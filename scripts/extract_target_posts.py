#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_posts():
    jxa = '''
    function run() {
        var chrome = Application("Google Chrome");
        var win = chrome.windows[0];
        var origBounds = win.bounds();
        win.bounds = {x: -3000, y: -3000, width: 1440, height: 840};

        var tab = win.tabs[1];

        var res = tab.execute({javascript: `(() => {
            const links = Array.from(document.querySelectorAll("a")).filter(a => a.href && a.href.includes("/post/edit/"));
            return JSON.stringify(links.map(a => ({
                href: a.href,
                text: a.innerText || a.getAttribute("aria-label") || ""
            })));
        })()`});

        win.bounds = origBounds;
        return res;
    }
    run();
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    return res.stdout.strip()

if __name__ == "__main__":
    out = get_posts()
    print("RESULT:", out)
