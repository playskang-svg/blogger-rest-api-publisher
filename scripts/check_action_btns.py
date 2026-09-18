#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def check_btns():
    jxa = '''
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    var res = null;
    for (var w = 0; w < wins.length; w++) {
        var tabs = wins[w].tabs();
        for (var t = 0; t < tabs.length; t++) {
            if (tabs[t].url().indexOf("post/edit/3287113241520886880") !== -1) {
                res = tabs[t].execute({javascript: `(() => {
                    const btns = Array.from(document.querySelectorAll("button, [role=button], .U26fgb")).map(b => ({
                        t: (b.innerText || "").trim(),
                        a: b.getAttribute("aria-label") || "",
                        c: b.className
                    }));
                    return JSON.stringify(btns.filter(b => b.t.includes("게시") || b.t.includes("예약") || b.t.includes("업데이트") || b.a.includes("게시") || b.a.includes("예약") || b.a.includes("업데이트")));
                })()`});
                break;
            }
        }
        if (res) break;
    }
    res;
    '''
    r = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("BUTTONS:", r.stdout.strip())

if __name__ == "__main__":
    check_btns()
