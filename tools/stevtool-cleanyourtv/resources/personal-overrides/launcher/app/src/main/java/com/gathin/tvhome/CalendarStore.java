package com.gathin.tvhome;

import android.content.Context;
import android.content.SharedPreferences;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.time.ZoneId;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/**
 * Shared Google Calendar repository, Custom Photo Wallpaper store, Live UI Style selector ("classic" | "minimal"),
 * and Personalization Suite preferences inside the unified 2-in-1 CleanYourTV APK.
 */
final class CalendarStore {

    private static final String TAG = "TvHome.Calendar";
    private static final String CACHE_FILE = "calendar_cache.json";
    private static final String CUSTOM_WALLPAPER_FILE = "custom_wallpaper.jpg";
    private static final long MIN_SYNC_INTERVAL_MS = 15L * 60_000L;
    private static final int MAX_RESPONSE_BYTES = 4 * 1024 * 1024;
    private static final int MAX_WALLPAPER_BYTES = 4 * 1024 * 1024;

    static final String KEY_UI_EDITION = "ui_edition";              // classic | minimal
    static final String KEY_URL = "calendar_url";
    static final String KEY_HIDDEN_CALENDARS = "calendar_hidden_ids";
    static final String KEY_PRIVACY = "calendar_privacy";
    static final String KEY_VIEW = "calendar_view";                 // bento | week | compact
    static final String KEY_MINIMAL_LAYOUT = "minimal_layout";      // bento | pure | swiss
    static final String KEY_APP_STYLE = "app_tile_style";           // default | mono_focus | matte_16_9 | squircle | minimal_white
    static final String KEY_FOCUS_STYLE = "focus_style";            // border | line | frame | contrast
    static final String KEY_MINIMAL_ACCENT = "minimal_accent";      // white | amber | ice | app
    static final String KEY_BACKDROP_PRESET = "backdrop_preset";    // classic_default | obsidian | warm | slate | grad_ocean | grad_dusk | grad_aurora | grad_sky | grad_reactive | art_ocean | art_alpine | art_arch | art_silk | custom_photo

    static final String[] ALL_BACKDROP_PRESETS = {
        "art_ocean", "art_alpine", "art_arch", "art_silk",
        "grad_reactive", "grad_sky", "grad_ocean", "grad_dusk", "grad_aurora",
        "obsidian", "warm", "slate", "custom_photo", "classic_default"
    };

    interface SyncListener {
        void onCalendarSynced(List<CalendarEvent> events, String errorOrNull);
    }

    private static final ExecutorService IO = Executors.newSingleThreadExecutor(r -> {
        Thread t = new Thread(r, "tvhome-calendar");
        t.setDaemon(true);
        return t;
    });
    private static final Handler MAIN = new Handler(Looper.getMainLooper());
    private static volatile long lastSyncAtMs = 0L;

    private CalendarStore() {
    }

    static SharedPreferences prefs(Context ctx) {
        return ctx.getSharedPreferences(Config.SETTINGS_NAME, Context.MODE_PRIVATE);
    }

    // ---- Live 2-in-1 UI Edition Selector ("classic" | "minimal") --------------------------------

    static String uiEdition(Context ctx, Config cfg) {
        String saved = prefs(ctx).getString(KEY_UI_EDITION, "").trim();
        if ("minimal".equals(saved) || "classic".equals(saved)) return saved;
        if (cfg != null && "minimal".equals(cfg.defaultUiEdition)) return "minimal";
        try {
            String resDef = ctx.getResources().getString(R.string.default_ui_edition).trim();
            if ("minimal".equalsIgnoreCase(resDef)) return "minimal";
        } catch (Exception ignored) {
        }
        return "classic";
    }

    static boolean isMinimal(Context ctx) {
        return "minimal".equals(uiEdition(ctx, null));
    }

    static boolean isMinimal(Context ctx, Config cfg) {
        return "minimal".equals(uiEdition(ctx, cfg));
    }

    static void setUiEdition(Context ctx, String edition) {
        String clean = "minimal".equalsIgnoreCase(edition) ? "minimal" : "classic";
        prefs(ctx).edit().putString(KEY_UI_EDITION, clean).apply();
    }

    // ---- Google Calendar URL & Privacy ----------------------------------------------------------

