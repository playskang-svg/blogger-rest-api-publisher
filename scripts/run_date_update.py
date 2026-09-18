#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess

def run_update():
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
                    const timeInput = document.querySelector("input[aria-label*='시간']");
                    if (dateInput) {
                        dateInput.value = "2026. 9. 20.";
                        dateInput.dispatchEvent(new Event("input", { bubbles: true }));
                        dateInput.dispatchEvent(new Event("change", { bubbles: true }));
                    }
                    if (timeInput) {
                        timeInput.value = "오후 1:40";
                        timeInput.dispatchEvent(new Event("input", { bubbles: true }));
                        timeInput.dispatchEvent(new Event("change", { bubbles: true }));
                    }
                    return (dateInput ? dateInput.value : "") + " | " + (timeInput ? timeInput.value : "");
                })()`});
                break;
            }
        }
        if (res) break;
    }
    res;
    '''
    r = subprocess.run(['osascript', '-l', 'JavaScript', '-e', jxa], capture_output=True, text=True)
    print("OUTPUT:", r.stdout.strip())

if __name__ == "__main__":
    run_update()
