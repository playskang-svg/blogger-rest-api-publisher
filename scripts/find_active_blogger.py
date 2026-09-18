#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger 100% Background Overwrite & Schedule Automator
Searches Chrome / Whale without window activation.
"""

import sys
import json
import subprocess

def find_blogger_tab():
    # Check Google Chrome first, then Whale
    browsers = ["Google Chrome", "Whale"]
    for app in browsers:
        jxa = f'''
        var app = Application("{app}");
        var found = null;
        try {{
            if (app.running()) {{
                var wins = app.windows();
                for (var w = 0; w < wins.length; w++) {{
                    var tabs = wins[w].tabs();
                    for (var t = 0; t < tabs.length; t++) {{
                        var u = tabs[t].url();
                        if (u.indexOf("3287113241520886880") !== -1) {{
                            found = {{ app: "{app}", win: w, tab: t, url: u, title: tabs[t].title() }};
                            break;
                        }}
                    }}
                    if (found) break;
                }}
            }}
        }} catch(e) {{}}
        JSON.stringify(found);
        '''
        res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
        out = res.stdout.strip()
        if out and out != "null":
            try:
                data = json.loads(out)
                if data:
                    return data
            except:
                pass
    return None

if __name__ == "__main__":
    tab = find_blogger_tab()
    print("TARGET_TAB:", json.dumps(tab, ensure_ascii=False))
