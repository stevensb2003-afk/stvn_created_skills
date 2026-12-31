package com.gathin.tvhome;

import android.animation.ArgbEvaluator;
import android.animation.ValueAnimator;
import android.app.ActivityManager;
import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RadialGradient;
import android.graphics.Shader;
import android.graphics.drawable.BitmapDrawable;
import android.util.AttributeSet;
import android.view.Gravity;
import android.view.View;

import androidx.annotation.Nullable;

import java.io.File;
import java.util.Calendar;

/**
 * Shared Ultra-Lightweight Backdrop Engine for Classic & Minimal modes:
 *  - Pure matte surfaces (Obsidian / Warm Charcoal): 0 KB bitmap RAM (direct solid background color)
 *  - Dynamic & interactive gradients: tiny 480x270 GPU-stretched texture (~500 KB RAM, 60 fps)
 *  - High-res Nano Banana WebP presets & custom phone photos: decoded directly in RGB_565
 *    (auto-capped to 720p on low_ram / 1 GB older TVs -> ~1.8 MB RAM, zero duplicate ARGB_8888 copy!)
 *  - Clean bitmap recycling on detach & mode switch.
 */
public class BackdropRendererView extends View {

    private static final int GRAD_W = 480;
    private static final int GRAD_H = 270;

    private String currentPreset = "";
    private long currentFileStamp = -1L;
    private int reactiveAccent = 0xFF3A5A8C;
    private int lastSkyMinute = -1;
    private boolean drawPhotoScrim = false;
    private Bitmap gradBitmap;
    private Bitmap imageBitmap;
    private BitmapDrawable drawable;
    private ValueAnimator reactiveAnim;
    private final Paint scrimPaint = new Paint();

    public BackdropRendererView(Context context, @Nullable AttributeSet attrs) {
        super(context, attrs);
    }

    @Override
    public boolean hasOverlappingRendering() {
        return false;
    }

    @Override
    protected void onSizeChanged(int w, int h, int oldw, int oldh) {
        super.onSizeChanged(w, h, oldw, oldh);
        if (h > 0) {
            scrimPaint.setShader(new LinearGradient(0, 0, 0, h,
                    new int[]{0x42060A12, 0x16060A12, 0x58060A12},
                    new float[]{0f, 0.45f, 1f}, Shader.TileMode.CLAMP));
        }
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        if (drawPhotoScrim && getWidth() > 0 && getHeight() > 0) {
            canvas.drawRect(0, 0, getWidth(), getHeight(), scrimPaint);
        }
    }

    @Override
    protected void onDetachedFromWindow() {
        stopReactiveAnim();
        releaseBitmaps();
        super.onDetachedFromWindow();
    }

    public void setPreset(String preset, File customPhotoFile) {
        String p = preset == null ? (CalendarStore.isMinimal(getContext()) ? "art_ocean" : "classic_default") : preset;
        if ("classic_default".equals(p)) {
            currentPreset = p;
            drawPhotoScrim = false;
            stopReactiveAnim();
            setBackground(null);
            releaseBitmaps();
            setVisibility(GONE);
            return;
        }
        setVisibility(VISIBLE);
        long stamp = ("custom_photo".equals(p) && customPhotoFile != null && customPhotoFile.isFile())
                ? customPhotoFile.lastModified() + customPhotoFile.length() : -1L;
        if (p.equals(currentPreset) && stamp == currentFileStamp && (drawable != null || "obsidian".equals(p) || "warm".equals(p))) {
            if ("grad_sky".equals(p)) renderSkyGradient(false);
            return;
        }
        currentPreset = p;
        currentFileStamp = stamp;
        stopReactiveAnim();

        // Pure matte solids: 0 KB bitmap allocation for maximum speed on old TVs!
        if ("obsidian".equals(p)) {
            drawPhotoScrim = false;
            releaseBitmaps();
            setBackgroundColor(0xFF0A0B0D);
            return;
        }
        if ("warm".equals(p)) {
            drawPhotoScrim = false;
            releaseBitmaps();
            setBackgroundColor(0xFF100F0E);
            return;
        }

        if ("custom_photo".equals(p) && customPhotoFile != null && customPhotoFile.isFile()) {
            loadPhotoFile(customPhotoFile);
        } else if (p.startsWith("art_")) {
            loadPresetResource(p);
        } else if ("grad_sky".equals(p)) {
            drawPhotoScrim = false;
            releaseImageBitmap();
            renderSkyGradient(true);
        } else {
            drawPhotoScrim = false;
            releaseImageBitmap();
            renderProcedural(p, reactiveAccent);
        }
    }

