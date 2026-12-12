package com.example.padmonwidget;

/** Design tokens from widget-redesign.html, one entry per appearance. */
public final class Palette {
    public final int layout;
    public final int compactLayout;
    public final int accent;
    public final int accent2;
    public final int track;
    public final int ink;
    public final int ink2;
    public final int ink3;

    private Palette(int layout, int compactLayout, String accent, String accent2, String track,
                    String ink, String ink2, String ink3) {
        this.layout = layout;
        this.compactLayout = compactLayout;
        this.accent = android.graphics.Color.parseColor(accent);
        this.accent2 = android.graphics.Color.parseColor(accent2);
        this.track = android.graphics.Color.parseColor(track);
        this.ink = android.graphics.Color.parseColor(ink);
        this.ink2 = android.graphics.Color.parseColor(ink2);
        this.ink3 = android.graphics.Color.parseColor(ink3);
    }

    public static Palette of(int theme) {
        switch (theme) {
            case Prefs.GRAPHITE: // .t-graphite
                return new Palette(R.layout.widget_graphite, R.layout.widget_compact_graphite,
                        "#66DDA8", "#57B6E8", "#1AFFFFFF",
                        "#EEF2F8", "#B3BDCC", "#78849A");
            case Prefs.PAPER: // .t-paper
                return new Palette(R.layout.widget_paper, R.layout.widget_compact_paper,
                        "#D2763C", "#C1993F", "#1A433423",
                        "#433423", "#7B6448", "#AC9675");
            case Prefs.AURORA: // .t-aurora
                return new Palette(R.layout.widget_aurora, R.layout.widget_compact_aurora,
                        "#3D9BD6", "#9675CF", "#1A263044",
                        "#263044", "#57657C", "#8796AC");
            case Prefs.DAWN: // default
            default:
                return new Palette(R.layout.widget_dawn, R.layout.widget_compact_dawn,
                        "#1FAE86", "#3A86D4", "#17202B3A",
                        "#202B3A", "#5A687C", "#93A0B2");
        }
    }
}
