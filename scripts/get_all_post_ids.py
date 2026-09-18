#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_post_ids():
    script = '''
    tell application "Google Chrome"
        set foundTab to missing value
        set foundWin to missing value
        repeat with w in windows
            repeat with t in tabs of w
                if URL of t contains "3287113241520886880" then
                    set foundTab to t
                    set foundWin to w
                    exit repeat
                end if
            end repeat
            if foundTab is not missing value then exit repeat
        end repeat

        if foundTab is missing value then
            return "NO_TAB"
        end if

        set origBounds to bounds of foundWin
        set bounds of foundWin to {-3000, -3000, -1560, -2160}

        set URL of foundTab to "https://www.blogger.com/blog/posts/3287113241520886880"
        delay 4.0

        set js to "(() => {
            const links = Array.from(document.querySelectorAll('a[href*=\\"post/edit/\\"]'));
            const res = [];
            for (let a of links) {
                const m = a.href.match(/post\\/edit\\/\\d+\\/(\\d+)/);
                if (m) {
                    const row = a.closest('div[role=row], .yGrhUb, .O1zJ9d, .ILb7Ne, .A482Ze') || a.parentElement;
                    res.push({
                        id: m[1],
                        href: a.href,
                        text: (row ? row.innerText : a.innerText).replace(/\\n/g, ' -- ')
                    });
                }
            }
            return JSON.stringify(res);
        })()"

        set resultText to execute foundTab javascript js
        set bounds of foundWin to origBounds
        return resultText
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    out = res.stdout.strip()
    return out

if __name__ == "__main__":
    r = get_post_ids()
    print("RES:\n", r)
