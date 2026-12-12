# -*- coding: utf-8 -*-
"""Generate the v6 widget resources directly from the design tokens in widget-redesign (1).html.

Everything here is written fresh: no drawable, layout or color is copied from the v4/v5 app.
Run with the bundled Python: python padmon-v6/tools/gen_res.py
"""
import os
from string import Template
from PIL import Image
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "app", "src", "main", "res")
LAYOUT = os.path.join(RES, "layout")
DRAW = os.path.join(RES, "drawable")
NODPI = os.path.join(RES, "drawable-nodpi")
XML = os.path.join(RES, "xml")
VALUES = os.path.join(RES, "values")
MIPMAP = os.path.join(RES, "mipmap-anydpi-v26")
MAIN = os.path.join(ROOT, "app", "src", "main")
for d in (LAYOUT, DRAW, NODPI, XML, VALUES, MIPMAP):
    os.makedirs(d, exist_ok=True)


def put(folder, name, text):
    with open(os.path.join(folder, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text.strip() + "\n")


# –– tokens lifted from the design CSS (.widget / .t-graphite / .t-paper / .t-aurora) ––
THEMES = {
    "dawn": dict(
        BG1="#FFFBFCFE", BG2="#FFEEF2F7", SURFACE="#B8FFFFFF",
        INK="#FF202B3A", INK2="#FF5A687C", INK3="#FF93A0B2",
        ACCENT="#FF1FAE86", ACCENT2="#FF3A86D4",
        TRACK="#17202B3A", LINE="#1A202B3A", STROKE="#40FFFFFF",
        BADGE="#661FAE86", TICK="#8093A0B2", POOLS=False),
    "graphite": dict(
        BG1="#FF232A35", BG2="#FF141A24", SURFACE="#0CFFFFFF",
        INK="#FFEEF2F8", INK2="#FFB3BDCC", INK3="#FF78849A",
        ACCENT="#FF66DDA8", ACCENT2="#FF57B6E8",
        TRACK="#1AFFFFFF", LINE="#17FFFFFF", STROKE="#0DFFFFFF",
        BADGE="#6666DDA8", TICK="#8078849A", POOLS=False),
    "paper": dict(
        BG1="#FFFBF2E2", BG2="#FFF2E4CC", SURFACE="#99FFFCF4",
        INK="#FF433423", INK2="#FF7B6448", INK3="#FFAC9675",
        ACCENT="#FFD2763C", ACCENT2="#FFC1993F",
        TRACK="#1A433423", LINE="#296E5534", STROKE="#40FFFFFF",
        BADGE="#66D2763C", TICK="#80AC9675", POOLS=False),
    "aurora": dict(
        BG1="#D2E2F0FA", BG2="#C7F0E2F6", SURFACE="#80FFFFFF",
        INK="#FF263044", INK2="#FF57657C", INK3="#FF8796AC",
        ACCENT="#FF3D9BD6", ACCENT2="#FF9675CF",
        TRACK="#1A263044", LINE="#99FFFFFF", STROKE="#B3FFFFFF",
        BADGE="#663D9BD6", TICK="#808796AC", POOLS=True),
}

# –––––––––––––––––––––––––––––––– layouts ––
LAYOUT_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_$T"
    android:padding="11dp">

    <TextView
        android:layout_width="10dp"
        android:layout_height="10dp"
        android:layout_gravity="top|left"
        android:layout_marginLeft="9dp"
        android:layout_marginTop="9dp"
        android:background="@drawable/tick_$T"
        android:text="" />

    <TextView
        android:layout_width="10dp"
        android:layout_height="10dp"
        android:layout_gravity="bottom|right"
        android:layout_marginRight="9dp"
        android:layout_marginBottom="9dp"
        android:background="@drawable/tick2_$T"
        android:text="" />

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <!-- Header: brand / time -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:baselineAligned="false"
            android:gravity="center_vertical">

            <TextView
                android:layout_width="5dp"
                android:layout_height="5dp"
                android:background="@drawable/dot_$T"
                android:text="" />

            <TextView
                android:id="@+id/tv_title"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginLeft="6dp"
                android:text="PAD MONITOR"
                android:textColor="$INK"
                android:textSize="8sp"
                android:textStyle="bold"
                android:letterSpacing="0.14"
                android:singleLine="true" />

            <TextView
                android:id="@+id/tv_ver"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginLeft="5dp"
                android:background="@drawable/badge_$T"
                android:paddingLeft="3dp"
                android:paddingRight="3dp"
                android:text="v6.0"
                android:textColor="$ACCENT"
                android:textSize="6sp"
                android:textStyle="bold" />

            <TextView
                android:layout_width="0dp"
                android:layout_height="0dp"
                android:layout_weight="1"
                android:text="" />

            <TextView
                android:id="@+id/tv_time"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginRight="2dp"
                android:text="–:–"
                android:textColor="$INK2"
                android:textSize="8sp"
                android:textStyle="bold"
                android:singleLine="true" />
        </LinearLayout>

        <!-- Body: ring gauge + three-tier metrics -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:layout_marginTop="6dp"
            android:orientation="horizontal"
            android:baselineAligned="false"
            android:gravity="center_vertical">

            <FrameLayout
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1">

                <ImageView
                    android:id="@+id/iv_ring"
                    android:layout_width="match_parent"
                    android:layout_height="match_parent"
                    android:scaleType="fitCenter" />

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="match_parent"
                    android:orientation="vertical"
                    android:gravity="center">

                    <LinearLayout
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:orientation="horizontal"
            android:baselineAligned="false"
                        android:gravity="bottom">
                        <TextView
                            android:id="@+id/tv_pct"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="–"
                            android:textColor="$INK"
                            android:textSize="24sp"
                            android:textStyle="bold"
                            android:singleLine="true" />
                        <TextView
                            android:id="@+id/tv_pct_unit"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:paddingBottom="2dp"
                            android:text="%"
                            android:textColor="$INK2"
                            android:textSize="10sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="1dp"
                        android:text="电量"
                        android:textColor="$INK3"
                        android:textSize="7sp"
                        android:letterSpacing="0.12" />
                </LinearLayout>
            </FrameLayout>

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1.45"
                android:layout_marginLeft="6dp"
                android:orientation="vertical"
                android:gravity="center_vertical">

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:background="@drawable/card_$T"
                    android:orientation="vertical"
                    android:paddingLeft="8dp"
                    android:paddingRight="8dp"
                    android:paddingTop="7dp"
                    android:paddingBottom="7dp">

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:orientation="horizontal"
            android:baselineAligned="false"
                        android:gravity="center_vertical">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="可用内存"
                            android:textColor="$INK2"
                            android:textSize="7.5sp" />
                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="0dp"
                            android:layout_weight="1"
                            android:text="" />
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:background="@drawable/badge_$T"
                            android:paddingLeft="4dp"
                            android:paddingRight="4dp"
                            android:paddingTop="1dp"
                            android:paddingBottom="1dp"
                            android:text="RAM"
                            android:textColor="$ACCENT"
                            android:textSize="6sp"
                            android:textStyle="bold" />
                    </LinearLayout>

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="2dp"
                        android:orientation="horizontal"
            android:baselineAligned="false"
                        android:gravity="bottom">
                        <TextView
                            android:id="@+id/tv_mem_big"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="–"
                            android:textColor="$INK"
                            android:textSize="16sp"
                            android:textStyle="bold"
                            android:singleLine="true" />
                        <TextView
                            android:id="@+id/tv_mem_unit"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginLeft="2dp"
                            android:paddingBottom="2dp"
                            android:text="/ – GB"
                            android:textColor="$INK3"
                            android:textSize="8sp"
                            android:singleLine="true" />
                    </LinearLayout>

                    <ProgressBar
                        android:id="@+id/pb_mem"
                        style="?android:attr/progressBarStyleHorizontal"
                        android:layout_width="match_parent"
                        android:layout_height="3dp"
                        android:layout_marginTop="4dp"
                        android:max="100"
                        android:progress="0"
                        android:progressDrawable="@drawable/bar_$T" />

                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="3dp"
                        android:orientation="horizontal" android:baselineAligned="false">
                        <TextView
                            android:id="@+id/tv_mem_pct"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="可用 –"
                            android:textColor="$INK3"
                            android:textSize="6.5sp"
                            android:singleLine="true" />
                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="0dp"
                            android:layout_weight="1"
                            android:text="" />
                        <TextView
                            android:id="@+id/tv_mem_used"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="已用 –"
                            android:textColor="$INK3"
                            android:textSize="6.5sp"
                            android:singleLine="true" />
                    </LinearLayout>
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="5dp"
                    android:orientation="horizontal" android:baselineAligned="false">

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:background="@drawable/chip_$T"
                        android:orientation="vertical"
                        android:paddingLeft="7dp"
                        android:paddingRight="7dp"
                        android:paddingTop="6dp"
                        android:paddingBottom="6dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="wrap_content"
                            android:orientation="horizontal"
            android:baselineAligned="false"
                            android:gravity="bottom">
                            <TextView
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="⚡"
                                android:textColor="$ACCENT"
                                android:textSize="10sp" />
                            <TextView
                                android:id="@+id/tv_power_value"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:layout_marginLeft="3dp"
                                android:text="–"
                                android:textColor="$INK"
                                android:textSize="12sp"
                                android:textStyle="bold"
                                android:singleLine="true" />
                            <TextView
                                android:id="@+id/tv_power_unit"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:paddingBottom="1dp"
                                android:text="W"
                                android:textColor="$INK2"
                                android:textSize="7sp" />
                        </LinearLayout>
                        <TextView
                            android:id="@+id/tv_power_label"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="2dp"
                            android:text="放电功率"
                            android:textColor="$INK3"
                            android:textSize="6.5sp"
                            android:singleLine="true" />
                    </LinearLayout>

                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:layout_marginLeft="4dp"
                        android:background="@drawable/chip_$T"
                        android:orientation="vertical"
                        android:paddingLeft="7dp"
                        android:paddingRight="7dp"
                        android:paddingTop="6dp"
                        android:paddingBottom="6dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="wrap_content"
                            android:orientation="horizontal"
            android:baselineAligned="false"
                            android:gravity="bottom">
                            <TextView
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="♡"
                                android:textColor="$ACCENT2"
                                android:textSize="10sp" />
                            <TextView
                                android:id="@+id/tv_health_value"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:layout_marginLeft="3dp"
                                android:text="–"
                                android:textColor="$INK"
                                android:textSize="12sp"
                                android:textStyle="bold"
                                android:singleLine="true" />
                            <TextView
                                android:id="@+id/tv_health_unit"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:paddingBottom="1dp"
                                android:text="%"
                                android:textColor="$INK2"
                                android:textSize="7sp" />
                        </LinearLayout>
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="2dp"
                            android:text="电池健康 SOH"
                            android:textColor="$INK3"
                            android:textSize="6.5sp"
                            android:singleLine="true" />
                    </LinearLayout>
                </LinearLayout>
            </LinearLayout>
        </LinearLayout>

        <!-- Footer: state / update time / wordmark -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="4dp"
            android:background="@drawable/foot_$T"
            android:orientation="horizontal"
            android:baselineAligned="false"
            android:gravity="center_vertical"
            android:paddingTop="5dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="●"
                android:textColor="$ACCENT"
                android:textSize="6sp" />
            <TextView
                android:id="@+id/tv_status"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginLeft="4dp"
                android:text="等待 Magisk 授权"
                android:textColor="$INK2"
                android:textSize="7sp"
                android:singleLine="true"
                android:ellipsize="end" />
            <TextView
                android:id="@+id/tv_wordmark"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginLeft="6dp"
                android:text="PAD · MONITOR"
                android:textColor="$INK3"
                android:textSize="6sp"
                android:letterSpacing="0.16"
                android:singleLine="true" />
        </LinearLayout>
    </LinearLayout>
</FrameLayout>''')

# Compact variant for a true 2x2 cell (~110-200dp): same design language, fewer tiers.
COMPACT_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_$T"
    android:padding="7dp">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:baselineAligned="false"
            android:gravity="center_vertical">
            <TextView
                android:layout_width="4dp"
                android:layout_height="4dp"
                android:background="@drawable/dot_$T"
                android:text="" />
            <TextView
                android:id="@+id/tv_title"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginLeft="4dp"
                android:text="PAD MONITOR"
                android:textColor="$INK"
                android:textSize="7.5sp"
                android:textStyle="bold"
                android:letterSpacing="0.1"
                android:singleLine="true" />
            <TextView
                android:layout_width="0dp"
                android:layout_height="0dp"
                android:layout_weight="1"
                android:text="" />
            <TextView
                android:id="@+id/tv_time"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginRight="2dp"
                android:text="–:–"
                android:textColor="$INK2"
                android:textSize="7.5sp"
                android:textStyle="bold"
                android:singleLine="true" />
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="0dp"
            android:layout_weight="1"
            android:layout_marginTop="3dp"
            android:orientation="horizontal"
            android:baselineAligned="false"
            android:gravity="center_vertical">

            <FrameLayout
                android:layout_width="0dp"
                android:layout_height="match_parent"
                android:layout_weight="1">
                <ImageView
                    android:id="@+id/iv_ring"
                    android:layout_width="match_parent"
                    android:layout_height="match_parent"
                    android:scaleType="fitCenter" />
                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="match_parent"
                    android:orientation="vertical"
                    android:gravity="center">
                    <LinearLayout
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:orientation="horizontal"
            android:baselineAligned="false"
                        android:gravity="bottom">
                        <TextView
                            android:id="@+id/tv_pct"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="–"
                            android:textColor="$INK"
                            android:textSize="18sp"
                            android:textStyle="bold"
                            android:singleLine="true" />
                        <TextView
                            android:id="@+id/tv_pct_unit"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:paddingBottom="1dp"
                            android:text="%"
                            android:textColor="$INK2"
                            android:textSize="8sp" />
                    </LinearLayout>
                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="电量"
                        android:textColor="$INK3"
                        android:textSize="7sp" />
                </LinearLayout>
            </FrameLayout>

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1.3"
                android:layout_gravity="center_vertical"
                android:layout_marginLeft="3dp"
                android:orientation="vertical"
                android:gravity="center_vertical">

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:background="@drawable/card_$T"
                    android:orientation="vertical"
                    android:paddingLeft="5dp"
                    android:paddingRight="5dp"
                    android:paddingTop="4dp"
                    android:paddingBottom="4dp">
                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:orientation="horizontal" android:baselineAligned="false">
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="可用内存"
                            android:textColor="$INK2"
                            android:textSize="7sp" />
                        <TextView
                            android:layout_width="0dp"
                            android:layout_height="0dp"
                            android:layout_weight="1"
                            android:text="" />
                        <TextView
                            android:id="@+id/tv_mem_pct"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="可用 –"
                            android:textColor="$INK3"
                            android:textSize="7sp"
                            android:singleLine="true" />
                    </LinearLayout>
                    <LinearLayout
                        android:layout_width="match_parent"
                        android:layout_height="wrap_content"
                        android:orientation="horizontal"
            android:baselineAligned="false"
                        android:gravity="bottom">
                        <TextView
                            android:id="@+id/tv_mem_big"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="–"
                            android:textColor="$INK"
                            android:textSize="13sp"
                            android:textStyle="bold"
                            android:singleLine="true" />
                        <TextView
                            android:id="@+id/tv_mem_unit"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginLeft="1dp"
                            android:paddingBottom="1dp"
                            android:text="/ – GB"
                            android:textColor="$INK3"
                            android:textSize="7.5sp"
                            android:singleLine="true" />
                    </LinearLayout>
                    <ProgressBar
                        android:id="@+id/pb_mem"
                        style="?android:attr/progressBarStyleHorizontal"
                        android:layout_width="match_parent"
                        android:layout_height="3dp"
                        android:layout_marginTop="3dp"
                        android:max="100"
                        android:progress="0"
                        android:progressDrawable="@drawable/bar_$T" />
                    <TextView
                        android:id="@+id/tv_mem_used"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="2dp"
                        android:text="已用 –"
                        android:textColor="$INK3"
                        android:textSize="7sp"
                        android:singleLine="true" />
                </LinearLayout>

                <LinearLayout
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="3dp"
                    android:orientation="horizontal" android:baselineAligned="false">
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:background="@drawable/chip_$T"
                        android:orientation="vertical"
                        android:paddingLeft="4dp"
                        android:paddingRight="4dp"
                        android:paddingTop="3dp"
                        android:paddingBottom="3dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="wrap_content"
                            android:orientation="horizontal"
            android:baselineAligned="false"
                            android:gravity="bottom">
                            <TextView
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="⚡"
                                android:textColor="$ACCENT"
                                android:textSize="7.5sp" />
                            <TextView
                                android:id="@+id/tv_power_value"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="–"
                                android:textColor="$INK"
                                android:textSize="10sp"
                                android:textStyle="bold"
                                android:singleLine="true" />
                            <TextView
                                android:id="@+id/tv_power_unit"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="W"
                                android:textColor="$INK2"
                                android:textSize="7sp" />
                        </LinearLayout>
                        <TextView
                            android:id="@+id/tv_power_label"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="放电功率"
                            android:textColor="$INK3"
                            android:textSize="7sp"
                            android:singleLine="true" />
                    </LinearLayout>
                    <LinearLayout
                        android:layout_width="0dp"
                        android:layout_height="wrap_content"
                        android:layout_weight="1"
                        android:layout_marginLeft="3dp"
                        android:background="@drawable/chip_$T"
                        android:orientation="vertical"
                        android:paddingLeft="4dp"
                        android:paddingRight="4dp"
                        android:paddingTop="3dp"
                        android:paddingBottom="3dp">
                        <LinearLayout
                            android:layout_width="match_parent"
                            android:layout_height="wrap_content"
                            android:orientation="horizontal"
            android:baselineAligned="false"
                            android:gravity="bottom">
                            <TextView
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="♡"
                                android:textColor="$ACCENT2"
                                android:textSize="7.5sp" />
                            <TextView
                                android:id="@+id/tv_health_value"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="–"
                                android:textColor="$INK"
                                android:textSize="10sp"
                                android:textStyle="bold"
                                android:singleLine="true" />
                            <TextView
                                android:id="@+id/tv_health_unit"
                                android:layout_width="wrap_content"
                                android:layout_height="wrap_content"
                                android:text="%"
                                android:textColor="$INK2"
                                android:textSize="7sp" />
                        </LinearLayout>
                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="健康 SOH"
                            android:textColor="$INK3"
                            android:textSize="7sp"
                            android:singleLine="true" />
                    </LinearLayout>
                </LinearLayout>
            </LinearLayout>
        </LinearLayout>

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:background="@drawable/foot_$T"
            android:orientation="horizontal"
            android:baselineAligned="false"
            android:gravity="center_vertical"
            android:paddingTop="3dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="●"
                android:textColor="$ACCENT"
                android:textSize="6sp" />
            <TextView
                android:id="@+id/tv_status"
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:layout_marginLeft="3dp"
                android:text="等待授权"
                android:textColor="$INK2"
                android:textSize="7.5sp"
                android:singleLine="true"
                android:ellipsize="end" />
            <TextView
                android:id="@+id/tv_wordmark"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginLeft="4dp"
                android:text="PAD"
                android:textColor="$INK3"
                android:textSize="6sp"
                android:letterSpacing="0.16"
                android:singleLine="true" />
        </LinearLayout>
    </LinearLayout>
</FrameLayout>''')

