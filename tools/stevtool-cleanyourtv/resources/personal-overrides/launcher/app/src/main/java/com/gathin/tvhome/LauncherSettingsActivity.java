package com.gathin.tvhome;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.Toast;

import java.io.File;
import java.util.ArrayList;
import java.util.List;

/** Remote-friendly Personalization Suite & settings shared across BOTH Classic and Minimal editions. */
public final class LauncherSettingsActivity extends Activity {
    private SharedPreferences choices;
    private final TextView[] columnChoices = new TextView[4];
    private final TextView[] rowChoices = new TextView[4];
    private TextView wallpaperChoice;
    private TextView inputTilesChoice;
    private TextView animationsChoice;
    private TextView advancedChoice;
    private TextView followThemeChoice;
    private TextView editionSubtitle;
    private TextView uiEditionChoice;
    private TextView columnsLabel;
    private View rowsLabel;
    private View rowsContainer;
    private TextView minimalLayoutChoice;
    private TextView appStyleChoice;
    private TextView focusStyleChoice;
    private TextView minimalAccentChoice;
    private TextView minimalBackdropChoice;
    private TextView calendarPairChoice;
    private TextView calendarPrivacyChoice;
    private TextView calendarViewChoice;
    private Config loadedConfig;
    private int columns;
    private int rowsBelowDock;
    private boolean showInputTiles;
    private boolean animations;
    private boolean advancedEffects;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_launcher_settings);
        choices = getSharedPreferences(Config.SETTINGS_NAME, MODE_PRIVATE);
        Config config = Config.load(this);
        loadedConfig = config;
        columns = config.columns;
        rowsBelowDock = config.rowsBelowDock;
        showInputTiles = config.showInputTiles;
        animations = config.animations;
        advancedEffects = config.animations && config.advancedEffects;

        editionSubtitle = findViewById(R.id.editionSubtitle);
        columnsLabel = findViewById(R.id.columnsLabel);
        rowsLabel = findViewById(R.id.rowsLabel);
        rowsContainer = findViewById(R.id.rowsContainer);

        // ---- Live 2-in-1 UI Edition Switcher (Classic <-> Minimal) ------------------------------
        uiEditionChoice = findViewById(R.id.uiEditionChoice);
        uiEditionChoice.setOnClickListener(v -> {
            boolean currentlyMinimal = CalendarStore.isMinimal(this, loadedConfig);
            CalendarStore.setUiEdition(this, currentlyMinimal ? "classic" : "minimal");
            setResult(RESULT_OK);
            refresh();
        });

        // ---- Shared Personalization Suite -------------------------------------------------------
        minimalLayoutChoice = findViewById(R.id.minimalLayoutChoice);
        minimalLayoutChoice.setOnClickListener(v -> {
            String cur = CalendarStore.minimalLayout(this);
            String next = "bento".equals(cur) ? "pure" : "pure".equals(cur) ? "swiss" : "bento";
            CalendarStore.setMinimalLayout(this, next);
            setResult(RESULT_OK);
            refresh();
        });

        appStyleChoice = findViewById(R.id.appStyleChoice);
        appStyleChoice.setOnClickListener(v -> showAppStylePicker());

        focusStyleChoice = findViewById(R.id.focusStyleChoice);
        focusStyleChoice.setOnClickListener(v -> {
            String cur = CalendarStore.focusStyle(this);
            String next = "border".equals(cur) ? "line"
                    : "line".equals(cur) ? "frame"
                    : "frame".equals(cur) ? "contrast" : "border";
            CalendarStore.setFocusStyle(this, next);
            setResult(RESULT_OK);
            refresh();
        });

        minimalAccentChoice = findViewById(R.id.minimalAccentChoice);
        minimalAccentChoice.setOnClickListener(v -> {
            String cur = CalendarStore.minimalAccent(this);
            String next = "white".equals(cur) ? "amber"
                    : "amber".equals(cur) ? "ice"
                    : "ice".equals(cur) ? "app" : "white";
            CalendarStore.setMinimalAccent(this, next);
            setResult(RESULT_OK);
            refresh();
        });

        minimalBackdropChoice = findViewById(R.id.minimalBackdropChoice);
        minimalBackdropChoice.setOnClickListener(v -> showBackdropPicker());

        // ---- Shared Google Account Calendar (all calendars from TV's Google account) ------------
        calendarPairChoice = findViewById(R.id.calendarPairChoice);
        calendarPairChoice.setOnClickListener(v -> CalendarUiHelper.showGoogleCalendarsPicker(this, () -> {
            setResult(RESULT_OK);
            refresh();
        }));

        calendarPrivacyChoice = findViewById(R.id.calendarPrivacyChoice);
        calendarPrivacyChoice.setOnClickListener(v -> {
            CalendarStore.setPrivacyMode(this, !CalendarStore.isPrivacyMode(this));
            setResult(RESULT_OK);
            refresh();
        });

        calendarViewChoice = findViewById(R.id.calendarViewChoice);
        calendarViewChoice.setOnClickListener(v -> {
            String cur = CalendarStore.calendarView(this);
            String next = "bento".equals(cur) ? "week" : "week".equals(cur) ? "compact" : "bento";
            CalendarStore.setCalendarView(this, next);
            setResult(RESULT_OK);
            refresh();
        });

        // ---- Standard Grid & System Choices -----------------------------------------------------
        int[] ids = {R.id.columns4, R.id.columns5, R.id.columns6, R.id.columns7};
        for (int i = 0; i < ids.length; i++) {
            final int value = i + 4;
            columnChoices[i] = findViewById(ids[i]);
            columnChoices[i].setOnClickListener(v -> {
                if (columns == value) return;
                columns = value;
                choices.edit().putInt("columns", value).apply();
                setResult(RESULT_OK);
                refresh();
            });
        }
        int[] rowIds = {R.id.rows0, R.id.rows1, R.id.rows2, R.id.rows3};
        for (int i = 0; i < rowIds.length; i++) {
            final int value = i;
            rowChoices[i] = findViewById(rowIds[i]);
            rowChoices[i].setOnClickListener(v -> {
                if (rowsBelowDock == value) return;
                rowsBelowDock = value;
                choices.edit().putInt(Config.ROWS_BELOW_DOCK_KEY, value).apply();
                setResult(RESULT_OK);
                refresh();
            });
        }
        if (getResources().getBoolean(R.bool.rtl_app_grid)) {
            reverseRow(columnChoices);
            reverseRow(rowChoices);
        }
        wallpaperChoice = findViewById(R.id.wallpaperChoice);
        wallpaperChoice.setOnClickListener(v -> showWallpaperPicker());
        inputTilesChoice = findViewById(R.id.inputTilesChoice);
        inputTilesChoice.setOnClickListener(v -> {
            showInputTiles = !showInputTiles;
            choices.edit().putBoolean("show_input_tiles", showInputTiles).apply();
            setResult(RESULT_OK);
            refresh();
        });
        animationsChoice = findViewById(R.id.animationsChoice);
        animationsChoice.setOnClickListener(v -> {
            animations = !animations;
            if (!animations) advancedEffects = false;
            choices.edit().putBoolean("animations", animations)
                    .putBoolean("advanced_effects", advancedEffects).apply();
            setResult(RESULT_OK);
            refresh();
        });
        advancedChoice = findViewById(R.id.advancedChoice);
        advancedChoice.setOnClickListener(v -> {
            if (advancedEffects) {
                setAdvanced(false);
            } else {
                new AlertDialog.Builder(this)
                        .setTitle(R.string.advanced_effects)
                        .setMessage(R.string.advanced_effects_warning)
                        .setPositiveButton(R.string.enable, (dialog, which) -> setAdvanced(true))
                        .setNegativeButton(android.R.string.cancel, null)
                        .show();
            }
        });
        followThemeChoice = findViewById(R.id.followThemeChoice);
        followThemeChoice.setOnClickListener(v -> {
            if (!hasOnTvChoices()) return;
            choices.edit().remove("columns").remove(Config.ROWS_BELOW_DOCK_KEY).remove("animations")
                    .remove("advanced_effects").remove("show_input_tiles").remove(Config.WALLPAPER_CHOICE_KEY).commit();
            Config current = Config.load(this);
            columns = current.columns;
            rowsBelowDock = current.rowsBelowDock;
            showInputTiles = current.showInputTiles;
            animations = current.animations;
            advancedEffects = current.animations && current.advancedEffects;
            setResult(RESULT_OK);
            refresh();
        });
        findViewById(R.id.defaultHomeChoice).setOnClickListener(v -> {
            Toast.makeText(this, R.string.home_settings_help, Toast.LENGTH_LONG).show();
            open(new Intent(Settings.ACTION_HOME_SETTINGS));
        });
        findViewById(R.id.tvSettingsChoice).setOnClickListener(v ->
                open(new Intent(Settings.ACTION_SETTINGS)));
        refresh();
        uiEditionChoice.requestFocus();
    }

    private void showAppStylePicker() {
        boolean minimal = CalendarStore.isMinimal(this, loadedConfig);
        List<String> keys = new ArrayList<>();
        List<String> labels = new ArrayList<>();
        if (!minimal) {
            keys.add("default");
            labels.add(getString(R.string.app_style_default));
        }
        keys.add("mono_focus");    labels.add(getString(R.string.app_style_mono_focus));
        keys.add("matte_16_9");    labels.add(getString(R.string.app_style_matte_16_9));
        keys.add("squircle");      labels.add(getString(R.string.app_style_squircle));
        keys.add("minimal_white"); labels.add(getString(R.string.app_style_minimal_white));

        String cur = CalendarStore.appTileStyle(this);
        int checked = Math.max(0, keys.indexOf(cur));
        new AlertDialog.Builder(this)
                .setTitle(R.string.personalize_section)
                .setSingleChoiceItems(labels.toArray(new String[0]), checked, (d, which) -> {
                    d.dismiss();
                    CalendarStore.setAppTileStyle(this, keys.get(which));
                    setResult(RESULT_OK);
                    refresh();
                })
                .setNegativeButton(android.R.string.cancel, null)
                .show();
    }

    private void showBackdropPicker() {
        boolean minimal = CalendarStore.isMinimal(this, loadedConfig);
        List<String> keys = new ArrayList<>();
        List<String> labels = new ArrayList<>();
        if (!minimal) {
            keys.add("classic_default"); labels.add(getString(R.string.bg_classic_default));
        }
        if (CalendarStore.hasCustomWallpaper(this)) {
            keys.add("custom_photo");    labels.add(getString(R.string.bg_custom_photo));
        }
        keys.add("__upload_photo_qr__"); labels.add(getString(R.string.bg_upload_photo_qr));
        keys.add("art_ocean");     labels.add(getString(R.string.bg_art_ocean));
        keys.add("art_alpine");    labels.add(getString(R.string.bg_art_alpine));
        keys.add("art_arch");      labels.add(getString(R.string.bg_art_arch));
        keys.add("art_silk");      labels.add(getString(R.string.bg_art_silk));
        keys.add("grad_reactive"); labels.add(getString(R.string.bg_grad_reactive));
        keys.add("grad_sky");      labels.add(getString(R.string.bg_grad_sky));
        keys.add("grad_ocean");    labels.add(getString(R.string.bg_grad_ocean));
        keys.add("grad_dusk");     labels.add(getString(R.string.bg_grad_dusk));
        keys.add("grad_aurora");   labels.add(getString(R.string.bg_grad_aurora));
        keys.add("obsidian");      labels.add(getString(R.string.bg_obsidian));
        keys.add("warm");          labels.add(getString(R.string.bg_warm));
        keys.add("slate");         labels.add(getString(R.string.bg_slate));

        String cur = CalendarStore.backdropPreset(this);
        int checked = Math.max(0, keys.indexOf(cur));
        new AlertDialog.Builder(this)
                .setTitle(R.string.backdrop_picker_title)
                .setSingleChoiceItems(labels.toArray(new String[0]), checked, (d, which) -> {
                    d.dismiss();
                    String picked = keys.get(which);
                    if ("__upload_photo_qr__".equals(picked)) {
                        CalendarUiHelper.showPairingDialog(this, loadedConfig,
                                new CalendarUiHelper.OnCompanionChangedListener() {
                                    @Override
                                    public void onCalendarUpdated(String newUrl, boolean privacy) {
                                        setResult(RESULT_OK);
                                        refresh();
                                    }

                                    @Override
                                    public void onPhotoUpdated(boolean hasPhoto) {
                                        setResult(RESULT_OK);
                                        refresh();
                                    }
                                });
                        return;
                    }
                    CalendarStore.setBackdropPreset(this, picked);
                    setResult(RESULT_OK);
                    refresh();
                })
                .setNegativeButton(android.R.string.cancel, null)
                .show();
    }

    private String backdropLabel(String key) {
        if ("art_ocean".equals(key)) return getString(R.string.bg_art_ocean);
        if ("art_alpine".equals(key)) return getString(R.string.bg_art_alpine);
        if ("art_arch".equals(key)) return getString(R.string.bg_art_arch);
        if ("art_silk".equals(key)) return getString(R.string.bg_art_silk);
        if ("grad_reactive".equals(key)) return getString(R.string.bg_grad_reactive);
        if ("grad_sky".equals(key)) return getString(R.string.bg_grad_sky);
        if ("grad_ocean".equals(key)) return getString(R.string.bg_grad_ocean);
        if ("grad_dusk".equals(key)) return getString(R.string.bg_grad_dusk);
        if ("grad_aurora".equals(key)) return getString(R.string.bg_grad_aurora);
        if ("obsidian".equals(key)) return getString(R.string.bg_obsidian);
        if ("warm".equals(key)) return getString(R.string.bg_warm);
        if ("slate".equals(key)) return getString(R.string.bg_slate);
        if ("custom_photo".equals(key)) return getString(R.string.bg_custom_photo);
        return getString(R.string.bg_classic_default);
    }

    private void reverseRow(TextView[] views) {
        LinearLayout row = (LinearLayout) views[0].getParent();
        row.removeAllViews();
        for (int i = views.length - 1; i >= 0; i--) row.addView(views[i]);
    }

    private void showWallpaperPicker() {
        File dir = Config.dir(this);
        List<File> images = new ArrayList<>(WallpaperRotation.images(
                dir == null ? null : new File(dir, "wallpapers")));
        File single = dir == null ? null : new File(dir, Config.WALLPAPER_NAME);
        if (single != null && single.isFile()) images.add(0, single);
        String[] labels = new String[images.size() + 1];
        for (int i = 0; i < images.size(); i++) labels[i] = images.get(i).getName();
        labels[images.size()] = getString(R.string.wallpaper_none);
        String current = choices.getString(Config.WALLPAPER_CHOICE_KEY, null);
        int checked = "none".equals(current) ? images.size() : indexOf(images, current);
        new AlertDialog.Builder(this)
                .setTitle(R.string.wallpaper_label)
                .setSingleChoiceItems(labels, checked, (dialog, which) -> {
                    dialog.dismiss();
                    if (which == images.size()) {
                        choices.edit().putString(Config.WALLPAPER_CHOICE_KEY, "none").apply();
                    } else {
                        choices.edit().putString(Config.WALLPAPER_CHOICE_KEY, images.get(which).getName()).apply();
                    }
                    setResult(RESULT_OK);
                    Toast.makeText(this, R.string.wallpaper_applied, Toast.LENGTH_SHORT).show();
                    refresh();
                })
                .setNeutralButton(R.string.wallpaper_theme_default, (dialog, which) -> {
                    choices.edit().remove(Config.WALLPAPER_CHOICE_KEY).apply();
                    setResult(RESULT_OK);
                    refresh();
                })
                .setNegativeButton(android.R.string.cancel, null)
                .show();
    }

    private static int indexOf(List<File> images, String name) {
        if (name == null) return -1;
        for (int i = 0; i < images.size(); i++) {
            if (images.get(i).getName().equals(name)) return i;
        }
        return -1;
    }

    private void setAdvanced(boolean enabled) {
        advancedEffects = enabled;
        choices.edit().putBoolean("advanced_effects", enabled).apply();
        setResult(RESULT_OK);
        refresh();
    }

    private void refresh() {
        for (int i = 0; i < columnChoices.length; i++) columnChoices[i].setSelected(columns == i + 4);
        for (int i = 0; i < rowChoices.length; i++) rowChoices[i].setSelected(rowsBelowDock == i);
        inputTilesChoice.setText(getString(R.string.input_tiles_state,
                getString(showInputTiles ? R.string.on : R.string.off)));
        animationsChoice.setText(getString(R.string.animations_state,
                getString(animations ? R.string.on : R.string.off)));
        advancedChoice.setText(getString(R.string.advanced_effects_state,
                getString(advancedEffects ? R.string.on : R.string.off)));
        advancedChoice.setEnabled(animations);
        advancedChoice.setAlpha(animations ? 1f : 0.5f);
        String wallpaperCurrent = choices.getString(Config.WALLPAPER_CHOICE_KEY, null);
        wallpaperChoice.setText(getString(R.string.wallpaper_state,
                "none".equals(wallpaperCurrent) ? getString(R.string.wallpaper_none)
                        : wallpaperCurrent != null ? wallpaperCurrent
                        : getString(R.string.wallpaper_theme_default)));
        followThemeChoice.setSelected(!hasOnTvChoices());

        // Live 2-in-1 UI Edition & Personalization Suite readouts
        boolean minimal = CalendarStore.isMinimal(this, loadedConfig);
        String edLabel = getString(minimal ? R.string.edition_minimal : R.string.edition_classic);
        if (editionSubtitle != null) {
            editionSubtitle.setText(getString(R.string.edition_badge_fmt, edLabel, BuildConfig.VERSION_NAME));
        }
        uiEditionChoice.setText(getString(R.string.ui_edition_state, edLabel));

        minimalLayoutChoice.setVisibility(minimal ? View.VISIBLE : View.GONE);
        calendarViewChoice.setVisibility(minimal ? View.VISIBLE : View.GONE);
        if (columnsLabel != null) {
            columnsLabel.setText(minimal ? R.string.carousel_visible_label : R.string.columns_label);
        }
        if (rowsLabel != null) rowsLabel.setVisibility(minimal ? View.GONE : View.VISIBLE);
        if (rowsContainer != null) rowsContainer.setVisibility(minimal ? View.GONE : View.VISIBLE);
        if (minimal) {
            String ly = CalendarStore.minimalLayout(this);
            int lyRes = "pure".equals(ly) ? R.string.layout_pure
                    : "swiss".equals(ly) ? R.string.layout_swiss : R.string.layout_bento;
            minimalLayoutChoice.setText(getString(R.string.layout_style_state, getString(lyRes)));

            String cv = CalendarStore.calendarView(this);
            int cvRes = "week".equals(cv) ? R.string.calendar_view_week
                    : "compact".equals(cv) ? R.string.calendar_view_compact : R.string.calendar_view_bento;
            calendarViewChoice.setText(getString(R.string.calendar_view_state, getString(cvRes)));
        }

        String appSt = CalendarStore.appTileStyle(this);
        int appRes = "mono_focus".equals(appSt) ? R.string.app_style_mono_focus
                : "matte_16_9".equals(appSt) ? R.string.app_style_matte_16_9
                : "squircle".equals(appSt) ? R.string.app_style_squircle
                : "minimal_white".equals(appSt) ? R.string.app_style_minimal_white : R.string.app_style_default;
        appStyleChoice.setText(getString(R.string.app_style_state, getString(appRes)));

        String fs = CalendarStore.focusStyle(this);
        int fsRes = "line".equals(fs) ? R.string.focus_style_line
                : "frame".equals(fs) ? R.string.focus_style_frame
                : "contrast".equals(fs) ? R.string.focus_style_contrast : R.string.focus_style_border;
        focusStyleChoice.setText(getString(R.string.focus_style_state, getString(fsRes)));

        String ac = CalendarStore.minimalAccent(this);
        int acRes = "amber".equals(ac) ? R.string.minimal_accent_amber
                : "ice".equals(ac) ? R.string.minimal_accent_ice
                : "app".equals(ac) ? R.string.minimal_accent_app : R.string.minimal_accent_white;
        minimalAccentChoice.setText(getString(R.string.minimal_accent_state, getString(acRes)));

        minimalBackdropChoice.setText(getString(R.string.backdrop_state,
                backdropLabel(CalendarStore.backdropPreset(this))));

        if (!DeviceCalendarProvider.hasPermission(this)) {
            calendarPairChoice.setText(getString(R.string.calendar_pair_state,
                    getString(R.string.calendar_google_need_perm)));
        } else {
            List<DeviceCalendarProvider.CalendarInfo> cals = DeviceCalendarProvider.listCalendars(this);
            List<String> accts = DeviceCalendarProvider.accountNames(cals);
            String calBadge;
            if (!cals.isEmpty()) {
                String acctLabel = accts.isEmpty() ? getString(R.string.calendar_connected) : accts.get(0);
                calBadge = getString(R.string.calendar_google_active_fmt, acctLabel, cals.size());
            } else if (!CalendarStore.effectiveUrl(this, loadedConfig).isEmpty()) {
                calBadge = getString(R.string.calendar_connected);
            } else {
                calBadge = getString(R.string.calendar_not_linked);
            }
            calendarPairChoice.setText(getString(R.string.calendar_pair_state, calBadge));
        }
        calendarPrivacyChoice.setText(getString(R.string.calendar_privacy_state,
                getString(CalendarStore.isPrivacyMode(this) ? R.string.on : R.string.off)));
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == CalendarUiHelper.REQ_CALENDAR_PERMISSION
                && DeviceCalendarProvider.hasPermission(this)) {
            setResult(RESULT_OK);
            refresh();
            CalendarUiHelper.showGoogleCalendarsPicker(this, () -> {
                setResult(RESULT_OK);
                refresh();
            });
        }
    }

    private boolean hasOnTvChoices() {
        return choices.contains("columns") || choices.contains(Config.ROWS_BELOW_DOCK_KEY)
                || choices.contains("animations") || choices.contains("advanced_effects")
                || choices.contains("show_input_tiles")
                || choices.contains(Config.WALLPAPER_CHOICE_KEY);
    }

    private void open(Intent intent) {
        try {
            startActivity(intent);
        } catch (ActivityNotFoundException | SecurityException e) {
            Toast.makeText(this, R.string.not_available, Toast.LENGTH_LONG).show();
        }
    }
}
