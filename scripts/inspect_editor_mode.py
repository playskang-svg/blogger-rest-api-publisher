#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

jxa = '''
function run() {
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    var res = tab.execute({javascript: `(() => {
        const btns = Array.from(document.querySelectorAll("div[role=button], button"));
        const modeBtns = btns.filter(b => {
            const txt = b.innerText || b.getAttribute("aria-label") || "";
            return txt.includes("HTML") || txt.includes("작성");
        });
        return JSON.stringify(modeBtns.map(b => ({
            text: b.innerText,
            ariaLabel: b.getAttribute("aria-label"),
            classes: b.className
        })));
    })()`});
    return res;
}
'''
print(run_jxa(jxa))