for key, tok in THEMES.items():
    put(LAYOUT, "widget_%s.xml" % key, LAYOUT_TMPL.substitute(T=key, **tok))
    put(LAYOUT, "widget_compact_%s.xml" % key, COMPACT_TMPL.substitute(T=key, **tok))

# –––––––––––––––––––––––––––––––- drawables ––
BG_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <corners android:radius="18dp" />
            <gradient android:startColor="$BG1" android:endColor="$BG2" android:angle="315" />
            <stroke android:width="1dp" android:color="$STROKE" />
        </shape>
    </item>
    $POOL
</layer-list>''')

CARD_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="10dp" />
    <solid android:color="$SURFACE" />
    <stroke android:width="1dp" android:color="$LINE" />
</shape>''')

CHIP_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="9dp" />
    <solid android:color="$SURFACE" />
    <stroke android:width="1dp" android:color="$LINE" />
</shape>''')

BADGE_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="3dp" />
    <solid android:color="#00000000" />
    <stroke android:width="1dp" android:color="$BADGE" />
</shape>''')

DOT_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="$ACCENT" />
</shape>''')

BAR_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background">
        <shape android:shape="rectangle">
            <corners android:radius="3dp" />
            <solid android:color="$TRACK" />
        </shape>
    </item>
    <item android:id="@android:id/progress">
        <clip>
            <shape android:shape="rectangle">
                <corners android:radius="3dp" />
                <gradient android:startColor="$ACCENT" android:endColor="$ACCENT2" android:angle="0" />
            </shape>
        </clip>
    </item>
</layer-list>''')

