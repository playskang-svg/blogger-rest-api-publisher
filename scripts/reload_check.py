#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import subprocess
import time

def reload_and_check():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    tab.reload();
    delay(4.0);
    var res = tab.execute({javascript: `(() => {
        const lines = document.body.innerText.split("\\n").filter(l => l.includes("반려견 동반 숙소") || l.includes("임시보관") || l.includes("게시됨") || l.includes("게시 예정"));
        return JSON.stringify(lines.slice(0, 40));
    })()`});
    res;
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    out = res.stdout.strip()
    try:
        data = json.loads(out)
        for d in data:
            print("LINE:", d)
    except Exception as e:
        print("RAW:", out)

if __name__ == "__main__":
    reload_and_check()
