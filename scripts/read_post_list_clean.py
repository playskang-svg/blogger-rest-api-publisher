#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_post_list():
    jxa = '''
    function run() {
        var chrome = Application("Google Chrome");
        var tab = chrome.windows[0].tabs[1];

        var js = "JSON.stringify(Array.from(document.querySelectorAll(\\"a[href*=\'/post/edit/\']\\")).map(a => { var m = a.href.match(/\\/post\\/edit\\/\\d+\\/(\\d+)/); return { id: m ? m[1] : \'\', title: (a.innerText || \'\').trim(), href: a.href }; }))";
        var r = tab.execute({javascript: js});
        return r;
    }
    run();
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    return res.stdout.strip()

if __name__ == "__main__":
    out = get_post_list()
    try:
        data = json.loads(out)
        print(f"Found {len(data)} posts:")
        for p in data[:15]:
            print(f"ID: {p['id']} | Title: {p['title'][:40]} | Info: {p['fullText'][:80]}")
    except Exception as e:
        print("ERR:", e, "RAW:", out[:300])