TICK_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:gravity="$G1" android:width="10dp" android:height="1dp">
        <shape android:shape="rectangle"><solid android:color="$TICK" /></shape>
    </item>
    <item android:gravity="$G2" android:width="1dp" android:height="10dp">
        <shape android:shape="rectangle"><solid android:color="$TICK" /></shape>
    </item>
</layer-list>''')

FOOT_TMPL = Template(r'''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:gravity="top">
        <shape android:shape="rectangle">
            <size android:height="1dp" />
            <solid android:color="$LINE" />
        </shape>
    </item>
</layer-list>''')

for key, tok in THEMES.items():
    pool = ('<item android:left="8dp" android:top="8dp" android:right="8dp" android:bottom="8dp">'
            '<bitmap android:src="@drawable/aurora_pools" /></item>') if tok["POOLS"] else ""
    put(DRAW, "bg_%s.xml" % key, BG_TMPL.substitute(POOL=pool, **tok))
    put(DRAW, "card_%s.xml" % key, CARD_TMPL.substitute(**tok))
    put(DRAW, "chip_%s.xml" % key, CHIP_TMPL.substitute(**tok))
    put(DRAW, "badge_%s.xml" % key, BADGE_TMPL.substitute(**tok))
    put(DRAW, "dot_%s.xml" % key, DOT_TMPL.substitute(**tok))
    put(DRAW, "bar_%s.xml" % key, BAR_TMPL.substitute(**tok))
    put(DRAW, "foot_%s.xml" % key, FOOT_TMPL.substitute(**tok))
    put(DRAW, "tick_%s.xml" % key, TICK_TMPL.substitute(G1="top|left", G2="top|left", **tok))
    put(DRAW, "tick2_%s.xml" % key, TICK_TMPL.substitute(G1="bottom|right", G2="bottom|right", **tok))

# Aurora's three colour pools (radial-gradient in the design CSS), rendered once as RGBA.
S = 512
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
pools = np.zeros((S, S, 4), np.float32)
for cx, cy, sx, sy, col, amp in [
    (0.10, 0.06, 0.55, 0.48, (110, 190, 240), 0.62),
    (0.94, 0.94, 0.52, 0.50, (190, 140, 222), 0.56),
    (0.58, 0.52, 0.42, 0.38, (150, 214, 204), 0.34),
]:
    d2 = ((xx / S - cx) / sx) ** 2 + ((yy / S - cy) / sy) ** 2
    w = np.clip(1.0 - d2, 0, 1) ** 1.6 * amp
    for i in range(3):
        pools[:, :, i] += w * col[i]
    pools[:, :, 3] = np.maximum(pools[:, :, 3], w * 255)
pools[:, :, 3] *= 0.75
Image.fromarray(pools.astype(np.uint8), "RGBA").save(os.path.join(NODPI, "aurora_pools.png"))

# –––––––––––––––––––––––––––––– app resources ––
put(DRAW, "activity_bg.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient android:startColor="#FF182231" android:endColor="#FF0C1119" android:angle="270" />
</shape>''')

