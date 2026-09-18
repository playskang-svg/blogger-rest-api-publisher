#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import time
import urllib.parse

def test_update_geoje():
    post_id = "1525309022248788633"
    html_path = "/Users/sgk/Posting/Blogger/posts/20260918_geoje_dog_stay.html"
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    encoded_html = urllib.parse.quote(html_content)
    target_url = f"https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}"

    script = f'''
    tell application "Google Chrome"
        tell tab 3 of window 1
            set URL to "{target_url}"
            delay 4.0

            -- 1. Inject HTML into Compose iframe
            set injectJs to "(() => {{
                const raw = decodeURIComponent('{encoded_html}');
                const ifr = document.querySelector('iframe.editable');
                const target = ifr && ifr.contentDocument ? ifr.contentDocument.body : document.querySelector('[contenteditable=true]');
                if (target) {{
                    target.innerHTML = raw;
                    target.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    target.dispatchEvent(new Event('change', {{ bubbles: true }}));
                    return 'INJECTED';
                }}
                return 'NO_TARGET';
            }})()"
            set res1 to execute javascript injectJs
            delay 1.5

            -- 2. Set Schedule Date & Time
            set scheduleJs to "(() => {{
                const dateHeader = Array.from(document.querySelectorAll('div[role=button]')).find(b => b.innerText && b.innerText.includes('게시 날짜'));
                if (dateHeader && !dateHeader.parentElement.innerText.includes('날짜 및 시간 설정')) {{
                    dateHeader.click();
                }}

                const customRadio = Array.from(document.querySelectorAll('[role=radio], input[type=radio]')).find(r => (r.innerText && r.innerText.includes('날짜 및 시간 설정')) || (r.parentElement && r.parentElement.innerText.includes('날짜 및 시간 설정')));
                if (customRadio) customRadio.click();

                const dateInput = document.querySelector(\\\"input[aria-label*='날짜']\\\");
                if (dateInput) {{
                    dateInput.value = '2026. 9. 20.';
                    dateInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    dateInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}

                const timeInput = document.querySelector(\\\"input[aria-label*='시간']\\\");
                if (timeInput) {{
                    timeInput.value = '오후 1:40';
                    timeInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    timeInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}
                return 'SCHEDULE_SET';
            }})()"
            set res2 to execute javascript scheduleJs
            delay 1.5

            -- 3. Click Publish / Schedule button
            set clickJs to "(() => {{
                const btn = Array.from(document.querySelectorAll('div[role=button], button')).find(b => {{
                    const t = (b.innerText || '').trim();
                    const a = b.getAttribute('aria-label') || '';
                    return t === '게시' || t === '예약' || a === '게시' || a === '예약';
                }});
                if (btn) {{
                    btn.dispatchEvent(new MouseEvent('mousedown', {{ bubbles: true, cancelable: true }}));
                    btn.dispatchEvent(new MouseEvent('mouseup', {{ bubbles: true, cancelable: true }}));
                    btn.click();
                    return 'CLICKED_ACTION';
                }}
                return 'NO_ACTION_BTN';
            }})()"
            set res3 to execute javascript clickJs
            delay 2.0

            -- 4. Confirm in modal
            set confirmJs to "(() => {{
                const confirmBtn = Array.from(document.querySelectorAll('div[role=button], button')).find(b => {{
                    const txt = (b.innerText || '').trim();
                    return txt === '확인' || txt === '게시' || txt === '예약';
                }});
                if (confirmBtn) {{
                    confirmBtn.dispatchEvent(new MouseEvent('mousedown', {{ bubbles: true, cancelable: true }}));
                    confirmBtn.dispatchEvent(new MouseEvent('mouseup', {{ bubbles: true, cancelable: true }}));
                    confirmBtn.click();
                    return 'CONFIRMED';
                }}
                return 'NO_MODAL';
            }})()"
            set res4 to execute javascript confirmJs
            delay 3.0

            return res1 & ' | ' & res2 & ' | ' & res3 & ' | ' & res4
        end tell
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    print("GEOJE_RESULT:", res.stdout.strip())

if __name__ == "__main__":
    test_update_geoje()
