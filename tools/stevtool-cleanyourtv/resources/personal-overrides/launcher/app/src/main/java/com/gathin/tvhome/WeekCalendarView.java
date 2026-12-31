package com.gathin.tvhome;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.text.TextPaint;
import android.text.TextUtils;
import android.text.format.DateFormat;
import android.util.AttributeSet;
import android.view.View;

import androidx.annotation.Nullable;

import java.time.DayOfWeek;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;

/**
 * Adaptive 7-column weekly Google Calendar view rendered directly on Canvas:
 *  - Pre-groups events by day outside onDraw() (zero O(N) filtering per frame, low_ram friendly)
 *  - Evaluates all-day events in pure UTC so they land only on their exact calendar day(s)
 *  - Renders all-day events as slim 1-line pills at the top of each column
 *  - Automatically switches busy columns to compact 1-line rows so 6–9+ events fit cleanly
 *  - Draws a subtle "+N más" overflow badge when even more events exist (press OK for full agenda)
 */
public class WeekCalendarView extends View {

    private final float d;
    private final Paint colTodayBg = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint colOtherBg = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint dividerPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint evBgPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint evBarPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint moreBgPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint needlePaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint dayPaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint numPaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint timePaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint titlePaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint compactTimePaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint compactTitlePaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final TextPaint morePaint = new TextPaint(Paint.ANTI_ALIAS_FLAG);
    private final RectF rect = new RectF();

    private List<CalendarEvent> rawEvents = Collections.emptyList();
    private List<List<CalendarEvent>> weekBuckets = Collections.emptyList();
    private LocalDate cachedMonday;
    private boolean privacyMode;

    public WeekCalendarView(Context context, @Nullable AttributeSet attrs) {
        super(context, attrs);
        d = context.getResources().getDisplayMetrics().density;

        colTodayBg.setColor(0x18FFFFFF);
        colOtherBg.setColor(0x06FFFFFF);
        dividerPaint.setColor(0x14FFFFFF);
        dividerPaint.setStrokeWidth(d);
        moreBgPaint.setColor(0x1AFFFFFF);
        needlePaint.setColor(0xCCFF6B6B);
        needlePaint.setStrokeWidth(1.2f * d);

        Typeface regular = Typeface.DEFAULT;
        Typeface medium = Typeface.DEFAULT_BOLD;
        try {
            regular = context.getResources().getFont(R.font.outfit_regular);
            medium = context.getResources().getFont(R.font.outfit_medium);
        } catch (Exception ignored) {
        }

        dayPaint.setTypeface(medium);
        dayPaint.setTextSize(9.5f * d);
        numPaint.setTypeface(medium);
        numPaint.setTextSize(11f * d);
        numPaint.setTextAlign(Paint.Align.RIGHT);

        timePaint.setTypeface(regular);
        timePaint.setTextSize(8.2f * d);
        timePaint.setColor(0xB8FFFFFF);
        titlePaint.setTypeface(medium);
        titlePaint.setTextSize(9.3f * d);
        titlePaint.setColor(0xF0FFFFFF);

        compactTimePaint.setTypeface(medium);
        compactTimePaint.setTextSize(8.2f * d);
        compactTimePaint.setColor(0xB8FFFFFF);
        compactTitlePaint.setTypeface(regular);
        compactTitlePaint.setTextSize(8.8f * d);
        compactTitlePaint.setColor(0xF0FFFFFF);

        morePaint.setTypeface(medium);
        morePaint.setTextSize(8.5f * d);
        morePaint.setColor(0xCCFFFFFF);
        morePaint.setTextAlign(Paint.Align.CENTER);
    }

    public void setEvents(List<CalendarEvent> list, boolean privacy) {
        this.rawEvents = list != null ? list : Collections.emptyList();
        this.privacyMode = privacy;
        rebuildBuckets(LocalDate.now(ZoneId.systemDefault()).with(DayOfWeek.MONDAY), ZoneId.systemDefault());
        invalidate();
    }