put(DRAW, "spinner_bg.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <corners android:radius="10dp" />
    <solid android:color="#FF1E2836" />
    <stroke android:width="1dp" android:color="#FF3A4A60" />
</shape>''')

put(LAYOUT, "spinner_item.xml", '''<?xml version="1.0" encoding="utf-8"?>
<TextView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:padding="12dp"
    android:textColor="#FFE9EDF5"
    android:textSize="15sp" />''')

put(LAYOUT, "spinner_dropdown.xml", '''<?xml version="1.0" encoding="utf-8"?>
<TextView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:padding="14dp"
    android:background="#FF1E2836"
    android:textColor="#FFE9EDF5"
    android:textSize="15sp" />''')

put(LAYOUT, "activity_main.xml", '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/activity_bg"
    android:orientation="vertical"
    android:padding="26dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="PAD MONITOR"
        android:textColor="#FFEAF1F8"
        android:textSize="24sp"
        android:textStyle="bold"
        android:letterSpacing="0.1" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="6dp"
        android:text="桌面状态组件 · 视觉重构 v6.0"
        android:textColor="#FF8B95A7"
        android:textSize="13sp" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="30dp"
        android:text="外观风格"
        android:textColor="#FF9AA6B8"
        android:textSize="13sp" />

    <Spinner
        android:id="@+id/spinner_theme"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:background="@drawable/spinner_bg"
        android:popupBackground="#FF1E2836" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="22dp"
        android:text="刷新间隔"
        android:textColor="#FF9AA6B8"
        android:textSize="13sp" />

    <Spinner
        android:id="@+id/spinner_interval"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="8dp"
        android:background="@drawable/spinner_bg"
        android:popupBackground="#FF1E2836" />

    <Button
        android:id="@+id/btn_refresh"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:text="立即刷新桌面组件"
        android:textColor="#FF102018"
        android:textSize="14sp"
        android:textStyle="bold"
        android:backgroundTint="#FF66DDA8" />

    <TextView
        android:id="@+id/tv_status"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="20dp"
        android:lineSpacingExtra="4dp"
        android:text="读取中…"
        android:textColor="#FFB3BDCC"
        android:textSize="13sp" />

    <TextView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="26dp"
        android:lineSpacingExtra="5dp"
        android:text="桌面长按 → 小组件 → PAD MONITOR 2×2 拖入。首次使用请在 Magisk 里永久授予 Root；电池/功率/健康度需要 Root，内存无需 Root。建议把本 App 加入自启动与电池不优化白名单。"
        android:textColor="#FF6F7B8E"
        android:textSize="13sp" />
</LinearLayout>''')

