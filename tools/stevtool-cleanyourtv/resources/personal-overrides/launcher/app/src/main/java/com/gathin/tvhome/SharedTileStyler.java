package com.gathin.tvhome;

import android.content.Context;
import android.graphics.ColorMatrix;
import android.graphics.ColorMatrixColorFilter;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.GradientDrawable;
import android.graphics.drawable.LayerDrawable;
import android.view.View;
import android.view.animation.DecelerateInterpolator;

/**
 * Shared tile & focus styling engine for BOTH Classic and Minimal editions:
 *  - App tile modes: mono_focus (real app icons/banners monochrome until focused -> full color!),
 *    matte_16_9 (clean real 16:9 banners), squircle (real icons centered on smoked/matte card),
 *    minimal_white (crisp monochrome white vector marks + calm fallback).
 *  - Focus styles: border, line (minimal bottom hairline), frame (gallery offset outline), contrast (pure dimming).
 *  - Accents: white, amber, ice, or focused app color.
 */
final class SharedTileStyler {

    private static final ColorMatrixColorFilter FULL_MONO_FILTER;
    private static final ColorMatrixColorFilter SOFT_MONO_FILTER;
    static {
        ColorMatrix full = new ColorMatrix();
        full.setSaturation(0f);
        ColorMatrix dim = new ColorMatrix(new float[]{
                0.80f, 0f, 0f, 0f, 0f,
                0f, 0.80f, 0f, 0f, 0f,
                0f, 0f, 0.80f, 0f, 0f,
                0f, 0f, 0f, 1f, 0f
        });
        full.postConcat(dim);
        FULL_MONO_FILTER = new ColorMatrixColorFilter(full);

        ColorMatrix soft = new ColorMatrix();
        soft.setSaturation(0.18f);
        SOFT_MONO_FILTER = new ColorMatrixColorFilter(soft);
    }

    interface MinimalIconLookup {
        int vectorRes(AppAdapter.Entry e);
        String wordmark(AppAdapter.Entry e);
    }

    private SharedTileStyler() {
    }

    static boolean usesCustomStyling(Context ctx) {
        if (CalendarStore.isMinimal(ctx)) return true;
        return !"default".equals(CalendarStore.appTileStyle(ctx));
    }

    static int resolveAccentColor(Context ctx, int appAmbientColor) {
        String accent = CalendarStore.minimalAccent(ctx);
        if ("amber".equals(accent)) return 0xFFE8C55A;
        if ("ice".equals(accent)) return 0xFF7CC4FA;
        if ("app".equals(accent) && appAmbientColor != 0) return appAmbientColor | 0xFF000000;
        return 0xEBFFFFFF;
    }