    private void rebuildBuckets(LocalDate monday, ZoneId zone) {
        cachedMonday = monday;
        weekBuckets = CalendarDayGrouper.groupWeek(rawEvents, monday, zone);
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        int w = getWidth();
        int h = getHeight();
        if (w <= 0 || h <= 0) return;

        float padH = 10 * d;
        float padV = 10 * d;
        float gap = 6 * d;
        float colW = (w - padH * 2 - gap * 6) / 7f;
        float colH = h - padV * 2;

        ZoneId zone = ZoneId.systemDefault();
        LocalDate today = LocalDate.now(zone);
        LocalDate monday = today.with(DayOfWeek.MONDAY);
        if (!monday.equals(cachedMonday) || weekBuckets.size() != 7) {
            rebuildBuckets(monday, zone);
        }

        Locale locale = Locale.getDefault();
        DateTimeFormatter dowFmt = DateTimeFormatter.ofPattern("EEE", locale);
        boolean use24h = DateFormat.is24HourFormat(getContext());
        String privateTitle = getContext().getString(R.string.calendar_privacy_title);

        for (int i = 0; i < 7; i++) {
            LocalDate day = monday.plusDays(i);
            boolean isToday = day.equals(today);
            float left = padH + i * (colW + gap);
            float top = padV;
            float right = left + colW;
            float bottom = top + colH;

            rect.set(left, top, right, bottom);
            canvas.drawRoundRect(rect, 12 * d, 12 * d, isToday ? colTodayBg : colOtherBg);

            // Day header
            String dow = day.format(dowFmt).replace(".", "").toUpperCase(locale);
            if (dow.length() > 3) dow = dow.substring(0, 3);
            dayPaint.setColor(isToday ? 0xFFFFFFFF : 0x7AFFFFFF);
            numPaint.setColor(isToday ? 0xFFFFFFFF : 0x8CFFFFFF);
            float headerBaseline = top + 16 * d;
            canvas.drawText(dow, left + 8 * d, headerBaseline, dayPaint);
            canvas.drawText(String.valueOf(day.getDayOfMonth()), right - 8 * d, headerBaseline, numPaint);

            float lineY = top + 23 * d;
            canvas.drawLine(left + 6 * d, lineY, right - 6 * d, lineY, dividerPaint);

            List<CalendarEvent> dayEvents = weekBuckets.get(i);
            drawColumnEvents(canvas, dayEvents, left, lineY + 5 * d, right, bottom - 5 * d,
                    colW, zone, use24h, privateTitle);

            // Subtle current-time hairline indicator on today's column
            if (isToday) {
                ZonedDateTime nowZ = Instant.now().atZone(zone);
                float frac = (nowZ.getHour() * 60 + nowZ.getMinute()) / 1440f;
                float ny = lineY + 4 * d + frac * Math.max(10 * d, (bottom - lineY - 10 * d));
                canvas.drawCircle(left + 5 * d, ny, 2.5f * d, needlePaint);
                canvas.drawLine(left + 7 * d, ny, right - 5 * d, ny, needlePaint);
            }
        }
    }

