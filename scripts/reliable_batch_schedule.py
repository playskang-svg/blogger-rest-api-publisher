#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger 8 Posts Overwrite & Schedule Automator
Dynamically finds Blogger tab coordinates, updates HTML & sets schedule without popups.
"""

import sys
import os
import json
import time
import subprocess
import urllib.parse

POSTS = [
    {
        "id": "1525309022248788633",
        "region": "거제",
        "file": "20260918_geoje_dog_stay.html",
        "date": "2026. 9. 20.",
        "time": "오후 1:40"
    },
    {
        "id": "5122373095902580762",
        "region": "평창",
        "file": "20260918_pyeongchang_dog_stay.html",
        "date": "2026. 9. 20.",
        "time": "오전 8:25"
    },
    {
        "id": "634920212075384990",
        "region": "남해",
        "file": "20260918_namhae_dog_stay.html",
        "date": "2026. 9. 20.",
        "time": "오전 3:10"
    },
    {
        "id": "6852723344354218151",
        "region": "포천",
        "file": "20260918_pocheon_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오후 9:55"
    },
    {
        "id": "1896104983532673479",
        "region": "여수",
        "file": "20260918_yeosu_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오후 4:45"
    },
    {
        "id": "8156225837216349819",
        "region": "태안",
        "file": "20260918_taean_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오전 11:35"
    },
    {
        "id": "2540509218407138905",
        "region": "경주",
        "file": "20260918_gyeongju_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오전 6:20"
    },
    {
        "id": "1855550191021448765",
        "region": "양양",
        "file": "20260918_yangyang_dog_stay.html",
        "date": "2026. 9. 19.",
        "time": "오전 1:05"
    }
]

def find_tab_coords():
    jxa = '''
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    var found = null;
    for (var w = 0; w < wins.length; w++) {
        var tabs = wins[w].tabs();
        for (var t = 0; t < tabs.length; t++) {
            var u = tabs[t].url();
            if (u.indexOf("3287113241520886880") !== -1) {
                found = { w1: w + 1, t1: t + 1 };
                break;
            }
        }
        if (found) break;
    }
    JSON.stringify(found);
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    out = res.stdout.strip()
    if out and out != "null":
        return json.loads(out)
    return None

def update_single_post(p):
    coords = find_tab_coords()
    if not coords:
        print("[ERROR] Cannot find Blogger tab!")
        return "NO_TAB"
    
    w1 = coords['w1']
    t1 = coords['t1']
    post_id = p["id"]
    date_val = p["date"]
    time_val = p["time"]

    with open(f"/Users/sgk/Posting/Blogger/posts/{p['file']}", "r", encoding="utf-8") as f:
        html = f.read()
    encoded = urllib.parse.quote(html)

    # 1. Navigate to editor
    nav_cmd = f'tell application "Google Chrome" to tell tab {t1} of window {w1} to set URL to "https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}"'
    subprocess.run(['osascript', '-e', nav_cmd])
    time.sleep(4.5)

    # Re-find coordinates after navigation
    coords = find_tab_coords()
    w1 = coords['w1']
    t1 = coords['t1']

    # 2. Inject HTML
    inject_js = f'''(() => {{
        const raw = decodeURIComponent("{encoded}");
        const ifr = document.querySelector("iframe.editable");
        if (ifr && ifr.contentDocument && ifr.contentDocument.body) {{
            ifr.contentDocument.body.innerHTML = raw;
            ifr.contentDocument.body.dispatchEvent(new Event("input", {{ bubbles: true }}));
            ifr.contentDocument.body.dispatchEvent(new Event("change", {{ bubbles: true }}));
            return "INJECTED";
        }}
        const cm = document.querySelector(".CodeMirror");
        if (cm && cm.CodeMirror) {{
            cm.CodeMirror.setValue(raw);
            return "INJECTED_CM";
        }}
        return "NO_EDITOR";
    }})()'''
    escaped_inject = inject_js.replace('\\', '\\\\').replace('"', '\\"')
    inj_cmd = f'tell application "Google Chrome" to tell tab {t1} of window {w1} to execute javascript "{escaped_inject}"'
    r_inj = subprocess.run(['osascript', '-e', inj_cmd], capture_output=True, text=True)
    time.sleep(1.5)

    # 3. Set Date and Time
    sched_js = f'''(() => {{
        const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
        if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
            dateHeader.click();
        }}

        const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => (r.innerText && r.innerText.includes("날짜 및 시간 설정")) || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
        if (customRadio) customRadio.click();

        const dateInput = document.querySelector("input[aria-label*='날짜']");
        if (dateInput) {{
            dateInput.value = "{date_val}";
            dateInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            dateInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        const timeInput = document.querySelector("input[aria-label*='시간']");
        if (timeInput) {{
            timeInput.value = "{time_val}";
            timeInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            timeInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}
        return "SCHEDULE_OK";
    }})()'''
    escaped_sched = sched_js.replace('\\', '\\\\').replace('"', '\\"')
    sched_cmd = f'tell application "Google Chrome" to tell tab {t1} of window {w1} to execute javascript "{escaped_sched}"'
    r_sched = subprocess.run(['osascript', '-e', sched_cmd], capture_output=True, text=True)
    time.sleep(1.5)

    # 4. Click Action Button (게시 / 예약 / 업데이트)
    click_js = '''(() => {
        const btn = document.querySelector("[aria-label='게시']") || document.querySelector("[aria-label='예약']") || Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
            const t = (b.innerText || "").trim();
            const a = b.getAttribute("aria-label") || "";
            return t === "게시" || t === "예약" || a === "게시" || a === "예약";
        });
        if (btn) {
            btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            btn.click();
            return "CLICKED";
        }
        return "NO_BTN";
    })()'''
    escaped_click = click_js.replace('\\', '\\\\').replace('"', '\\"')
    click_cmd = f'tell application "Google Chrome" to tell tab {t1} of window {w1} to execute javascript "{escaped_click}"'
    r_click = subprocess.run(['osascript', '-e', click_cmd], capture_output=True, text=True)
    time.sleep(2.0)

    # 5. Confirm in modal if any
    confirm_js = '''(() => {
        const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
            const txt = (b.innerText || "").trim();
            return txt === "확인" || txt === "게시" || txt === "예약";
        });
        if (confirmBtn) {
            confirmBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            confirmBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            confirmBtn.click();
            return "CONFIRMED";
        }
        return "NO_MODAL";
    })()'''
    escaped_confirm = confirm_js.replace('\\', '\\\\').replace('"', '\\"')
    conf_cmd = f'tell application "Google Chrome" to tell tab {t1} of window {w1} to execute javascript "{escaped_confirm}"'
    r_conf = subprocess.run(['osascript', '-e', conf_cmd], capture_output=True, text=True)
    time.sleep(3.0)

    res = f"{r_inj.stdout.strip()} | {r_sched.stdout.strip()} | {r_click.stdout.strip()} | {r_conf.stdout.strip()}"
    return res

def main():
    print("=== [ATOTRIP] Starting Reliable Overwrite & Schedule ===", flush=True)
    for i, p in enumerate(POSTS):
        print(f"\n[{i+1}/{len(POSTS)}] {p['region']} 편 처리 중... ({p['date']} {p['time']})", flush=True)
        result = update_single_post(p)
        print(f"  -> 결과: {result}", flush=True)
        time.sleep(1)

    print("\n=== 전체 8개 글 덮어쓰기 및 예약 완료! ===", flush=True)

if __name__ == "__main__":
    main()
