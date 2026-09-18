#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json

def get_titles():
    script = '''
    tell application "Google Chrome"
        tell tab 3 of window 1
            set js to "(() => {
                const links = Array.from(document.querySelectorAll('a'));
                const postLinks = links.filter(a => a.href && a.href.includes('post/edit'));
                return postLinks.map(a => a.innerText.trim()).filter(t => t.length > 0).join(' || ');
            })()"
            return execute javascript js
        end tell
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    print("TITLES:", res.stdout.strip())

if __name__ == "__main__":
    get_titles()
