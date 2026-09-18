#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import urllib.parse

POST_HTML = "/Users/sgk/Posting/Blogger/posts/20260918_gapyeong_dog_stay.html"
with open(POST_HTML, "r", encoding="utf-8") as f:
    html_content = f.read()

encoded_html = urllib.parse.quote(html_content)

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

jxa = f'''
function run() {{
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[2];

    // 1. Set data attribute
    tab.execute({{javascript: `document.body.setAttribute('data-raw-html', decodeURIComponent("{encoded_html}"));`}});
    delay(0.5);

    // 2. Inject into CodeMirror
    tab.url = "javascript:void((() => {{ const h = document.body.getAttribute('data-raw-html'); const cm = document.querySelector('.CodeMirror'); if (cm && cm.CodeMirror && h) {{ cm.CodeMirror.setValue(h); cm.CodeMirror.save(); document.body.setAttribute('data-inject-status', 'INJECTED_' + h.length); }} }})())";
    delay(1.5);

    // 3. Switch back to Compose (WYSIWYG) view so user sees the formatted text & images!
    tab.execute({{javascript: `(() => {{
        const switchBtn = document.querySelector(".gw7PYd");
        if (switchBtn) switchBtn.click();
    }})()`}});
    delay(1.0);

    tab.execute({{javascript: `(() => {{
        const wysiwygOpt = document.querySelector("[data-value='wysiwyg']");
        if (wysiwygOpt) wysiwygOpt.click();
    }})()`}});
    delay(1.5);

    var res = tab.execute({{javascript: `(() => {{
        const status = document.body.getAttribute('data-inject-status');
        const editable = document.querySelector(".editable, [contenteditable=true]");
        return status + " | Editable text len: " + (editable ? editable.innerText.length : 0);
    }})()`}});

    return res;
}}
'''

print(run_jxa(jxa))
