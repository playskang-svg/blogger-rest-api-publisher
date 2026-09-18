#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_draft_posts():
    script = '''
    tell application "Google Chrome"
        tell tab 3 of window 5
            set js to "(() => {
                const links = Array.from(document.querySelectorAll('a'));
                const res = [];
                for (let a of links) {
                    if (a.href && a.href.includes('post/edit')) {
                        const row = a.closest('div[role=row], .yGrhUb, .O1zJ9d') || a.parentElement;
                        const txt = row ? row.innerText : '';
                        if (txt.includes('임시보관')) {
                            const m = a.href.match(/post\\/edit\\/\\d+\\/(\\d+)/);
                            if (m) {
                                res.push(m[1] + ':::' + txt.split('\\n')[0].trim());
                            }
                        }
                    }
                }
                return res.join(' ||| ');
            })()"
            return execute javascript js
        end tell
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    out = res.stdout.strip()
    print("DRAFTS:", out)

if __name__ == "__main__":
    get_draft_posts()