    static boolean bindTile(Context ctx, AppAdapter.Holder h, AppAdapter.Entry e,
                            boolean focused, MinimalIconLookup minimalLookup) {
        String mode = CalendarStore.appTileStyle(ctx);
        if (!CalendarStore.isMinimal(ctx) && "default".equals(mode)) return false;
        if ("default".equals(mode)) mode = "mono_focus";

        // Store per-holder accent & mode tags for focus transitions without touching AppAdapter fields
        h.card.setTag(R.id.tag_tile_ambient, e.ambient);
        h.card.setTag(R.id.tag_tile_mode, mode);

        h.name.setVisibility(View.VISIBLE);
        h.name.setTranslationY(0f);

        if ("mono_focus".equals(mode)) {
            if (e.banner != null) {
                h.banner.setImageDrawable(e.banner);
                h.banner.setVisibility(View.VISIBLE);
                h.banner.setColorFilter(focused ? null : FULL_MONO_FILTER);
                h.banner.setAlpha(focused ? 1f : 0.62f);
                h.icon.setVisibility(View.GONE);
                h.label.setVisibility(View.GONE);
            } else {
                h.banner.setImageDrawable(null);
                h.banner.setVisibility(View.GONE);
                h.icon.setImageDrawable(e.icon);
                h.icon.setColorFilter(focused ? null : FULL_MONO_FILTER);
                h.icon.setAlpha(focused ? 1f : 0.68f);
                h.icon.setVisibility(View.VISIBLE);
                h.label.setVisibility(View.GONE);
            }
        } else if ("matte_16_9".equals(mode)) {
            if (e.banner != null) {
                h.banner.setImageDrawable(e.banner);
                h.banner.setColorFilter(null);
                h.banner.setAlpha(focused ? 1f : 0.88f);
                h.banner.setVisibility(View.VISIBLE);
                h.icon.setVisibility(View.GONE);
                h.label.setVisibility(View.GONE);
            } else {
                h.banner.setImageDrawable(null);
                h.banner.setVisibility(View.GONE);
                h.icon.setImageDrawable(e.icon);
                h.icon.setColorFilter(null);
                h.icon.setAlpha(1f);
                h.icon.setVisibility(View.VISIBLE);
                h.label.setVisibility(View.GONE);
            }
        } else if ("squircle".equals(mode)) {
            h.banner.setImageDrawable(null);
            h.banner.setVisibility(View.GONE);
            h.label.setVisibility(View.GONE);
            h.icon.setImageDrawable(e.icon != null ? e.icon : e.banner);
            h.icon.setColorFilter(null);
            h.icon.setAlpha(focused ? 1f : 0.86f);
            h.icon.setVisibility(View.VISIBLE);
        } else {
            // minimal_white
            h.banner.setImageDrawable(null);
            h.banner.setVisibility(View.GONE);
            String wm = minimalLookup != null ? minimalLookup.wordmark(e) : null;
            int vec = minimalLookup != null ? minimalLookup.vectorRes(e) : 0;
            if (wm != null) {
                h.icon.setVisibility(View.GONE);
                h.label.setText(wm);
                h.label.setVisibility(View.VISIBLE);
            } else if (vec != 0) {
                h.label.setVisibility(View.GONE);
                h.icon.setTag(Boolean.FALSE);
                h.icon.setColorFilter(null);
                h.icon.setAlpha(1f);
                h.icon.setImageResource(vec);
                h.icon.setVisibility(View.VISIBLE);
            } else {
                h.label.setVisibility(View.GONE);
                h.icon.setTag(Boolean.TRUE);
                h.icon.setImageDrawable(e.icon);
                h.icon.setColorFilter(focused ? null : SOFT_MONO_FILTER);
                h.icon.setAlpha(focused ? 1f : 0.82f);
                h.icon.setVisibility(View.VISIBLE);
            }
        }

        applyFocusAppearance(ctx, h, focused, false, false);
        return true;
    }

    static boolean applyFocusVisual(Context ctx, AppAdapter.Holder h, boolean focused,
                                    boolean animations, boolean reducedMotion) {
        if (!usesCustomStyling(ctx)) return false;
        applyFocusAppearance(ctx, h, focused, animations, reducedMotion);
        return true;
    }

    private static void applyFocusAppearance(Context ctx, AppAdapter.Holder h, boolean focused,
                                             boolean animations, boolean reducedMotion) {
        float d = ctx.getResources().getDisplayMetrics().density;
        String mode = h.card.getTag(R.id.tag_tile_mode) instanceof String
                ? (String) h.card.getTag(R.id.tag_tile_mode) : CalendarStore.appTileStyle(ctx);
        int ambient = h.card.getTag(R.id.tag_tile_ambient) instanceof Integer
                ? (Integer) h.card.getTag(R.id.tag_tile_ambient) : 0;
        String focusStyle = CalendarStore.focusStyle(ctx);
        int accent = resolveAccentColor(ctx, ambient);

        // Update color bloom for mono_focus & minimal_white fallback
        if ("mono_focus".equals(mode)) {
            if (h.banner.getVisibility() == View.VISIBLE) {
                h.banner.setColorFilter(focused ? null : FULL_MONO_FILTER);
                h.banner.setAlpha(focused ? 1f : 0.62f);
            }
            if (h.icon.getVisibility() == View.VISIBLE) {
                h.icon.setColorFilter(focused ? null : FULL_MONO_FILTER);
                h.icon.setAlpha(focused ? 1f : 0.68f);
            }
        } else if ("minimal_white".equals(mode) && Boolean.TRUE.equals(h.icon.getTag())) {
            h.icon.setColorFilter(focused ? null : SOFT_MONO_FILTER);
            h.icon.setAlpha(focused ? 1f : 0.82f);
        } else if ("matte_16_9".equals(mode) && h.banner.getVisibility() == View.VISIBLE) {
            h.banner.setAlpha(focused ? 1f : 0.85f);
        }

        // Surface fill behind content + crisp focus stroke ABOVE banners via setForeground()
        int tileW = h.card.getLayoutParams() != null && h.card.getLayoutParams().width > 0
                ? h.card.getLayoutParams().width : Math.round(144 * d);
        float radius = AppAdapter.cornerRadius(tileW, d);
        h.card.setBackground(buildCardBackground(radius, focused));
        h.card.setForeground(buildCardForeground(d, radius, focusStyle, focused, accent));

        // Optional minimal bottom focus line indicator (present in minimal item_app.xml)
        View focusLine = h.itemView.findViewById(R.id.focusIndicator);
        if (focusLine != null) {
            boolean showLine = "line".equals(focusStyle);
            focusLine.setVisibility(showLine ? View.VISIBLE : View.GONE);
            if (showLine) {
                GradientDrawable lineBg = new GradientDrawable();
                lineBg.setCornerRadius(2 * d);
                lineBg.setColor(accent);
                focusLine.setBackground(lineBg);
                focusLine.setAlpha(focused ? 1f : 0f);
            }
        }

        float targetItemAlpha = "contrast".equals(focusStyle) ? (focused ? 1f : 0.44f)
                : "line".equals(focusStyle) ? (focused ? 1f : 0.64f) : 1f;
        float targetNameAlpha = focused ? 1f : 0.70f;
        float targetScale = !focused ? 1f
                : "contrast".equals(focusStyle) ? 1.055f
                : "line".equals(focusStyle) ? 1.03f : 1.045f;
        float targetTy = (focused && "line".equals(focusStyle)) ? (-4f * d) : 0f;

        if (!animations) {
            h.card.setScaleX(targetScale);
            h.card.setScaleY(targetScale);
            h.card.setTranslationY(targetTy);
            h.itemView.setAlpha(targetItemAlpha);
            h.name.setAlpha(targetNameAlpha);
        } else {
            long dur = reducedMotion ? 110 : 170;
            DecelerateInterpolator interp = new DecelerateInterpolator();
            h.card.animate().scaleX(targetScale).scaleY(targetScale).translationY(targetTy)
                    .setDuration(dur).setInterpolator(interp).withLayer().start();
            h.itemView.animate().alpha(targetItemAlpha).setDuration(dur).start();
            h.name.animate().alpha(targetNameAlpha).setDuration(dur).start();
        }
    }

