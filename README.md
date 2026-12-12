# PAD MONITOR · 桌面状态组件 v6.0

依据 `widget-redesign (1).html`、`icon-design (1).html`、`widget-handoff (1) (2).md` 从零重写的 Android 桌面小组件 App。包名沿用 `com.example.padmonwidget`，versionName 6.0 / versionCode 9，minSdk 26 / targetSdk 34，纯 Java + Android SDK，无第三方依赖，Gradle Kotlin DSL + AGP 8.5.2（离线缓存）。

- GitHub 仓库：https://github.com/1211g/PadMonWidget（公开；`v6.0` tag 与 Release 附 APK）
- 成品 APK：[`PadMonWidget-v6.0.apk`](PadMonWidget-v6.0.apk)（仓库根目录，release；签名用的 `padmon-release.jks` 是本地私钥，**未提交到 GitHub**，与已安装的 v5 同签名，可直接覆盖安装）
- 源码根目录：`app/src/main/java/com/example/padmonwidget/`
- 资源生成脚本：`tools/gen_res.py`（4 套主题 × 全量/紧凑布局、drawable、values 均由它生成，改设计请先改脚本再重跑）
- 实测截图：`screenshots/`（`v62_*` 为最终版，`v6_*` / `v61_*` 为早期版本记录）
- 输入设计稿 `widget-redesign (1).html`、`icon-design (1).html`、`widget-handoff (1) (2).md` 为原始工作区文件，未随本仓库分发；复现资源生成时把它们放回工作区根目录即可。

## 功能

- **尺寸自适应两级布局**：`AppWidgetManager.getAppWidgetOptions()` 读取 `OPTION_APPWIDGET_MIN_WIDTH`，宽度 < 210dp 时使用 `widget_compact_*`（2×2 紧凑版），否则使用 `widget_*`（4×2 全量 hero）。拖动改变尺寸时 `onAppWidgetOptionsChanged` 自动重绘。注意不能用 `MAX_WIDTH` 判断竖屏 2×2，它是横屏宽度。
- **4 套主题**：晨雾（默认）、石墨（深色）、暖纸、极光（玻璃）。主题 token 集中在 `Palette.java`，布局资源由 `gen_res.py` 按 token 生成。
- **数据**：内存读 `/proc/meminfo`（无需 Root）；电量/放电或充电功率/电池健康 SOH/循环次数用单次 `su -c` 读取 `/sys/class/power_supply/battery/` 下 7 个节点（`current_now`、`voltage_now`、`status`、`capacity`、`charge_full`、`charge_full_design`、`cycle_count`）。功率 = |µA| × µV / 1e12，SOH = charge_full / charge_full_design × 100。无 Root 时降级为 `–` 占位并显示「等待 Magisk 授权」。
- **电量环**：`Gauge.ring()` 用 Canvas 画 360px 的渐变扫描弧 + 底环，通过 `RemoteViews.setImageViewBitmap` 注入（RemoteViews 不支持渐变描边与自定义 View）。
- **充放电状态**：`DeviceStats.isCharging()` 判定 `status` 节点，只有 `Charging` 算充电；`Discharging` / `Not charging` / `Full` 一律按放电处理，chip 显示「放电功率 + 当前放电瓦数」，footer 显示「放电中」「未充电」「已充满」。功率值本身取 `|current_now| × voltage_now / 1e12`，放电时即为实时放电功率。
- **刷新**：`AlarmScheduler` 用 `setExactAndAllowWhileIdle` 定时，间隔可选 1 / 3 / 5 / 15 分钟（默认 3 分钟）；**点击组件任意位置立即刷新数据，且不会打开 App**（`WidgetUpdater.build()` 只给 `widget_root` 绑 `ACTION_REFRESH` 广播 PendingIntent，没有 `getActivity` 的 PendingIntent）。设置页仍可从启动器图标进入。开机、应用升级后自动重排定时。
- **设置页**：外观风格、刷新间隔、立即刷新按钮、当前状态预览。
- **逻辑回归测试**：`tools/DeviceStatsLogicTest.java`（纯 JVM，无需 Android），用 JDK 直接 javac/java 运行，覆盖 Charging / Discharging / Not charging / Full / 空值等状态与标签。

## 构建

在 PowerShell 中（工作区根为 `C:\Users\chen5\Documents\deepseek-harness\default-workspace`）：

```powershell
$ws = 'C:\Users\chen5\Documents\deepseek-harness\default-workspace'
$env:JAVA_HOME = "$ws\.toolchain\zulu17.54.21-ca-jdk17.0.13-win_x64"
$env:GRADLE_USER_HOME = (Resolve-Path "$ws\widget-app\.gradle-home").Path
& "$ws\build\gradle_home\gradle-8.7\bin\gradle.bat" -p "$ws\padmon-v6" assembleRelease --offline --no-daemon --console=plain
```

