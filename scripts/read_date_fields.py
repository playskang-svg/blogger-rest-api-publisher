#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def read_fields():
    js = """
    (() => {
        const dIn = document.querySelector("input[aria-label*='날짜']");
        const tIn = document.querySelector("input[aria-label*='시간']");
        const btn = document.querySelector("div.U26fgb.jPVgtf[aria-label*='게시']") || document.querySelector("div.U26fgb.jPVgtf[aria-label*='업데이트']");
        return 'DATE: ' + (dIn ? dIn.value : 'NO_D') + ' | TIME: ' + (tIn ? tIn.value : 'NO_T') + ' | BTN: ' + (btn ? (btn.innerText || btn.getAttribute('aria-label')) : 'NO_BTN');
    })()
    """
    escaped = js.replace('\\', '\\\\').replace('"', '\\"')
    script = f'''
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
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    print("OUTPUT:", res.stdout.strip())

if __name__ == "__main__":
    read_fields()
