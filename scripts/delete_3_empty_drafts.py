#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import time

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

def delete_one():
    jxa = '''
    function run() {
        var chrome = Application("Google Chrome");
        var wins = chrome.windows();
        var tab = null;
        for (var w = 0; w < wins.length; w++) {
            var tabs = wins[w].tabs();
            for (var t = 0; t < tabs.length; t++) {
                if (tabs[t].url().indexOf("3287113241520886880") !== -1) {
                    tab = tabs[t];
                    break;
                }
            }
            if (tab) break;
        }
        if (!tab) return "NO_TAB";

        var clickTrash = tab.execute({javascript: `(() => {
            const rows = Array.from(document.querySelectorAll(".yGrhUb, div[role=row], .O1zJ9d"));
            for (let r of rows) {
                if (r.innerText && r.innerText.includes("(제목 없음)") && r.innerText.includes("임시보관")) {
                    const btn = Array.from(r.querySelectorAll("[role=button], button")).find(b => (b.getAttribute("aria-label") || b.innerText || "").includes("이 글 삭제"));
                    if (btn) {
                        btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                        btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                        btn.click();
                        return "CLICKED_DELETE_ON_ROW";
                    }
                }
            }
            return "NOT_FOUND";
        })()`});

        delay(1.5);

        var confirmRes = tab.execute({javascript: `(() => {
            const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
                const txt = (b.innerText || "").trim();
                return txt === "휴지통으로 이동" || txt === "삭제" || txt === "글 삭제" || txt === "확인";
            });
            if (confirmBtn) {
                confirmBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                confirmBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                confirmBtn.click();
                return "CONFIRMED";
            }
            return "NO_MODAL";
        })()`});

        delay(2.0);
        return clickTrash + " -> " + confirmRes;
    }
    '''
    return run_jxa(jxa)

def main():
    print("Deleting 3 empty drafts one by one...")
    for i in range(3):
        res = delete_one()
        print(f"[{i+1}/3] {res}")
        time.sleep(2)

if __name__ == "__main__":
    main()
