#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

as_code = '''
tell application "Google Chrome"
    set w to window 1
    set origBounds to bounds of w
    set bounds of w to {-3000, -3000, -1560, -2160}
    
    set t to tab 2 of w
    set jsRes to execute t javascript "
        (function() {
            var links = Array.from(document.querySelectorAll('a[href*=\\"/post/edit/\\"]'));
            return links.map(function(a) {
                return a.href + ' ||| ' + (a.innerText || '').replace(/\\n/g, ' ');
            }).slice(0, 15).join('\\n');
        })()
    "
    
    set bounds of w to origBounds
    return jsRes
end tell
'''

res = subprocess.run(['osascript', '-e', as_code], capture_output=True, text=True)
print("OUT:\n" + res.stdout.strip())
if res.stderr:
    print("ERR:\n" + res.stderr.strip())
