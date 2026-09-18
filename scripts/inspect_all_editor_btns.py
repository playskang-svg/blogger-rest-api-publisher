#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def inspect_btns():
    script = '''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    tell t
                        set js to "(() => {
                            const all = Array.from(document.querySelectorAll('button, [role=button], .U26fgb')).map(b => ({
                                txt: (b.innerText || '').trim().replace(/\\n/g, ' '),
                                aria: b.getAttribute('aria-label') || '',
                                cls: b.className
                            }));
                            return JSON.stringify(all);
                        })()"
                        return execute javascript js
                    end tell
                end if
            end repeat
        end repeat
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    out = res.stdout.strip()
    try:
        data = json.loads(out)
        for i, b in enumerate(data):
            if any(k in b['txt'] or k in b['aria'] for k in ['게시', '예약', '저장', '미리보기', '확인']):
                print(f"[{i}] {b}")
    except Exception as e:
        print("ERR:", e, out[:300])

if __name__ == "__main__":
    inspect_btns()
