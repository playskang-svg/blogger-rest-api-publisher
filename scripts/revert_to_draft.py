#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import subprocess
import time

REGIONS = ["가평", "강릉", "양양", "경주", "태안", "여수", "포천", "남해", "평창", "거제"]

def revert_10_posts_to_draft():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    tab.url = "https://www.blogger.com/blog/posts/3287113241520886880";
    delay(3.0);
    var reverted = tab.execute({javascript: `(() => {
        const regions = ["가평", "강릉", "양양", "경주", "태안", "여수", "포천", "남해", "평창", "거제"];
        const rows = Array.from(document.querySelectorAll("div[role=row], .yGrhUb, .O1zJ9d"));
        const results = [];
        for (let r of rows) {
            const txt = r.innerText || "";
            // Check if this row is one of our 10 posts and currently "게시됨"
            const matchRegion = regions.find(reg => txt.includes(reg) && txt.includes("반려견 동반 숙소"));
            if (matchRegion && txt.includes("게시됨")) {
                const revertBtn = r.querySelector("[aria-label*='초안으로 되돌리기']");
                if (revertBtn) {
                    revertBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                    revertBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                    revertBtn.click();
                    results.push(matchRegion + ": REVERTED_CLICKED");
                } else {
                    results.push(matchRegion + ": NO_BTN");
                }
            }
        }
        return JSON.stringify(results);
    })()`});
    reverted;
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("REVERT_RESULTS:", res.stdout.strip())

if __name__ == "__main__":
    revert_10_posts_to_draft()
