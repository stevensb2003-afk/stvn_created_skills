package com.gathin.tvhome;

import java.time.DayOfWeek;
import java.time.Duration;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/**
 * Dual-format Google Calendar parser shared across Classic & Minimal editions.
 * Pure Java (zero Android or third-party dependencies):
 *  - Google Apps Script Web App JSON (array or {"events": [...]})
 *  - Standard RFC-5545 iCal / .ics feeds (Google Calendar Secret iCal URL, iCloud, Outlook)
 *    with streaming line unfolding and DAILY/WEEKLY RRULE expansion within the visible window.
 */
final class CalendarParser {

    private static final DateTimeFormatter ICS_DATE = DateTimeFormatter.ofPattern("yyyyMMdd", Locale.ROOT);
    private static final DateTimeFormatter ICS_DT = DateTimeFormatter.ofPattern("yyyyMMdd'T'HHmmss", Locale.ROOT);

    private CalendarParser() {
    }

    static List<CalendarEvent> parse(String payload, long windowStartMillis, long windowEndMillis, ZoneId zone) {
        if (payload == null) return Collections.emptyList();
        String trimmed = payload.trim();
        if (trimmed.startsWith("\uFEFF")) trimmed = trimmed.substring(1).trim();
        if (trimmed.isEmpty()) return Collections.emptyList();
        ZoneId safeZone = zone != null ? zone : ZoneId.systemDefault();
        List<CalendarEvent> events;
        if (trimmed.startsWith("[") || trimmed.startsWith("{")) {
            events = parseJson(trimmed, windowStartMillis, windowEndMillis, safeZone);
        } else if (trimmed.contains("BEGIN:VEVENT") || trimmed.contains("BEGIN:VCALENDAR")) {
            events = parseIcs(trimmed, windowStartMillis, windowEndMillis, safeZone);
        } else {
            return Collections.emptyList();
        }
        events.sort((a, b) -> {
            int cmp = Long.compare(a.startMillis, b.startMillis);
            if (cmp != 0) return cmp;
            return a.title.compareToIgnoreCase(b.title);
        });
        return dedupe(events);
    }

    private static List<CalendarEvent> dedupe(List<CalendarEvent> input) {
        List<CalendarEvent> out = new ArrayList<>(input.size());
        Set<String> seen = new HashSet<>();
        for (CalendarEvent e : input) {
            String key = e.startMillis + "|" + e.endMillis + "|" + e.title.toLowerCase(Locale.ROOT);
            if (seen.add(key)) out.add(e);
        }
        return out;
    }

    /** Serializes parsed events to compact JSON for fast offline cache reload on TV startup. */
    static String serializeCache(List<CalendarEvent> events) {
        StringBuilder sb = new StringBuilder();
        sb.append("{\"events\":[");
        for (int i = 0; i < events.size(); i++) {
            CalendarEvent e = events.get(i);
            if (i > 0) sb.append(',');
            sb.append("{\"title\":\"").append(escapeJson(e.title))
                    .append("\",\"start\":").append(e.startMillis)
                    .append(",\"end\":").append(e.endMillis)
                    .append(",\"allDay\":").append(e.allDay)
                    .append(",\"location\":\"").append(escapeJson(e.location))
                    .append("\",\"calendar\":\"").append(escapeJson(e.calendarName))
                    .append("\",\"color\":\"").append(String.format(Locale.ROOT, "#%06X", e.colorArgb & 0xFFFFFF))
                    .append("\"}");
        }
        sb.append("]}");
        return sb.toString();
    }

