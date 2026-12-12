package com.example.padmonwidget;

import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Shader;

/** Draws the design's ring gauge (track + gradient arc + four ticks) into a Bitmap for RemoteViews. */
public final class Gauge {
    private Gauge() {}

    public static Bitmap ring(int size, float fraction, Palette p) {
        int s = Math.max(64, size);
        Bitmap b = Bitmap.createBitmap(s, s, Bitmap.Config.ARGB_8888);
        Canvas c = new Canvas(b);
        float f = Math.max(0f, Math.min(1f, fraction));
        float stroke = s * 0.065f;
        float pad = stroke / 2f + s * 0.045f;
        RectF box = new RectF(pad, pad, s - pad, s - pad);

        Paint track = new Paint(Paint.ANTI_ALIAS_FLAG);
        track.setStyle(Paint.Style.STROKE);
        track.setStrokeWidth(stroke);
        track.setColor(p.track);
        c.drawArc(box, 0f, 360f, false, track);

        if (f > 0.001f) {
            Paint arc = new Paint(Paint.ANTI_ALIAS_FLAG);
            arc.setStyle(Paint.Style.STROKE);
            arc.setStrokeWidth(stroke);
            arc.setStrokeCap(Paint.Cap.ROUND);
            arc.setShader(new LinearGradient(0, 0, s, s, p.accent, p.accent2, Shader.TileMode.CLAMP));
            c.drawArc(box, -90f, 360f * f, false, arc);
        }

        Paint tick = new Paint(Paint.ANTI_ALIAS_FLAG);
        tick.setColor(p.ink3);
        tick.setStrokeWidth(Math.max(1f, s * 0.007f));
        float in = pad - stroke * 0.9f;
        float out = in - s * 0.028f;
        float mid = s / 2f;
        c.drawLine(mid, in, mid, out, tick);
        c.drawLine(mid, s - in, mid, s - out, tick);
        c.drawLine(in, mid, out, mid, tick);
        c.drawLine(s - in, mid, s - out, mid, tick);
        return b;
    }
}
