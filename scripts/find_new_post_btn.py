#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def check_new_post_button():
    jxa = '''
    function run() {
        var chrome = Application("Google Chrome");
        var tab = null;
        var win = null;
        for (var w = 0; w < chrome.windows.length; w++) {
            for (var t = 0; t < chrome.windows[w].tabs.length; t++) {
                var u = chrome.windows[w].tabs[t].url();
                if (u.indexOf("3287113241520886880") !== -1) {
                    tab = chrome.windows[w].tabs[t];
                    win = chrome.windows[w];
                    break;
                }
            }
            if (tab) break;
        }
        if (!tab) return JSON.stringify({err: "NO_TAB"});

        var origBounds = win.bounds();
        win.bounds = {x: -3000, y: -3000, width: 1440, height: 840};

        tab.url = "https://www.blogger.com/blog/posts/3287113241520886880";
        delay(4.0);

        var res = tab.execute({javascript: `(() => {
            const allLinks = Array.from(document.querySelectorAll("a, button, [role=button]")).map(el => ({
                tag: el.tagName,
                href: el.href || "",
                txt: (el.innerText || "").trim().replace(/\\n/g, " "),
                aria: el.getAttribute("aria-label") || "",
                cls: el.className
            }));
            const newPost = allLinks.filter(l => l.txt.includes("새 글") || l.aria.includes("새 글") || l.href.includes("post/edit") || l.href.includes("create"));
            return {
                newPost: newPost,
                sampleLinks: allLinks.slice(0, 20)
            };
        })()`});

        win.bounds = origBounds;
        return JSON.stringify(res);
    }
    run();
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("RES:", res.stdout.strip())

if __name__ == "__main__":
    check_new_post_button()