    public void tickMinute() {
        if ("grad_sky".equals(currentPreset) && getVisibility() == VISIBLE) {
            renderSkyGradient(false);
        }
    }

    /** Smoothly shifts the interactive gradient when the user focuses a different app. */
    public void setReactiveColor(int targetArgb, boolean animate) {
        if (!"grad_reactive".equals(currentPreset) || getVisibility() != VISIBLE) return;
        int clean = (targetArgb == 0) ? 0xFF3A5A8C : (targetArgb | 0xFF000000);
        if (clean == reactiveAccent) return;
        stopReactiveAnim();
        if (!animate || isLowRamDevice()) {
            reactiveAccent = clean;
            renderProcedural("grad_reactive", reactiveAccent);
            return;
        }
        int from = reactiveAccent;
        reactiveAnim = ValueAnimator.ofObject(new ArgbEvaluator(), from, clean);
        reactiveAnim.setDuration(380);
        reactiveAnim.addUpdateListener(a -> {
            reactiveAccent = (int) a.getAnimatedValue();
            renderProcedural("grad_reactive", reactiveAccent);
        });
        reactiveAnim.start();
    }

    private boolean isLowRamDevice() {
        ActivityManager am = (ActivityManager) getContext().getSystemService(Context.ACTIVITY_SERVICE);
        return am != null && am.isLowRamDevice();
    }

    private void stopReactiveAnim() {
        if (reactiveAnim != null) {
            reactiveAnim.cancel();
            reactiveAnim = null;
        }
    }

    private void loadPresetResource(String presetKey) {
        int resId = 0;
        if ("art_ocean".equals(presetKey)) resId = R.drawable.preset_ocean_dusk;
        else if ("art_alpine".equals(presetKey)) resId = R.drawable.preset_alpine_mist;
        else if ("art_arch".equals(presetKey)) resId = R.drawable.preset_warm_arch;
        else if ("art_silk".equals(presetKey)) resId = R.drawable.preset_silk_obsidian;
        if (resId == 0) {
            drawPhotoScrim = false;
            renderProcedural("grad_ocean", reactiveAccent);
            return;
        }
        try {
            BitmapFactory.Options opts = new BitmapFactory.Options();
            opts.inPreferredConfig = Bitmap.Config.RGB_565;
            // On low_ram / 1 GB older TVs, halve decode resolution to 960x540 RGB_565 (~1 MB RAM!)
            if (isLowRamDevice()) opts.inSampleSize = 2;
            Bitmap decoded = BitmapFactory.decodeResource(getResources(), resId, opts);
            if (decoded != null) {
                applyImageBitmap(decoded);
                return;
            }
        } catch (Throwable ignored) {
        }
        drawPhotoScrim = false;
        renderProcedural("grad_ocean", reactiveAccent);
    }

    private void loadPhotoFile(File file) {
        try {
            BitmapFactory.Options bounds = new BitmapFactory.Options();
            bounds.inJustDecodeBounds = true;
            BitmapFactory.decodeFile(file.getAbsolutePath(), bounds);
            boolean lowRam = isLowRamDevice();
            int targetW = lowRam ? 1280 : Math.min(1920, Math.max(1280, getResources().getDisplayMetrics().widthPixels));
            int targetH = lowRam ? 720 : Math.min(1080, Math.max(720, getResources().getDisplayMetrics().heightPixels));
            int sample = 1;
            while (bounds.outWidth / (sample * 2) >= targetW && bounds.outHeight / (sample * 2) >= targetH) {
                sample *= 2;
            }
            BitmapFactory.Options opts = new BitmapFactory.Options();
            opts.inSampleSize = sample;
            opts.inPreferredConfig = Bitmap.Config.RGB_565;
            Bitmap decoded = BitmapFactory.decodeFile(file.getAbsolutePath(), opts);
            if (decoded != null) {
                applyImageBitmap(decoded);
                return;
            }
        } catch (Throwable ignored) {
        }
        drawPhotoScrim = false;
        setBackgroundColor(0xFF0A0B0D);
    }

