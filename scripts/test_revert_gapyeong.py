#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import time

def test_revert():
    js_click = """
    (() => {
        const item = document.querySelector("div.yGrhUb[role=listitem]");
        if (!item) return "NO_ITEM";
        const btn = item.querySelector("[aria-label*='초안으로 되돌리기']");
        if (!btn) return "NO_DRAFT_BTN";
        btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
        btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
        btn.click();
        return "CLICKED_DRAFT";
    })()
    """
    res = exec_js(js_click)
    print("CLICK RES:", res)
    time.sleep(3.0)

    js_check = """
    (() => {
        const item = document.querySelector("div.yGrhUb[role=listitem]");
        const statusEl = item ? item.querySelector(".gRzh8c, [jsname=Zb8fBd]") : null;
        const text = document.body.innerText;
        const match = text.match(/(전체\\(\\d+개\\)[\\s\\S]*?휴지통\\(\\d+개\\))/);
        return JSON.stringify({
            status: statusEl ? statusEl.innerText : "UNKNOWN",
            counts: match ? match[1] : ""
        });
    })()
    """
    print("STATUS AFTER:", exec_js(js_check))

if __name__ == "__main__":
    test_revert()