    static String effectiveUrl(Context ctx, Config cfg) {
        String saved = prefs(ctx).getString(KEY_URL, "").trim();
        if (!saved.isEmpty()) return saved;
        return cfg != null && cfg.calendarUrl != null ? cfg.calendarUrl.trim() : "";
    }

    static void saveUrl(Context ctx, String url) {
        String clean = url == null ? "" : url.trim();
        prefs(ctx).edit().putString(KEY_URL, clean).apply();
        lastSyncAtMs = 0L;
        if (clean.isEmpty()) {
            File f = cacheFile(ctx);
            if (f.exists()) //noinspection ResultOfMethodCallIgnored
                f.delete();
        }
    }

    static boolean isPrivacyMode(Context ctx) {
        return prefs(ctx).getBoolean(KEY_PRIVACY, false);
    }

    static void setPrivacyMode(Context ctx, boolean privacy) {
        prefs(ctx).edit().putBoolean(KEY_PRIVACY, privacy).apply();
    }

    static String calendarView(Context ctx) {
        String v = prefs(ctx).getString(KEY_VIEW, "bento");
        if (!"bento".equals(v) && !"week".equals(v) && !"compact".equals(v)) return "bento";
        return v;
    }

    static void setCalendarView(Context ctx, String view) {
        prefs(ctx).edit().putString(KEY_VIEW, view).apply();
    }

    // ---- Personalization Suite Preferences (Shared across Classic & Minimal) --------------------

    static String minimalLayout(Context ctx) {
        String v = prefs(ctx).getString(KEY_MINIMAL_LAYOUT, "bento");
        if (!"bento".equals(v) && !"pure".equals(v) && !"swiss".equals(v)) return "bento";
        return v;
    }

    static void setMinimalLayout(Context ctx, String layout) {
        prefs(ctx).edit().putString(KEY_MINIMAL_LAYOUT, layout).apply();
    }

    static String appTileStyle(Context ctx) {
        boolean minimal = isMinimal(ctx);
        String def = minimal ? "mono_focus" : "default";
        String v = prefs(ctx).getString(KEY_APP_STYLE, def);
        if (minimal && "default".equals(v)) return "mono_focus";
        if (!"default".equals(v) && !"mono_focus".equals(v) && !"matte_16_9".equals(v)
                && !"squircle".equals(v) && !"minimal_white".equals(v)) {
            return def;
        }
        return v;
    }

    static void setAppTileStyle(Context ctx, String style) {
        prefs(ctx).edit().putString(KEY_APP_STYLE, style).apply();
    }

    static String focusStyle(Context ctx) {
        String v = prefs(ctx).getString(KEY_FOCUS_STYLE, "border");
        if (!"border".equals(v) && !"line".equals(v) && !"frame".equals(v) && !"contrast".equals(v)) {
            return "border";
        }
        return v;
    }

    static void setFocusStyle(Context ctx, String style) {
        prefs(ctx).edit().putString(KEY_FOCUS_STYLE, style).apply();
    }

    static String minimalAccent(Context ctx) {
        String v = prefs(ctx).getString(KEY_MINIMAL_ACCENT, "white");
        if (!"white".equals(v) && !"amber".equals(v) && !"ice".equals(v) && !"app".equals(v)) {
            return "white";
        }
        return v;
    }

    static void setMinimalAccent(Context ctx, String accent) {
        prefs(ctx).edit().putString(KEY_MINIMAL_ACCENT, accent).apply();
    }

    static String backdropPreset(Context ctx) {
        boolean minimal = isMinimal(ctx);
        String def = minimal ? "art_ocean" : "classic_default";
        String v = prefs(ctx).getString(KEY_BACKDROP_PRESET, def);
        if (minimal && "classic_default".equals(v)) return "art_ocean";
        if ("custom_photo".equals(v) && !hasCustomWallpaper(ctx)) return def;
        for (String valid : ALL_BACKDROP_PRESETS) {
            if (valid.equals(v)) return v;
        }
        return def;
    }

    static void setBackdropPreset(Context ctx, String preset) {
        prefs(ctx).edit().putString(KEY_BACKDROP_PRESET, preset).apply();
    }

    static File customWallpaperFile(Context ctx) {
        return new File(ctx.getFilesDir(), CUSTOM_WALLPAPER_FILE);
    }

