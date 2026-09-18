#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import time

def open_new_post():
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

        // click new post button on posts list
        var clickRes = tab.execute({javascript: `(() => {
            const btn = Array.from(document.querySelectorAll("a, button, div[role=button]")).find(e => (e.innerText && e.innerText.includes("새 글")) || (e.getAttribute("aria-label") && e.getAttribute("aria-label").includes("새 글")));
            if (btn) {
                btn.click();
                return "CLICKED_NEW_POST";
            }
            // fallback: window.location.href
            window.location.href = "https://www.blogger.com/blog/post/edit/3287113241520886880";
            return "NAVIGATED";
        })()`});

        delay(6.0);

        var pageInfo = tab.execute({javascript: `(() => {
            return {
                url: window.location.href,
                title: document.title,
                inputs: Array.from(document.querySelectorAll("input, textarea")).map(i => ({
                    aria: i.getAttribute("aria-label"),
                    val: i.value,
                    cls: i.className
                }))
            };
        })()`});

        win.bounds = origBounds;
        return JSON.stringify({clickRes: clickRes, pageInfo: pageInfo});
    }
    run();
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("RES:", res.stdout.strip())

if __name__ == "__main__":
    open_new_post()
