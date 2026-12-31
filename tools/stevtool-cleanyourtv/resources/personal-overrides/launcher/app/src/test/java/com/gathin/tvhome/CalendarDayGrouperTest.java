package com.gathin.tvhome;

import org.junit.Test;

import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import java.util.Locale;
import java.util.Map;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

/** Pure-JVM tests verifying allDay UTC bucketing across time zones and weekly grouping. */
public class CalendarDayGrouperTest {

    @Test
    public void allDayEventInCostaRicaDoesNotBleedIntoPreviousDay() {
        ZoneId costaRica = ZoneId.of("America/Costa_Rica"); // UTC-6
        long startUtc = Instant.parse("2026-12-30T00:00:00Z").toEpochMilli();
        long endUtc = Instant.parse("2026-12-31T00:00:00Z").toEpochMilli();
        CalendarEvent bday = new CalendarEvent("Cumple Nimrod", startUtc, endUtc, true, "", "8. Cumpleaños", 0xFF00AA88);

        assertFalse(CalendarDayGrouper.occursOnDay(bday, LocalDate.of(2026, 12, 29), costaRica));
        assertTrue(CalendarDayGrouper.occursOnDay(bday, LocalDate.of(2026, 12, 30), costaRica));
        assertFalse(CalendarDayGrouper.occursOnDay(bday, LocalDate.of(2026, 12, 31), costaRica));

        // Even at 23:30 Costa Rica time on Dec 30 (which is Dec 31 05:30 UTC), it is STILL "Hoy" and live!
        long lateEveningCr = Instant.parse("2026-12-31T05:30:00Z").toEpochMilli();
        assertTrue(bday.isHappeningNow(lateEveningCr, costaRica));
        assertTrue(bday.isUpcomingOrLive(lateEveningCr, costaRica));
        assertEquals("Hoy", bday.dayBadge(lateEveningCr, costaRica, new Locale("es")));
    }

    @Test
    public void allDayEventInTokyoDoesNotBleedIntoNextDay() {
        ZoneId tokyo = ZoneId.of("Asia/Tokyo"); // UTC+9
        long startUtc = Instant.parse("2026-12-30T00:00:00Z").toEpochMilli();
        long endUtc = Instant.parse("2026-12-31T00:00:00Z").toEpochMilli();
        CalendarEvent holiday = new CalendarEvent("Year End", startUtc, endUtc, true, "", "Holidays", 0xFF4488FF);

        assertFalse(CalendarDayGrouper.occursOnDay(holiday, LocalDate.of(2026, 12, 29), tokyo));
        assertTrue(CalendarDayGrouper.occursOnDay(holiday, LocalDate.of(2026, 12, 30), tokyo));
        assertFalse(CalendarDayGrouper.occursOnDay(holiday, LocalDate.of(2026, 12, 31), tokyo));
    }

    @Test
    public void multiDayAllDaySpansExactDaysAndSortsBeforeTimedEvents() {
        ZoneId cr = ZoneId.of("America/Costa_Rica");
        CalendarEvent trip = new CalendarEvent("Viaje",
                Instant.parse("2026-12-29T00:00:00Z").toEpochMilli(),
                Instant.parse("2027-01-01T00:00:00Z").toEpochMilli(),
                true, "", "Personal", 0xFF3366FF);
        CalendarEvent morning = new CalendarEvent("Vuelo",
                Instant.parse("2026-12-29T16:00:00Z").toEpochMilli(), // 10:00 AM CR
                Instant.parse("2026-12-29T18:00:00Z").toEpochMilli(),
                false, "SJO", "Personal", 0xFFFF6633);
        CalendarEvent evening = new CalendarEvent("Cena",
                Instant.parse("2026-12-30T01:00:00Z").toEpochMilli(), // 7:00 PM Dec 29 CR
                Instant.parse("2026-12-30T03:00:00Z").toEpochMilli(),
                false, "", "Familia", 0xFF22AA66);

        List<CalendarEvent> dec29 = CalendarDayGrouper.eventsForDay(
                Arrays.asList(evening, morning, trip), LocalDate.of(2026, 12, 29), cr);
        assertEquals(3, dec29.size());
        assertEquals("Viaje", dec29.get(0).title);
        assertEquals("Vuelo", dec29.get(1).title);
        assertEquals("Cena", dec29.get(2).title);

        List<List<CalendarEvent>> week = CalendarDayGrouper.groupWeek(
                Collections.singletonList(trip), LocalDate.of(2026, 12, 28), cr);
        assertEquals(0, week.get(0).size()); // Mon 28
        assertEquals(1, week.get(1).size()); // Tue 29
        assertEquals(1, week.get(2).size()); // Wed 30
        assertEquals(1, week.get(3).size()); // Thu 31
        assertEquals(0, week.get(4).size()); // Fri 1
    }

    @Test
    public void groupRangeIncludesEmptyTodayAndOnlyPopulatedFutureDays() {
        ZoneId cr = ZoneId.of("America/Costa_Rica");
        CalendarEvent fri = new CalendarEvent("Mejenga",
                Instant.parse("2027-01-02T01:00:00Z").toEpochMilli(), // Fri Jan 1 7:00 PM CR
                Instant.parse("2027-01-02T02:00:00Z").toEpochMilli(),
                false, "", "Personal", 0xFF3366FF);
        Map<LocalDate, List<CalendarEvent>> range = CalendarDayGrouper.groupRange(
                Collections.singletonList(fri), LocalDate.of(2026, 12, 28), 14, cr, true);
        assertEquals(2, range.size());
        assertTrue(range.containsKey(LocalDate.of(2026, 12, 28)));
        assertTrue(range.containsKey(LocalDate.of(2027, 1, 1)));
    }
}
