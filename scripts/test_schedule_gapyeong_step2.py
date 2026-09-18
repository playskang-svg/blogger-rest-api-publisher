#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import subprocess
import urllib.parse
import time
import json

def step2_schedule_gapyeong():
    post_id = "5074293489761733986"
    date_val = "2026. 9. 18."
    time_val = "오후 2:40"

    with open("/Users/sgk/Posting/Blogger/posts/20260918_gapyeong_dog_stay.html", "r", encoding="utf-8") as f:
        html = f.read()
    encoded = urllib.parse.quote(html)

    # 1. Navigate to editor
    print("[1] Navigating to editor for Gapyeong...")
    jxa_nav = f'''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];
    tab.url = "https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}";
    '''
    subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa_nav])
    time.sleep(5.0)

    # 2. Inject clean HTML with HTTPS images
    print("[2] Injecting clean HTML...")
    inject_js = f'''(() => {{
        const raw = decodeURIComponent("{encoded}");
        const ifr = document.querySelector("iframe.editable");
        if (ifr && ifr.contentDocument && ifr.contentDocument.body) {{
            ifr.contentDocument.body.innerHTML = raw;
            ifr.contentDocument.body.dispatchEvent(new Event("input", {{ bubbles: true }}));
            ifr.contentDocument.body.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}
        const cm = document.querySelector(".CodeMirror");
        if (cm && cm.CodeMirror) {{
            cm.CodeMirror.setValue(raw);
        }}
        return "INJECTED";
    }})()'''
    res_inject = exec_js(inject_js)
    print("  -> Inject:", res_inject)
    time.sleep(2.0)

    # 3. Configure Schedule Date & Time
    print(f"[3] Setting schedule date: {date_val} {time_val}...")
    sched_js = f'''(() => {{
        // Open date panel
        const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
        if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
            dateHeader.click();
        }}

        // Select custom radio
        const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => (r.innerText && r.innerText.includes("날짜 및 시간 설정")) || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
        if (customRadio) customRadio.click();

        // Set date
        const dateInput = document.querySelector("input[aria-label*='날짜']");
        if (dateInput) {{
            dateInput.focus();
            dateInput.value = "{date_val}";
            dateInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            dateInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
            dateInput.dispatchEvent(new KeyboardEvent("keydown", {{ key: "Enter", keyCode: 13, bubbles: true }}));
            dateInput.dispatchEvent(new Event("blur", {{ bubbles: true }}));
        }}

        // Set time
        const timeInput = document.querySelector("input[aria-label*='시간']");
        if (timeInput) {{
            timeInput.focus();
            timeInput.value = "{time_val}";
            timeInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            timeInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
            timeInput.dispatchEvent(new KeyboardEvent("keydown", {{ key: "Enter", keyCode: 13, bubbles: true }}));
            timeInput.dispatchEvent(new Event("blur", {{ bubbles: true }}));
        }}

        return "DATE_TIME_APPLIED";
    }})()'''
    res_sched = exec_js(sched_js)
    print("  -> Sched apply:", res_sched)
    time.sleep(2.0)

    # 4. Check Publish button text and click it
    print("[4] Checking action buttons and clicking Publish/Schedule...")
    btn_check_js = '''(() => {
        const btns = Array.from(document.querySelectorAll("div[role=button], button")).map(b => ({
            txt: (b.innerText || "").trim().replace(/\\n/g, " "),
            aria: b.getAttribute("aria-label") || ""
        }));
        const mainBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
            const t = (b.innerText || "").trim();
            const a = b.getAttribute("aria-label") || "";
            return t === "게시" || t === "예약" || a === "게시" || a === "예약";
        });
        if (mainBtn) {
            mainBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            mainBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            mainBtn.click();
            return JSON.stringify({ clicked: true, text: mainBtn.innerText, aria: mainBtn.getAttribute("aria-label") });
        }
        return JSON.stringify({ clicked: false, allBtns: btns.slice(0, 15) });
    })()'''
    btn_res = exec_js(btn_check_js)
    print("  -> Button click res:", btn_res)
    time.sleep(2.5)

    # 5. Confirm in modal
    print("[5] Confirming in modal...")
    conf_js = '''(() => {
        const dialog = document.querySelector("div[role=dialog]");
        const btns = Array.from((dialog || document).querySelectorAll("div[role=button], button"));
        const confirmBtn = btns.find(b => {
            const txt = (b.innerText || "").trim();
            return txt === "확인" || txt === "게시" || txt === "예약";
        });
        if (confirmBtn) {
            confirmBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            confirmBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            confirmBtn.click();
            return JSON.stringify({ confirmed: true, btnText: confirmBtn.innerText, dialogText: dialog ? dialog.innerText.replace(/\\n/g, " ") : "" });
        }
        return JSON.stringify({ confirmed: false, btns: btns.map(b => b.innerText.trim()) });
    })()'''
    conf_res = exec_js(conf_js)
    print("  -> Modal confirm:", conf_res)
    time.sleep(4.0)

    # 6. Go back to posts list and verify
    print("[6] Navigating back to posts list...")
    jxa_back = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];
    tab.url = "https://www.blogger.com/blog/posts/3287113241520886880";
    '''
    subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa_back])
    time.sleep(4.0)

    check_js = '''(() => {
        const text = document.body.innerText;
        const match = text.match(/(전체\\(\\d+개\\)[\\s\\S]*?휴지통\\(\\d+개\\))/);
        const item = document.querySelector("div.yGrhUb[role=listitem]");
        const statusEl = item ? item.querySelector(".gRzh8c, [jsname=Zb8fBd]") : null;
        const thumbEl = item ? item.querySelector(".erwcce") : null;
        return JSON.stringify({
            counts: match ? match[1] : "",
            firstPostStatus: statusEl ? statusEl.innerText : "UNKNOWN",
            firstPostThumb: thumbEl ? thumbEl.outerHTML : ""
        });
    })()'''
    final_res = exec_js(check_js)
    print("=== FINAL VERIFY FOR GAPYEONG ===")
    print(final_res)

if __name__ == "__main__":
    step2_schedule_gapyeong()
