#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import json
import time

def verify_and_inject():
    # 1. Check current URL and wait for editor
    script = '''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    set js to "(() => {
                        const ifr = document.querySelector('iframe.editable');
                        const cm = document.querySelector('.CodeMirror');
                        const dateInput = document.querySelector('input[aria-label*=\"날짜\"]');
                        const timeInput = document.querySelector('input[aria-label*=\"시간\"]');
                        return JSON.stringify({
                            hasIframe: !!ifr,
                            hasCM: !!cm,
                            dateVal: dateInput ? dateInput.value : 'NO_DATE_INPUT',
                            timeVal: timeInput ? timeInput.value : 'NO_TIME_INPUT'
                        });
                    })()"
                    return execute t javascript js
                end if
            end repeat
        end repeat
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    print("EDITOR_STATE:", res.stdout.strip())

if __name__ == "__main__":
    verify_and_inject()
