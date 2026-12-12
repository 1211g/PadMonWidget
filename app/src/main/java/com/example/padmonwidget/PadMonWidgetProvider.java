package com.example.padmonwidget;

import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;

/** The single v6 engine. All three receivers share it; no code from v4/v5 is reused. */
public class PadMonWidgetProvider extends AppWidgetProvider {

    @Override
    public void onReceive(Context c, Intent intent) {
        String a = intent == null ? "" : intent.getAction();
        if (a == null) a = "";
        if (WidgetUpdater.ACTION_REFRESH.equals(a)
                || WidgetUpdater.ACTION_TICK.equals(a)
                || Intent.ACTION_BOOT_COMPLETED.equals(a)
                || Intent.ACTION_MY_PACKAGE_REPLACED.equals(a)) {
            WidgetUpdater.updateAll(c);
            AlarmScheduler.schedule(c);
            return;
        }
        super.onReceive(c, intent);
    }

    @Override
    public void onUpdate(Context c, android.appwidget.AppWidgetManager mgr, int[] ids) {
        WidgetUpdater.updateAll(c);
        AlarmScheduler.schedule(c);
    }

    @Override
    public void onAppWidgetOptionsChanged(Context c, android.appwidget.AppWidgetManager mgr,
                                          int id, Bundle options) {
        WidgetUpdater.updateAll(c);
    }

    @Override
    public void onEnabled(Context c) {
        AlarmScheduler.schedule(c);
    }

    @Override
    public void onDisabled(Context c) {
        AlarmScheduler.cancel(c);
    }
}
