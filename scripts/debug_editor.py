#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

jxa = '''
function run() {
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    var tab = null;
    for (var w = 0; w < wins.length; w++) {
        var tabs = wins[w].tabs();
        for (var t = 0; t < tabs.length; t++) {
            if (tabs[t].url().indexOf("3287113241520886880") !== -1) {
                tab = tabs[t];
                break;
            }
        }
        if (tab) break;
    }
    if (!tab) return "NO_TAB";

    var info = tab.execute({javascript: `(() => {
        const titleEl = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
        const cm = document.querySelector(".CodeMirror");
        const modeBtn = document.querySelector("[aria-label*='HTML 보기'], [aria-label*='작성 보기'], .gw7PYd");
        const editable = document.querySelector("[contenteditable=true]");
        return JSON.stringify({
            url: window.location.href,
            hasTitle: !!titleEl,
            hasCM: !!cm,
            hasEditable: !!editable,
            modeBtn: modeBtn ? (modeBtn.getAttribute("aria-label") || modeBtn.innerText) : "NONE"
        });
    })()`});
    return info;
}
'''

print(run_jxa(jxa))
