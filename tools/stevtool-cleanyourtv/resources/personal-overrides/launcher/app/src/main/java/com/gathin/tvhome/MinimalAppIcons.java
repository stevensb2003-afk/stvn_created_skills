package com.gathin.tvhome;

import java.util.Locale;

/**
 * Resolves known Android TV apps and inputs to crisp white minimalist marks
 * (vector drawables or clean typographic wordmarks) for the Minimal UI edition.
 */
final class MinimalAppIcons {

    private MinimalAppIcons() {
    }

    /** Returns a bundled white vector drawable resource ID, or 0 if not mapped. */
    static int vectorFor(AppAdapter.Entry e) {
        if (e == null) return 0;
        if (e.kind == AppAdapter.Entry.INPUT) return R.drawable.ic_min_hdmi;
        String pkg = e.pkg == null ? "" : e.pkg.toLowerCase(Locale.ROOT);
        if (pkg.contains("youtube") || pkg.contains("smarttube") || pkg.contains("teamsmart.videomanager")) {
            return R.drawable.ic_min_youtube;
        }
        if (pkg.contains("netflix")) return R.drawable.ic_min_netflix;
        if (pkg.contains("disney")) return R.drawable.ic_min_disney;
        if (pkg.contains("amazonvideo") || pkg.contains("avod")) return R.drawable.ic_min_prime;
        if (pkg.contains("crunchyroll")) return R.drawable.ic_min_crunchyroll;
        if (pkg.contains("spotify")) return R.drawable.ic_min_spotify;
        if (pkg.equals("com.android.vending")) return R.drawable.ic_min_playstore;
        if (pkg.contains("twitch")) return R.drawable.ic_min_twitch;
        if (pkg.contains("jellyfin")) return R.drawable.ic_min_jellyfin;
        if (pkg.contains("livetv") || pkg.equals("com.sony.dtv.tvx") || pkg.contains("tvcenter")) {
            return R.drawable.ic_min_livetv;
        }
        if (pkg.contains("settings")) return R.drawable.ic_settings;
        return 0;
    }

    /** Clean minimalist typographic wordmark for brands that shine best as crisp white type. */
    static String wordmarkFor(AppAdapter.Entry e) {
        if (e == null) return null;
        if (e.kind == AppAdapter.Entry.INPUT) {
            String lbl = e.label == null ? "" : e.label.trim();
            if (lbl.toUpperCase(Locale.ROOT).contains("PLAYSTATION") || lbl.toUpperCase(Locale.ROOT).contains("PS5")) {
                return "PS5";
            }
            return null;
        }
        String pkg = e.pkg == null ? "" : e.pkg.toLowerCase(Locale.ROOT);
        if (pkg.equals("com.wbd.stream") || pkg.contains("hbo")) return "max";
        if (pkg.contains("apple.atve") || pkg.contains("appletv")) return "tv";
        if (pkg.contains("plexapp")) return "plex";
        if (pkg.contains("stremio")) return "stremio";
        if (pkg.contains("kodi")) return "kodi";
        if (pkg.contains("videolan.vlc")) return "VLC";
        if (pkg.contains("mediashell")) return "Cast";
        return null;
    }
}
