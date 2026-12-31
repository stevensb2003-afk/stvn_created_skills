package com.gathin.tvhome;

import android.Manifest;
import android.accounts.Account;
import android.content.ContentResolver;
import android.content.ContentUris;
import android.content.Context;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.net.Uri;
import android.os.Bundle;
import android.provider.CalendarContract;
import android.util.Log;

import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * Native Google Account Calendar provider backed directly by Android TV's built-in
 * GoogleCalendarSyncAdapter + CalendarContract.
 * Automatically surfaces ALL calendars belonging to the TV's signed-in Google account(s)
 * with their real Google Calendar colors and expanded recurring events — zero QR or iCal links needed!
 */
final class DeviceCalendarProvider {

    private static final String TAG = "TvHome.DeviceCal";

    static final class CalendarInfo {
        final long id;
        final String accountName;
        final String accountType;
        final String displayName;
        final int colorArgb;
        final boolean systemVisible;

        CalendarInfo(long id, String accountName, String accountType, String displayName,
                     int colorArgb, boolean systemVisible) {
            this.id = id;
            this.accountName = accountName == null ? "" : accountName;
            this.accountType = accountType == null ? "" : accountType;
            this.displayName = (displayName == null || displayName.trim().isEmpty())
                    ? this.accountName : displayName.trim();
            this.colorArgb = colorArgb == 0 ? CalendarEvent.DEFAULT_COLOR : (colorArgb | 0xFF000000);
            this.systemVisible = systemVisible;
        }
    }

    private DeviceCalendarProvider() {
    }

    static boolean hasPermission(Context ctx) {
        return ctx.checkSelfPermission(Manifest.permission.READ_CALENDAR) == PackageManager.PERMISSION_GRANTED;
    }

    /** Lists all calendars synced on the TV (prioritizing Google accounts). */
    static List<CalendarInfo> listCalendars(Context ctx) {
        if (!hasPermission(ctx)) return Collections.emptyList();
        List<CalendarInfo> out = new ArrayList<>();
        String[] proj = {
                CalendarContract.Calendars._ID,
                CalendarContract.Calendars.ACCOUNT_NAME,
                CalendarContract.Calendars.ACCOUNT_TYPE,
                CalendarContract.Calendars.CALENDAR_DISPLAY_NAME,
                CalendarContract.Calendars.CALENDAR_COLOR,
                CalendarContract.Calendars.VISIBLE
        };
        try (Cursor c = ctx.getContentResolver().query(
                CalendarContract.Calendars.CONTENT_URI, proj, null, null,
                CalendarContract.Calendars.ACCOUNT_NAME + " ASC, "
                        + CalendarContract.Calendars.IS_PRIMARY + " DESC, "
                        + CalendarContract.Calendars.CALENDAR_DISPLAY_NAME + " ASC")) {
            if (c == null) return out;
            while (c.moveToNext()) {
                long id = c.getLong(0);
                String acctName = c.getString(1);
                String acctType = c.getString(2);
                String dispName = c.getString(3);
                int color = c.getInt(4);
                boolean vis = c.getInt(5) != 0;
                out.add(new CalendarInfo(id, acctName, acctType, dispName, color, vis));
            }
        } catch (Throwable t) {
            Log.w(TAG, "listCalendars failed: " + t.getMessage());
        }
        return out;
    }

    /** Unique signed-in Google account names visible in CalendarProvider. */
    static List<String> accountNames(List<CalendarInfo> calendars) {
        List<String> names = new ArrayList<>();
        Set<String> seen = new HashSet<>();
        for (CalendarInfo info : calendars) {
            if (!info.accountName.isEmpty() && seen.add(info.accountName)) {
                names.add(info.accountName);
            }
        }
        return names;
    }

    /** Loads expanded event instances across all non-hidden calendars of the TV's Google account(s). */
    static List<CalendarEvent> loadEvents(Context ctx, Set<String> hiddenCalendarIds) {
        if (!hasPermission(ctx)) return Collections.emptyList();
        long now = System.currentTimeMillis();
        long start = now - Duration.ofDays(7).toMillis();
        long end = now + Duration.ofDays(14).toMillis();

        Uri.Builder builder = CalendarContract.Instances.CONTENT_URI.buildUpon();
        ContentUris.appendId(builder, start);
        ContentUris.appendId(builder, end);

        String[] proj = {
                CalendarContract.Instances.CALENDAR_ID,
                CalendarContract.Instances.TITLE,
                CalendarContract.Instances.BEGIN,
                CalendarContract.Instances.END,
                CalendarContract.Instances.ALL_DAY,
                CalendarContract.Instances.EVENT_LOCATION,
                CalendarContract.Instances.CALENDAR_DISPLAY_NAME,
                CalendarContract.Instances.DISPLAY_COLOR,
                CalendarContract.Instances.CALENDAR_COLOR
        };
        List<CalendarEvent> out = new ArrayList<>();
        try (Cursor c = ctx.getContentResolver().query(
                builder.build(), proj, null, null,
                CalendarContract.Instances.BEGIN + " ASC")) {
            if (c == null) return out;
            while (c.moveToNext()) {
                String calId = String.valueOf(c.getLong(0));
                if (hiddenCalendarIds != null && hiddenCalendarIds.contains(calId)) continue;
                String title = c.getString(1);
                if (title == null || title.trim().isEmpty()) title = "(Sin título)";
                long evStart = c.getLong(2);
                long evEnd = c.getLong(3);
                boolean allDay = c.getInt(4) != 0;
                String loc = c.getString(5);
                String calName = c.getString(6);
                int color = c.getInt(7);
                if (color == 0) color = c.getInt(8);
                out.add(new CalendarEvent(title, evStart, evEnd, allDay, loc, calName, color));
            }
        } catch (Throwable t) {
            Log.w(TAG, "loadEvents failed: " + t.getMessage());
        }
        out.sort(Comparator.comparingLong(e -> e.startMillis));
        return out;
    }

    /** Requests an immediate sync from GoogleCalendarSyncAdapter for every synced Google account on the TV. */
    static boolean requestGoogleSync(Context ctx) {
        List<CalendarInfo> cals = listCalendars(ctx);
        Map<String, Account> accounts = new LinkedHashMap<>();
        for (CalendarInfo info : cals) {
            if (!info.accountName.isEmpty() && !info.accountType.isEmpty()) {
                accounts.put(info.accountName + "|" + info.accountType,
                        new Account(info.accountName, info.accountType));
            }
        }
        if (accounts.isEmpty()) return false;
        boolean triggered = false;
        for (Account acct : accounts.values()) {
            try {
                ContentResolver.setSyncAutomatically(acct, CalendarContract.AUTHORITY, true);
            } catch (Throwable ignored) {
            }
            try {
                Bundle extras = new Bundle();
                extras.putBoolean(ContentResolver.SYNC_EXTRAS_MANUAL, true);
                extras.putBoolean(ContentResolver.SYNC_EXTRAS_EXPEDITED, true);
                ContentResolver.requestSync(acct, CalendarContract.AUTHORITY, extras);
                triggered = true;
            } catch (Throwable t) {
                Log.w(TAG, "requestSync failed for " + acct.name + ": " + t.getMessage());
            }
        }
        return triggered;
    }
}
