package com.gathin.tvhome;

import android.content.Context;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.text.TextUtils;
import android.text.format.DateFormat;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.View;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

import java.time.ZoneId;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Unified runtime UI delegate for the 2-in-1 CleanYourTV APK.
 * Switches cleanly between Classic (tvOS dock & glass) and Minimal (Kyu-style Bento/Pure/Swiss + Rail)
 * based on {@link CalendarStore#isMinimal(Context, Config)} while keeping 100% functional parity.
 */
final class UiEdition {

    interface HostCallbacks {
        void openCalendarMenu(View anchor);
        void openFullAgenda();
        void openInputsMenu();
        void openLauncherSettings();
        void toggleReorderMode();
        void togglePrivacyMode();
        void cycleCalendarView();
        void focusFirstAppTile();
        void focusTopBar();
    }

    private static final SharedTileStyler.MinimalIconLookup MINIMAL_ICONS = new SharedTileStyler.MinimalIconLookup() {
        @Override
        public int vectorRes(AppAdapter.Entry e) {
            return MinimalAppIcons.vectorFor(e);
        }

        @Override
        public String wordmark(AppAdapter.Entry e) {
            return MinimalAppIcons.wordmarkFor(e);
        }
    };

    private UiEdition() {
    }

    static boolean isMinimal(Context ctx) {
        return CalendarStore.isMinimal(ctx);
    }

    static boolean isMinimal(Context ctx, Config cfg) {
        return CalendarStore.isMinimal(ctx, cfg);
    }

    static void bindHome(MainActivity activity, Config cfg, HostCallbacks cb) {
        if (!isMinimal(activity, cfg)) {
            TextView calLine = activity.findViewById(R.id.classicCalendarLine);
            if (calLine != null) {
                calLine.setOnClickListener(v -> cb.openCalendarMenu(v));
                calLine.setOnFocusChangeListener((v, focused) -> {
                    v.setAlpha(focused ? 1f : 0.78f);
                    v.setScaleX(focused ? 1.03f : 1f);
                    v.setScaleY(focused ? 1.03f : 1f);
                });
            }
            return;
        }

        applyStructureChrome(activity);

        ImageView railHome = activity.findViewById(R.id.railHome);
        ImageView railCalendar = activity.findViewById(R.id.railCalendar);
        ImageView railInputs = activity.findViewById(R.id.railInputs);
        ImageView railPrivacy = activity.findViewById(R.id.railPrivacy);

        View.OnKeyListener railKeys = (v, keyCode, event) -> {
            if (event.getAction() != KeyEvent.ACTION_DOWN) return false;
            if (keyCode == KeyEvent.KEYCODE_DPAD_RIGHT) {
                cb.focusFirstAppTile();
                return true;
            }
            if (keyCode == KeyEvent.KEYCODE_DPAD_LEFT) return true;
            if (keyCode == KeyEvent.KEYCODE_DPAD_UP && v == railHome) {
                cb.focusTopBar();
                return true;
            }
            return false;
        };

        if (railHome != null) {
            railHome.setOnClickListener(v -> cb.focusFirstAppTile());
            railHome.setOnKeyListener(railKeys);
        }
        if (railCalendar != null) {
            railCalendar.setOnClickListener(v -> cb.openCalendarMenu(v));
            railCalendar.setOnLongClickListener(v -> {
                cb.cycleCalendarView();
                return true;
            });
            railCalendar.setOnKeyListener(railKeys);
        }
        if (railInputs != null) {
            railInputs.setOnClickListener(v -> cb.openInputsMenu());
            railInputs.setOnKeyListener(railKeys);
        }
        if (railPrivacy != null) {
            railPrivacy.setOnClickListener(v -> cb.togglePrivacyMode());
            railPrivacy.setOnKeyListener(railKeys);
        }

        View bentoNext = activity.findViewById(R.id.bentoNextCard);
        View bentoList = activity.findViewById(R.id.bentoListCard);
        View weekView = activity.findViewById(R.id.weekCalendarView);
        View swissList = activity.findViewById(R.id.swissAgendaList);

        View.OnClickListener openFull = v -> cb.openFullAgenda();
        View.OnLongClickListener cycleView = v -> {
            cb.cycleCalendarView();
            return true;
        };
        View.OnKeyListener calCardKeys = (v, keyCode, event) -> {
            if (event.getAction() != KeyEvent.ACTION_DOWN) return false;
            if (keyCode == KeyEvent.KEYCODE_DPAD_DOWN) {
                cb.focusFirstAppTile();
                return true;
            }
            if (keyCode == KeyEvent.KEYCODE_DPAD_UP) {
                cb.focusTopBar();
                return true;
            }
            if (keyCode == KeyEvent.KEYCODE_DPAD_LEFT && (v == bentoNext || v == weekView)) {
                View rail = activity.findViewById(R.id.minimalRail);
                if (rail != null && rail.getVisibility() == View.VISIBLE && railCalendar != null) {
                    railCalendar.requestFocus();
                }
                return true;
            }
            return false;
        };

        for (View card : new View[]{bentoNext, bentoList, weekView}) {
            if (card == null) continue;
            card.setOnClickListener(openFull);
            card.setOnLongClickListener(cycleView);
            card.setOnKeyListener(calCardKeys);
            card.setOnFocusChangeListener((v, focused) -> v.animate()
                    .scaleX(focused ? 1.014f : 1f)
                    .scaleY(focused ? 1.014f : 1f)
                    .setDuration(140).start());
        }

        if (swissList != null) {
            swissList.setOnClickListener(openFull);
            swissList.setOnKeyListener((v, keyCode, event) -> {
                if (event.getAction() != KeyEvent.ACTION_DOWN) return false;
                if (keyCode == KeyEvent.KEYCODE_DPAD_RIGHT) {
                    cb.focusFirstAppTile();
                    return true;
                }
                if (keyCode == KeyEvent.KEYCODE_DPAD_UP) {
                    cb.focusTopBar();
                    return true;
                }
                return keyCode == KeyEvent.KEYCODE_DPAD_LEFT;
            });
            swissList.setOnFocusChangeListener((v, focused) -> v.setAlpha(focused ? 1f : 0.88f));
        }

        // Subtle 1-click bottom quick bar (Customize / Reorder / Calendar)
        View btnCustomize = activity.findViewById(R.id.btnMinimalCustomize);
        View btnReorder = activity.findViewById(R.id.btnMinimalReorder);
        View btnCal = activity.findViewById(R.id.btnMinimalCalendar);
        View.OnKeyListener footerKeys = (v, keyCode, event) -> {
            if (event.getAction() != KeyEvent.ACTION_DOWN) return false;
            if (keyCode == KeyEvent.KEYCODE_DPAD_UP) {
                cb.focusFirstAppTile();
                return true;
            }
            if (keyCode == KeyEvent.KEYCODE_DPAD_DOWN) return true;
            if (keyCode == KeyEvent.KEYCODE_DPAD_LEFT && v == btnCustomize) return true;
            if (keyCode == KeyEvent.KEYCODE_DPAD_RIGHT && v == btnCal) return true;
            return false;
        };
        if (btnCustomize != null) {
            btnCustomize.setOnClickListener(v -> cb.openLauncherSettings());
            btnCustomize.setOnKeyListener(footerKeys);
        }
        if (btnReorder != null) {
            btnReorder.setOnClickListener(v -> cb.toggleReorderMode());
            btnReorder.setOnKeyListener(footerKeys);
        }
        if (btnCal != null) {
            btnCal.setOnClickListener(v -> cb.openCalendarMenu(v));
            btnCal.setOnKeyListener(footerKeys);
        }
    }

    static boolean focusMinimalFooter(MainActivity activity) {
        if (!isMinimal(activity)) return false;
        View btn = activity.findViewById(R.id.btnMinimalCustomize);
        if (btn != null && btn.getVisibility() == View.VISIBLE) {
            btn.requestFocus();
            return true;
        }
        return false;
    }

    static void applyStructureChrome(MainActivity activity) {
        if (!isMinimal(activity)) return;
        String layout = CalendarStore.minimalLayout(activity);
        float d = activity.getResources().getDisplayMetrics().density;

        View rail = activity.findViewById(R.id.minimalRail);
        View swissPane = activity.findViewById(R.id.swissEditorialPane);
        View swissDiv = activity.findViewById(R.id.swissDivider);
        View bentoHeaderRow = activity.findViewById(R.id.bentoHeaderTitleRow);
        View pureClock = activity.findViewById(R.id.pureClockBlock);
        View compactClock = activity.findViewById(R.id.compactClockCluster);
        View stage = activity.findViewById(R.id.minimalStage);

        boolean isSwiss = "swiss".equals(layout);
        boolean isPure = "pure".equals(layout);

        if (rail != null) rail.setVisibility(!isSwiss && !isPure ? View.VISIBLE : View.GONE);
        if (swissPane != null) swissPane.setVisibility(isSwiss ? View.VISIBLE : View.GONE);
        if (swissDiv != null) swissDiv.setVisibility(isSwiss ? View.VISIBLE : View.GONE);
        if (bentoHeaderRow != null) bentoHeaderRow.setVisibility(isPure ? View.GONE : View.VISIBLE);
        if (pureClock != null) pureClock.setVisibility(isPure ? View.VISIBLE : View.GONE);
        if (compactClock != null) compactClock.setVisibility(!isSwiss && !isPure ? View.VISIBLE : View.GONE);

        if (stage != null) {
            if (isSwiss) {
                stage.setPadding((int) (26 * d), (int) (22 * d), (int) (36 * d), (int) (14 * d));
            } else if (isPure) {
                stage.setPadding((int) (44 * d), (int) (26 * d), (int) (44 * d), (int) (14 * d));
            } else {
                stage.setPadding((int) (16 * d), (int) (20 * d), (int) (36 * d), (int) (14 * d));
            }
        }
    }

    static void refreshBackdrop(MainActivity activity, Config cfg) {
        if (isMinimal(activity, cfg)) {
            applyStructureChrome(activity);
        }
        BackdropRendererView backdrop = activity.findViewById(R.id.sharedBackdrop);
        if (backdrop == null) return;
        if (cfg != null && cfg.wallpaperEnabled && !cfg.wallpapers.isEmpty()) {
            backdrop.setPreset("classic_default", null);
            return;
        }
        backdrop.setPreset(CalendarStore.backdropPreset(activity), CalendarStore.customWallpaperFile(activity));
    }

    static void onMinuteTick(MainActivity activity) {
        BackdropRendererView backdrop = activity.findViewById(R.id.sharedBackdrop);
        if (backdrop != null) backdrop.tickMinute();
    }

    static void onFocusedAppColor(MainActivity activity, int ambientColor, boolean animate) {
        BackdropRendererView backdrop = activity.findViewById(R.id.sharedBackdrop);
        if (backdrop != null) backdrop.setReactiveColor(ambientColor, animate);
    }

    static void onCalendarUpdated(MainActivity activity, List<CalendarEvent> events, boolean privacy, boolean hasUrl) {
        long now = System.currentTimeMillis();
        ZoneId zone = ZoneId.systemDefault();
        Locale locale = Locale.getDefault();
        boolean use24h = DateFormat.is24HourFormat(activity);

        List<CalendarEvent> upcoming = new ArrayList<>();
        if (events != null) {
            for (CalendarEvent ev : events) {
                if (ev.isUpcomingOrLive(now)) upcoming.add(ev);
            }
        }

        if (!isMinimal(activity)) {
            TextView calLine = activity.findViewById(R.id.classicCalendarLine);
            if (calLine == null) return;
            if (!hasUrl && upcoming.isEmpty()) {
                calLine.setVisibility(View.GONE);
                return;
            }
            calLine.setVisibility(View.VISIBLE);
            if (upcoming.isEmpty()) {
                calLine.setText(activity.getString(R.string.calendar_empty));
            } else {
                CalendarEvent next = upcoming.get(0);
                String title = privacy ? activity.getString(R.string.calendar_privacy_title) : next.title;
                calLine.setText(next.dayBadge(now, zone, locale) + "  \u00B7  "
                        + next.startTimeText(zone, use24h) + "  \u00B7  " + title);
            }
            return;
        }

        // Minimal UI rendering
        ImageView railPrivacy = activity.findViewById(R.id.railPrivacy);
        if (railPrivacy != null) {
            railPrivacy.setAlpha(privacy ? 1f : 0.72f);
        }

        String layout = CalendarStore.minimalLayout(activity);
        String viewMode = CalendarStore.calendarView(activity);
        View bentoRow = activity.findViewById(R.id.bentoRow);
        WeekCalendarView weekView = activity.findViewById(R.id.weekCalendarView);
        View spacer = activity.findViewById(R.id.carouselSpacer);
        LinearLayout swissList = activity.findViewById(R.id.swissAgendaList);

        if ("swiss".equals(layout)) {
            if (bentoRow != null) bentoRow.setVisibility(View.GONE);
            if (weekView != null) weekView.setVisibility(View.GONE);
            if (spacer != null) spacer.setVisibility(View.VISIBLE);
            if (swissList != null) {
                populateSwissAgenda(activity, swissList, upcoming, privacy, hasUrl, now, zone, locale, use24h);
            }
            return;
        }

        if ("compact".equals(viewMode)) {
            if (bentoRow != null) bentoRow.setVisibility(View.GONE);
            if (weekView != null) weekView.setVisibility(View.GONE);
            if (spacer != null) spacer.setVisibility(View.VISIBLE);
            return;
        }

        if ("week".equals(viewMode)) {
            if (bentoRow != null) bentoRow.setVisibility(View.GONE);
            if (spacer != null) spacer.setVisibility(View.GONE);
            if (weekView != null) {
                weekView.setVisibility(View.VISIBLE);
                weekView.setEvents(events, privacy);
            }
            return;
        }

        // Bento / Pure top agenda strip
        if (weekView != null) weekView.setVisibility(View.GONE);
        if (spacer != null) spacer.setVisibility(View.VISIBLE);
        if (bentoRow == null) return;
        bentoRow.setVisibility(View.VISIBLE);

        View bentoNext = activity.findViewById(R.id.bentoNextCard);
        View bentoList = activity.findViewById(R.id.bentoListCard);
        boolean isPure = "pure".equals(layout);
        if (bentoNext != null) {
            if (isPure) bentoNext.setBackground(null);
            else bentoNext.setBackgroundResource(R.drawable.bg_smoked_card);
        }
        if (bentoList != null) {
            if (isPure) bentoList.setBackground(null);
            else bentoList.setBackgroundResource(R.drawable.bg_smoked_card);
        }

        TextView nextBadge = activity.findViewById(R.id.bentoNextBadge);
        TextView nextCal = activity.findViewById(R.id.bentoNextCal);
        TextView nextTime = activity.findViewById(R.id.bentoNextTime);
        TextView nextTitle = activity.findViewById(R.id.bentoNextTitle);
        TextView nextMeta = activity.findViewById(R.id.bentoNextMeta);
        View nextDot = activity.findViewById(R.id.bentoNextDot);
        LinearLayout listContainer = activity.findViewById(R.id.bentoEventsList);

        if (upcoming.isEmpty()) {
            if (nextBadge != null) nextBadge.setText(activity.getString(R.string.calendar_title));
            if (nextCal != null) nextCal.setText(hasUrl ? "Google Calendar" : "");
            if (nextTime != null) {
                java.time.LocalDate today = java.time.LocalDate.now(zone);
                String dayShort = today.format(java.time.format.DateTimeFormatter.ofPattern("d MMM", locale))
                        .replace(".", "").toUpperCase(locale);
                nextTime.setText(hasUrl ? dayShort : dayShort);
            }
            if (nextTitle != null) {
                nextTitle.setText(activity.getString(hasUrl ? R.string.calendar_empty : R.string.calendar_google_connect_title));
            }
            if (nextMeta != null) {
                nextMeta.setText(hasUrl ? "" : activity.getString(R.string.calendar_google_connect_cta));
            }
            if (nextDot != null) nextDot.setVisibility(View.GONE);
        } else {
            CalendarEvent first = upcoming.get(0);
            if (nextBadge != null) {
                nextBadge.setText(first.dayBadge(now, zone, locale));
            }
            if (nextCal != null) nextCal.setText(first.calendarName);
            if (nextTime != null) nextTime.setText(first.startTimeText(zone, use24h));
            if (nextTitle != null) {
                nextTitle.setText(privacy ? activity.getString(R.string.calendar_privacy_title) : first.title);
            }
            if (nextMeta != null) {
                String meta = first.isHappeningNow(now)
                        ? first.timeRangeText(zone, use24h)
                        : CalendarEvent.countdownText(now, first.startMillis, locale);
                if (!privacy && !first.location.isEmpty()) {
                    meta = meta.isEmpty() ? first.location : (meta + "  \u00B7  " + first.location);
                }
                nextMeta.setText(meta);
            }
            if (nextDot != null) {
                nextDot.setVisibility(View.VISIBLE);
                GradientDrawable dotBg = new GradientDrawable();
                dotBg.setShape(GradientDrawable.OVAL);
                dotBg.setColor(first.colorArgb | 0xFF000000);
                nextDot.setBackground(dotBg);
            }
        }

        if (listContainer != null) {
            populateBentoList(activity, listContainer, upcoming, privacy, hasUrl, now, zone, locale, use24h);
        }
    }

    private static void populateBentoList(Context ctx, LinearLayout container, List<CalendarEvent> upcoming,
                                          boolean privacy, boolean hasUrl, long now, ZoneId zone,
                                          Locale locale, boolean use24h) {
        container.removeAllViews();
        float d = ctx.getResources().getDisplayMetrics().density;
        Typeface regular = loadFont(ctx, R.font.outfit_regular, Typeface.DEFAULT);
        Typeface medium = loadFont(ctx, R.font.outfit_medium, Typeface.DEFAULT_BOLD);

        if (upcoming.isEmpty()) {
            TextView tv = new TextView(ctx);
            tv.setText(ctx.getString(hasUrl ? R.string.calendar_empty : R.string.calendar_google_list_hint));
            tv.setTextColor(0x99FFFFFF);
            tv.setTextSize(13f);
            tv.setLineSpacing(3 * d, 1f);
            tv.setTypeface(regular);
            container.addView(tv);
            return;
        }

        int startIdx = upcoming.size() > 1 ? 1 : 0;
        int maxRows = Math.min(4, upcoming.size() - startIdx);
        for (int i = 0; i < maxRows; i++) {
            CalendarEvent ev = upcoming.get(startIdx + i);
            LinearLayout row = new LinearLayout(ctx);
            row.setOrientation(LinearLayout.HORIZONTAL);
            row.setGravity(Gravity.CENTER_VERTICAL);
            LinearLayout.LayoutParams rlp = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            if (i > 0) rlp.topMargin = (int) (7 * d);
            row.setLayoutParams(rlp);

            View bar = new View(ctx);
            GradientDrawable barBg = new GradientDrawable();
            barBg.setCornerRadius(2 * d);
            barBg.setColor(ev.colorArgb | 0xFF000000);
            bar.setBackground(barBg);
            LinearLayout.LayoutParams blp = new LinearLayout.LayoutParams((int) (3 * d), (int) (18 * d));
            blp.setMarginEnd((int) (10 * d));
            row.addView(bar, blp);

            TextView time = new TextView(ctx);
            time.setText(ev.startTimeText(zone, use24h));
            time.setTextColor(0xCCFFFFFF);
            time.setTextSize(12f);
            time.setTypeface(medium);
            time.setFontFeatureSettings("tnum");
            time.setMinWidth((int) (54 * d));
            row.addView(time);

            TextView title = new TextView(ctx);
            title.setText(privacy ? ctx.getString(R.string.calendar_privacy_title) : ev.title);
            title.setTextColor(0xF2FFFFFF);
            title.setTextSize(13f);
            title.setTypeface(regular);
            title.setSingleLine(true);
            title.setEllipsize(TextUtils.TruncateAt.END);
            LinearLayout.LayoutParams tlp = new LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            tlp.setMarginStart((int) (8 * d));
            tlp.setMarginEnd((int) (8 * d));
            row.addView(title, tlp);

            TextView day = new TextView(ctx);
            day.setText(ev.dayBadge(now, zone, locale));
            day.setTextColor(0x7AFFFFFF);
            day.setTextSize(10.5f);
            day.setTypeface(medium);
            day.setAllCaps(true);
            row.addView(day);

            container.addView(row);
        }
    }

    private static void populateSwissAgenda(Context ctx, LinearLayout container, List<CalendarEvent> upcoming,
                                            boolean privacy, boolean hasUrl, long now, ZoneId zone,
                                            Locale locale, boolean use24h) {
        container.removeAllViews();
        float d = ctx.getResources().getDisplayMetrics().density;
        Typeface regular = loadFont(ctx, R.font.outfit_regular, Typeface.DEFAULT);
        Typeface medium = loadFont(ctx, R.font.outfit_medium, Typeface.DEFAULT_BOLD);

        if (upcoming.isEmpty()) {
            TextView tv = new TextView(ctx);
            tv.setText(ctx.getString(hasUrl ? R.string.calendar_empty : R.string.calendar_empty_hint));
            tv.setTextColor(0x8CFFFFFF);
            tv.setTextSize(12.5f);
            tv.setTypeface(regular);
            container.addView(tv);
            return;
        }

        int maxRows = Math.min(6, upcoming.size());
        for (int i = 0; i < maxRows; i++) {
            CalendarEvent ev = upcoming.get(i);
            LinearLayout item = new LinearLayout(ctx);
            item.setOrientation(LinearLayout.VERTICAL);
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
            if (i > 0) lp.topMargin = (int) (11 * d);
            item.setLayoutParams(lp);

            TextView meta = new TextView(ctx);
            meta.setText(ev.dayBadge(now, zone, locale) + "  \u00B7  " + ev.startTimeText(zone, use24h));
            meta.setTextColor(i == 0 ? (ev.colorArgb | 0xFF000000) : 0x80FFFFFF);
            meta.setTextSize(10.5f);
            meta.setTypeface(medium);
            meta.setAllCaps(true);
            item.addView(meta);

            TextView title = new TextView(ctx);
            title.setText(privacy ? ctx.getString(R.string.calendar_privacy_title) : ev.title);
            title.setTextColor(i == 0 ? Color.WHITE : 0xCCFFFFFF);
            title.setTextSize(13.5f);
            title.setTypeface(i == 0 ? medium : regular);
            title.setSingleLine(true);
            title.setEllipsize(TextUtils.TruncateAt.END);
            item.addView(title);

            container.addView(item);
        }
    }

    private static Typeface loadFont(Context ctx, int resId, Typeface fallback) {
        try {
            Typeface tf = ctx.getResources().getFont(resId);
            return tf != null ? tf : fallback;
        } catch (Exception ignored) {
            return fallback;
        }
    }

    static boolean bindAppTile(Context ctx, AppAdapter.Holder h, AppAdapter.Entry e, boolean focused) {
        return SharedTileStyler.bindTile(ctx, h, e, focused, MINIMAL_ICONS);
    }

    static boolean handleTileFocusVisual(Context ctx, AppAdapter.Holder h, boolean focused,
                                         boolean animations, boolean reducedMotion) {
        return SharedTileStyler.applyFocusVisual(ctx, h, focused, animations, reducedMotion);
    }

    static boolean handleTileLeftEdge(MainActivity activity, int position) {
        if (!isMinimal(activity)) return false;
        View swiss = activity.findViewById(R.id.swissEditorialPane);
        if (swiss != null && swiss.getVisibility() == View.VISIBLE) {
            View list = activity.findViewById(R.id.swissAgendaList);
            if (list != null) {
                list.requestFocus();
                return true;
            }
        }
        View rail = activity.findViewById(R.id.minimalRail);
        if (rail != null && rail.getVisibility() == View.VISIBLE) {
            View home = activity.findViewById(R.id.railHome);
            if (home != null) {
                home.requestFocus();
                return true;
            }
        }
        return false;
    }

    static boolean handleTileTopEdge(MainActivity activity) {
        if (!isMinimal(activity)) return false;
        View week = activity.findViewById(R.id.weekCalendarView);
        if (week != null && week.getVisibility() == View.VISIBLE) {
            week.requestFocus();
            return true;
        }
        View bento = activity.findViewById(R.id.bentoRow);
        if (bento != null && bento.getVisibility() == View.VISIBLE) {
            View next = activity.findViewById(R.id.bentoNextCard);
            if (next != null) {
                next.requestFocus();
                return true;
            }
        }
        return false;
    }
}
