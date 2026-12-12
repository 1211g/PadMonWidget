package com.example.padmonwidget;

import android.content.Context;
import android.content.SharedPreferences;

/** Fresh v6 preferences. Deliberately a NEW file name so no v4/v5 theme or interval leaks in. */
public final class Prefs {
    public static final String FILE = "padmon_v6";
    private static final String KEY_THEME = "theme";
    private static final String KEY_INTERVAL = "interval";

    public static final int DAWN = 0;
    public static final int GRAPHITE = 1;
    public static final int PAPER = 2;
    public static final int AURORA = 3;

    public static final String[] THEME_NAMES = {"晨雾（默认）", "石墨（深色）", "暖纸", "极光（玻璃）"};
    public static final int[] INTERVAL_MINUTES = {1, 3, 5, 15};
    public static final String[] INTERVAL_NAMES = {"1 分钟", "3 分钟", "5 分钟", "15 分钟"};

    private Prefs() {}

    private static SharedPreferences sp(Context c) {
        return c.getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }

    public static int theme(Context c) {
        int t = sp(c).getInt(KEY_THEME, DAWN);
        return (t < 0 || t >= THEME_NAMES.length) ? DAWN : t;
    }

    public static void setTheme(Context c, int t) {
        sp(c).edit().putInt(KEY_THEME, t).apply();
    }

    public static int intervalIndex(Context c) {
        int i = sp(c).getInt(KEY_INTERVAL, 1);
        return (i < 0 || i >= INTERVAL_MINUTES.length) ? 1 : i;
    }

    public static void setIntervalIndex(Context c, int i) {
        sp(c).edit().putInt(KEY_INTERVAL, i).apply();
    }
}