    static boolean hasCustomWallpaper(Context ctx) {
        File f = customWallpaperFile(ctx);
        return f.isFile() && f.length() > 1024;
    }

    static boolean saveCustomWallpaper(Context ctx, byte[] data) {
        if (data == null || data.length < 512 || data.length > MAX_WALLPAPER_BYTES) return false;
        File tmp = new File(ctx.getFilesDir(), CUSTOM_WALLPAPER_FILE + ".tmp");
        File dst = customWallpaperFile(ctx);
        try (FileOutputStream fos = new FileOutputStream(tmp)) {
            fos.write(data);
            fos.flush();
        } catch (Exception e) {
            Log.w(TAG, "custom wallpaper write failed: " + e.getMessage());
            return false;
        }
        if (tmp.renameTo(dst)) {
            setBackdropPreset(ctx, "custom_photo");
            return true;
        }
        return false;
    }

    static void clearCustomWallpaper(Context ctx) {
        File f = customWallpaperFile(ctx);
        if (f.exists()) //noinspection ResultOfMethodCallIgnored
            f.delete();
        if ("custom_photo".equals(prefs(ctx).getString(KEY_BACKDROP_PRESET, ""))) {
            setBackdropPreset(ctx, isMinimal(ctx) ? "art_ocean" : "classic_default");
        }
    }

    static java.util.Set<String> hiddenCalendarIds(Context ctx) {
        java.util.Set<String> raw = prefs(ctx).getStringSet(KEY_HIDDEN_CALENDARS, null);
        return raw == null ? Collections.emptySet() : new java.util.HashSet<>(raw);
    }

    static void setHiddenCalendarIds(Context ctx, java.util.Set<String> ids) {
        prefs(ctx).edit().putStringSet(KEY_HIDDEN_CALENDARS,
                ids == null ? Collections.emptySet() : new java.util.HashSet<>(ids)).apply();
    }

    static boolean hasAnyCalendarSource(Context ctx, Config cfg) {
        if (DeviceCalendarProvider.hasPermission(ctx)
                && !DeviceCalendarProvider.listCalendars(ctx).isEmpty()) {
            return true;
        }
        return !effectiveUrl(ctx, cfg).isEmpty();
    }

    // ---- Calendar Offline Cache, Native Google Account & Network Sync ---------------------------

    static List<CalendarEvent> loadCached(Context ctx) {
        List<CalendarEvent> merged = new java.util.ArrayList<>();
        if (DeviceCalendarProvider.hasPermission(ctx)) {
            merged.addAll(DeviceCalendarProvider.loadEvents(ctx, hiddenCalendarIds(ctx)));
        }
        File file = cacheFile(ctx);
        if (file.isFile() && file.length() > 0 && file.length() <= MAX_RESPONSE_BYTES) {
            try (InputStream in = new FileInputStream(file)) {
                byte[] buf = readAll(in, MAX_RESPONSE_BYTES);
                long now = System.currentTimeMillis();
                merged.addAll(CalendarParser.parse(
                        new String(buf, StandardCharsets.UTF_8),
                        now - Duration.ofDays(7).toMillis(),
                        now + Duration.ofDays(14).toMillis(),
                        ZoneId.systemDefault()));
            } catch (Exception e) {
                Log.w(TAG, "cache read failed: " + e.getMessage());
            }
        }
        merged.sort(java.util.Comparator.comparingLong(e -> e.startMillis));
        return merged;
    }

