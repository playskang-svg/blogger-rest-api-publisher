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
        const toolbar = document.querySelector(".I1Xpcc, div[role=toolbar], .gw7PYd");
        const allBtns = Array.from(document.querySelectorAll("[role=button], [role=menuitem]"));
        return JSON.stringify({
            toolbarText: toolbar ? toolbar.innerText : "NO_TB",
            btnCount: allBtns.length,
            sampleBtns: allBtns.slice(0, 20).map(b => b.getAttribute("aria-label") || b.innerText || b.className)
        });
    })()`});
    return res;
}
'''
print(run_jxa(jxa))
