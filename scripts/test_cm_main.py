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
    tab.url = 'javascript:void((() => { const cm = document.querySelector(".CodeMirror"); if (cm && cm.CodeMirror) { cm.CodeMirror.setValue("<h1>TEST SUCCESS</h1>"); cm.CodeMirror.save(); document.body.setAttribute("data-test-cm", "SUCCESS"); } else { document.body.setAttribute("data-test-cm", "FAIL"); } })())';
    delay(1.5);
    return tab.execute({javascript: 'document.body.getAttribute("data-test-cm")'});
}
'''
print(run_jxa(jxa))