put(XML, "widget_info.xml", '''<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="110dp"
    android:minHeight="110dp"
    android:minResizeWidth="80dp"
    android:minResizeHeight="80dp"
    android:updatePeriodMillis="0"
    android:initialLayout="@layout/widget_dawn"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen"
    android:description="@string/widget_desc" />''')

put(VALUES, "strings.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">PAD MONITOR</string>
    <string name="widget_label">PAD MONITOR 2×2</string>
    <string name="widget_desc">电量环 · 内存 · 功率 · 电池健康</string>
</resources>''')

put(MAIN, "AndroidManifest.xml", '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS" />
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:supportsRtl="false">

        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <receiver android:name=".PadMonWidgetProvider" android:exported="true"
            android:label="@string/widget_label">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
                <action android:name="com.example.padmonwidget.V6_REFRESH" />
                <action android:name="com.example.padmonwidget.V6_TICK" />
                <action android:name="android.intent.action.BOOT_COMPLETED" />
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED" />
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/widget_info" />
        </receiver>

        <!-- Fresh aliases: keep widget ids created by older installs alive, same v6 engine. -->
        <receiver android:name=".MiniWidgetProvider" android:exported="true"
            android:label="@string/widget_label">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
                <action android:name="com.example.padmonwidget.V6_REFRESH" />
                <action android:name="com.example.padmonwidget.V6_TICK" />
                <action android:name="android.intent.action.BOOT_COMPLETED" />
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED" />
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/widget_info" />
        </receiver>

        <receiver android:name=".LargeWidgetProvider" android:exported="true"
            android:label="@string/widget_label">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
                <action android:name="com.example.padmonwidget.V6_REFRESH" />
                <action android:name="com.example.padmonwidget.V6_TICK" />
                <action android:name="android.intent.action.BOOT_COMPLETED" />
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED" />
            </intent-filter>
            <meta-data android:name="android.appwidget.provider" android:resource="@xml/widget_info" />
        </receiver>
    </application>
</manifest>''')

