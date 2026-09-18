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
    var tab = chrome.windows[1].tabs[2];

    var clickRes = tab.execute({javascript: `(() => {
        const row = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d")).find(r => r.innerText && r.innerText.includes("2026 거제"));
        if (row) {
            const titleLink = row.querySelector("a, .oM7jbe") || row;
            titleLink.click();
            return "CLICKED_GEOJE";
        }
        return "NO_ROW";
    })()`});
    delay(4.0);

    var info = tab.execute({javascript: `(() => {
        const ifr = document.querySelector("iframe.editable");
        const body = ifr && ifr.contentDocument ? ifr.contentDocument.body : document.querySelector("[contenteditable=true]");
        const imgs = body ? Array.from(body.querySelectorAll("img")).map(i => ({ srcPrefix: i.src.slice(0, 40), alt: i.alt })) : [];
        return JSON.stringify({
            url: window.location.href,
            title: document.querySelector("input.Fdco1c") ? document.querySelector("input.Fdco1c").value : "NO_TITLE",
            hasBody: !!body,
            bodyLength: body ? body.innerHTML.length : 0,
            imgs: imgs
        });
    })()`});

    return clickRes + " | " + info;
}
'''
print(run_jxa(jxa))
