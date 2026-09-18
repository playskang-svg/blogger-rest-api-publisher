#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import urllib.parse
import json

def test_insert():
    with open("posts/20260918_gapyeong_dog_stay.html", "r", encoding="utf-8") as f:
        html = f.read()

    encoded = urllib.parse.quote(html)

    js = f'''
    (() => {{
        // Switch to compose view if currently in HTML view
        const toggleBtn = document.querySelector("[aria-label*='보기 전환']");
        if (toggleBtn) {{
            const cm = document.querySelector(".CodeMirror");
            if (cm && window.getComputedStyle(cm).display !== "none") {{
                toggleBtn.click();
                const composeItem = Array.from(document.querySelectorAll("div.MocG8c")).find(d => d.innerText.includes("새 글 작성 보기"));
                if (composeItem) composeItem.click();
            }}
        }}

        const ifr = document.querySelector("iframe.editable");
        if (!ifr) return "NO_IFR";
        const doc = ifr.contentDocument || ifr.contentWindow.document;
        if (!doc || !doc.body) return "NO_DOC";

        doc.body.focus();
        
        // Select all existing content
        const sel = ifr.contentWindow.getSelection();
        const range = doc.createRange();
        range.selectNodeContents(doc.body);
        sel.removeAllRanges();
        sel.addRange(range);

        const raw = decodeURIComponent("{encoded}");
        const res = doc.execCommand("insertHTML", false, raw);

        // Dispatch input and change
        doc.body.dispatchEvent(new Event("input", {{ bubbles: true }}));
        doc.body.dispatchEvent(new Event("change", {{ bubbles: true }}));

        const saveBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => (b.innerText || "").includes("저장"));

        return JSON.stringify({{
            execCommandRes: res,
            bodyLen: doc.body.innerHTML.length,
            imgCount: doc.body.querySelectorAll("img").length,
            textSnippet: doc.body.innerText.slice(0, 150),
            saveBtn: saveBtn ? saveBtn.innerText.trim() : null
        }});
    }})()
    '''
    out = exec_js(js)
    print("TEST INSERT RES:\n", out)

if __name__ == "__main__":
    test_insert()
