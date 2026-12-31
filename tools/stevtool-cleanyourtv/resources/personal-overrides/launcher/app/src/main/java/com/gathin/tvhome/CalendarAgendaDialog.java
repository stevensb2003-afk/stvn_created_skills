package com.gathin.tvhome;

import android.app.Activity;
import android.app.Dialog;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.GradientDrawable;
import android.text.TextUtils;
import android.text.format.DateFormat;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.time.LocalDate;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * Full scrollable 14-day Google Calendar Agenda modal (D-pad Up/Down friendly, shared by Classic & Minimal).
 * Displays 100% of events across all enabled Google calendars with zero artificial count limits,
 * full time ranges, calendar names, locations, and quick actions to pick calendars or sync.
 */
final class CalendarAgendaDialog {

    interface Actions {
        void onPickGoogleCalendars(Runnable onDone);
        void onSyncRequested();
    }

    private CalendarAgendaDialog() {
    }

    static Dialog show(Activity activity, List<CalendarEvent> events, boolean privacy, Actions actions) {
        final float d = activity.getResources().getDisplayMetrics().density;
        final Dialog dialog = new Dialog(activity);
        dialog.requestWindowFeature(Window.FEATURE_NO_TITLE);

        Typeface regular = loadFont(activity, R.font.outfit_regular, Typeface.DEFAULT);
        Typeface medium = loadFont(activity, R.font.outfit_medium, Typeface.DEFAULT_BOLD);

        LinearLayout root = new LinearLayout(activity);
        root.setOrientation(LinearLayout.VERTICAL);
        int padH = (int) (26 * d), padV = (int) (22 * d);
        root.setPadding(padH, padV, padH, padV);
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(0xF70F141E);
        bg.setCornerRadius(22 * d);
        bg.setStroke((int) d, 0x26FFFFFF);
        root.setBackground(bg);

        // Header row: Title + quick remote actions (Calendars / Sync / Close)
        LinearLayout header = new LinearLayout(activity);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);
        root.addView(header, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        ZoneId zone = ZoneId.systemDefault();
        LocalDate today = LocalDate.now(zone);
        Locale locale = Locale.getDefault();
        DateTimeFormatter rangeFmt = DateTimeFormatter.ofPattern("d MMM", locale);
        String rangeSub = today.format(rangeFmt) + " – " + today.plusDays(13).format(rangeFmt);

        LinearLayout titleCol = new LinearLayout(activity);
        titleCol.setOrientation(LinearLayout.VERTICAL);
        header.addView(titleCol, new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f));

        TextView title = new TextView(activity);
        title.setText(R.string.calendar_full_agenda_title);
        title.setTextColor(Color.WHITE);
        title.setTextSize(22f);
        title.setTypeface(medium);
        titleCol.addView(title);

        TextView sub = new TextView(activity);
        sub.setText(rangeSub.replace(".", ""));
        sub.setTextColor(0x99FFFFFF);
        sub.setTextSize(12.5f);
        sub.setTypeface(regular);
        titleCol.addView(sub);

        TextView btnCalendars = makeActionChip(activity, R.string.calendar_pick_google_title, medium, d);
        btnCalendars.setOnClickListener(v -> {
            if (actions != null) {
                actions.onPickGoogleCalendars(() -> {
                    if (dialog.isShowing()) dialog.dismiss();
                });
            }
        });
        header.addView(btnCalendars);

        TextView btnSync = makeActionChip(activity, R.string.calendar_sync_short, medium, d);
        LinearLayout.LayoutParams syncLp = (LinearLayout.LayoutParams) btnSync.getLayoutParams();
        syncLp.setMarginStart((int) (8 * d));
        btnSync.setOnClickListener(v -> {
            if (actions != null) actions.onSyncRequested();
            dialog.dismiss();
        });
        header.addView(btnSync);

        TextView btnClose = makeActionChip(activity, R.string.action_back, medium, d);
        LinearLayout.LayoutParams closeLp = (LinearLayout.LayoutParams) btnClose.getLayoutParams();
        closeLp.setMarginStart((int) (8 * d));
        btnClose.setOnClickListener(v -> dialog.dismiss());
        header.addView(btnClose);

