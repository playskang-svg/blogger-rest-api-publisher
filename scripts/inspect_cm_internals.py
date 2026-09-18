#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import json

def inspect_cm():
    js = """
    (() => {
        const cm = document.querySelector(".CodeMirror");
        const ta = cm ? cm.querySelector("textarea") : null;
        
        let cmKey = null;
        if (cm) {
            for (let k in cm) {
                if (k.toLowerCase().includes("code") || k.toLowerCase().includes("mirror")) cmKey = k;
            }
        }

        // find compose / html mode switch button
        const modeBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
            const a = b.getAttribute("aria-label") || "";
            const t = b.innerText || "";
            return a.includes("HTML") || a.includes("작성") || a.includes("보기") || t.includes("code") || t.includes("edit");
        });

        // check iframe
        const ifr = document.querySelector("iframe.editable, iframe");
        const ifrDoc = ifr ? ifr.contentDocument : null;

        return JSON.stringify({
            hasTa: !!ta,
            cmKey: cmKey,
            cmKeys: cm ? Object.keys(cm).slice(0, 15) : [],
            modeBtn: modeBtn ? { aria: modeBtn.getAttribute("aria-label"), txt: modeBtn.innerText, cls: modeBtn.className } : null,
            hasIfr: !!ifr,
            ifrStyle: ifr ? ifr.style.display : null,
            ifrBodyLen: ifrDoc && ifrDoc.body ? ifrDoc.body.innerHTML.length : 0
        });
    })()
    """
    out = exec_js(js)
    print("OUTPUT:\n", out)

if __name__ == "__main__":
    inspect_cm()
