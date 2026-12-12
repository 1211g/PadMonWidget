package com.example.padmonwidget;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.os.SystemClock;

/** Exact-but-idle-tolerant tick, as required by widget-handoff.md section 4. */
public final class AlarmScheduler {
    private static final int REQ = 61;

    private AlarmScheduler() {}

    private static PendingIntent pi(Context c) {
        Intent i = new Intent(c, PadMonWidgetProvider.class).setAction(WidgetUpdater.ACTION_TICK);
        int flags = PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT;
        return PendingIntent.getBroadcast(c, REQ, i, flags);
    }

    public static void schedule(Context c) {
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;
        long delay = (long) Prefs.INTERVAL_MINUTES[Prefs.intervalIndex(c)] * 60_000L;
        long at = SystemClock.elapsedRealtime() + delay;
        try {
            am.setExactAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, at, pi(c));
        } catch (SecurityException e) {
            am.setAndAllowWhileIdle(AlarmManager.ELAPSED_REALTIME_WAKEUP, at, pi(c));
        }
    }

    public static void cancel(Context c) {
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (am != null) am.cancel(pi(c));
    }
}
