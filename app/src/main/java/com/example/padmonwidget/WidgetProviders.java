package com.example.padmonwidget;

import android.content.ComponentName;
import android.content.Context;

/**
 * The v6 app exposes one real 2x2 appearance. The two extra receivers are fresh, empty
 * aliases that keep widget ids created by older installs alive: they inherit the same engine.
 */
public final class WidgetProviders {
    private WidgetProviders() {}

    public static ComponentName[] all(Context c) {
        return new ComponentName[]{
                new ComponentName(c, PadMonWidgetProvider.class),
                new ComponentName(c, MiniWidgetProvider.class),
                new ComponentName(c, LargeWidgetProvider.class)
        };
    }
}
