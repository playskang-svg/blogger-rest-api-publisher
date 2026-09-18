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
        const title = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
        const cm = document.querySelector(".CodeMirror");
        const dateInput = document.querySelector("input[aria-label*='날짜']");
        const timeInput = document.querySelector("input[aria-label*='시간']");
        const bodyText = document.body.innerText;
        return JSON.stringify({
            title: title ? title.value : "NO_TITLE",
            hasCM: !!cm,
            date: dateInput ? dateInput.value : "NO_DATE",
            time: timeInput ? timeInput.value : "NO_TIME",
            previewExcerpt: bodyText.slice(bodyText.indexOf("2026"), bodyText.indexOf("2026") + 200)
        });
    })()`});
    return res;
}
'''
print(run_jxa(jxa))
