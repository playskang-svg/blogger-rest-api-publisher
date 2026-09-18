#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger Automated Background Publisher
Publishes or schedules SEO-optimized posts to Google Blogger in Google Chrome 100% in background without raising windows or stealing focus.
"""

import sys
import os
import time
import json
import subprocess
import argparse
import urllib.parse
from datetime import datetime, timedelta

BLOG_ID = "3287113241520886880"
BLOG_DOMAIN = "https://www.atttrip.com"

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 and res.stderr:
        print(f"[JXA ERROR] {res.stderr.strip()}", file=sys.stderr)
    return res.stdout.strip()

def find_target_tab():
    """Finds the window and tab index containing the Blogger blog ID across all open Chrome windows."""
    find_js = f'''
    var chrome = Application("Google Chrome");
    var found = null;
    for (var w = 0; w < chrome.windows.length; w++) {{
        for (var t = 0; t < chrome.windows[w].tabs.length; t++) {{
            var u = chrome.windows[w].tabs[t].url();
            if (u.indexOf("{BLOG_ID}") !== -1) {{
                found = {{ w: w, t: t, url: u }};
                break;
            }}
        }}
        if (found) break;
    }}
    JSON.stringify(found);
    '''
    out = run_jxa(find_js)
    if out and out != "null":
        try:
            return json.loads(out)
        except:
            pass
    return None

def publish_or_schedule(title, html_content, labels="", search_desc="", schedule_minutes=None):
    loc = find_target_tab()
    if not loc:
        print("[ERROR] Could not find any Chrome tab with Atotrip Blogger. Please ensure Blogger is opened in Chrome.", file=sys.stderr)
        sys.exit(1)

    w = loc["w"]
    t = loc["t"]
    url = loc["url"]
    print(f"[CONNECTED] Found Atotrip Blogger on Chrome Window {w}, Tab {t} (URL: {url})")

    # If currently on post list, click '새 글' (New Post) button
    if "post/edit" not in url:
        print("[INIT] Opening New Post editor from post list...")
        open_new_js = f'''
        var chrome = Application("Google Chrome");
        var tab = chrome.windows[{w}].tabs[{t}];
        var clickRes = tab.execute({{javascript: `(() => {{
            const el = Array.from(document.querySelectorAll("a, button, div[role=button]")).find(e => e.innerText && e.innerText.includes("새 글"));
            if (el) {{
                el.click();
                return "CLICKED_NEW_POST";
            }}
            return "NOT_FOUND";
        }})()`}});
        clickRes;
        '''
        res = run_jxa(open_new_js)
        print(f"[INIT] New Post Click: {res}")
        time.sleep(3)

    # Prepare schedule parameters
    day_str = ""
    time_str = ""
    if schedule_minutes is not None and schedule_minutes > 0:
        target_time = datetime.now() + timedelta(minutes=schedule_minutes)
        hour = target_time.hour
        ampm = "오전" if hour < 12 else "오후"
        display_hour = hour if hour <= 12 else hour - 12
        if display_hour == 0:
            display_hour = 12
        time_str = f"{ampm} {display_hour}:{target_time.minute:02d}"
        day_str = str(target_time.day)

    encoded_html = urllib.parse.quote(html_content)

    # 100% quiet background injection without window focus
    inject_script = f'''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[{w}].tabs[{t}];

    // 1. Set Title and Labels and open search desc & HTML view
    var step1 = tab.execute({{javascript: `(() => {{
        const titleInput = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
        if (titleInput) {{
            titleInput.focus();
            titleInput.value = {json.dumps(title)};
            titleInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
            titleInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
        }}

        const labelInput = document.querySelector("textarea[aria-label*='라벨'], input[aria-label*='라벨']");
        if (labelInput) {{
            labelInput.value = {json.dumps(labels)};
            labelInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
            labelInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
        }}

        const descHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("검색 설명"));
        if (descHeader && !document.querySelector("textarea[aria-label*='검색 설명']")) {{
            descHeader.click();
        }}

        const htmlOpt = document.querySelector(".gw7PYd [data-value='html']");
        if (htmlOpt) {{
            htmlOpt.click();
        }} else {{
            const switchBtn = document.querySelector(".gw7PYd") || Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && (b.innerText.includes("새 글 작성 보기") || b.innerText.includes("HTML 보기")));
            if (switchBtn) {{
                switchBtn.click();
                const opt = document.querySelector(".gw7PYd [data-value='html'], div[data-value='html']");
                if (opt) opt.click();
            }}
        }}

        return "STEP1_OK";
    }})()`}});

    delay(1.5);

    // 2. Set search description text
    var step2 = tab.execute({{javascript: `(() => {{
        const descInput = document.querySelector("textarea[aria-label*='검색 설명'], textarea[aria-label*='Search description']");
        if (descInput) {{
            descInput.value = {json.dumps(search_desc)};
            descInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
            descInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            return "DESC_SET";
        }}
        return "DESC_NOT_FOUND";
    }})()`}});

    // 3. Inject HTML content via CodeMirror
    tab.execute({{javascript: `document.body.setAttribute('data-raw-html', decodeURIComponent("{encoded_html}"));`}});
    delay(0.5);

    tab.url = "javascript:void((() => {{ const h = document.body.getAttribute('data-raw-html'); const cm = document.querySelector('.CodeMirror'); if (cm && cm.CodeMirror && h) {{ cm.CodeMirror.setValue(h); cm.CodeMirror.save(); document.body.setAttribute('data-inject-status', 'SUCCESS_' + h.length); }} else {{ document.body.setAttribute('data-inject-status', 'ERR_NO_CM'); }} }})())";
    delay(1.0);

    var injectStatus = tab.execute({{javascript: "document.body.getAttribute('data-inject-status')"}});

    // 4. Set Schedule if requested
    var step4 = "NO_SCHEDULE";
    if ({json.dumps(bool(schedule_minutes and schedule_minutes > 0))}) {{
        step4 = tab.execute({{javascript: `(() => {{
            const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
            if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
                dateHeader.click();
            }}

            const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => r.innerText && r.innerText.includes("날짜 및 시간 설정") || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
            if (customRadio) customRadio.click();

            const dateInput = document.querySelector("input[aria-label*='날짜']");
            if (dateInput) dateInput.click();

            const dayCell = Array.from(document.querySelectorAll("[role=gridcell]")).find(c => c.innerText.trim() === "{day_str}");
            if (dayCell) dayCell.click();

            const timeInput = document.querySelector("input[aria-label*='시간']");
            if (timeInput) {{
                timeInput.focus();
                timeInput.value = "{time_str}";
                timeInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                timeInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
            return "SCHEDULE_OK_{day_str}_{time_str}";
        }})()`}});
        delay(1.5);
    }}

    // 5. Click Publish / Confirm
    var pubRes = tab.execute({{javascript: `(() => {{
        const btn = document.querySelector("div.U26fgb.jPVgtf[aria-label*='게시']") || Array.from(document.querySelectorAll("div[role='button']")).find(d => d.innerText && d.innerText.includes("게시"));
        if (!btn) return "NO_PUB_BTN";
        btn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
        btn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
        btn.click();
        return "CLICKED_PUBLISH";
    }})()`}});

    delay(1.0);

    var confirmRes = tab.execute({{javascript: `(() => {{
        const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => b.innerText && (b.innerText.trim() === "확인" || b.innerText.trim() === "게시"));
        if (confirmBtn) {{
            confirmBtn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
            confirmBtn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
            confirmBtn.click();
            return "CONFIRMED";
        }}
        return "NO_MODAL_DIRECT_PUBLISHED";
    }})()`}});

    JSON.stringify({{ step1, step2, injectStatus, step4, pubRes, confirmRes }});
    '''

    res = run_jxa(inject_script)
    print(f"[RESULT] {res}")

def main():
    parser = argparse.ArgumentParser(description="Atotrip Blogger Auto Background Publisher")
    parser.add_argument("--file", help="Path to HTML file to publish", required=False)
    parser.add_argument("--title", help="Post Title", required=False)
    parser.add_argument("--labels", help="Comma-separated labels", default="반려견 여행, 제주도 애견동반, 아토트립")
    parser.add_argument("--desc", help="SEO Search Description (max 150 chars)", default="")
    parser.add_argument("--schedule", help="Schedule delay in minutes (e.g. 60)", type=int, default=None)
    args = parser.parse_args()

    if args.file and os.path.exists(args.file):
        with open(args.file, 'r', encoding='utf-8') as f:
            html = f.read()
        title = args.title or "아토트립 새 글"
        publish_or_schedule(title, html, args.labels, args.desc, args.schedule)
    else:
        print("[READY] Background publisher engine initialized.")

if __name__ == "__main__":
    main()