# –– adaptive launcher icon, rebuilt from icon-design.html geometry ––
put(DRAW, "ic_launcher_background.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient android:startColor="#FF1B2A33" android:endColor="#FF0A1119" android:angle="315" />
</shape>''')

put(VALUES, "ic_launcher_background_color.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#FF101C24</color>
</resources>''')

put(MIPMAP, "ic_launcher.xml", '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>''')

put(DRAW, "ic_launcher_foreground.xml", '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <!-- 300° open energy ring, centered on the 66dp safe zone -->
    <path
        android:pathData="M 54 20 A 34 34 0 1 1 24.6 71"
        android:strokeColor="#FF7DE3BE"
        android:strokeWidth="6"
        android:strokeLineCap="round"
        android:fillColor="#00000000" />
    <path
        android:pathData="M 54 20 A 34 34 0 1 1 24.6 71"
        android:strokeColor="#405FD6B0"
        android:strokeWidth="12"
        android:strokeLineCap="round"
        android:fillColor="#00000000" />
    <!-- lightning core -->
    <path
        android:pathData="M 58 32 L 42 57 L 52 57 L 48 76 L 66 49 L 55 49 Z"
        android:fillColor="#FF7DE3BE" />
    <!-- four calibration ticks -->
    <path android:pathData="M 54 12 L 54 16" android:strokeColor="#6096AAC3" android:strokeWidth="2" />
    <path android:pathData="M 96 54 L 92 54" android:strokeColor="#6096AAC3" android:strokeWidth="2" />
    <path android:pathData="M 54 96 L 54 92" android:strokeColor="#6096AAC3" android:strokeWidth="2" />
    <path android:pathData="M 12 54 L 16 54" android:strokeColor="#6096AAC3" android:strokeWidth="2" />
</vector>''')

print("generated v6 resources in", RES)
