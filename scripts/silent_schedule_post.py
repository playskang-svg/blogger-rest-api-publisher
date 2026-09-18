#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
100% Silent Background Scheduler - ZERO window focus, ZERO popups.
Injects directly into iframe.editable body without tab.url or .focus().
"""

import sys
import os
import json
import time
import subprocess
import urllib.parse

BLOG_ID = "3287113241520886880"
POSTS_DIR = "/Users/sgk/Posting/Blogger/posts"

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

def schedule_post_silently(title, html_file, labels, desc, date_str, time_str):
    with open(html_file, "r", encoding="utf-8") as f:
        html_content = f.read()

    encoded_html = urllib.parse.quote(html_content)

    jxa = f'''
    function run() {{
        var chrome = Application("Google Chrome");
        var wins = chrome.windows();
        var tab = null;
        for (var w = 0; w < wins.length; w++) {{
            var tabs = wins[w].tabs();
            for (var t = 0; t < tabs.length; t++) {{
                if (tabs[t].url().indexOf("{BLOG_ID}") !== -1) {{
                    tab = tabs[t];
                    break;
                }}
            }}
            if (tab) break;
        }}
        if (!tab) return "NO_TAB";

        // 1. Set Title & Labels & Desc
        var step1 = tab.execute({{javascript: `(() => {{
            const titleInput = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
            if (titleInput) {{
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

            const descInput = document.querySelector("textarea[aria-label*='검색 설명'], textarea[aria-label*='Search description']");
            if (descInput) {{
                descInput.value = {json.dumps(desc)};
                descInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                descInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
            return "METADATA_SET";
        }})()`}});

        delay(1.0);

        // 2. Inject HTML content directly into Compose iframe body
        var step2 = tab.execute({{javascript: `(() => {{
            const raw = decodeURIComponent("{encoded_html}");
            const ifr = document.querySelector("iframe.editable");
            const target = ifr && ifr.contentDocument ? ifr.contentDocument.body : document.querySelector("[contenteditable=true]");
            if (target) {{
                target.innerHTML = raw;
                target.dispatchEvent(new Event("input", {{ bubbles: true }}));
                target.dispatchEvent(new Event("change", {{ bubbles: true }}));
                return "CONTENT_INJECTED_" + raw.length;
            }}
            return "ERR_NO_EDITABLE_TARGET";
        }})()`}});

        delay(1.5);

        // 3. Set Schedule Date & Time
        var step3 = tab.execute({{javascript: `(() => {{
            const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
            if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
                dateHeader.click();
            }}

            const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => r.innerText.includes("날짜 및 시간 설정") || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
            if (customRadio) customRadio.click();

            const dateInput = document.querySelector("input[aria-label*='날짜']");
            if (dateInput) {{
                dateInput.value = "{date_str}";
                dateInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                dateInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}

            const timeInput = document.querySelector("input[aria-label*='시간']");
            if (timeInput) {{
                timeInput.value = "{time_str}";
                timeInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                timeInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
            return "SCHEDULE_SET";
        }})()`}});

        delay(1.5);

        // 4. Click Publish / Schedule button
        var step4 = tab.execute({{javascript: `(() => {{
            const btn = document.querySelector("div.U26fgb.jPVgtf[aria-label*='게시']") || document.querySelector("div.U26fgb.jPVgtf[aria-label*='예약']") || Array.from(document.querySelectorAll("div[role='button']")).find(d => d.innerText && (d.innerText.includes("게시") || d.innerText.includes("예약")));
            if (btn) {{
                btn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                btn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                btn.click();
                return "PUB_CLICKED";
            }}
            return "NO_PUB_BTN";
        }})()`}});

        delay(1.5);

        // 5. Confirm in modal
        var step5 = tab.execute({{javascript: `(() => {{
            const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => b.innerText && (b.innerText.trim() === "확인" || b.innerText.trim() === "게시" || b.innerText.trim() === "예약"));
            if (confirmBtn) {{
                confirmBtn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                confirmBtn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                confirmBtn.click();
                return "CONFIRMED";
            }}
            return "DIRECT_DONE";
        }})()`}});

        delay(3.5);
        return step1 + " | " + step2 + " | " + step3 + " | " + step4 + " | " + step5;
    }}
    '''
    return run_jxa(jxa)

if __name__ == "__main__":
    title = "2026 가평 반려견 동반 펜션 추천 BEST 4: 단독 온수풀 & 천연 잔디 운동장 완벽 비교"
    html_file = os.path.join(POSTS_DIR, "20260918_gapyeong_dog_stay.html")
    labels = "가평 반려견 펜션, 가평 애견동반 숙소, 가평 독채 풀빌라, 반려견 여행, 아토트립"
    desc = "2026년 최신 기준 가평 반려견 동반 펜션 BEST 4 추천! 단독 온수풀, 대형 천연 잔디 운동장, 안전 펜스 독채 숙소 및 장거리 차량 이동 멀미 대처 꿀팁 완벽 정리."
    date_str = "2026. 9. 18."
    time_str = "오후 2:40"

    print("Testing 100% silent post scheduling...")
    res = schedule_post_silently(title, html_file, labels, desc, date_str, time_str)
    print("Result:", res)
