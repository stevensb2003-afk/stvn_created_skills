package com.gathin.tvhome;

import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Pure-Java date bucketing for Google Calendar events (JVM unit-testable, zero Android dependencies).
 *
 * Properly handles Android CalendarContract / RFC-5545 all-day events stored at UTC midnight
 * so an all-day event in UTC-6 (Costa Rica) or UTC+9 (Tokyo) lands ONLY on its true calendar day(s)
 * and never bleeds into the previous evening.
 */
final class CalendarDayGrouper {

    private static final Comparator<CalendarEvent> DAY_ORDER = (a, b) -> {
        if (a.allDay != b.allDay) return a.allDay ? -1 : 1;
        return Long.compare(a.startMillis, b.startMillis);
    };

    private CalendarDayGrouper() {
    }

    /** Inclusive start LocalDate for an event (UTC for allDay, local zone for timed). */
    static LocalDate startDate(CalendarEvent ev, ZoneId localZone) {
        if (ev.allDay) {
            return Instant.ofEpochMilli(ev.startMillis).atZone(ZoneOffset.UTC).toLocalDate();
        }
        return Instant.ofEpochMilli(ev.startMillis).atZone(localZone).toLocalDate();
    }

    /** Exclusive end LocalDate for an all-day event in UTC (at least startDate + 1 day). */
    static LocalDate allDayEndDateExclusive(CalendarEvent ev) {
        LocalDate start = Instant.ofEpochMilli(ev.startMillis).atZone(ZoneOffset.UTC).toLocalDate();
        LocalDate end = Instant.ofEpochMilli(ev.endMillis).atZone(ZoneOffset.UTC).toLocalDate();
        return end.isAfter(start) ? end : start.plusDays(1);
    }

    /** Returns true if event occurs on the given local calendar date. */
    static boolean occursOnDay(CalendarEvent ev, LocalDate day, ZoneId localZone) {
        if (ev == null || day == null) return false;
        if (ev.allDay) {
            LocalDate start = startDate(ev, localZone);
            LocalDate endExcl = allDayEndDateExclusive(ev);
            return !day.isBefore(start) && day.isBefore(endExcl);
        }
        long dayStart = day.atStartOfDay(localZone).toInstant().toEpochMilli();
        long dayEnd = day.plusDays(1).atStartOfDay(localZone).toInstant().toEpochMilli();
        if (ev.endMillis <= ev.startMillis) {
            return ev.startMillis >= dayStart && ev.startMillis < dayEnd;
        }
        return ev.endMillis > dayStart && ev.startMillis < dayEnd;
    }

    /** Returns all events occurring on a single day, sorted with all-day events first then chronologically. */
    static List<CalendarEvent> eventsForDay(List<CalendarEvent> events, LocalDate day, ZoneId localZone) {
        if (events == null || events.isEmpty() || day == null) return Collections.emptyList();
        List<CalendarEvent> out = new ArrayList<>();
        for (CalendarEvent ev : events) {
            if (occursOnDay(ev, day, localZone)) out.add(ev);
        }
        if (out.size() > 1) out.sort(DAY_ORDER);
        return out;
    }

    /** Pre-groups a 7-day Monday..Sunday window once (so WeekCalendarView.onDraw does zero O(N) filtering). */
    static List<List<CalendarEvent>> groupWeek(List<CalendarEvent> events, LocalDate monday, ZoneId localZone) {
        List<List<CalendarEvent>> buckets = new ArrayList<>(7);
        for (int i = 0; i < 7; i++) {
            buckets.add(eventsForDay(events, monday.plusDays(i), localZone));
        }
        return buckets;
    }

    /** Groups upcoming events across [startDay, startDay + numDays) keeping only days with events (plus today). */
    static Map<LocalDate, List<CalendarEvent>> groupRange(List<CalendarEvent> events, LocalDate startDay,
                                                          int numDays, ZoneId localZone, boolean includeEmptyToday) {
        Map<LocalDate, List<CalendarEvent>> map = new LinkedHashMap<>();
        for (int i = 0; i < numDays; i++) {
            LocalDate day = startDay.plusDays(i);
            List<CalendarEvent> dayList = eventsForDay(events, day, localZone);
            if (!dayList.isEmpty() || (includeEmptyToday && i == 0)) {
                map.put(day, dayList);
            }
        }
        return map;
    }
}
