#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import subprocess
import time

def check_editor():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    tab.execute({javascript: `(() => {
        const btns = Array.from(document.querySelectorAll("button, [role=button], .U26fgb")).map(b => ({
            text: (b.innerText || "").trim(),
            aria: b.getAttribute("aria-label") || "",
            cls: b.className
        })).filter(b => b.text || b.aria);
        return JSON.stringify(btns);
    })()`});
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    out = res.stdout.strip()
    try:
        data = json.loads(out)
        for b in data:
            if any(k in b['text'] or k in b['aria'] for k in ['초안', '게시', '업데이트', '예약', '되돌리기']):
                print("ACTION_BTN:", b)
    except Exception as e:
        print("PARSE_ERR:", e, out[:300])

if __name__ == "__main__":
    check_editor()
