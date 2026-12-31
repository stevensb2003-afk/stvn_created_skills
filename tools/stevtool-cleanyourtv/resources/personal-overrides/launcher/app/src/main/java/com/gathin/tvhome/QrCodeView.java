package com.gathin.tvhome;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.RectF;
import android.view.View;

/** Renders a pure-Java {@link QrMatrix} crisply on a rounded white quiet zone. */
final class QrCodeView extends View {

    private final QrMatrix matrix;
    private final Paint whitePaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint darkPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF bounds = new RectF();

    QrCodeView(Context context, QrMatrix matrix) {
        super(context);
        this.matrix = matrix;
        whitePaint.setColor(0xFFFFFFFF);
        darkPaint.setColor(0xFF0B1019);
    }

    @Override
    protected void onDraw(Canvas canvas) {
        int w = getWidth();
        int h = getHeight();
        int side = Math.min(w, h);
        if (side <= 0 || matrix == null) return;
        float left = (w - side) / 2f;
        float top = (h - side) / 2f;
        float radius = side * 0.08f;
        bounds.set(left, top, left + side, top + side);
        canvas.drawRoundRect(bounds, radius, radius, whitePaint);

        int quiet = 3;
        int cells = matrix.size + quiet * 2;
        float cell = side / (float) cells;
        for (int y = 0; y < matrix.size; y++) {
            for (int x = 0; x < matrix.size; x++) {
                if (!matrix.get(x, y)) continue;
                float rx = left + (x + quiet) * cell;
                float ry = top + (y + quiet) * cell;
                canvas.drawRect(rx, ry, rx + cell + 0.4f, ry + cell + 0.4f, darkPaint);
            }
        }
    }
}