    private static String escapeJson(String s) {
        if (s == null) return "";
        StringBuilder sb = new StringBuilder(s.length() + 8);
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            switch (c) {
                case '"': sb.append("\\\""); break;
                case '\\': sb.append("\\\\"); break;
                case '\n': sb.append("\\n"); break;
                case '\r': sb.append("\\r"); break;
                case '\t': sb.append("\\t"); break;
                default:
                    if (c < 0x20) sb.append(String.format(Locale.ROOT, "\\u%04x", (int) c));
                    else sb.append(c);
            }
        }
        return sb.toString();
    }

    // ---- JSON Parser (Apps Script Web App + Local Cache) ----------------------------------------

    @SuppressWarnings("unchecked")
    private static List<CalendarEvent> parseJson(String text, long winStart, long winEnd, ZoneId zone) {
        Object root;
        try {
            root = new MiniJson(text).parseValue();
        } catch (RuntimeException e) {
            return Collections.emptyList();
        }
        List<Object> rawList = null;
        String defaultCal = "Google Calendar";
        if (root instanceof List) {
            rawList = (List<Object>) root;
        } else if (root instanceof Map) {
            Map<String, Object> obj = (Map<String, Object>) root;
            if (obj.get("calendar") instanceof String) defaultCal = ((String) obj.get("calendar")).trim();
            Object evs = obj.get("events");
            if (!(evs instanceof List)) evs = obj.get("items");
            if (evs instanceof List) rawList = (List<Object>) evs;
        }
        if (rawList == null) return Collections.emptyList();

        List<CalendarEvent> out = new ArrayList<>();
        for (Object item : rawList) {
            if (!(item instanceof Map)) continue;
            Map<String, Object> m = (Map<String, Object>) item;
            String title = str(m, "title", str(m, "summary", ""));
            if (title.isEmpty()) continue;
            boolean allDay = bool(m, "allDay", bool(m, "isAllDay", false));
            long start = parseJsonTime(m.get("start"), zone, false);
            if (start == Long.MIN_VALUE) continue;
            long end = parseJsonTime(m.get("end"), zone, allDay);
            if (end == Long.MIN_VALUE || end < start) {
                end = allDay ? start + Duration.ofDays(1).toMillis() : start + Duration.ofHours(1).toMillis();
            }
            if (end <= winStart || start > winEnd) continue;
            String location = str(m, "location", "");
            String cal = str(m, "calendar", str(m, "calendarName", defaultCal));
            int color = parseHexColor(str(m, "color", ""), CalendarEvent.DEFAULT_COLOR);
            out.add(new CalendarEvent(title, start, end, allDay, location, cal, color));
        }
        return out;
    }

    @SuppressWarnings("unchecked")
    private static long parseJsonTime(Object raw, ZoneId zone, boolean isAllDayEnd) {
        if (raw instanceof Number) return ((Number) raw).longValue();
        if (raw instanceof Map) {
            Map<String, Object> nested = (Map<String, Object>) raw;
            Object dt = nested.get("dateTime");
            if (dt != null) return parseJsonTime(dt, zone, isAllDayEnd);
            Object d = nested.get("date");
            if (d != null) return parseJsonTime(d, zone, isAllDayEnd);
            return Long.MIN_VALUE;
        }
        if (!(raw instanceof String)) return Long.MIN_VALUE;
        String s = ((String) raw).trim();
        if (s.isEmpty()) return Long.MIN_VALUE;
        try {
            if (s.length() == 10 && s.charAt(4) == '-' && s.charAt(7) == '-') {
                return LocalDate.parse(s).atStartOfDay(zone).toInstant().toEpochMilli();
            }
            if (s.endsWith("Z") || s.endsWith("z")) {
                return Instant.parse(s).toEpochMilli();
            }
            return OffsetDateTime.parse(s).toInstant().toEpochMilli();
        } catch (Exception ignored) {
            try {
                return LocalDateTime.parse(s).atZone(zone).toInstant().toEpochMilli();
            } catch (Exception ignored2) {
                return Long.MIN_VALUE;
            }
        }
    }

    // ---- RFC-5545 iCal (.ics) Parser ------------------------------------------------------------

    private static List<CalendarEvent> parseIcs(String text, long winStart, long winEnd, ZoneId zone) {
        List<String> lines = unfoldIcsLines(text);
        List<CalendarEvent> out = new ArrayList<>();
        String calName = "Google Calendar";
        boolean inEvent = false;
        String summary = "", location = "", dtStartRaw = null, dtStartParam = "", dtEndRaw = null, dtEndParam = "", rrule = null;
        String status = "";

        for (String line : lines) {
            if ("BEGIN:VEVENT".equalsIgnoreCase(line)) {
                inEvent = true;
                summary = "";
                location = "";
                dtStartRaw = null;
                dtStartParam = "";
                dtEndRaw = null;
                dtEndParam = "";
                rrule = null;
                status = "";
                continue;
            }
            if ("END:VEVENT".equalsIgnoreCase(line)) {
                if (inEvent && !"CANCELLED".equalsIgnoreCase(status) && !summary.isEmpty() && dtStartRaw != null) {
                    emitIcsEvent(out, summary, location, calName, dtStartParam, dtStartRaw, dtEndParam, dtEndRaw, rrule, winStart, winEnd, zone);
                }
                inEvent = false;
                continue;
            }
            int colon = line.indexOf(':');
            if (colon <= 0) continue;
            String head = line.substring(0, colon);
            String value = line.substring(colon + 1);
            int semi = head.indexOf(';');
            String key = (semi >= 0 ? head.substring(0, semi) : head).toUpperCase(Locale.ROOT);
            String params = semi >= 0 ? head.substring(semi + 1) : "";

            if (!inEvent) {
                if ("X-WR-CALNAME".equals(key)) calName = unescapeIcs(value).trim();
                continue;
            }
            switch (key) {
                case "SUMMARY": summary = unescapeIcs(value); break;
                case "LOCATION": location = unescapeIcs(value); break;
                case "STATUS": status = value.trim(); break;
                case "DTSTART": dtStartParam = params; dtStartRaw = value.trim(); break;
                case "DTEND": dtEndParam = params; dtEndRaw = value.trim(); break;
                case "RRULE": rrule = value.trim(); break;
                default: break;
            }
        }
        return out;
    }

    private static void emitIcsEvent(List<CalendarEvent> out, String summary, String location, String calName,
                                     String startParam, String startVal, String endParam, String endVal,
                                     String rrule, long winStart, long winEnd, ZoneId zone) {
        boolean allDay = startParam.toUpperCase(Locale.ROOT).contains("VALUE=DATE")
                || (startVal.length() == 8 && !startVal.contains("T"));
        ZoneId evZone = extractTzid(startParam, zone);
        ZonedDateTime startZdt = parseIcsDateTime(startVal, allDay, evZone);
        if (startZdt == null) return;
        long startMs = startZdt.toInstant().toEpochMilli();

        long durationMs;
        if (endVal != null && !endVal.isEmpty()) {
            ZoneId endZone = extractTzid(endParam, evZone);
            ZonedDateTime endZdt = parseIcsDateTime(endVal, allDay, endZone);
            durationMs = (endZdt != null && endZdt.toInstant().toEpochMilli() > startMs)
                    ? endZdt.toInstant().toEpochMilli() - startMs
                    : (allDay ? Duration.ofDays(1).toMillis() : Duration.ofHours(1).toMillis());
        } else {
            durationMs = allDay ? Duration.ofDays(1).toMillis() : Duration.ofHours(1).toMillis();
        }

        int color = pickColorForCalendar(calName);
        if (rrule == null || rrule.isEmpty()) {
            long endMs = startMs + durationMs;
            if (endMs > winStart && startMs <= winEnd) {
                out.add(new CalendarEvent(summary, startMs, endMs, allDay, location, calName, color));
            }
            return;
        }
        expandRrule(out, summary, location, calName, color, allDay, startZdt, durationMs, rrule, winStart, winEnd, evZone);
    }

    private static void expandRrule(List<CalendarEvent> out, String summary, String location, String calName,
                                    int color, boolean allDay, ZonedDateTime firstStart, long durationMs,
                                    String rrule, long winStart, long winEnd, ZoneId evZone) {
        Map<String, String> parts = new HashMap<>();
        for (String token : rrule.split(";")) {
            int eq = token.indexOf('=');
            if (eq > 0) parts.put(token.substring(0, eq).toUpperCase(Locale.ROOT), token.substring(eq + 1));
        }
        String freq = parts.getOrDefault("FREQ", "");
        int interval = 1;
        try {
            if (parts.containsKey("INTERVAL")) interval = Math.max(1, Integer.parseInt(parts.get("INTERVAL")));
        } catch (NumberFormatException ignored) {}
        int maxCount = Integer.MAX_VALUE;
        try {
            if (parts.containsKey("COUNT")) maxCount = Math.max(1, Integer.parseInt(parts.get("COUNT")));
        } catch (NumberFormatException ignored) {}
        long untilMs = Long.MAX_VALUE;
        if (parts.containsKey("UNTIL")) {
            String u = parts.get("UNTIL");
            ZonedDateTime uZdt = parseIcsDateTime(u, u.length() == 8, evZone);
            if (uZdt != null) untilMs = uZdt.toInstant().toEpochMilli();
        }
        long stopMs = Math.min(winEnd, untilMs);
        if (firstStart.toInstant().toEpochMilli() > stopMs) return;

        if ("DAILY".equals(freq)) {
            int emitted = 0;
            ZonedDateTime cur = firstStart;
            // Fast-forward old daily rules so we don't iterate years of past events
            long startMs = cur.toInstant().toEpochMilli();
            if (maxCount == Integer.MAX_VALUE && startMs + durationMs < winStart) {
                long daysBehind = Duration.between(cur.toInstant(), Instant.ofEpochMilli(winStart)).toDays();
                long skip = Math.max(0L, (daysBehind / interval) - 1L);
                cur = cur.plusDays(skip * interval);
            }
            for (int guard = 0; guard < 1000 && emitted < maxCount; guard++) {
                long ms = cur.toInstant().toEpochMilli();
                if (ms > stopMs) break;
                emitted++;
                if (ms + durationMs > winStart && ms <= winEnd) {
                    out.add(new CalendarEvent(summary, ms, ms + durationMs, allDay, location, calName, color));
                }
                cur = cur.plusDays(interval);
            }
        } else if ("WEEKLY".equals(freq)) {
            Set<DayOfWeek> byDays = parseByDay(parts.get("BYDAY"));
            if (byDays.isEmpty()) byDays.add(firstStart.getDayOfWeek());
            ZonedDateTime weekStart = firstStart.with(DayOfWeek.MONDAY);
            if (maxCount == Integer.MAX_VALUE && weekStart.plusWeeks(1).toInstant().toEpochMilli() < winStart) {
                long weeksBehind = Duration.between(weekStart.toInstant(), Instant.ofEpochMilli(winStart)).toDays() / 7;
                long skip = Math.max(0L, (weeksBehind / interval) - 1L);
                weekStart = weekStart.plusWeeks(skip * interval);
            }
            int emitted = 0;
            long firstMs = firstStart.toInstant().toEpochMilli();
            for (int w = 0; w < 600 && emitted < maxCount; w++) {
                if (weekStart.toInstant().toEpochMilli() > stopMs) break;
                for (int d = 0; d < 7 && emitted < maxCount; d++) {
                    ZonedDateTime cand = weekStart.plusDays(d);
                    if (!byDays.contains(cand.getDayOfWeek())) continue;
                    long ms = cand.toInstant().toEpochMilli();
                    if (ms < firstMs) continue;
                    if (ms > stopMs) return;
                    emitted++;
                    if (ms + durationMs > winStart && ms <= winEnd) {
                        out.add(new CalendarEvent(summary, ms, ms + durationMs, allDay, location, calName, color));
                    }
                }
                weekStart = weekStart.plusWeeks(interval);
            }
        } else {
            // Fallback for MONTHLY / YEARLY: check base occurrence or simple step
            long ms = firstStart.toInstant().toEpochMilli();
            if (ms + durationMs > winStart && ms <= winEnd) {
                out.add(new CalendarEvent(summary, ms, ms + durationMs, allDay, location, calName, color));
            }
        }
    }

    private static Set<DayOfWeek> parseByDay(String raw) {
        Set<DayOfWeek> set = new HashSet<>();
        if (raw == null || raw.isEmpty()) return set;
        for (String tok : raw.split(",")) {
            String t = tok.trim().toUpperCase(Locale.ROOT);
            if (t.endsWith("MO")) set.add(DayOfWeek.MONDAY);
            else if (t.endsWith("TU")) set.add(DayOfWeek.TUESDAY);
            else if (t.endsWith("WE")) set.add(DayOfWeek.WEDNESDAY);
            else if (t.endsWith("TH")) set.add(DayOfWeek.THURSDAY);
            else if (t.endsWith("FR")) set.add(DayOfWeek.FRIDAY);
            else if (t.endsWith("SA")) set.add(DayOfWeek.SATURDAY);
            else if (t.endsWith("SU")) set.add(DayOfWeek.SUNDAY);
        }
        return set;
    }

    private static ZoneId extractTzid(String params, ZoneId fallback) {
        if (params == null || params.isEmpty()) return fallback;
        for (String p : params.split(";")) {
            int eq = p.indexOf('=');
            if (eq > 0 && "TZID".equalsIgnoreCase(p.substring(0, eq).trim())) {
                String tz = p.substring(eq + 1).trim().replace("\"", "");
                try {
                    return ZoneId.of(tz);
                } catch (Exception ignored) {
                    return fallback;
                }
            }
        }
        return fallback;
    }

    private static ZonedDateTime parseIcsDateTime(String raw, boolean allDay, ZoneId zone) {
        if (raw == null || raw.isEmpty()) return null;
        try {
            if (allDay || raw.length() == 8) {
                return LocalDate.parse(raw.substring(0, 8), ICS_DATE).atStartOfDay(zone);
            }
            boolean utc = raw.endsWith("Z") || raw.endsWith("z");
            String core = utc ? raw.substring(0, raw.length() - 1) : raw;
            if (core.length() < 15) return null;
            LocalDateTime ldt = LocalDateTime.parse(core.substring(0, 15), ICS_DT);
            return utc ? ldt.atZone(ZoneOffset.UTC).withZoneSameInstant(zone) : ldt.atZone(zone);
        } catch (Exception ignored) {
            return null;
        }
    }

    private static List<String> unfoldIcsLines(String text) {
        List<String> out = new ArrayList<>();
        String[] raw = text.replace("\r\n", "\n").replace('\r', '\n').split("\n");
        for (String line : raw) {
            if ((line.startsWith(" ") || line.startsWith("\t")) && !out.isEmpty()) {
                out.set(out.size() - 1, out.get(out.size() - 1) + line.substring(1));
            } else if (!line.isEmpty()) {
                out.add(line);
            }
        }
        return out;
    }

    private static String unescapeIcs(String s) {
        if (s == null) return "";
        return s.replace("\\n", " ").replace("\\N", " ")
                .replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\");
    }

    private static int pickColorForCalendar(String name) {
        int[] palette = {0xFF78A9FF, 0xFF6FDC8C, 0xFFF1C21B, 0xFFD4BBFF, 0xFF7DD3FC};
        int idx = Math.abs((name == null ? "" : name).hashCode()) % palette.length;
        return palette[idx];
    }

    private static int parseHexColor(String hex, int fallback) {
        if (hex == null) return fallback;
        String s = hex.trim();
        if (s.startsWith("#")) s = s.substring(1);
        if (s.length() == 6) {
            try { return 0xFF000000 | Integer.parseInt(s, 16); } catch (NumberFormatException ignored) {}
        } else if (s.length() == 8) {
            try { return (int) Long.parseLong(s, 16); } catch (NumberFormatException ignored) {}
        }
        return fallback;
    }

    private static String str(Map<String, Object> m, String key, String fallback) {
        Object v = m.get(key);
        return v instanceof String ? ((String) v).trim() : fallback;
    }

    private static boolean bool(Map<String, Object> m, String key, boolean fallback) {
        Object v = m.get(key);
        return v instanceof Boolean ? (Boolean) v : fallback;
    }

    // ---- Tiny Pure-Java JSON Reader (Zero Android dependencies) ---------------------------------

    private static final class MiniJson {
        private final String s;
        private int pos;

        MiniJson(String s) { this.s = s; }

        Object parseValue() {
            skipWs();
            if (pos >= s.length()) throw new IllegalArgumentException("Unexpected end");
            char c = s.charAt(pos);
            if (c == '{') return parseObject();
            if (c == '[') return parseArray();
            if (c == '"') return parseString();
            if (c == 't') { expect("true"); return Boolean.TRUE; }
            if (c == 'f') { expect("false"); return Boolean.FALSE; }
            if (c == 'n') { expect("null"); return null; }
            return parseNumber();
        }

        private Map<String, Object> parseObject() {
            pos++; // '{'
            Map<String, Object> map = new HashMap<>();
            skipWs();
            if (peek('}')) { pos++; return map; }
            while (true) {
                skipWs();
                String key = parseString();
                skipWs();
                if (!peek(':')) throw new IllegalArgumentException("Expected :");
                pos++;
                Object val = parseValue();
                map.put(key, val);
                skipWs();
                if (peek('}')) { pos++; return map; }
                if (!peek(',')) throw new IllegalArgumentException("Expected ,");
                pos++;
            }
        }

        private List<Object> parseArray() {
            pos++; // '['
            List<Object> list = new ArrayList<>();
            skipWs();
            if (peek(']')) { pos++; return list; }
            while (true) {
                list.add(parseValue());
                skipWs();
                if (peek(']')) { pos++; return list; }
                if (!peek(',')) throw new IllegalArgumentException("Expected ,");
                pos++;
            }
        }

        private String parseString() {
            if (!peek('"')) throw new IllegalArgumentException("Expected \"");
            pos++;
            StringBuilder sb = new StringBuilder();
            while (pos < s.length()) {
                char c = s.charAt(pos++);
                if (c == '"') return sb.toString();
                if (c == '\\' && pos < s.length()) {
                    char esc = s.charAt(pos++);
                    switch (esc) {
                        case '"': sb.append('"'); break;
                        case '\\': sb.append('\\'); break;
                        case '/': sb.append('/'); break;
                        case 'n': sb.append('\n'); break;
                        case 'r': sb.append('\r'); break;
                        case 't': sb.append('\t'); break;
                        case 'u':
                            if (pos + 4 <= s.length()) {
                                sb.append((char) Integer.parseInt(s.substring(pos, pos + 4), 16));
                                pos += 4;
                            }
                            break;
                        default: sb.append(esc); break;
                    }
                } else {
                    sb.append(c);
                }
            }
            throw new IllegalArgumentException("Unterminated string");
        }

        private Number parseNumber() {
            int start = pos;
            if (peek('-')) pos++;
            while (pos < s.length() && Character.isDigit(s.charAt(pos))) pos++;
            boolean isFloat = false;
            if (peek('.')) { isFloat = true; pos++; while (pos < s.length() && Character.isDigit(s.charAt(pos))) pos++; }
            if (peek('e') || peek('E')) {
                isFloat = true;
                pos++;
                if (peek('+') || peek('-')) pos++;
                while (pos < s.length() && Character.isDigit(s.charAt(pos))) pos++;
            }
            String num = s.substring(start, pos);
            return isFloat ? Double.parseDouble(num) : Long.parseLong(num);
        }

        private void expect(String lit) {
            if (!s.startsWith(lit, pos)) throw new IllegalArgumentException("Expected " + lit);
            pos += lit.length();
        }

        private boolean peek(char c) { return pos < s.length() && s.charAt(pos) == c; }

        private void skipWs() {
            while (pos < s.length() && s.charAt(pos) <= ' ') pos++;
        }
    }
}
