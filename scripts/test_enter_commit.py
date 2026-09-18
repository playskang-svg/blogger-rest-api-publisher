#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def test_enter_commit():
    jxa = '''
    var chrome = Application("Google Chrome");
    var wins = chrome.windows();
    var res = null;
    for (var w = 0; w < wins.length; w++) {
        var tabs = wins[w].tabs();
        for (var t = 0; t < tabs.length; t++) {
            if (tabs[t].url().indexOf("post/edit/3287113241520886880") !== -1) {
                res = tabs[t].execute({javascript: `(() => {
                    const dateInput = document.querySelector("input[aria-label*='날짜']");
                    if (dateInput) {
                        dateInput.focus();
                        dateInput.select();
                        document.execCommand('insertText', false, '2026. 9. 20.');
                        dateInput.dispatchEvent(new Event("input", { bubbles: true }));
                        dateInput.dispatchEvent(new Event("change", { bubbles: true }));
                        dateInput.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', keyCode: 13, which: 13, bubbles: true }));
                        dateInput.dispatchEvent(new KeyboardEvent('keyup', { key: 'Enter', keyCode: 13, which: 13, bubbles: true }));
                        dateInput.blur();
                    }
                    const timeInput = document.querySelector("input[aria-label*='시간']");
                    if (timeInput) {
                        timeInput.focus();
                        timeInput.select();
                        document.execCommand('insertText', false, '오후 1:40');
                        timeInput.dispatchEvent(new Event("input", { bubbles: true }));
                        timeInput.dispatchEvent(new Event("change", { bubbles: true }));
                        timeInput.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', keyCode: 13, which: 13, bubbles: true }));
                        timeInput.dispatchEvent(new KeyboardEvent('keyup', { key: 'Enter', keyCode: 13, which: 13, bubbles: true }));
                        timeInput.blur();
                    }
                    
                    const header = document.querySelector('.oX8Xbb.Tj1T2');
                    return header ? header.innerText.replace(/\\n/g, ' ') : 'NO_HEADER';
                })()`});
                break;
            }
        }
        if (res) break;
    }
    res;
    '''
    r = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("RESULT:", r.stdout.strip())

if __name__ == "__main__":
    test_enter_commit()
