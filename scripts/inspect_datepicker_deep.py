#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import time

def inspect_date_picker():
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

        tab.url = "https://www.blogger.com/blog/post/edit/3287113241520886880";
        delay(4.0);

        var res = tab.execute({javascript: `(() => {
            // Click "게시 날짜" sidebar item
            const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
            if (dateHeader) dateHeader.click();

            // Find custom radio
            const radios = Array.from(document.querySelectorAll("[role=radio], input[type=radio]"));
            const customRadio = radios.find(r => (r.innerText && r.innerText.includes("날짜 및 시간 설정")) || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
            if (customRadio) customRadio.click();

            const inputs = Array.from(document.querySelectorAll("input")).map(inp => ({
                aria: inp.getAttribute("aria-label"),
                type: inp.type,
                val: inp.value,
                cls: inp.className,
                placeholder: inp.placeholder
            }));

            // Check if there is a calendar popup or date picker trigger
            const calendarBtns = Array.from(document.querySelectorAll("div[role=button], button")).filter(b => b.getAttribute("aria-label") && b.getAttribute("aria-label").includes("달력") || b.innerText.includes("달력") || b.querySelector("svg, i"));

            return {
                inputs: inputs,
                calendarBtns: calendarBtns.slice(0, 10).map(b => ({
                    aria: b.getAttribute("aria-label"),
                    txt: b.innerText
                }))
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
    inspect_date_picker()
