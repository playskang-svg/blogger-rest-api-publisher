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
        const switchBtn = document.querySelector(".gw7PYd");
        if (switchBtn) {
            switchBtn.click();
            return "SWITCH_CLICKED";
        }
        return "NO_SWITCH";
    })()`});
    delay(1.0);

    var menuRes = tab.execute({javascript: `(() => {
        const htmlOpt = document.querySelector("[data-value='html']");
        if (htmlOpt) {
            htmlOpt.click();
            return "HTML_OPT_CLICKED";
        }
        return "NO_HTML_OPT";
    })()`});

    delay(1.5);
    var cmCheck = tab.execute({javascript: `(() => {
        const cm = document.querySelector(".CodeMirror");
        return cm && cm.CodeMirror ? "CM_READY" : "NO_CM";
    })()`});

    return res + " -> " + menuRes + " -> " + cmCheck;
}
'''
print(run_jxa(jxa))