        // Divider
        View divider = new View(activity);
        divider.setBackgroundColor(0x1CFFFFFF);
        LinearLayout.LayoutParams divLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, Math.max(1, (int) d));
        divLp.topMargin = (int) (14 * d);
        divLp.bottomMargin = (int) (10 * d);
        root.addView(divider, divLp);

        // Scrollable full agenda list
        ScrollView scroll = new ScrollView(activity);
        scroll.setVerticalScrollBarEnabled(true);
        scroll.setOverScrollMode(View.OVER_SCROLL_NEVER);
        LinearLayout.LayoutParams scrollLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f);
        root.addView(scroll, scrollLp);

        LinearLayout list = new LinearLayout(activity);
        list.setOrientation(LinearLayout.VERTICAL);
        list.setPadding(0, (int) (2 * d), (int) (6 * d), (int) (12 * d));
        scroll.addView(list, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        long now = System.currentTimeMillis();
        boolean use24h = DateFormat.is24HourFormat(activity);
        boolean es = "es".equalsIgnoreCase(locale.getLanguage());
        DateTimeFormatter dayHeaderFmt = DateTimeFormatter.ofPattern("EEEE d MMMM", locale);
        Map<LocalDate, List<CalendarEvent>> grouped =
                CalendarDayGrouper.groupRange(events, today, 14, zone, true);

        View firstEventFocus = null;
        int totalEvents = 0;

        for (Map.Entry<LocalDate, List<CalendarEvent>> entry : grouped.entrySet()) {
            LocalDate day = entry.getKey();
            List<CalendarEvent> dayEvents = entry.getValue();

            String prefix = day.equals(today) ? (es ? "HOY  ·  " : "TODAY  ·  ")
                    : day.equals(today.plusDays(1)) ? (es ? "MAÑANA  ·  " : "TOMORROW  ·  ") : "";
            String dayLabel = (prefix + day.format(dayHeaderFmt)).toUpperCase(locale);

            TextView dayHead = new TextView(activity);
            dayHead.setText(dayLabel);
            dayHead.setTextColor(day.equals(today) ? 0xFFFFFFFF : 0x99FFFFFF);
            dayHead.setTextSize(11.5f);
            dayHead.setTypeface(medium);
            dayHead.setLetterSpacing(0.12f);
            LinearLayout.LayoutParams hlp = new LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            hlp.topMargin = list.getChildCount() == 0 ? (int) (4 * d) : (int) (16 * d);
            hlp.bottomMargin = (int) (6 * d);
            list.addView(dayHead, hlp);

            if (dayEvents.isEmpty()) {
                TextView empty = new TextView(activity);
                empty.setText(R.string.calendar_empty_today);
                empty.setTextColor(0x66FFFFFF);
                empty.setTextSize(13f);
                empty.setTypeface(regular);
                empty.setPadding((int) (12 * d), (int) (4 * d), (int) (12 * d), (int) (4 * d));
                list.addView(empty);
                continue;
            }

            for (CalendarEvent ev : dayEvents) {
                totalEvents++;
                LinearLayout row = new LinearLayout(activity);
                row.setOrientation(LinearLayout.HORIZONTAL);
                row.setGravity(Gravity.CENTER_VERTICAL);
                row.setBackgroundResource(R.drawable.input_row_bg);
                row.setPadding((int) (14 * d), (int) (10 * d), (int) (14 * d), (int) (10 * d));
                row.setFocusable(true);
                row.setClickable(true);
                LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
                rlp.bottomMargin = (int) (5 * d);
                row.setLayoutParams(rlp);

                View colorBar = new View(activity);
                GradientDrawable barBg = new GradientDrawable();
                barBg.setCornerRadius(2 * d);
                barBg.setColor(ev.colorArgb | 0xFF000000);
                colorBar.setBackground(barBg);
                LinearLayout.LayoutParams blp = new LinearLayout.LayoutParams((int) (4 * d), (int) (30 * d));
                blp.setMarginEnd((int) (12 * d));
                row.addView(colorBar, blp);

                TextView timeCol = new TextView(activity);
                String timeText = ev.allDay
                        ? activity.getString(R.string.calendar_all_day)
                        : ev.timeRangeText(zone, use24h);
                timeCol.setText(timeText);
                timeCol.setTextColor(ev.isHappeningNow(now, zone) ? 0xFF7CC4FA : 0xCCFFFFFF);
                timeCol.setTextSize(12.5f);
                timeCol.setTypeface(medium);
                timeCol.setFontFeatureSettings("tnum");
                timeCol.setMinWidth((int) (108 * d));
                row.addView(timeCol);

                LinearLayout textCol = new LinearLayout(activity);
                textCol.setOrientation(LinearLayout.VERTICAL);
                LinearLayout.LayoutParams clp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
                clp.setMarginStart((int) (10 * d));
                row.addView(textCol, clp);

                TextView evTitle = new TextView(activity);
                String displayTitle = privacy ? activity.getString(R.string.calendar_privacy_title) : ev.title;
                evTitle.setText(displayTitle);
                evTitle.setTextColor(Color.WHITE);
                evTitle.setTextSize(14.5f);
                evTitle.setTypeface(medium);
                evTitle.setMaxLines(2);
                evTitle.setEllipsize(TextUtils.TruncateAt.END);
                textCol.addView(evTitle);

                String meta = ev.calendarName;
                if (!privacy && !ev.location.isEmpty()) {
                    meta = meta.isEmpty() ? ev.location : (meta + "  \u00B7  " + ev.location);
                }
                if (!meta.isEmpty()) {
                    TextView evMeta = new TextView(activity);
                    evMeta.setText(meta);
                    evMeta.setTextColor(0x8CFFFFFF);
                    evMeta.setTextSize(11.5f);
                    evMeta.setTypeface(regular);
                    evMeta.setSingleLine(true);
                    evMeta.setEllipsize(TextUtils.TruncateAt.END);
                    textCol.addView(evMeta);
                }

                final String detailToast = displayTitle + " · " + timeText
                        + (meta.isEmpty() ? "" : (" (" + meta + ")"));
                row.setOnClickListener(v -> Toast.makeText(activity, detailToast, Toast.LENGTH_LONG).show());
                list.addView(row);
                if (firstEventFocus == null) firstEventFocus = row;
            }
        }

        if (totalEvents > 0) {
            sub.setText(rangeSub.replace(".", "") + "  \u00B7  "
                    + activity.getString(R.string.calendar_event_count_fmt, totalEvents));
        }

        dialog.setContentView(root);
        Window w = dialog.getWindow();
        if (w != null) {
            w.setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
            int dlgW = Math.min((int) (720 * d), (int) (activity.getResources().getDisplayMetrics().widthPixels * 0.84f));
            int dlgH = (int) (activity.getResources().getDisplayMetrics().heightPixels * 0.82f);
            w.setLayout(dlgW, dlgH);
            w.setDimAmount(0.75f);
        }
        dialog.show();
        if (firstEventFocus != null) firstEventFocus.requestFocus();
        else btnCalendars.requestFocus();
        return dialog;
    }

    private static TextView makeActionChip(Activity activity, int textRes, Typeface tf, float d) {
        TextView btn = new TextView(activity);
        btn.setText(textRes);
        btn.setTextColor(activity.getResources().getColorStateList(R.drawable.pill_text, activity.getTheme()));
        btn.setBackgroundResource(R.drawable.input_row_bg);
        btn.setTextSize(12.5f);
        btn.setTypeface(tf);
        btn.setGravity(Gravity.CENTER);
        btn.setPadding((int) (14 * d), (int) (8 * d), (int) (14 * d), (int) (8 * d));
        btn.setFocusable(true);
        btn.setClickable(true);
        btn.setLayoutParams(new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        return btn;
    }

    private static Typeface loadFont(Activity activity, int resId, Typeface fallback) {
        try {
            Typeface tf = activity.getResources().getFont(resId);
            return tf != null ? tf : fallback;
        } catch (Exception ignored) {
            return fallback;
        }
    }
}
