#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import time

def test_switch():
    js = """
    (() => {
        const toggleBtn = document.querySelector("[aria-label*='보기 전환']");
        if (!toggleBtn) return "NO_TOGGLE_BTN";
        toggleBtn.click();
        
        // Find dropdown menu items
        const items = Array.from(document.querySelectorAll("[role=menuitem], [role=option], span")).filter(e => {
            const t = (e.innerText || "").trim();
            return t.includes("새 글 작성") || t.includes("HTML 보기");
        });
        
        return JSON.stringify({
            clickedToggle: true,
            menuItems: items.map(i => ({ txt: i.innerText.trim(), tag: i.tagName, cls: i.className }))
        });
    })()
    """
    out = exec_js(js)
    print("SWITCH TEST:\n", out)

if __name__ == "__main__":
    test_switch()
