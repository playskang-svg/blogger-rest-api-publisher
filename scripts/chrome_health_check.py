#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chrome & Blogger Automation Environment Health Checker
Diagnoses:
1. Google Chrome execution status
2. AppleScript / JXA permissions & JavaScript from Apple Events status
3. All open Chrome windows and tabs
4. Blogger (atttrip.com) tab detection
5. Aside Browser CLI & MCP status
"""

import sys
import os
import json
import subprocess

BLOG_ID = "3287113241520886880"

def check_chrome_status():
    print("=" * 60)
    print("🔍 [1/4] Google Chrome 실행 및 Apple Events 연동 점검")
    print("=" * 60)
    
    js = '''
    var chrome = Application("Google Chrome");
    var res = {
        running: chrome.running(),
        windowCount: chrome.windows.length,
        windows: []
    };
    for (var w = 0; w < chrome.windows.length; w++) {
        var tabs = [];
        for (var t = 0; t < chrome.windows[w].tabs.length; t++) {
            var tab = chrome.windows[w].tabs[t];
            tabs.push({
                idx: t,
                title: tab.title() || "",
                url: tab.url() || ""
            });
        }
        res.windows.push({winIdx: w, tabCount: tabs.length, tabs: tabs});
    }
    JSON.stringify(res);
    '''
    try:
        proc = subprocess.run(['osascript', '-l', 'JavaScript', '-e', js], capture_output=True, text=True, timeout=8)
        if proc.returncode != 0:
            print("❌ Chrome JXA 실행 실패:")
            print(proc.stderr)
            print("💡 팁: Chrome 상단 메뉴 [보기] -> [개발자 정보] -> [Apple Events의 자바스크립트 허용]이 켜져 있는지 확인하세요.")
            return False, None
        
        data = json.loads(proc.stdout)
        print(f"✅ Google Chrome 실행 중: {data['running']}")
        print(f"✅ 열린 윈도우 수: {data['windowCount']}개")
        total_tabs = sum(w['tabCount'] for w in data['windows'])
        print(f"✅ 총 활성 탭 수: {total_tabs}개")
        return True, data
    except Exception as e:
        print(f"❌ 점검 중 오류: {e}")
        return False, None

def check_blogger_tabs(data):
    print("\n" + "=" * 60)
    print("📝 [2/4] Blogger (atttrip.com) 작업 탭 검색")
    print("=" * 60)
    if not data:
        print("⚠️ Chrome 상태를 읽을 수 없어 건너뜁니다.")
        return

    blogger_tabs = []
    for w in data['windows']:
        for t in w['tabs']:
            if BLOG_ID in t['url'] or "blogger.com" in t['url']:
                blogger_tabs.append((w['winIdx'], t['idx'], t['title'], t['url']))
    
    if blogger_tabs:
        for win, tab, title, url in blogger_tabs:
            tab_type = "에디터 (편집중)" if "post/edit" in url else "대시보드 (글 목록)"
            print(f"  👉 [윈도우 {win} | 탭 {tab}] {tab_type}: {title}")
            print(f"     URL: {url}")
        print(f"✅ 총 {len(blogger_tabs)}개의 Blogger 관련 탭이 정상 감지되었습니다.")
    else:
        print("ℹ️ 현재 열려 있는 Blogger 탭이 없습니다. (글 발행 시 자동으로 백그라운드 탭 생성)")

def check_mcp_config():
    print("\n" + "=" * 60)
    print("⚙️ [3/4] Antigravity IDE MCP 서버 설정 점검")
    print("=" * 60)
    mcp_path = os.path.expanduser("~/.gemini/config/mcp_config.json")
    if os.path.exists(mcp_path):
        try:
            with open(mcp_path, 'r', encoding='utf-8') as f:
                cfg = json.load(f)
            servers = cfg.get("mcpServers", {})
            print(f"✅ 설정 파일 위치: {mcp_path}")
            print(f"✅ 등록된 MCP 서버: {list(servers.keys())}")
            for name, s in servers.items():
                print(f"   - {name}: {s.get('command')} {' '.join(s.get('args', []))}")
        except Exception as e:
            print(f"❌ MCP 설정 파일 파싱 오류: {e}")
    else:
        print(f"⚠️ {mcp_path} 파일이 존재하지 않습니다.")

def check_aside_cli():
    print("\n" + "=" * 60)
    print("🌐 [4/4] Aside 브라우저 CLI 상태 점검")
    print("=" * 60)
    aside_path = "/Users/sgk/.local/bin/aside"
    if os.path.exists(aside_path):
        try:
            proc = subprocess.run([aside_path, "account", "list"], capture_output=True, text=True, timeout=5)
            print(f"✅ Aside CLI 정상 설치: {aside_path}")
            print(f"✅ 계정 상태:\n{proc.stdout.strip()}")
        except Exception as e:
            print(f"⚠️ Aside 상태 확인 실패: {e}")
    else:
        print(f"ℹ️ {aside_path} 미설치")

def main():
    ok, data = check_chrome_status()
    check_blogger_tabs(data)
    check_mcp_config()
    check_aside_cli()
    print("\n" + "=" * 60)
    print("🎉 브라우징 및 자동화 환경 점검 완료!")
    print("=" * 60)

if __name__ == "__main__":
    main()
