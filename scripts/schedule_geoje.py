#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import time
import urllib.parse

def schedule_geoje():
    post_id = "1525309022248788633"
    with open("/Users/sgk/Posting/Blogger/posts/20260918_geoje_dog_stay.html", "r", encoding="utf-8") as f:
        html = f.read()

    encoded = urllib.parse.quote(html)
    date_val = "2026. 9. 20."
    time_val = "오후 1:40"

    # Step 1: Open editor
    print("[1] Opening Geoje editor...")
    cmd1 = f'''tell application "Google Chrome" to tell tab 3 of window 5 to set URL to "https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}"'''
    subprocess.run(['osascript', '-e', cmd1])
    time.sleep(4.5)

    # Step 2: Inject HTML into Compose iframe
    print("[2] Injecting clean HTML...")
    inject_js = f'''(() => {{
        const raw = decodeURIComponent("{encoded}");
        const ifr = document.querySelector("iframe.editable");
        const target = ifr && ifr.contentDocument ? ifr.contentDocument.body : document.querySelector("[contenteditable=true]");
        if (target) {{
            target.innerHTML = raw;
            target.dispatchEvent(new Event("input", {{ bubbles: true }}));
            target.dispatchEvent(new Event("change", {{ bubbles: true }}));
            return "INJECTED";
        }}
        return "NO_TARGET";
    }})()'''
    escaped = inject_js.replace('\\', '\\\\').replace('"', '\\"')
    cmd2 = f'''tell application "Google Chrome" to tell tab 3 of window 5 to execute javascript "{escaped}"'''
    res2 = subprocess.run(['osascript', '-e', cmd2], capture_output=True, text=True)
    print("  -> Inject:", res2.stdout.strip())
    time.sleep(1.5)

    # Step 3: Set Schedule Date & Time
    print("[3] Setting schedule date & time...")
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
        return "CONFIGURED";
    }})()'''
    escaped = sched_js.replace('\\', '\\\\').replace('"', '\\"')
    cmd3 = f'''tell application "Google Chrome" to tell tab 3 of window 5 to execute javascript "{escaped}"'''
    res3 = subprocess.run(['osascript', '-e', cmd3], capture_output=True, text=True)
    print("  -> Sched:", res3.stdout.strip())
    time.sleep(1.5)

    # Step 4: Click Publish / Schedule button
    print("[4] Clicking Publish / Schedule...")
    click_js = '''(() => {
        const btn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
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
        return "NOT_FOUND";
    })()'''
    escaped = click_js.replace('\\', '\\\\').replace('"', '\\"')
    cmd4 = f'''tell application "Google Chrome" to tell tab 3 of window 5 to execute javascript "{escaped}"'''
    res4 = subprocess.run(['osascript', '-e', cmd4], capture_output=True, text=True)
    print("  -> Click:", res4.stdout.strip())
    time.sleep(2.0)

    # Step 5: Confirm in modal
    print("[5] Confirming in modal...")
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
    escaped = confirm_js.replace('\\', '\\\\').replace('"', '\\"')
    cmd5 = f'''tell application "Google Chrome" to tell tab 3 of window 5 to execute javascript "{escaped}"'''
    res5 = subprocess.run(['osascript', '-e', cmd5], capture_output=True, text=True)
    print("  -> Modal:", res5.stdout.strip())
    time.sleep(3.0)

    print("=== Done scheduling Geoje! ===")

if __name__ == "__main__":
    schedule_geoje()
