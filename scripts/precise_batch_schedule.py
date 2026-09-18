#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger 10 Regional Posts Perfect Background Scheduler
Targeting window 5 tab 3 (the real Blogger tab)
100% Background, Zero Focus, Zero Popup
"""

import sys
import os
import json
import time
import subprocess
import urllib.parse

POSTS = [
    {
        "region": "거제",
        "file": "20260918_geoje_dog_stay.html",
        "date": "2026. 9. 20.",
        "time": "오후 1:40"
    },
    {
        "region": "평창",
        "file": "20260918_pyeongchang_dog_stay.html",
        "date": "2026. 9. 20.",
        "time": "오전 8:25"
    },
    {
        "region": "남해",
        "file": "20260918_namhae_dog_stay.html",
        "date": "2026. 9. 20.",
        "time": "오전 3:10"
    },
    {
        "region": "포천",
        "file": "20260918_pocheon_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오후 9:55"
    },
    {
        "region": "여수",
        "file": "20260918_yeosu_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오후 4:45"
    },
    {
        "region": "태안",
        "file": "20260918_taean_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오전 11:35"
    },
    {
        "region": "경주",
        "file": "20260918_gyeongju_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오전 6:20"
    },
    {
        "region": "양양",
        "file": "20260918_yangyang_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오전 1:05"
    }
]

def run_apple_script(js_code):
    escaped_js = js_code.replace('\\', '\\\\').replace('"', '\\"')
    cmd = [
        'osascript', '-e',
        f'tell application "Google Chrome" to tell tab 3 of window 5 to execute javascript "{escaped_js}"'
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

def revert_all_to_draft():
    js = """
    (() => {
        const rows = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d"));
        const regions = ["거제", "평창", "남해", "포천", "여수", "태안", "경주", "양양", "강릉", "가평"];
        const out = [];
        for (let r of rows) {
            const t = r.innerText || "";
            const reg = regions.find(x => t.includes(x) && t.includes("반려견"));
            if (reg && t.includes("게시됨")) {
                const btn = r.querySelector("[aria-label*='초안으로 되돌리기']");
                if (btn) {
                    btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                    btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                    btn.click();
                    out.push(reg);
                }
            }
        }
        return out.join(", ");
    })()
    """
    res = run_apple_script(js)
    print(f"[REVERTED TO DRAFT] {res}", flush=True)

if __name__ == "__main__":
    print("=== Step 1: Reverting all Live regional posts to Draft in Window 5 ===", flush=True)
    revert_all_to_draft()
