package com.gathin.tvhome;

import org.junit.Test;

import java.time.Instant;
import java.time.ZoneId;
import java.util.List;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

public class CalendarParserTest {

    private static final ZoneId UTC = ZoneId.of("UTC");

    @Test
    public void parsesAppsScriptJsonAndRoundTripsCache() {
        String json = "{\"generatedAt\":\"2026-12-25T14:00:00Z\",\"events\":["
                + "{\"title\":\"Cena Sharon\",\"start\":\"2026-12-25T20:00:00Z\",\"end\":\"2026-12-25T22:00:00Z\","
                + "\"allDay\":false,\"location\":\"Sala\",\"calendar\":\"Familia\",\"color\":\"#F1C21B\"},"
                + "{\"title\":\"Revisión \\\"CleanYourTV\\\"\",\"start\":\"2026-12-25T15:00:00Z\",\"end\":\"2026-12-25T15:45:00Z\","
                + "\"allDay\":false,\"location\":\"Meet\",\"calendar\":\"Trabajo\",\"color\":\"#78A9FF\"},"
                + "{\"title\":\"Old event\",\"start\":\"2026-11-01T10:00:00Z\",\"end\":\"2026-11-01T11:00:00Z\"}"
                + "]}";
        long winStart = Instant.parse("2026-12-24T00:00:00Z").toEpochMilli();
        long winEnd = Instant.parse("2027-01-05T00:00:00Z").toEpochMilli();

        List<CalendarEvent> events = CalendarParser.parse(json, winStart, winEnd, UTC);
        assertEquals(2, events.size());
        assertEquals("Revisión \"CleanYourTV\"", events.get(0).title);
        assertEquals(0xFF78A9FF, events.get(0).colorArgb);
        assertEquals("Cena Sharon", events.get(1).title);
        assertEquals("Familia", events.get(1).calendarName);

        String cached = CalendarParser.serializeCache(events);
        List<CalendarEvent> reloaded = CalendarParser.parse(cached, winStart, winEnd, UTC);
        assertEquals(2, reloaded.size());
        assertEquals(events.get(0).title, reloaded.get(0).title);
        assertEquals(events.get(1).colorArgb, reloaded.get(1).colorArgb);
    }

    @Test
    public void parsesIcsWithUnfoldingAllDayAndWeeklyRrule() {
        String ics = "BEGIN:VCALENDAR\r\n"
                + "X-WR-CALNAME:Personal\r\n"
                + "BEGIN:VEVENT\r\n"
                + "SUMMARY:Navidad en\r\n"
                + "  familia\r\n"
                + "DTSTART;VALUE=DATE:20261225\r\n"
                + "DTEND;VALUE=DATE:20261226\r\n"
                + "END:VEVENT\r\n"
                + "BEGIN:VEVENT\r\n"
                + "SUMMARY:Gimnasio\r\n"
                + "LOCATION:SmartFit\\, Escazú\r\n"
                + "DTSTART:20261221T173000Z\r\n"
                + "DTEND:20261221T183000Z\r\n"
                + "RRULE:FREQ=WEEKLY;BYDAY=MO,WE,FR\r\n"
                + "END:VEVENT\r\n"
                + "BEGIN:VEVENT\r\n"
                + "SUMMARY:Cancelled\r\n"
                + "STATUS:CANCELLED\r\n"
                + "DTSTART:20261225T120000Z\r\n"
                + "END:VEVENT\r\n"
                + "END:VCALENDAR\r\n";

        long winStart = Instant.parse("2026-12-25T00:00:00Z").toEpochMilli();
        long winEnd = Instant.parse("2026-12-29T00:00:00Z").toEpochMilli();

        List<CalendarEvent> events = CalendarParser.parse(ics, winStart, winEnd, UTC);
        // Dec 25 all-day + Fri Dec 25 gym + Mon Dec 28 gym = 3 events
        assertEquals(3, events.size());
        assertTrue(events.get(0).allDay);
        assertEquals("Navidad en familia", events.get(0).title);
        assertFalse(events.get(1).allDay);
        assertEquals("Gimnasio", events.get(1).title);
        assertEquals("SmartFit, Escazú", events.get(1).location);
        assertEquals("Personal", events.get(1).calendarName);
    }
}
