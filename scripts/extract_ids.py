#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_post_ids():
    script = '''
    tell application "Google Chrome"
        tell tab 3 of window 1
            set js to "(() => {
                const links = Array.from(document.querySelectorAll('a[href*=post\\\\/edit]'));
                const res = [];
                for (let a of links) {
                    const m = a.href.match(/post\\/edit\\/\\d+\\/(\\d+)/);
                    if (m) {
                        const row = a.closest('div[role=row], .yGrhUb, .O1zJ9d') || a.parentElement;
                        res.push({
                            id: m[1],
                            text: (row ? row.innerText : a.innerText).split('\\n')[0].trim()
                        });
                    }
                }
                return JSON.stringify(res);
            })()"
            return execute javascript js
        end tell
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    out = res.stdout.strip()
    print("OUTPUT:", out)

if __name__ == "__main__":
    get_post_ids()
