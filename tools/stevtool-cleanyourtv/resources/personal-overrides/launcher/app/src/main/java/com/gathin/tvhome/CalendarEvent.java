package com.gathin.tvhome;

import java.time.Duration;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.Locale;

/**
 * Immutable calendar event shared by both Classic and Minimal UI editions.
 * Pure Java (no Android framework types) so unit tests run directly on the JVM.
 */
final class CalendarEvent {

    static final int DEFAULT_COLOR = 0xFF78A9FF;

    final String title;
    final long startMillis;
    final long endMillis;
    final boolean allDay;
    final String location;
    final String calendarName;
    final int colorArgb;

    CalendarEvent(String title, long startMillis, long endMillis, boolean allDay,
                  String location, String calendarName, int colorArgb) {
        this.title = title == null ? "" : title.trim();
        this.startMillis = startMillis;
        this.endMillis = endMillis >= startMillis ? endMillis : startMillis;
        this.allDay = allDay;
        this.location = location == null ? "" : location.trim();
        this.calendarName = calendarName == null ? "" : calendarName.trim();
        this.colorArgb = colorArgb == 0 ? DEFAULT_COLOR : (colorArgb | 0xFF000000);
    }

    boolean isHappeningNow(long nowMillis) {
        return isHappeningNow(nowMillis, ZoneId.systemDefault());
    }

    boolean isHappeningNow(long nowMillis, ZoneId zone) {
        if (allDay) {
            LocalDate today = Instant.ofEpochMilli(nowMillis).atZone(zone).toLocalDate();
            return CalendarDayGrouper.occursOnDay(this, today, zone);
        }
        return nowMillis >= startMillis && nowMillis < endMillis;
    }

    boolean isUpcomingOrLive(long nowMillis) {
        return isUpcomingOrLive(nowMillis, ZoneId.systemDefault());
    }

    boolean isUpcomingOrLive(long nowMillis, ZoneId zone) {
        if (allDay) {
            LocalDate today = Instant.ofEpochMilli(nowMillis).atZone(zone).toLocalDate();
            return CalendarDayGrouper.allDayEndDateExclusive(this).isAfter(today);
        }
        return endMillis > nowMillis;
    }

    String startTimeText(ZoneId zone, boolean use24h) {
        if (allDay) return "Todo el día";
        ZonedDateTime zdt = Instant.ofEpochMilli(startMillis).atZone(zone);
        DateTimeFormatter fmt = DateTimeFormatter.ofPattern(use24h ? "HH:mm" : "h:mm a", Locale.getDefault());
        return zdt.format(fmt);
    }

    String timeRangeText(ZoneId zone, boolean use24h) {
        if (allDay) return "Todo el día";
        DateTimeFormatter fmt = DateTimeFormatter.ofPattern(use24h ? "HH:mm" : "h:mm", Locale.getDefault());
        String s = Instant.ofEpochMilli(startMillis).atZone(zone).format(fmt);
        if (endMillis <= startMillis) return s;
        String e = Instant.ofEpochMilli(endMillis).atZone(zone).format(fmt);
        return s + " – " + e;
    }

    String dayBadge(long nowMillis, ZoneId zone, Locale locale) {
        LocalDate today = Instant.ofEpochMilli(nowMillis).atZone(zone).toLocalDate();
        LocalDate evDay = CalendarDayGrouper.startDate(this, zone);
        boolean es = locale != null && "es".equalsIgnoreCase(locale.getLanguage());
        if (allDay && CalendarDayGrouper.occursOnDay(this, today, zone)) {
            return es ? "Hoy" : "Today";
        }
        if (evDay.equals(today)) {
            if (isHappeningNow(nowMillis, zone)) return es ? "Ahora" : "Now";
            long mins = (startMillis - nowMillis + 59_999L) / 60_000L;
            if (mins > 0 && mins < 60) return es ? ("En " + mins + " min") : ("In " + mins + "m");
            if (mins >= 60 && mins <= 180) {
                long h = mins / 60;
                long rem = mins % 60;
                if (rem == 0) return es ? ("En " + h + "h") : ("In " + h + "h");
                return es ? ("En " + h + "h " + rem + "m") : ("In " + h + "h " + rem + "m");
            }
            return es ? "Hoy" : "Today";
        }
        if (evDay.equals(today.plusDays(1))) return es ? "Mañana" : "Tomorrow";
        DateTimeFormatter fmt = DateTimeFormatter.ofPattern("EEE d", locale != null ? locale : Locale.getDefault());
        String label = evDay.format(fmt).replace(".", "");
        return label.isEmpty() ? label : Character.toUpperCase(label.charAt(0)) + label.substring(1);
    }

    static String countdownText(long nowMillis, long targetMillis, Locale locale) {
        Duration d = Duration.ofMillis(Math.max(0L, targetMillis - nowMillis));
        long mins = Math.max(1L, (d.getSeconds() + 59L) / 60L);
        boolean es = locale != null && "es".equalsIgnoreCase(locale.getLanguage());
        if (mins < 60) return es ? ("En " + mins + " min") : ("In " + mins + " min");
        long hours = mins / 60;
        long rem = mins % 60;
        if (hours < 24) {
            return rem == 0
                    ? (es ? ("En " + hours + " h") : ("In " + hours + "h"))
                    : (es ? ("En " + hours + "h " + rem + "m") : ("In " + hours + "h " + rem + "m"));
        }
        long days = hours / 24;
        return es ? ("En " + days + (days == 1 ? " día" : " días"))
                : ("In " + days + (days == 1 ? " day" : " days"));
    }
}
