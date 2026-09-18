#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_draft_posts():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[4].tabs[2];
    var res = tab.execute({javascript: `(() => {
        const rows = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d"));
        const out = [];
        for (let r of rows) {
            const txt = r.innerText || "";
            if (txt.includes("임시보관")) {
                const link = r.querySelector("a[href*='post/edit']");
                if (link) {
                    const m = link.href.match(/post\\/edit\\/\\d+\\/(\\d+)/);
                    if (m) {
                        out.push({ id: m[1], title: txt.split("\\n")[0].trim() });
                    }
                }
            }
        }
        return JSON.stringify(out);
    })()`});
    res;
    '''
    cmd = ['osascript', '-l', 'JavaScript', '-e', jxa]
    res = subprocess.run(cmd, capture_output=True, text=True)
    out = res.stdout.strip()
    print("DRAFTS:", out)

if __name__ == "__main__":
    get_draft_posts()
