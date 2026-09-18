#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fetch Ato Photos from Background Google Photos Tab
Completely silent, zero window focus/popups.
"""

import os
import sys
import json
import base64
import subprocess
import time

ASSETS_DIR = "/Users/sgk/Posting/Blogger/assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

def get_photos():
    jxa = '''
    function run() {
        var chrome = Application("Google Chrome");
        var tab = null;
        var wins = chrome.windows();
        for (var w = 0; w < wins.length; w++) {
            var tabs = wins[w].tabs();
            for (var t = 0; t < tabs.length; t++) {
                if (tabs[t].url().indexOf("photos.google.com/search") !== -1) {
                    tab = tabs[t];
                    break;
                }
            }
            if (tab) break;
        }
        if (!tab) return "NO_TAB";

        var matches = tab.execute({javascript: `(() => {
            const m = document.body.innerHTML.match(/https:\\/\\/photos\\.fife\\.usercontent\\.google\\.com\\/pw\\/[a-zA-Z0-9_-]+/g);
            return m ? JSON.stringify(Array.from(new Set(m)).slice(0, 10)) : "[]";
        })()`});
        return matches;
    }
    '''
    raw = run_jxa(jxa)
    try:
        urls = json.loads(raw)
        return urls
    except Exception as e:
        print(f"Error parsing photo URLs: {e}, raw: {raw}")
        return []

def download_photo_via_jxa(base_url, idx):
    target_url = f"{base_url}=w800"
    jxa = f'''
    function run() {{
        var chrome = Application("Google Chrome");
        var tab = null;
        var wins = chrome.windows();
        for (var w = 0; w < wins.length; w++) {{
            var tabs = wins[w].tabs();
            for (var t = 0; t < tabs.length; t++) {{
                if (tabs[t].url().indexOf("photos.google.com/search") !== -1) {{
                    tab = tabs[t];
                    break;
                }}
            }}
            if (tab) break;
        }}
        if (!tab) return "NO_TAB";

        tab.execute({{javascript: `(() => {{
            window.__ato_dl_{idx} = "PENDING";
            const img = new Image();
            img.crossOrigin = "anonymous";
            img.src = "{target_url}";
            img.onload = () => {{
                try {{
                    const cvs = document.createElement("canvas");
                    cvs.width = img.width;
                    cvs.height = img.height;
                    const ctx = cvs.getContext("2d");
                    ctx.drawImage(img, 0, 0);
                    window.__ato_dl_{idx} = cvs.toDataURL("image/jpeg", 0.85);
                }} catch (err) {{
                    window.__ato_dl_{idx} = "ERR:" + err.message;
                }}
            }};
            img.onerror = () => {{ window.__ato_dl_{idx} = "IMG_ERR"; }};
        }})()`}});
        delay(2.5);
        var res = tab.execute({{javascript: `window.__ato_dl_{idx};`}});
        return res;
    }}
    '''
    return run_jxa(jxa)

def main():
    print("Finding Ato album in background Google Photos...")
    urls = get_photos()
    print(f"Found {len(urls)} photo base URLs.")
    
    saved = []
    for i, u in enumerate(urls[:5]):
        print(f"[{i+1}/5] Fetching photo {u[-10:]}...")
        data_url = download_photo_via_jxa(u, i)
        if data_url and data_url.startswith("data:image/jpeg;base64,"):
            b64_str = data_url.split(",", 1)[1]
            out_file = os.path.join(ASSETS_DIR, f"ato_real_{i+1}.jpg")
            with open(out_file, "wb") as f:
                f.write(base64.b64decode(b64_str))
            size = os.path.getsize(out_file)
            print(f"  -> Saved {out_file} ({size // 1024} KB)")
            saved.append(out_file)
        else:
            print(f"  -> Failed or pending: {data_url[:50] if data_url else 'None'}")
        time.sleep(1)

    print(f"Total {len(saved)} real Ato photos saved successfully.")

if __name__ == "__main__":
    main()
