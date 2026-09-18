#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import subprocess
import time

def check_list_actions():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    tab.url = "https://www.blogger.com/blog/posts/3287113241520886880";
    delay(3.0);
    tab.execute({javascript: `(() => {
        const rows = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d"));
        const firstRow = rows[0];
        if (!firstRow) return "NO_ROW";
        const allBtns = Array.from(firstRow.querySelectorAll("[role=button], button, a")).map(b => ({
            aria: b.getAttribute("aria-label"),
            title: b.getAttribute("title"),
            text: b.innerText,
            cls: b.className
        }));
        return JSON.stringify(allBtns);
    })()`});
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("ROW_BTNS:", res.stdout.strip())

if __name__ == "__main__":
    check_list_actions()