    private void drawColumnEvents(Canvas canvas, List<CalendarEvent> dayEvents,
                                  float left, float startY, float right, float maxBottom,
                                  float colW, ZoneId zone, boolean use24h, String privateTitle) {
        if (dayEvents == null || dayEvents.isEmpty()) return;

        List<CalendarEvent> allDayList = new ArrayList<>();
        List<CalendarEvent> timedList = new ArrayList<>();
        for (CalendarEvent ev : dayEvents) {
            if (ev.allDay) allDayList.add(ev);
            else timedList.add(ev);
        }

        float availH = maxBottom - startY;
        float allDayH = 16f * d;
        float allDayGap = 3f * d;
        float roomyH = 28f * d;
        float roomyGap = 4f * d;
        float compactH = 17.5f * d;
        float compactGap = 3f * d;
        float moreBadgeH = 15f * d;

        // Decide per column whether timed events fit comfortably in 2-line roomy mode or need 1-line compact mode
        float neededRoomy = allDayList.size() * (allDayH + allDayGap) + timedList.size() * (roomyH + roomyGap);
        boolean useCompactTimed = neededRoomy > availH + 2f * d;
        float timedRowH = useCompactTimed ? compactH : roomyH;
        float timedGap = useCompactTimed ? compactGap : roomyGap;

        // Combine drawing sequence (all-day slim pills first, then timed events) and check if "+N más" is needed
        List<CalendarEvent> ordered = new ArrayList<>(dayEvents.size());
        ordered.addAll(allDayList);
        ordered.addAll(timedList);

        int total = ordered.size();
        float totalNeeded = allDayList.size() * (allDayH + allDayGap) + timedList.size() * (timedRowH + timedGap);
        boolean willOverflow = totalNeeded > availH + 2f * d;
        float drawLimitY = willOverflow ? (maxBottom - moreBadgeH - 2f * d) : maxBottom;

        float curY = startY;
        int drawn = 0;
        for (int k = 0; k < total; k++) {
            CalendarEvent ev = ordered.get(k);
            float rowH = ev.allDay ? allDayH : timedRowH;
            float rowGap = ev.allDay ? allDayGap : timedGap;
            if (curY + rowH > drawLimitY + 1f) break;

            int rgb = ev.colorArgb & 0x00FFFFFF;
            evBgPaint.setColor((ev.allDay ? 0x45000000 : 0x34000000) | rgb);
            evBarPaint.setColor(0xFF000000 | rgb);

            rect.set(left + 5 * d, curY, right - 5 * d, curY + rowH);
            canvas.drawRoundRect(rect, (ev.allDay || useCompactTimed ? 4.5f : 5.5f) * d,
                    (ev.allDay || useCompactTimed ? 4.5f : 5.5f) * d, evBgPaint);
            rect.set(left + 5 * d, curY + 2 * d, left + 7.5f * d, curY + rowH - 2 * d);
            canvas.drawRoundRect(rect, 1.5f * d, 1.5f * d, evBarPaint);

            String name = privacyMode ? privateTitle : ev.title;
            if (ev.allDay) {
                float availW = Math.max(10 * d, colW - 20 * d);
                CharSequence clipped = TextUtils.ellipsize(name, compactTitlePaint, availW, TextUtils.TruncateAt.END);
                canvas.drawText(clipped.toString(), left + 10.5f * d, curY + 11.5f * d, compactTitlePaint);
            } else if (useCompactTimed) {
                String shortTime = formatCompactTime(ev.startMillis, zone, use24h);
                float timeW = compactTimePaint.measureText(shortTime);
                float gapText = 4f * d;
                float availW = Math.max(8 * d, colW - 20 * d - timeW - gapText);
                canvas.drawText(shortTime, left + 10.5f * d, curY + 12.2f * d, compactTimePaint);
                CharSequence clipped = TextUtils.ellipsize(name, compactTitlePaint, availW, TextUtils.TruncateAt.END);
                canvas.drawText(clipped.toString(), left + 10.5f * d + timeW + gapText, curY + 12.2f * d, compactTitlePaint);
            } else {
                float availW = Math.max(10 * d, colW - 20 * d);
                String tStr = ev.startTimeText(zone, use24h);
                CharSequence clipped = TextUtils.ellipsize(name, titlePaint, availW, TextUtils.TruncateAt.END);
                canvas.drawText(tStr, left + 10.5f * d, curY + 10.8f * d, timePaint);
                canvas.drawText(clipped.toString(), left + 10.5f * d, curY + 22.5f * d, titlePaint);
            }

            curY += rowH + rowGap;
            drawn++;
        }

        int hidden = total - drawn;
        if (hidden > 0) {
            float badgeTop = Math.min(curY + 1f * d, maxBottom - moreBadgeH);
            rect.set(left + 5 * d, badgeTop, right - 5 * d, badgeTop + moreBadgeH);
            canvas.drawRoundRect(rect, 4 * d, 4 * d, moreBgPaint);
            String label = getContext().getString(R.string.calendar_more_events_fmt, hidden);
            canvas.drawText(label, (left + right) / 2f, badgeTop + 10.8f * d, morePaint);
        }
    }

    private static String formatCompactTime(long startMillis, ZoneId zone, boolean use24h) {
        ZonedDateTime zdt = Instant.ofEpochMilli(startMillis).atZone(zone);
        if (use24h) {
            return String.format(Locale.US, "%02d:%02d", zdt.getHour(), zdt.getMinute());
        }
        int h = zdt.getHour() % 12;
        if (h == 0) h = 12;
        String suffix = zdt.getHour() < 12 ? "a" : "p";
        return zdt.getMinute() == 0
                ? (h + suffix)
                : String.format(Locale.US, "%d:%02d%s", h, zdt.getMinute(), suffix);
    }
}
