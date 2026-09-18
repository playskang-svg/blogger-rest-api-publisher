#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import subprocess
import time

def test_paste():
    # 1. Copy to clipboard
    with open("posts/20260918_gapyeong_dog_stay.html", "r", encoding="utf-8") as f:
        html = f.read()

    p = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
    p.communicate(html.encode("utf-8"))
    print("[1] Copied to clipboard, len:", len(html))

    # 2. Ensure HTML view & focus textarea
    focus_js = """
    (() => {
        const toggleBtn = document.querySelector("[aria-label*='보기 전환']");
        const cm = document.querySelector(".CodeMirror");
        if (!cm || window.getComputedStyle(cm).display === "none") {
            if (toggleBtn) {
                toggleBtn.click();
                const htmlItem = Array.from(document.querySelectorAll("div.MocG8c")).find(d => d.innerText.includes("HTML 보기"));
                if (htmlItem) htmlItem.click();
            }
        }
        const activeCm = document.querySelector(".CodeMirror");
        const ta = activeCm ? activeCm.querySelector("textarea") : null;
        if (ta) {
            ta.focus();
            return "FOCUSED_CM_TA";
        }
        return "NO_CM_TA";
    })()
    """
    res_focus = exec_js(focus_js)
    print("[2] Focus res:", res_focus)
    time.sleep(1.0)

    # 3. Off-screen paste with System Events
    as_paste = '''
    tell application "Google Chrome"
        set w to window 1
        set origBounds to bounds of w
        set bounds of w to {-3000, -3000, -1560, -2160}
        activate
    end tell
    delay 0.5
    tell application "System Events"
        keystroke "a" using command down
        delay 0.3
        keystroke "v" using command down
        delay 1.0
        keystroke "s" using command down
    end tell
    delay 1.0
    tell application "Google Chrome"
        set bounds of window 1 to origBounds
    end tell
    '''
    subprocess.run(['osascript', '-e', as_paste])
    print("[3] Pasted and saved via Cmd+V / Cmd+S")
    time.sleep(3.0)

    # 4. Check CodeMirror line count and text snippet
    check_js = """
    (() => {
        const cm = document.querySelector(".CodeMirror");
        const lines = cm ? cm.querySelectorAll(".CodeMirror-line") : [];
        return JSON.stringify({
            lineCount: lines.length,
            snippet: cm ? cm.innerText.slice(0, 200) : ""
        });
    })()
    """
    print("[4] CodeMirror content check:\n", exec_js(check_js))

if __name__ == "__main__":
    test_paste()
