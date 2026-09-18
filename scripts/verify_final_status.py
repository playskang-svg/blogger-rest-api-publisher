#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import time

def verify():
    # Navigate to post list
    jxa_nav = '''
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    for (var w = 0; w < wins.length; w++) {
        var tabs = wins[w].tabs();
        for (var t = 0; t < tabs.length; t++) {
            if (tabs[t].url().indexOf("3287113241520886880") !== -1) {
                tabs[t].url = "https://www.blogger.com/blog/posts/3287113241520886880";
                break;
            }
        }
    }
    '''
    subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa_nav])
    time.sleep(4.0)

    # Check status
    jxa_check = '''
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    var out = null;
    for (var w = 0; w < wins.length; w++) {
        var tabs = wins[w].tabs();
        for (var t = 0; t < tabs.length; t++) {
            if (tabs[t].url().indexOf("3287113241520886880") !== -1) {
                out = tabs[t].execute({javascript: `(() => {
                    const text = document.body.innerText;
                    const countMatch = text.match(/(전체\\(\\d+개\\)[\\s\\S]*?휴지통\\(\\d+개\\))/);
                    const rows = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d"));
                    const items = [];
                    for (let r of rows) {
                        const txt = r.innerText || "";
                        if (txt.includes("2026") && txt.includes("반려견 동반 숙소")) {
                            const lines = txt.split("\\n").map(s => s.trim()).filter(Boolean);
                            items.push({
                                title: lines[0] || "",
                                status: txt.includes("게시 예정") ? "게시 예정" : (txt.includes("임시보관") ? "임시보관" : (txt.includes("게시됨") ? "게시됨" : "기타")),
                                snippet: lines.slice(0, 4).join(" | ")
                            });
                        }
                    }
                    return JSON.stringify({
                        counts: countMatch ? countMatch[1] : "",
                        items: items
                    });
                })()`});
                break;
            }
        }
        if (out) break;
    }
    out;
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa_check], capture_output=True, text=True)
    out = res.stdout.strip()
    try:
        data = json.loads(out)
        print("\n=== [BLOGGER STATUS COUNTS] ===")
        print(data.get("counts", ""))
        print("\n=== [POST SCHEDULE STATUSES] ===")
        for it in data.get("items", []):
            print(f"[{it['status']}] {it['title']} ({it['snippet']})")
    except Exception as e:
        print("RAW_OUTPUT:", out)

    # Restore window 0 bounds to original on-screen position
    jxa_restore = '''
    var chrome = Application("Google Chrome");
    chrome.windows[0].bounds = {x: 0, y: 29, width: 1440, height: 840};
    '''
    subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa_restore])
    print("\n[WINDOW RESTORED] Chrome window bounds restored cleanly.")

if __name__ == "__main__":
    verify()
