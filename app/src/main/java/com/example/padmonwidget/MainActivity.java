package com.example.padmonwidget;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.Spinner;
import android.widget.TextView;

/** Minimal configuration screen, written from scratch for v6. */
public class MainActivity extends Activity {
    private TextView status;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        status = findViewById(R.id.tv_status);

        Spinner theme = findViewById(R.id.spinner_theme);
        ArrayAdapter<String> ta = new ArrayAdapter<>(this,
                R.layout.spinner_item, Prefs.THEME_NAMES);
        ta.setDropDownViewResource(R.layout.spinner_dropdown);
        theme.setAdapter(ta);
        theme.setSelection(Prefs.theme(this));
        theme.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
            @Override public void onItemSelected(AdapterView<?> parent, View v, int pos, long id) {
                if (Prefs.theme(MainActivity.this) == pos) return;
                Prefs.setTheme(MainActivity.this, pos);
                reloadWidgets();
            }
            @Override public void onNothingSelected(AdapterView<?> parent) {}
        });

        Spinner interval = findViewById(R.id.spinner_interval);
        ArrayAdapter<String> ia = new ArrayAdapter<>(this,
                R.layout.spinner_item, Prefs.INTERVAL_NAMES);
        ia.setDropDownViewResource(R.layout.spinner_dropdown);
        interval.setAdapter(ia);
        interval.setSelection(Prefs.intervalIndex(this));
        interval.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
            @Override public void onItemSelected(AdapterView<?> parent, View v, int pos, long id) {
                if (Prefs.intervalIndex(MainActivity.this) == pos) return;
                Prefs.setIntervalIndex(MainActivity.this, pos);
                AlarmScheduler.schedule(MainActivity.this);
            }
            @Override public void onNothingSelected(AdapterView<?> parent) {}
        });

        Button refresh = findViewById(R.id.btn_refresh);
        refresh.setOnClickListener(v -> {
            sendBroadcast(new Intent(this, PadMonWidgetProvider.class)
                    .setAction(WidgetUpdater.ACTION_REFRESH));
            readStatus();
        });

        readStatus();
    }

    private void reloadWidgets() {
        WidgetUpdater.updateAll(this);
        AlarmScheduler.schedule(this);
    }

    private void readStatus() {
        status.setText("读取中…");
        new Thread(() -> {
            DeviceStats d = DeviceStats.read();
            String mem = d.memOk
                    ? DeviceStats.gb(d.availKb) + " / " + DeviceStats.gb(d.totalKb) + " GB"
                    : "– / – GB";
            String power = Double.isNaN(d.powerW) ? "– W" :
                    String.format(java.util.Locale.US, "%.1f W", d.powerW);
            String soh = Double.isNaN(d.soh) ? "–%" : Math.round(d.soh) + "%";
            String text = "内存 " + mem + "  ·  功率 " + power + "  ·  SOH " + soh
                    + "\n" + d.stateLabel();
            runOnUiThread(() -> status.setText(text));
        }).start();
    }
}
