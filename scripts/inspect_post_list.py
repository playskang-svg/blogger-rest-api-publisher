#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import subprocess

def inspect_dom():
    jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];
    tab.execute({javascript: `(() => {
        const links = Array.from(document.querySelectorAll("a[href*='post/edit']"));
        return JSON.stringify(links.map(a => ({
            text: a.innerText.trim(),
            href: a.href
        })).slice(0, 15));
    })()`});
    '''
    res = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("OUTPUT:", res.stdout.strip())

if __name__ == "__main__":
    inspect_dom()