    private static Drawable buildCardBackground(float radius, boolean focused) {
        GradientDrawable fill = new GradientDrawable();
        fill.setShape(GradientDrawable.RECTANGLE);
        fill.setCornerRadius(radius);
        fill.setColor(focused ? 0xC8141D2C : 0xA60B1019);
        return fill;
    }

    private static Drawable buildCardForeground(float d, float radius, String focusStyle, boolean focused, int accent) {
        if (!focused) {
            GradientDrawable idle = new GradientDrawable();
            idle.setShape(GradientDrawable.RECTANGLE);
            idle.setCornerRadius(radius);
            idle.setColor(0x00000000);
            idle.setStroke(Math.max(1, (int) d), 0x16FFFFFF);
            return idle;
        }
        if ("border".equals(focusStyle)) {
            GradientDrawable outer = new GradientDrawable();
            outer.setShape(GradientDrawable.RECTANGLE);
            outer.setCornerRadius(radius);
            outer.setColor(0x00000000);
            outer.setStroke(Math.max(3, (int) (2.5f * d)), accent);

            GradientDrawable innerContrast = new GradientDrawable();
            innerContrast.setShape(GradientDrawable.RECTANGLE);
            innerContrast.setCornerRadius(Math.max(0f, radius - 2.5f * d));
            innerContrast.setColor(0x00000000);
            innerContrast.setStroke(Math.max(1, (int) d), 0x45000000);

            LayerDrawable layers = new LayerDrawable(new Drawable[]{innerContrast, outer});
            int inset = Math.max(2, (int) (2.5f * d));
            layers.setLayerInset(0, inset, inset, inset, inset);
            return layers;
        }
        if ("frame".equals(focusStyle)) {
            GradientDrawable outer = new GradientDrawable();
            outer.setShape(GradientDrawable.RECTANGLE);
            outer.setCornerRadius(radius);
            outer.setColor(0x00000000);
            outer.setStroke(Math.max(2, (int) (2f * d)), accent);

            GradientDrawable inner = new GradientDrawable();
            inner.setShape(GradientDrawable.RECTANGLE);
            inner.setCornerRadius(Math.max(0f, radius - 4f * d));
            inner.setColor(0x00000000);
            inner.setStroke(Math.max(1, (int) d), 0x55FFFFFF);

            LayerDrawable layers = new LayerDrawable(new Drawable[]{outer, inner});
            int inset = Math.max(4, (int) (4f * d));
            layers.setLayerInset(1, inset, inset, inset, inset);
            return layers;
        }
        GradientDrawable subtle = new GradientDrawable();
        subtle.setShape(GradientDrawable.RECTANGLE);
        subtle.setCornerRadius(radius);
        subtle.setColor(0x00000000);
        subtle.setStroke(Math.max(1, (int) (1.2f * d)), 0x40FFFFFF);
        return subtle;
    }
}
