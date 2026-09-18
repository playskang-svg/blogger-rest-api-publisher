#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def test_date():
    script = '''
    tell application "Google Chrome"
        set wins to windows
        repeat with w in wins
            set tList to tabs of w
            repeat with t in tList
                if URL of t contains "3287113241520886880" and URL of t contains "post/edit" then
                    set js to "(() => {
                        const dateInput = document.querySelector('input[aria-label*=\"날짜\"]');
                        const timeInput = document.querySelector('input[aria-label*=\"시간\"]');
                        if (dateInput) {
                            dateInput.focus();
                            dateInput.value = '2026. 9. 20.';
                            dateInput.dispatchEvent(new Event('input', { bubbles: true }));
                            dateInput.dispatchEvent(new Event('change', { bubbles: true }));
                            dateInput.blur();
                        }
                        if (timeInput) {
                            timeInput.focus();
                            timeInput.value = '오후 1:40';
                            timeInput.dispatchEvent(new Event('input', { bubbles: true }));
                            timeInput.dispatchEvent(new Event('change', { bubbles: true }));
                            timeInput.blur();
                        }
                        return 'DATE:' + (dateInput ? dateInput.value : '') + ' | TIME:' + (timeInput ? timeInput.value : '');
                    })()"
                    return execute t javascript js
                end if
            end repeat
        end repeat
    end tell
    '''
    res = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    print("RES:", res.stdout.strip())

if __name__ == "__main__":
    test_date()
