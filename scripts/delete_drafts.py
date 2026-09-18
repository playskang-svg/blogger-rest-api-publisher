#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import time

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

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

    // 1. Select all empty draft checkboxes
    var selectRes = tab.execute({javascript: `(() => {
        const rows = Array.from(document.querySelectorAll("div[role=row], .O1zJ9d, div[role=listitem]"));
        let count = 0;
        rows.forEach(r => {
            if (r.innerText && r.innerText.includes("임시보관") && r.innerText.includes("(제목 없음)")) {
                const cb = r.querySelector("div[role=checkbox], input[type=checkbox]");
                if (cb && cb.getAttribute("aria-checked") !== "true") {
                    cb.click();
                    count++;
                }
            }
        });
        return "SELECTED_" + count;
    })()`});

    delay(1.5);

    // 2. Click the trash icon in toolbar
    var clickTrash = tab.execute({javascript: `(() => {
        const btn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
            const lbl = b.getAttribute("aria-label") || b.innerText || "";
            return lbl.includes("선택한 글을 휴지통으로 이동") || lbl.includes("휴지통으로 이동");
        });
        if (btn) {
            btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            btn.click();
            return "CLICKED_TRASH";
        }
        return "NO_TRASH_BTN";
    })()`});

    delay(2.0);

    // 3. Confirm modal if any
    var confirmRes = tab.execute({javascript: `(() => {
        const btns = Array.from(document.querySelectorAll("div[role=button], button"));
        const confirmBtn = btns.find(b => {
            const txt = (b.innerText || "").trim();
            return txt === "휴지통으로 이동" || txt === "삭제" || txt === "확인" || txt === "글 삭제";
        });
        if (confirmBtn) {
            confirmBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            confirmBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            confirmBtn.click();
            return "CONFIRMED";
        }
        return "NO_MODAL_OR_ALREADY_DELETED";
    })()`});

    delay(2.0);
    return selectRes + " | " + clickTrash + " | " + confirmRes;
}
'''

print(run_jxa(jxa))
