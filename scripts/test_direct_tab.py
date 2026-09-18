#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def test_direct_tab():
    jxa = '''
    function run() {
        var chrome = Application("Google Chrome");
        var tab = null;
        for (var w = 0; w < chrome.windows.length; w++) {
            for (var t = 0; t < chrome.windows[w].tabs.length; t++) {
                if (chrome.windows[w].tabs[t].url().indexOf("3287113241520886880") !== -1) {
                    tab = chrome.windows[w].tabs[t];
                    break;
                }
            }
            if (tab) break;
        }
        if (!tab) return "NO_TAB";
        
        var txt = tab.execute({javascript: `(() => {
            const lines = document.body.innerText.split("\\n");
            const countLine = lines.find(l => l.includes("게시됨") || l.includes("임시보관") || l.includes("게시 예정"));
            const posts = lines.filter(l => l.includes("2026") && l.includes("반려견 동반 숙소"));
            return countLine + " ||| " + posts.slice(0, 10).join(" === ");
        })()`});
        return txt;
    }
    run();
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("DIRECT_TAB_RESULT:", res.stdout.strip())

if __name__ == "__main__":
    test_direct_tab()
