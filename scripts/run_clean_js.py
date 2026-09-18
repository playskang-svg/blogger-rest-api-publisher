#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import base64
import json

def exec_js(js_code):
    b64 = base64.b64encode(js_code.encode("utf-8")).decode("utf-8")
    jxa = f'''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];
    var r = tab.execute({{javascript: "eval(decodeURIComponent(escape(atob('{b64}'))))"}});
    r;
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    return res.stdout.strip()

if __name__ == "__main__":
    test_js = """
    (() => {
        const text = document.body.innerText;
        const match = text.match(/(전체\\(\\d+개\\)[\\s\\S]*?휴지통\\(\\d+개\\))/);
        const titles = Array.from(document.querySelectorAll("a[href*='/post/edit/']")).map(a => a.innerText.trim()).filter(Boolean);
        return JSON.stringify({
            counts: match ? match[1] : "",
            titles: titles.slice(0, 12)
        });
    })()
    """
    out = exec_js(test_js)
    print("OUTPUT:", out)