    static void syncAsync(Context ctx, Config cfg, boolean force, SyncListener listener) {
        final Context appCtx = ctx.getApplicationContext();
        final String url = effectiveUrl(ctx, cfg);

        // Native Google Account calendars are read immediately from CalendarContract (zero QR/iCal!)
        if (force && DeviceCalendarProvider.hasPermission(appCtx)) {
            DeviceCalendarProvider.requestGoogleSync(appCtx);
        }

        if (url.isEmpty()) {
            IO.execute(() -> {
                List<CalendarEvent> deviceEvents = DeviceCalendarProvider.hasPermission(appCtx)
                        ? DeviceCalendarProvider.loadEvents(appCtx, hiddenCalendarIds(appCtx))
                        : Collections.emptyList();
                if (listener != null) MAIN.post(() -> listener.onCalendarSynced(deviceEvents, null));
            });
            return;
        }
        long now = System.currentTimeMillis();
        if (!force && (now - lastSyncAtMs) < MIN_SYNC_INTERVAL_MS) {
            IO.execute(() -> {
                List<CalendarEvent> combined = loadCached(appCtx);
                if (listener != null) MAIN.post(() -> listener.onCalendarSynced(combined, null));
            });
            return;
        }
        IO.execute(() -> {
            List<CalendarEvent> deviceEvents = DeviceCalendarProvider.hasPermission(appCtx)
                    ? DeviceCalendarProvider.loadEvents(appCtx, hiddenCalendarIds(appCtx))
                    : Collections.emptyList();
            try {
                String body = fetchWithRedirects(url, 5);
                long ts = System.currentTimeMillis();
                List<CalendarEvent> urlEvents = CalendarParser.parse(
                        body,
                        ts - Duration.ofDays(7).toMillis(),
                        ts + Duration.ofDays(14).toMillis(),
                        ZoneId.systemDefault());
                writeCache(appCtx, CalendarParser.serializeCache(urlEvents));
                lastSyncAtMs = ts;
                List<CalendarEvent> merged = new java.util.ArrayList<>(deviceEvents);
                merged.addAll(urlEvents);
                merged.sort(java.util.Comparator.comparingLong(e -> e.startMillis));
                if (listener != null) MAIN.post(() -> listener.onCalendarSynced(merged, null));
            } catch (Exception e) {
                Log.w(TAG, "calendar sync failed: " + e.getMessage());
                if (listener != null) {
                    List<CalendarEvent> cached = loadCached(appCtx);
                    String err = e.getMessage() != null ? e.getMessage() : e.getClass().getSimpleName();
                    MAIN.post(() -> listener.onCalendarSynced(cached, err));
                }
            }
        });
    }

    private static String fetchWithRedirects(String rawUrl, int maxRedirects) throws Exception {
        String current = rawUrl;
        for (int i = 0; i <= maxRedirects; i++) {
            HttpURLConnection conn = (HttpURLConnection) new URL(current).openConnection();
            conn.setInstanceFollowRedirects(false);
            conn.setConnectTimeout(10_000);
            conn.setReadTimeout(12_000);
            conn.setRequestProperty("User-Agent", "CleanYourTV/" + BuildConfig.VERSION_NAME);
            conn.setRequestProperty("Accept", "application/json, text/calendar, text/plain, */*");
            try {
                int code = conn.getResponseCode();
                if (code == 301 || code == 302 || code == 303 || code == 307 || code == 308) {
                    String loc = conn.getHeaderField("Location");
                    if (loc == null || loc.trim().isEmpty()) throw new IllegalStateException("Empty redirect");
                    current = new URL(new URL(current), loc.trim()).toString();
                    continue;
                }
                if (code < 200 || code >= 300) {
                    throw new IllegalStateException("HTTP " + code);
                }
                try (InputStream in = conn.getInputStream()) {
                    return new String(readAll(in, MAX_RESPONSE_BYTES), StandardCharsets.UTF_8);
                }
            } finally {
                conn.disconnect();
            }
        }
        throw new IllegalStateException("Too many redirects");
    }

    private static byte[] readAll(InputStream in, int maxBytes) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream(8192);
        byte[] buf = new byte[8192];
        int total = 0, n;
        while ((n = in.read(buf)) > 0) {
            total += n;
            if (total > maxBytes) {
                out.write(buf, 0, n - (total - maxBytes));
                break;
            }
            out.write(buf, 0, n);
        }
        return out.toByteArray();
    }

    private static File cacheFile(Context ctx) {
        return new File(ctx.getFilesDir(), CACHE_FILE);
    }

    private static void writeCache(Context ctx, String json) {
        File tmp = new File(ctx.getFilesDir(), CACHE_FILE + ".tmp");
        File dst = cacheFile(ctx);
        try (FileOutputStream fos = new FileOutputStream(tmp)) {
            fos.write(json.getBytes(StandardCharsets.UTF_8));
            fos.flush();
        } catch (Exception e) {
            Log.w(TAG, "cache write failed: " + e.getMessage());
            return;
        }
        //noinspection ResultOfMethodCallIgnored
        tmp.renameTo(dst);
    }
}
