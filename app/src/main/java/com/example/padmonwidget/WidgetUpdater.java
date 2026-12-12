package com.example.padmonwidget;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.os.Bundle;
import android.widget.RemoteViews;

import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/** Builds one RemoteViews tree from the redesign tokens and pushes it to every live widget id. */
public final class WidgetUpdater {
    public static final String ACTION_REFRESH = "com.example.padmonwidget.V6_REFRESH";
    public static final String ACTION_TICK = "com.example.padmonwidget.V6_TICK";

    private WidgetUpdater() {}

    public static void updateAll(Context c) {
        AppWidgetManager mgr = AppWidgetManager.getInstance(c);
        DeviceStats d = DeviceStats.read();
        Palette p = Palette.of(Prefs.theme(c));
        String time = new SimpleDateFormat("HH:mm", Locale.US).format(new Date());
        Bitmap ring = Gauge.ring(360, d.capacity >= 0 ? d.capacity / 100f : 0f, p);

        for (ComponentName cn : WidgetProviders.all(c)) {
            int[] ids;
            try { ids = mgr.getAppWidgetIds(cn); } catch (Exception e) { continue; }
            for (int id : ids) {
                try {
                    Bundle opts = mgr.getAppWidgetOptions(id);
                    mgr.updateAppWidget(id, build(c, p, d, time, ring, opts));
                } catch (Exception ignored) {}
            }
        }
    }

    /** Small cells (<210dp wide) get the compact tier, larger ones the full hero layout. */
    private static int layoutFor(Palette p, Bundle opts) {
        // MIN_WIDTH is the portrait cell width; MAX_WIDTH is the (larger) landscape width.
        int minW = opts.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 0);
        int maxW = opts.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH, 0);
        int w = minW > 0 ? minW : maxW;
        return (w > 0 && w < 210) ? p.compactLayout : p.layout;
    }

    private static RemoteViews build(Context c, Palette p, DeviceStats d, String time,
                                    Bitmap ring, Bundle opts) {
        int layout = layoutFor(p, opts);
        boolean compact = layout == p.compactLayout;
        RemoteViews v = new RemoteViews(c.getPackageName(), layout);

        v.setTextViewText(R.id.tv_time, time);
        v.setTextViewText(R.id.tv_pct, d.capacity >= 0 ? String.valueOf(d.capacity) : "–");

        v.setTextViewText(R.id.tv_mem_big, d.memOk ? DeviceStats.gb(d.availKb) : "–");
        v.setTextViewText(R.id.tv_mem_unit, d.memOk ? "/ " + DeviceStats.gb(d.totalKb) + " GB" : "/ – GB");
        v.setProgressBar(R.id.pb_mem, 100, Math.round((float) (d.availFraction() * 100)), false);
        v.setTextViewText(R.id.tv_mem_pct, d.memOk ? "可用 " + Math.round(d.availFraction() * 100) + "%" : "可用 –");
        v.setTextViewText(R.id.tv_mem_used, d.memOk ? "已用 " + DeviceStats.gb(d.totalKb - d.availKb) + " GB" : "已用 –");

        v.setTextViewText(R.id.tv_power_value, Double.isNaN(d.powerW)
                ? "–" : String.format(Locale.US, "%.1f", d.powerW));
        v.setTextViewText(R.id.tv_power_label, d.powerLabel());
        v.setTextViewText(R.id.tv_health_value, Double.isNaN(d.soh)
                ? "–" : String.valueOf(Math.round(d.soh)));
        // Compact footer is narrow: keep state + time, drop the " 更新" suffix.
        v.setTextViewText(R.id.tv_status, d.stateLabel() + " · " + time + (compact ? "" : " 更新"));
        v.setImageViewBitmap(R.id.iv_ring, ring);

        // Tapping anywhere on the widget refreshes the data; it never opens the app.
        int flags = PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT;
        Intent refresh = new Intent(c, PadMonWidgetProvider.class).setAction(ACTION_REFRESH);
        PendingIntent refreshPi = PendingIntent.getBroadcast(c, 62, refresh, flags);
        v.setOnClickPendingIntent(R.id.widget_root, refreshPi);
        return v;
    }
}
