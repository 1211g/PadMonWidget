package com.example.padmonwidget;

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.InputStreamReader;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.TimeUnit;

/**
 * Reads the device state exactly as described in widget-handoff.md:
 *  - /proc/meminfo with normal permissions
 *  - one single `su -c` invocation for all seven battery sysfs nodes
 * Only numbers/strings are parsed; the shell output is never executed.
 */
public final class DeviceStats {
    private static final String BATT = "/sys/class/power_supply/battery/";
    private static final String SU_CMD =
            "for n in current_now voltage_now status capacity charge_full charge_full_design cycle_count; do " +
            "printf '%s=%s\\n' \"$n\" \"$(cat " + BATT + "$n 2>/dev/null)\"; done";

    public boolean memOk;
    public long totalKb;
    public long availKb;

    public boolean rootOk;
    public int capacity = -1;
    public int cycles = -1;
    public double powerW = Double.NaN;      // |µA| * µV / 1e12
    public double soh = Double.NaN;         // charge_full / charge_full_design * 100
    public String status = "";              // Charging / Discharging / ...

    public static DeviceStats read() {
        DeviceStats d = new DeviceStats();
        d.readMemory();
        d.readBattery();
        return d;
    }

    private void readMemory() {
        BufferedReader r = null;
        try {
            r = new BufferedReader(new FileReader("/proc/meminfo"));
            String line;
            while ((line = r.readLine()) != null) {
                if (line.startsWith("MemTotal:")) totalKb = kb(line);
                else if (line.startsWith("MemAvailable:")) availKb = kb(line);
            }
            memOk = totalKb > 0 && availKb >= 0 && availKb <= totalKb;
        } catch (Exception ignored) {
            memOk = false;
        } finally {
            close(r);
        }
    }

    private static long kb(String line) {
        String[] p = line.trim().split("\\s+");
        if (p.length < 2) return -1;
        try { return Long.parseLong(p[1]); } catch (NumberFormatException e) { return -1; }
    }

    private void readBattery() {
        Process p = null;
        BufferedReader r = null;
        try {
            p = Runtime.getRuntime().exec(new String[]{"su", "-c", SU_CMD});
            r = new BufferedReader(new InputStreamReader(p.getInputStream()));
            Map<String, String> v = new HashMap<>();
            String line;
            while ((line = r.readLine()) != null) {
                int i = line.indexOf('=');
                if (i > 0) v.put(line.substring(0, i), line.substring(i + 1).trim());
            }
            p.waitFor(4, TimeUnit.SECONDS);
            if (v.isEmpty()) return;
            rootOk = true;
            double ua = num(v.get("current_now"));
            double uv = num(v.get("voltage_now"));
            double full = num(v.get("charge_full"));
            double design = num(v.get("charge_full_design"));
            double cap = num(v.get("capacity"));
            double cyc = num(v.get("cycle_count"));
            status = v.containsKey("status") ? v.get("status") : "";
            if (!Double.isNaN(ua) && !Double.isNaN(uv)) powerW = Math.abs(ua) * uv / 1e12;
            if (!Double.isNaN(full) && !Double.isNaN(design) && design > 0) soh = full / design * 100.0;
            if (!Double.isNaN(cap) && cap >= 0 && cap <= 100) capacity = (int) Math.round(cap);
            if (!Double.isNaN(cyc)) cycles = (int) Math.round(cyc);
        } catch (Exception ignored) {
            rootOk = false;
        } finally {
            close(r);
            if (p != null) p.destroy();
        }
    }

    private static double num(String s) {
        if (s == null) return Double.NaN;
        try { return Double.parseDouble(s.trim()); } catch (NumberFormatException e) { return Double.NaN; }
    }

    private static void close(BufferedReader r) {
        if (r != null) try { r.close(); } catch (Exception ignored) {}
    }

    /** KB -> GB with one decimal, matching the design's "3.8 / 11.2 GB". */
    public static String gb(long kb) {
        return String.format(Locale.US, "%.1f", kb / 1048576.0);
    }

    public double availFraction() {
        return memOk ? (double) availKb / (double) totalKb : 0;
    }

    /** "Discharging" and "Not charging" both contain "charging": never use contains("charg"). */
    public boolean isCharging() {
        String s = status == null ? "" : status.trim().toLowerCase(Locale.US);
        return s.equals("charging") || s.startsWith("charging ");
    }

    /** Chip label follows the real charge state: show discharge power when unplugged. */
    public String powerLabel() {
        return isCharging() ? "充电功率" : "放电功率";
    }

    public String stateLabel() {
        if (!rootOk) return "等待 Magisk 授权";
        String s = status == null ? "" : status.trim().toLowerCase(Locale.US);
        if (s.contains("discharg")) return "放电中";
        if (isCharging()) return powerW >= 10 ? "闪充中" : "充电中";
        if (s.contains("not charging")) return "未充电";
        if (s.contains("full")) return "已充满";
        return s.isEmpty() ? "状态未知" : status;
    }
}
