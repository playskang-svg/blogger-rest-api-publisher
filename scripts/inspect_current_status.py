#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import subprocess

def inspect_all_status():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    tab.execute({javascript: `(() => {
        const rows = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d"));
        const regions = ["가평", "강릉", "양양", "경주", "태안", "여수", "포천", "남해", "평창", "거제"];
        const res = [];
        for (let r of rows) {
            const txt = r.innerText || "";
            const reg = regions.find(re => txt.includes(re));
            if (reg) {
                const isDraft = txt.includes("임시보관");
                const isPub = txt.includes("게시됨");
                const isSched = txt.includes("게시 예정");
                res.push({
                    region: reg,
                    status: isDraft ? "임시보관" : (isSched ? "게시 예정" : (isPub ? "게시됨" : "기타")),
                    fullSnippet: txt.split("\\n").slice(0, 3).join(" | ")
                });
            }
        }
        return JSON.stringify(res);
    })()`});
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("STATUSES:", res.stdout.strip())

if __name__ == "__main__":
    inspect_all_status()
