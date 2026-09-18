#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from scripts.run_clean_js import exec_js
import json

def main():
    js = """
    (() => {
        const items = Array.from(document.querySelectorAll("div.yGrhUb[role=listitem]"));
        const res = [];
        for (let it of items) {
            const titleEl = it.querySelector(".wCHCXe, .UHwcef");
            const title = titleEl ? titleEl.innerText.trim() : "";
            const m = it.outerHTML.match(/post\\/edit\\/\\d+\\/(\\d+)/);
            const id = m ? m[1] : "";
            const draftBtn = it.querySelector("[aria-label*='초안으로 되돌리기']");
            const statusEl = it.querySelector(".gRzh8c, [jsname=Zb8fBd]");
            const status = statusEl ? statusEl.innerText.trim() : "";
            res.push({
                id: id,
                title: title,
                status: status,
                hasDraftBtn: !!draftBtn
            });
        }
        return JSON.stringify(res.slice(0, 15));
    })()
    """
    out = exec_js(js)
    data = json.loads(out)
    print(f"Total found: {len(data)}")
    for i, d in enumerate(data):
        print(f"[{i}] ID: {d['id']} | Status: {d['status']} | DraftBtn: {d['hasDraftBtn']} | Title: {d['title'][:35]}")

if __name__ == "__main__":
    main()
