#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test creating a brand NEW post with future date to verify it becomes '게시 예정'
"""

import subprocess
import time
import urllib.parse

def test_new_scheduled_post():
    with open("/Users/sgk/Posting/Blogger/posts/20260918_gapyeong_dog_stay.html", "r", encoding="utf-8") as f:
        html = f.read()

    encoded = urllib.parse.quote(html)
    title = "2026 가평 반려견 동반 숙소 추천 BEST 4: 북한강 뷰 독채 풀빌라부터 잔디마당 펜션까지"
    labels = "가평 반려견 숙소, 가평 애견동반 펜션, 가평 애견 풀빌라, 반려견 여행, 아토트립"
    desc = "2026년 최신 가평 반려견 동반 숙소 BEST 4 추천! 북한강 파노라마 뷰, 천연 잔디 오프리시 마당, 프라이빗 사계절 온수풀 비교 및 반려견 짐싸기 체크리스트 총정리."
    date_val = "2026. 9. 18."
    time_val = "오후 2:40"

    # Step 1: Open New Post editor
    print("[1] Opening New Post editor...")
    nav_script = '''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" then
                    tell t
                        set URL to "https://www.blogger.com/blog/post/edit/3287113241520886880"
                    end tell
                end if
            end repeat
        end repeat
    end tell
    '''
    subprocess.run(['osascript', '-e', nav_script])
    time.sleep(4.5)

    # Step 2: Set Title, Labels, Description & HTML
    print("[2] Setting post metadata & HTML...")
    inject_js = f'''(() => {{
        // Title
        const titleInput = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
        if (titleInput) {{
            titleInput.value = "{title}";
            titleInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            titleInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        // Labels
        const labelInput = document.querySelector("textarea[aria-label*='라벨'], input[aria-label*='라벨']");
        if (labelInput) {{
            labelInput.value = "{labels}";
            labelInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            labelInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        // Description
        const descHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("검색 설명"));
        if (descHeader && !document.querySelector("textarea[aria-label*='검색 설명']")) {{
            descHeader.click();
        }}
        const descInput = document.querySelector("textarea[aria-label*='검색 설명'], textarea[aria-label*='Search description']");
        if (descInput) {{
            descInput.value = "{desc}";
            descInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            descInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        // HTML
        const raw = decodeURIComponent("{encoded}");
        const ifr = document.querySelector("iframe.editable");
        if (ifr && ifr.contentDocument && ifr.contentDocument.body) {{
            ifr.contentDocument.body.innerHTML = raw;
            ifr.contentDocument.body.dispatchEvent(new Event("input", {{ bubbles: true }}));
            ifr.contentDocument.body.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}
        return "META_AND_HTML_SET";
    }})()'''

    escaped = inject_js.replace('\\', '\\\\').replace('"', '\\"')
    script2 = f'''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    tell t
                        return execute javascript "{escaped}"
                    end tell
                end if
            end repeat
        end repeat
    end tell
    '''
    r2 = subprocess.run(['osascript', '-e', script2], capture_output=True, text=True)
    print("  -> Inject:", r2.stdout.strip())
    time.sleep(2.0)

    # Step 3: Set Schedule Date & Time
    print(f"[3] Setting schedule to {date_val} {time_val}...")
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
        return "DATE_TIME_SET";
    }})()'''

    escaped_sched = sched_js.replace('\\', '\\\\').replace('"', '\\"')
    script3 = f'''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    tell t
                        return execute javascript "{escaped_sched}"
                    end tell
                end if
            end repeat
        end repeat
    end tell
    '''
    r3 = subprocess.run(['osascript', '-e', script3], capture_output=True, text=True)
    print("  -> Sched:", r3.stdout.strip())
    time.sleep(2.0)

    # Step 4: Click Publish / Schedule button
    print("[4] Clicking Publish / Schedule button...")
    click_js = '''(() => {
        const btn = document.querySelector("div.U26fgb.jPVgtf[aria-label*='게시']") || document.querySelector("div.U26fgb.jPVgtf[aria-label*='예약']") || Array.from(document.querySelectorAll("div[role='button']")).find(d => d.innerText && (d.innerText.includes("게시") || d.innerText.includes("예약")));
        if (btn) {
            btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            btn.click();
            return "CLICKED";
        }
        return "NO_BTN";
    })()'''
    escaped_click = click_js.replace('\\', '\\\\').replace('"', '\\"')
    script4 = f'''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    tell t
                        return execute javascript "{escaped_click}"
                    end tell
                end if
            end repeat
        end repeat
    end tell
    '''
    r4 = subprocess.run(['osascript', '-e', script4], capture_output=True, text=True)
    print("  -> Click:", r4.stdout.strip())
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
    escaped_conf = confirm_js.replace('\\', '\\\\').replace('"', '\\"')
    script5 = f'''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    tell t
                        return execute javascript "{escaped_conf}"
                    end tell
                end if
            end repeat
        end repeat
    end tell
    '''
    r5 = subprocess.run(['osascript', '-e', script5], capture_output=True, text=True)
    print("  -> Modal:", r5.stdout.strip())
    time.sleep(3.5)

    print("=== Test Gapyeong post creation done! ===")

if __name__ == "__main__":
    test_new_scheduled_post()
