/** Standalone JVM test of the pure-Java charge-state / label logic in DeviceStats.java. */
import com.example.padmonwidget.DeviceStats;

public class DeviceStatsLogicTest {
    private static int checks = 0;
    private static int failures = 0;

    private static void eq(String what, Object got, Object want) {
        checks++;
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + what + " -> " + got
                + (ok ? "" : " (expected " + want + ")"));
    }

    private static DeviceStats stats(String status, double powerW) {
        DeviceStats d = new DeviceStats();
        d.rootOk = true;
        d.status = status;
        d.powerW = powerW;
        return d;
    }

    public static void main(String[] args) {
        // The regression: "Discharging" contains "charg" -> must NOT be read as charging.
        DeviceStats dis = stats("Discharging", 2.3);
        eq("discharge isCharging", dis.isCharging(), false);
        eq("discharge powerLabel", dis.powerLabel(), "放电功率");
        eq("discharge stateLabel", dis.stateLabel(), "放电中");

        DeviceStats chg = stats("Charging", 7.4);
        eq("charge isCharging", chg.isCharging(), true);
        eq("charge powerLabel", chg.powerLabel(), "充电功率");
        eq("charge stateLabel", chg.stateLabel(), "充电中");

        DeviceStats fast = stats("Charging", 12.0);
        eq("fast charge stateLabel", fast.stateLabel(), "闪充中");

        DeviceStats not = stats("Not charging", 0.0);
        eq("not-charging isCharging", not.isCharging(), false);
        eq("not-charging powerLabel", not.powerLabel(), "放电功率");
        eq("not-charging stateLabel", not.stateLabel(), "未充电");

        eq("full stateLabel", stats("Full", 0.0).stateLabel(), "已充满");
        eq("unknown stateLabel", stats("Unknown", Double.NaN).stateLabel(), "Unknown");
        eq("empty stateLabel", stats("", Double.NaN).stateLabel(), "状态未知");
        eq("null status stateLabel", stats(null, Double.NaN).stateLabel(), "状态未知");
        eq("null status powerLabel", stats(null, Double.NaN).powerLabel(), "放电功率");
        eq("mixed case discharge", stats("discharging", 1.0).stateLabel(), "放电中");
        eq("whitespace status", stats("  Discharging  ", 1.0).stateLabel(), "放电中");

        DeviceStats none = new DeviceStats();
        eq("no-root stateLabel", none.stateLabel(), "等待 Magisk 授权");
        eq("gb formatting", DeviceStats.gb(Math.round(3.8 * 1048576)), "3.8");

        System.out.println("\n" + checks + " checks, " + failures + " failures");
        if (failures > 0) System.exit(1);
    }
}
