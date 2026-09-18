#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import time
import urllib.parse

def test_jxa_direct():
    post_id = "1525309022248788633"
    with open("/Users/sgk/Posting/Blogger/posts/20260918_geoje_dog_stay.html", "r", encoding="utf-8") as f:
        html = f.read()

    encoded = urllib.parse.quote(html)
    date_val = "2026. 9. 20."
    time_val = "오후 1:40"

    jxa = f'''
    function run() {{
        var chrome = Application("Google Chrome");
        var tab = null;
        for (var w = 0; w < chrome.windows.length; w++) {{
            for (var t = 0; t < chrome.windows[w].tabs.length; t++) {{
                var u = chrome.windows[w].tabs[t].url();
                if (u.indexOf("3287113241520886880") !== -1) {{
                    tab = chrome.windows[w].tabs[t];
                    break;
                }}
            }}
            if (tab) break;
        }}
        if (!tab) return "NO_TAB";

        // Open editor
        tab.url = "https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}";
        delay(4.5);

        // Inject HTML
        var res1 = tab.execute({{javascript: `(() => {{
            const raw = decodeURIComponent("{encoded}");
            const ifr = document.querySelector("iframe.editable");
            if (ifr && ifr.contentDocument && ifr.contentDocument.body) {{
                ifr.contentDocument.body.innerHTML = raw;
                ifr.contentDocument.body.dispatchEvent(new Event("input", {{ bubbles: true }}));
                ifr.contentDocument.body.dispatchEvent(new Event("change", {{ bubbles: true }}));
                return "INJECTED_IFRAME";
            }}
            const cm = document.querySelector(".CodeMirror");
            if (cm && cm.CodeMirror) {{
                cm.CodeMirror.setValue(raw);
                return "INJECTED_CODEMIRROR";
            }}
            return "NO_EDITOR";
        }})()`}});
        delay(1.5);

        // Set Date and Time
        var res2 = tab.execute({{javascript: `(() => {{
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
        }})()`}});
        delay(1.5);

        // Click Action Button
        var res3 = tab.execute({{javascript: `(() => {{
            const btn = document.querySelector("[aria-label='게시']") || Array.from(document.querySelectorAll("div[role=button], button")).find(b => {{
                const t = (b.innerText || "").trim();
                const a = b.getAttribute("aria-label") || "";
                return t === "게시" || t === "예약" || a === "게시" || a === "예약";
            }});
            if (btn) {{
                btn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                btn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                btn.click();
                return "CLICKED";
            }}
            return "NO_BTN";
        }})()`}});
        delay(2.0);

        // Confirm in modal
        var res4 = tab.execute({{javascript: `(() => {{
            const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {{
                const txt = (b.innerText || "").trim();
                return txt === "확인" || txt === "게시" || txt === "예약";
            }});
            if (confirmBtn) {{
                confirmBtn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                confirmBtn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                confirmBtn.click();
                return "CONFIRMED";
            }}
            return "NO_MODAL";
        }})()`}});
        delay(3.0);

        return String(res1) + " | " + String(res2) + " | " + String(res3) + " | " + String(res4);
    }}
    run();
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("OUTPUT:", res.stdout.strip())
    if res.stderr:
        print("ERR:", res.stderr.strip())

if __name__ == "__main__":
    test_jxa_direct()