产物：`app/build/outputs/apk/release/app-release.apk`。构建时若出现 `Caught exception: Couldn't open current thread, error = 5`（file watcher）或 `Unable to initialize metrics` 是沙箱环境噪声，只要 `BUILD SUCCESSFUL` 即可。

仓库已带 Gradle Wrapper（Gradle 8.7）：联网机器用 Android Studio 打开本目录即可 Sync / Build，或在命令行执行 `gradlew.bat assembleRelease`（Linux/macOS 用 `./gradlew`）。本机离线构建请沿用上面的命令；`local.properties` 与签名 keystore 属于机器本地文件，已由 `.gitignore` 排除。

## 安装与使用

```powershell
adb install -r PadMonWidget-v6.0.apk
```

桌面长按 → 小组件 → 选择 `PAD MONITOR 2×2` 拖入并按需拉伸尺寸。列表里有 3 个同名条目（`.PadMonWidgetProvider`、`.MiniWidgetProvider`、`.LargeWidgetProvider`），共用同一份 `xml/widget_info.xml` 与同一套渲染引擎，任选其一即可。首次使用在 Magisk 中永久授予 Root，电池相关数值才会出现。建议把本 App 加入自启动与电池优化白名单，避免定时刷新被冻结。

## 实测记录（Pixel 类模拟器，Android 14，density 420）

- `adb install -r` 覆盖安装成功；`dumpsys appwidget` 显示 3 个 provider 与已加载的 widget id，无 inflation 报错。
- logcat 实测尺寸：`minW=276 maxW=634`（4×2 → full）、`minW=179 maxW=419`（2×2 → compact）。
- 4 套主题逐一在桌面切换验证，两套尺寸下文字均完整可读；早期版本点 ↻ 触发刷新后 logcat 出现 3 个 widget 的重新布局（临时 debug 日志已在最终版移除，按钮现已删除）。
- 截图：`screenshots/v62_final.png`（最终默认晨雾）、`screenshots/v62_aurora.png`（最终极光）；`screenshots/v6_dawn.png` / `screenshots/v6_graphite.png` / `screenshots/v6_paper.png` / `screenshots/v6_aurora.png` 为四主题配色对照，`screenshots/v61_full_zoom.png` / `screenshots/v61_compact_zoom.png` 为放大细节图（这几张属早期版本，仍保留细网格与刷新按钮）。
- 修复后复测：`screenshots/v61_home_final.png`（桌面）、`screenshots/v61_full_zoom.png` / `screenshots/v61_compact_zoom.png`（放大）；`uiautomator dump` 实测早期版本按钮 bounds `[579,791][747,907]`（全量，64×44dp）与 `[356,1395][503,1500]`（紧凑，56×40dp）；点按钮后 `dumpsys appwidget` 的 3 个 RemoteViews 对象全部换新，点品牌后 `topResumedActivity=com.example.padmonwidget/.MainActivity`（该行为在最终版已改为点击即刷新、不打开 App）。
- `tools/DeviceStatsLogicTest.java`：19 checks / 0 failures，含「Discharging 不得判成充电」回归用例。
- 去掉刷新按钮 / 点击即刷新 / 去掉背景格子后复测：`BUILD SUCCESSFUL in 15s` → `install -r Success`，APK 139364 B，SHA256 `A44369F1C5459CFFBA7C637872D4CF6B79D6144630883A736F49A93A2C3122E4`。点品牌 `(192,427)` 与紧凑卡片中心 `(270,1150)` 均使 `dumpsys appwidget` 的 3 个 RemoteViews 全部换新，`topResumedActivity` 始终是 `com.google.android.apps.nexuslauncher/.NexusLauncherActivity`；APK 内已无 `grid_*` / `btn_*` 资源。截图 `screenshots/v62_final.png`（默认晨雾）、`screenshots/v62_aurora.png`（极光，验证 4 主题无残留引用）。

## 已知取舍

- horizontal `LinearLayout` 必须写 `android:baselineAligned="false"`：同行含 0dp spacer 与不同字号 TextView 时，默认基线对齐会把兄弟 TextView 压到 5–8px，出现「文字只剩下半截」。生成器已对所有横向容器统一加上此属性。
- 绝不能用 `status.toLowerCase().contains("charg")` 判断充电：`Discharging` 和 `Not charging` 都含 "charg"，会把放电误判成充电中/充电功率。用 `isCharging()` 的精确匹配。
- RemoteViews 不支持真正的毛玻璃与 blur，极光主题用径向渐变 PNG 模拟；圆角、卡片描边、footer 分隔线均由 XML drawable 实现。**背景细网格已按用户要求移除**：`gen_res.py` 不再生成 `grid_*.xml` / `grid_dot_*.png` / `GRID` token，两套布局里也没有 `tv_grid` 覆盖层；电量环上四个小刻度属于 `Gauge.ring()` 的仪表设计，不是网格。
- 环上的渐变弧是静态 Bitmap，刷新时重绘，不做逐帧动画（省电，也符合 widget-handoff 的定时刷新约束）。