    private void applyImageBitmap(Bitmap bmp) {
        releaseGradBitmap();
        if (imageBitmap != null && imageBitmap != bmp) imageBitmap.recycle();
        imageBitmap = bmp;
        drawPhotoScrim = true;
        drawable = new BitmapDrawable(getResources(), imageBitmap);
        drawable.setGravity(Gravity.FILL);
        setBackground(drawable);
        invalidate();
    }

    private void renderSkyGradient(boolean force) {
        Calendar now = Calendar.getInstance();
        int minute = Sky.minuteOfDay(now.get(Calendar.HOUR_OF_DAY), now.get(Calendar.MINUTE));
        if (!force && minute == lastSkyMinute && drawable != null) return;
        lastSkyMinute = minute;

        Sky.Palette sky = Sky.at(minute);
        ensureGradBitmap();
        Canvas c = new Canvas(gradBitmap);
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
        p.setShader(new LinearGradient(0, 0, 0, GRAD_H,
                new int[]{sky.top, sky.mid, sky.bottom},
                new float[]{0f, 0.55f, 1f}, Shader.TileMode.CLAMP));
        c.drawRect(0, 0, GRAD_W, GRAD_H, p);
        if (sky.sun > 0) {
            int warm = Sky.lerpColor(sky.bottom, 0xFFFFD9A0, 0.65f);
            p.setShader(new RadialGradient(sky.sunX * GRAD_W, GRAD_H * 0.80f, GRAD_W * 0.55f,
                    new int[]{(sky.sun << 24) | (warm & 0x00FFFFFF), warm & 0x00FFFFFF},
                    new float[]{0f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
        }
        bindGradDrawable();
    }

    private void renderProcedural(String key, int accent) {
        ensureGradBitmap();
        Canvas c = new Canvas(gradBitmap);
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);

        if ("slate".equals(key)) {
            p.setShader(new LinearGradient(0, 0, GRAD_W, GRAD_H,
                    new int[]{0xFF0E121A, 0xFF141B27, 0xFF090C11},
                    new float[]{0f, 0.5f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
        } else if ("grad_dusk".equals(key)) {
            p.setShader(new LinearGradient(0, 0, GRAD_W, GRAD_H,
                    new int[]{0xFF1B1A2D, 0xFF2B243E, 0xFF100F18},
                    new float[]{0f, 0.52f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(new RadialGradient(GRAD_W * 0.66f, GRAD_H * 0.28f, GRAD_W * 0.52f,
                    new int[]{0x58E29578, 0x267F5A83, 0x00100F18},
                    new float[]{0f, 0.55f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(null);
            drawMountain(c, p, 0xA613111C, 0.68f, 0.55f, 0.65f, 0.52f, 0.62f);
            drawMountain(c, p, 0xCC0B0A11, 0.80f, 0.70f, 0.78f, 0.68f, 0.77f);
        } else if ("grad_aurora".equals(key)) {
            p.setShader(new LinearGradient(0, 0, GRAD_W, GRAD_H,
                    new int[]{0xFF07131D, 0xFF0D2330, 0xFF090E18},
                    new float[]{0f, 0.5f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(new RadialGradient(GRAD_W * 0.28f, GRAD_H * 0.22f, GRAD_W * 0.55f,
                    new int[]{0x4D34D399, 0x1F38BDF8, 0x00090E18},
                    new float[]{0f, 0.55f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(new RadialGradient(GRAD_W * 0.78f, GRAD_H * 0.30f, GRAD_W * 0.48f,
                    new int[]{0x40818CF8, 0x00090E18},
                    new float[]{0f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
        } else if ("grad_reactive".equals(key)) {
            int rgb = accent & 0x00FFFFFF;
            p.setShader(new LinearGradient(0, 0, GRAD_W, GRAD_H,
                    new int[]{0xFF0B0E14, 0xFF10151F, 0xFF07090D},
                    new float[]{0f, 0.5f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(new RadialGradient(GRAD_W * 0.50f, GRAD_H * 0.85f, GRAD_W * 0.68f,
                    new int[]{0x52000000 | rgb, 0x1C000000 | rgb, 0x00000000 | rgb},
                    new float[]{0f, 0.55f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(new RadialGradient(GRAD_W * 0.22f, GRAD_H * 0.16f, GRAD_W * 0.45f,
                    new int[]{0x24000000 | rgb, 0x00000000 | rgb},
                    new float[]{0f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
        } else {
            p.setShader(new LinearGradient(0, 0, GRAD_W, GRAD_H,
                    new int[]{0xFF0B2238, 0xFF173B58, 0xFF0B1524},
                    new float[]{0f, 0.48f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(new RadialGradient(GRAD_W * 0.72f, GRAD_H * 0.22f, GRAD_W * 0.52f,
                    new int[]{0x6B4EA8DE, 0x24276086, 0x000B1524},
                    new float[]{0f, 0.60f, 1f}, Shader.TileMode.CLAMP));
            c.drawRect(0, 0, GRAD_W, GRAD_H, p);
            p.setShader(null);
            drawWave(c, p, 0x9409131F, GRAD_H * 0.71f, GRAD_H * 0.60f, GRAD_H * 0.69f, GRAD_H * 0.63f);
            drawWave(c, p, 0xB3070D16, GRAD_H * 0.81f, GRAD_H * 0.73f, GRAD_H * 0.82f, GRAD_H * 0.76f);
        }
        bindGradDrawable();
    }

    private void ensureGradBitmap() {
        if (gradBitmap == null || gradBitmap.isRecycled()) {
            gradBitmap = Bitmap.createBitmap(GRAD_W, GRAD_H, Bitmap.Config.RGB_565);
        }
    }

    private void bindGradDrawable() {
        drawable = new BitmapDrawable(getResources(), gradBitmap);
        drawable.setGravity(Gravity.FILL);
        setBackground(drawable);
        invalidate();
    }

    private void releaseImageBitmap() {
        if (imageBitmap != null) {
            imageBitmap.recycle();
            imageBitmap = null;
        }
    }

    private void releaseGradBitmap() {
        if (gradBitmap != null) {
            gradBitmap.recycle();
            gradBitmap = null;
        }
    }

    private void releaseBitmaps() {
        drawable = null;
        releaseImageBitmap();
        releaseGradBitmap();
    }

    private static void drawWave(Canvas c, Paint p, int color, float y0, float cy1, float yMid, float yEnd) {
        p.setColor(color);
        Path path = new Path();
        path.moveTo(0, y0);
        path.quadTo(GRAD_W * 0.25f, cy1, GRAD_W * 0.52f, yMid);
        path.quadTo(GRAD_W * 0.78f, yMid + 14f, GRAD_W, yEnd);
        path.lineTo(GRAD_W, GRAD_H);
        path.lineTo(0, GRAD_H);
        path.close();
        c.drawPath(path, p);
    }

    private static void drawMountain(Canvas c, Paint p, int color, float y0, float p1, float v1, float p2, float yEnd) {
        p.setColor(color);
        Path path = new Path();
        path.moveTo(0, GRAD_H * y0);
        path.lineTo(GRAD_W * 0.20f, GRAD_H * p1);
        path.lineTo(GRAD_W * 0.40f, GRAD_H * v1);
        path.lineTo(GRAD_W * 0.64f, GRAD_H * p2);
        path.lineTo(GRAD_W * 0.84f, GRAD_H * (v1 + 0.02f));
        path.lineTo(GRAD_W, GRAD_H * yEnd);
        path.lineTo(GRAD_W, GRAD_H);
        path.lineTo(0, GRAD_H);
        path.close();
        c.drawPath(path, p);
    }
}
