#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import time

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

jxa = '''
function run() {
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    var tab = wins[1].tabs()[2];

    // Click "새 글"
    var clickNew = tab.execute({javascript: `(() => {
        const btn = Array.from(document.querySelectorAll("a, button, div[role=button]")).find(e => e.innerText && e.innerText.includes("새 글"));
        if (btn) {
            btn.click();
            return "CLICKED_NEW";
        }
        return "NOT_FOUND";
    })()`});

    delay(4.0);

    // Check DOM state
    var domState = tab.execute({javascript: `(() => {
        const title = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
        const cm = document.querySelector(".CodeMirror");
        const switchBtn = document.querySelector(".gw7PYd") || Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && (b.innerText.includes("작성 보기") || b.innerText.includes("HTML 보기")));
        const editable = document.querySelector(".editable, [contenteditable=true]");
        return JSON.stringify({
            url: window.location.href,
            hasTitle: !!title,
            hasCM: !!cm,
            hasEditable: !!editable,
            switchBtnText: switchBtn ? (switchBtn.getAttribute("aria-label") || switchBtn.innerText) : "NONE"
        });
    })()`});

    return clickNew + " | " + domState;
}
'''

print(run_jxa(jxa))
