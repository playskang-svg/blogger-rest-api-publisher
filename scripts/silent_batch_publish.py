#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger 9 Regional Posts 100% Silent Background Publisher
Zero window focus, zero popups.
"""

import sys
import os
import json
import time
import subprocess
import urllib.parse
from datetime import datetime, timedelta

BLOG_ID = "3287113241520886880"
POSTS_DIR = "/Users/sgk/Posting/Blogger/posts"

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 and res.stderr:
        print(f"[JXA ERROR] {res.stderr.strip()}", file=sys.stderr)
    return res.stdout.strip()

def get_remaining_posts():
    return [
        {
            "region": "강릉",
            "file": "20260918_gangneung_dog_stay.html",
            "title": "2026 강릉 반려견 동반 숙소 추천 BEST 4: 안목해변 오션뷰부터 솔향 독채 펜션까지",
            "labels": "강릉 반려견 숙소, 강릉 애견동반 펜션, 강릉 오션뷰 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 강릉 반려견 동반 숙소 BEST 4 추천! 안목해변 오션뷰 테라스, 솔향 소나무 숲길 독채 스테이 비교 및 KTX 기차 탑승 이동장 꿀팁 완벽 정리.",
            "date": "2026. 9. 18.",
            "time": "오후 7:50"
        },
        {
            "region": "양양",
            "file": "20260918_yangyang_dog_stay.html",
            "title": "2026 양양 반려견 동반 숙소 추천 BEST 4: 서피비치 멍비치 전용 글램핑 & 힐링 펜션",
            "labels": "양양 반려견 숙소, 양양 애견동반 글램핑, 양양 멍비치 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 양양 반려견 동반 숙소 BEST 4 추천! 국내 최초 댕댕이 전용 해변 멍비치 인근 펜션, 프라이빗 숲속 글램핑 비교 및 반려견 짐싸기 체크리스트 총정리.",
            "date": "2026. 9. 19.",
            "time": "오전 1:05"
        },
        {
            "region": "경주",
            "file": "20260918_gyeongju_dog_stay.html",
            "title": "2026 경주 반려견 동반 한옥 숙소 추천 BEST 4: 보문단지 독채 마당 & 감성 스테이",
            "labels": "경주 반려견 숙소, 경주 애견동반 한옥, 보문단지 애견 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 경주 반려견 동반 숙소 BEST 4 추천! 고즈넉한 한옥 독채 마당, 보문단지 인근 힐링 펜션 비교 및 KTX 신경주역 반려견 기차 여행 가이드 총정리.",
            "date": "2026. 9. 19.",
            "time": "오전 6:20"
        },
        {
            "region": "태안",
            "file": "20260918_taean_dog_stay.html",
            "title": "2026 태안 안면도 반려견 동반 숙소 추천 BEST 4: 서해 낙조 오션뷰 & 갯벌 잔디 펜션",
            "labels": "태안 반려견 숙소, 안면도 애견동반 펜션, 꽃지해수욕장 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 태안 안면도 반려견 동반 숙소 BEST 4 추천! 서해 낙조 오션뷰, 댕댕이 갯벌 체험 및 넓은 천연 잔디 운동장 독채 펜션 완벽 비교.",
            "date": "2026. 9. 19.",
            "time": "오전 11:35"
        },
        {
            "region": "여수",
            "file": "20260918_yeosu_dog_stay.html",
            "title": "2026 여수 반려견 동반 호텔 & 풀빌라 추천 BEST 4: 밤바다 오션뷰 테라스 완벽 비교",
            "labels": "여수 반려견 호텔, 여수 애견동반 풀빌라, 여수 오션뷰 숙소, 반려견 여행, 아토트립",
            "desc": "2026년 최신 여수 반려견 동반 호텔 & 풀빌라 BEST 4 추천! 여수 밤바다 파노라마 오션뷰 테라스, 프라이빗 온수풀 및 KTX 여수엑스포역 이동 팁 정리.",
            "date": "2026. 9. 19.",
            "time": "오후 4:45"
        },
        {
            "region": "포천",
            "file": "20260918_pocheon_dog_stay.html",
            "title": "2026 포천 반려견 동반 숙소 추천 BEST 4: 산정호수 숲속 힐링 & 체급별 분리 운동장",
            "labels": "포천 반려견 펜션, 포천 애견동반 숙소, 산정호수 애견 글램핑, 반려견 여행, 아토트립",
            "desc": "2026년 최신 포천 반려견 동반 숙소 BEST 4 추천! 산정호수 청정 잣나무 숲속 힐링, 소형견/대형견 체급별 분리 운동장 및 안전 펜스 독채 완벽 비교.",
            "date": "2026. 9. 19.",
            "time": "오후 9:55"
        },
        {
            "region": "남해",
            "file": "20260918_namhae_dog_stay.html",
            "title": "2026 남해 반려견 동반 숙소 추천 BEST 4: 독일마을 해안 절경 & 이국적인 유럽풍 독채",
            "labels": "남해 반려견 숙소, 남해 애견동반 펜션, 독일마을 애견 숙소, 반려견 여행, 아토트립",
            "desc": "2026년 최신 남해 반려견 동반 숙소 BEST 4 추천! 독일마을 인근 해안 절경 오션뷰, 이국적인 유럽풍 감성 독채 및 장거리 차량 이동 멀미 케어 꿀팁 총정리.",
            "date": "2026. 9. 20.",
            "time": "오전 3:10"
        },
        {
            "region": "평창",
            "file": "20260918_pyeongchang_dog_stay.html",
            "title": "2026 평창 반려견 동반 리조트 & 숙소 추천 BEST 4: 대관령 청정 숲속 펫캉스",
            "labels": "평창 반려견 리조트, 대관령 애견동반 펜션, 평창 펫캉스, 반려견 여행, 아토트립",
            "desc": "2026년 최신 평창 반려견 동반 숙소 BEST 4 추천! 해발 700m 대관령 청정 숲속 프라이빗 샬레, 넓은 잔디마당 및 사계절 펫캉스 맞춤 편의시설 완벽 정리.",
            "date": "2026. 9. 20.",
            "time": "오전 8:25"
        },
        {
            "region": "거제",
            "file": "20260918_geoje_dog_stay.html",
            "title": "2026 거제 통영 반려견 동반 숙소 추천 BEST 4: 몽돌해변 오션뷰 & 프라이빗 풀빌라",
            "labels": "거제 반려견 풀빌라, 통영 애견동반 펜션, 몽돌해변 애견 숙소, 반려견 여행, 아토트립",
            "desc": "2026년 최신 거제·통영 반려견 동반 숙소 BEST 4 추천! 학동 몽돌해변 파도 소리 오션뷰, 잔디마당 단독 풀빌라 및 남해안 장거리 여행 준비물 완벽 가이드.",
            "date": "2026. 9. 20.",
            "time": "오후 1:40"
        }
    ]

def publish_single(p):
    html_path = os.path.join(POSTS_DIR, p["file"])
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    title = p["title"]
    labels = p["labels"]
    desc = p["desc"]
    date_str = p["date"]
    time_str = p["time"]
    encoded_html = urllib.parse.quote(html_content)

    jxa = f'''
    function getBloggerTab() {{
        var chrome = Application("Google Chrome");
        var wins = chrome.windows();
        for (var w = 0; w < wins.length; w++) {{
            var tabs = wins[w].tabs();
            for (var t = 0; t < tabs.length; t++) {{
                if (tabs[t].url().indexOf("{BLOG_ID}") !== -1) {{
                    return tabs[t];
                }}
            }}
        }}
        return null;
    }}

    var tab = getBloggerTab();
    if (!tab) {{
        "NO_TAB";
    }} else {{
        // If not in editor, click "새 글"
        if (tab.url().indexOf("post/edit") === -1) {{
            tab.execute({{javascript: `(() => {{
                const el = Array.from(document.querySelectorAll("a, button, div[role=button]")).find(e => e.innerText && e.innerText.includes("새 글"));
                if (el) el.click();
            }})()`}});
            delay(4.0);
        }}

        // 1. Set Title & Labels & Search Description
        tab.execute({{javascript: `(() => {{
            const titleInput = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
            if (titleInput) {{
                titleInput.value = {json.dumps(title)};
                titleInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                titleInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}

            const labelInput = document.querySelector("textarea[aria-label*='라벨'], input[aria-label*='라벨']");
            if (labelInput) {{
                labelInput.value = {json.dumps(labels)};
                labelInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                labelInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}

            const descHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("검색 설명"));
            if (descHeader && !document.querySelector("textarea[aria-label*='검색 설명']")) {{
                descHeader.click();
            }}

            const descInput = document.querySelector("textarea[aria-label*='검색 설명'], textarea[aria-label*='Search description']");
            if (descInput) {{
                descInput.value = {json.dumps(desc)};
                descInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                descInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
        }})()`}});
        delay(1.0);

        // 2. Inject HTML content directly into Compose iframe body
        tab.execute({{javascript: `(() => {{
            const raw = decodeURIComponent("{encoded_html}");
            const ifr = document.querySelector("iframe.editable");
            const target = ifr && ifr.contentDocument ? ifr.contentDocument.body : document.querySelector("[contenteditable=true]");
            if (target) {{
                target.innerHTML = raw;
                target.dispatchEvent(new Event("input", {{ bubbles: true }}));
                target.dispatchEvent(new Event("change", {{ bubbles: true }}));
            }}
        }})()`}});
        delay(1.5);

        // 3. Set Schedule Date & Time
        tab.execute({{javascript: `(() => {{
            const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
            if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
                dateHeader.click();
            }}

            const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => r.innerText.includes("날짜 및 시간 설정") || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
            if (customRadio) customRadio.click();

            const dateInput = document.querySelector("input[aria-label*='날짜']");
            if (dateInput) {{
                dateInput.value = "{date_str}";
                dateInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                dateInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}

            const timeInput = document.querySelector("input[aria-label*='시간']");
            if (timeInput) {{
                timeInput.value = "{time_str}";
                timeInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                timeInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
        }})()`}});
        delay(1.5);

        // 4. Click Publish / Schedule
        tab.execute({{javascript: `(() => {{
            const btn = document.querySelector("div.U26fgb.jPVgtf[aria-label*='게시']") || document.querySelector("div.U26fgb.jPVgtf[aria-label*='예약']") || Array.from(document.querySelectorAll("div[role='button']")).find(d => d.innerText && (d.innerText.includes("게시") || d.innerText.includes("예약")));
            if (btn) {{
                btn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                btn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                btn.click();
            }}
        }})()`}});
        delay(1.5);

        // 5. Confirm in modal
        var pubResult = tab.execute({{javascript: `(() => {{
            const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => b.innerText && (b.innerText.trim() === "확인" || b.innerText.trim() === "게시" || b.innerText.trim() === "예약"));
            if (confirmBtn) {{
                confirmBtn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                confirmBtn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                confirmBtn.click();
                return "CONFIRMED";
            }}
            return "DIRECT_DONE";
        }})()`}});
        delay(3.5);
        pubResult;
    }}
    '''
    return run_jxa(jxa)

def main():
    print("=== [ATOTRIP] Starting 9 Posts 100% Silent Background Publishing ===", flush=True)
    posts = get_remaining_posts()
    for i, p in enumerate(posts):
        print(f"\n[{i+1}/9] [진행 중] {p['region']} 편 등록 중...", flush=True)
        print(f"  - 제목: {p['title']}", flush=True)
        print(f"  - 예약 일시: {p['date']} {p['time']}", flush=True)
        res = publish_single(p)
        print(f"  -> 결과: {res}", flush=True)
        time.sleep(2)

    print("\n=== [완료] 9개 포스팅 백그라운드 등록 완료! ===", flush=True)

if __name__ == "__main__":
    main()
