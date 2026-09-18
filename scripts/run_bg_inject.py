#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import urllib.parse
import time

def inject_main_world(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    encoded_html = urllib.parse.quote(html)

    jxa = f'''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];

    // 1. Set raw html attribute
    tab.execute({{javascript: `document.body.setAttribute("data-raw-html", decodeURIComponent("{encoded_html}"));`}});
    delay(0.5);

    // 2. Execute via tab.url in main world
    tab.url = "javascript:void((() => {{ const h = document.body.getAttribute('data-raw-html'); const cm = document.querySelector('.CodeMirror'); if (cm && cm.CodeMirror && h) {{ cm.CodeMirror.setValue(h); cm.CodeMirror.save(); document.body.setAttribute('data-inject-status', 'SUCCESS_' + h.length); }} else {{ document.body.setAttribute('data-inject-status', 'ERR_NO_CM_' + !!cm + '_' + !!(cm && cm.CodeMirror)); }} }})())";
    delay(1.5);

    var status = tab.execute({{javascript: "document.body.getAttribute('data-inject-status')"}});
    status;
    '''

    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    out = res.stdout.strip()
    print("STATUS:", out)

    # 3. Check CodeMirror text in tab
    check_js = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];
    var r = tab.execute({javascript: `(() => {
        const cm = document.querySelector(".CodeMirror");
        return JSON.stringify({
            textLen: cm ? cm.innerText.length : 0,
            snippet: cm ? cm.innerText.slice(0, 150) : ""
        });
    })()`});
    r;
    '''
    res2 = subprocess.run(['osascript', '-l', 'JavaScript', '-e', check_js], capture_output=True, text=True)
    print("CM CHECK:", res2.stdout.strip())

if __name__ == "__main__":
    inject_main_world("posts/20260918_gapyeong_dog_stay.html")
