#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def find_atotrip_tab():
    jxa = '''
    function getTab() {
        var chrome = Application("Google Chrome");
        var wins = chrome.windows();
        for (var w = 0; w < wins.length; w++) {
            var tabs = wins[w].tabs();
            for (var t = 0; t < tabs.length; t++) {
                var u = tabs[t].url();
                if (u.indexOf("3287113241520886880") !== -1) {
                    return { w: w, t: t, url: u, title: tabs[t].title() };
                }
            }
        }
        return null;
    }
    JSON.stringify(getTab());
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    out = res.stdout.strip()
    print("FOUND:", out)

if __name__ == "__main__":
    find_atotrip_tab()
