#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Perfect schedule updater for a single post in tab 3 of window 4
"""

import subprocess
import time
import urllib.parse

def schedule_single(post_id, html_filename, date_str, time_str):
    with open(f"/Users/sgk/Posting/Blogger/posts/{html_filename}", "r", encoding="utf-8") as f:
        html = f.read()

    encoded = urllib.parse.quote(html)
    
    # 1. Open editor
    print(f"Opening editor for {post_id}...")
    subprocess.run([
        'osascript', '-e',
        f'tell application "Google Chrome" to tell tab 3 of window 4 to set URL to "https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}"'
    ])
    time.sleep(4.0)

    # 2. Inject HTML into both CodeMirror and iframe
    print("Injecting clean HTML...")
    inject_js = f'''(() => {{
        const raw = decodeURIComponent("{encoded}");
        let done = [];
        const ifr = document.querySelector("iframe.editable");
        if (ifr && ifr.contentDocument && ifr.contentDocument.body) {{
            ifr.contentDocument.body.innerHTML = raw;
            ifr.contentDocument.body.dispatchEvent(new Event("input", {{ bubbles: true }}));
            ifr.contentDocument.body.dispatchEvent(new Event("change", {{ bubbles: true }}));
            done.push("IFRAME");
        }}
        const cm = document.querySelector(".CodeMirror");
        if (cm && cm.CodeMirror) {{
            cm.CodeMirror.setValue(raw);
            done.push("CODEMIRROR");
        }}
        return done.join(" & ") || "NONE";
    }})()'''
    escaped_inject = inject_js.replace('\\', '\\\\').replace('"', '\\"')
    res_inj = subprocess.run([
        'osascript', '-e',
        f'tell application "Google Chrome" to tell tab 3 of window 4 to execute javascript "{escaped_inject}"'
    ], capture_output=True, text=True)
    print("  -> Inject:", res_inj.stdout.strip())
    time.sleep(1.5)

    # 3. Set Schedule Date & Time
    print(f"Setting schedule to {date_str} {time_str}...")
    sched_js = f'''(() => {{
        const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
        if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
            dateHeader.click();
        }}

        const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => (r.innerText && r.innerText.includes("날짜 및 시간 설정")) || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
        if (customRadio) customRadio.click();

        const dateInput = document.querySelector("input[aria-label*='날짜']");
        if (dateInput) {{
            dateInput.value = "{date_str}";
            dateInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            dateInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        const timeInput = document.querySelector("input[aria-label*='시간']");
        if (timeInput) {{
            timeInput.value = "{time_str}";
            timeInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            timeInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}
        return "SCHEDULED";
    }})()'''
    escaped_sched = sched_js.replace('\\', '\\\\').replace('"', '\\"')
    res_sched = subprocess.run([
        'osascript', '-e',
        f'tell application "Google Chrome" to tell tab 3 of window 4 to execute javascript "{escaped_sched}"'
    ], capture_output=True, text=True)
    print("  -> Sched:", res_sched.stdout.strip())
    time.sleep(1.5)

    # 4. Click Action Button (게시 / 예약)
    print("Clicking Action button...")
    click_js = '''(() => {
        const btn = Array.from(document.querySelectorAll("button, [role=button], .U26fgb")).find(b => {
            const t = (b.innerText || "").trim();
            const a = b.getAttribute("aria-label") || "";
            return t === "게시" || t === "예약" || a === "게시" || a === "예약";
        });
        if (btn) {
            btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            btn.click();
            return "CLICKED:" + ((btn.innerText || "").trim() || btn.getAttribute("aria-label"));
        }
        return "NO_ACTION_BTN";
    })()'''
    escaped_click = click_js.replace('\\', '\\\\').replace('"', '\\"')
    res_click = subprocess.run([
        'osascript', '-e',
        f'tell application "Google Chrome" to tell tab 3 of window 4 to execute javascript "{escaped_click}"'
    ], capture_output=True, text=True)
    print("  -> Click:", res_click.stdout.strip())
    time.sleep(2.0)

    # 5. Confirm in modal if any
    print("Confirming in modal...")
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
    res_confirm = subprocess.run([
        'osascript', '-e',
        f'tell application "Google Chrome" to tell tab 3 of window 4 to execute javascript "{escaped_confirm}"'
    ], capture_output=True, text=True)
    print("  -> Modal:", res_confirm.stdout.strip())
    time.sleep(3.0)

if __name__ == "__main__":
    schedule_single(
        post_id="1525309022248788633",
        html_filename="20260918_geoje_dog_stay.html",
        date_str="2026. 9. 20.",
        time_str="오후 1:40"
    )
