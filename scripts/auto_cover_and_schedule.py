#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger Overwrite & Batch Scheduler
100% Background Execution (Off-screen window, zero popups)
"""

import sys
import os
import json
import time
import subprocess
import urllib.parse

POSTS = [
    {
        "id": "1525309022248788633",
        "region": "거제",
        "file": "20260918_geoje_dog_stay.html",
        "title": "2026 거제 통영 반려견 동반 숙소 추천 BEST 4: 몽돌해변 오션뷰 & 프라이빗 풀빌라",
        "labels": "거제 반려견 풀빌라, 통영 애견동반 펜션, 몽돌해변 애견 숙소, 반려견 여행, 아토트립",
        "desc": "2026년 최신 거제·통영 반려견 동반 숙소 BEST 4 추천! 학동 몽돌해변 파도 소리 오션뷰, 잔디마당 단독 풀빌라 및 남해안 장거리 여행 준비물 완벽 가이드.",
        "date": "2026. 9. 20.",
        "time": "오후 1:40"
    },
    {
        "id": "5122373095902580762",
        "region": "평창",
        "file": "20260918_pyeongchang_dog_stay.html",
        "title": "2026 평창 반려견 동반 리조트 & 숙소 추천 BEST 4: 대관령 청정 숲속 펫캉스",
        "labels": "평창 반려견 리조트, 대관령 애견동반 펜션, 평창 펫캉스, 반려견 여행, 아토트립",
        "desc": "2026년 최신 평창 반려견 동반 숙소 BEST 4 추천! 해발 700m 대관령 청정 숲속 프라이빗 샬레, 넓은 잔디마당 및 사계절 펫캉스 맞춤 편의시설 완벽 정리.",
        "date": "2026. 9. 20.",
        "time": "오전 8:25"
    },
    {
        "id": "634920212075384990",
        "region": "남해",
        "file": "20260918_namhae_dog_stay.html",
        "title": "2026 남해 반려견 동반 숙소 추천 BEST 4: 독일마을 해안 절경 & 이국적인 유럽풍 독채",
        "labels": "남해 반려견 숙소, 남해 애견동반 펜션, 독일마을 애견 숙소, 반려견 여행, 아토트립",
        "desc": "2026년 최신 남해 반려견 동반 숙소 BEST 4 추천! 독일마을 인근 해안 절경 오션뷰, 이국적인 유럽풍 감성 독채 및 장거리 차량 이동 멀미 케어 꿀팁 총정리.",
        "date": "2026. 9. 20.",
        "time": "오전 3:10"
    },
    {
        "id": "6852723344354218151",
        "region": "포천",
        "file": "20260918_pocheon_dog_stay.html",
        "title": "2026 포천 반려견 동반 숙소 추천 BEST 4: 산정호수 숲속 힐링 & 체급별 분리 운동장",
        "labels": "포천 반려견 펜션, 포천 애견동반 숙소, 산정호수 애견 글램핑, 반려견 여행, 아토트립",
        "desc": "2026년 최신 포천 반려견 동반 숙소 BEST 4 추천! 산정호수 청정 잣나무 숲속 힐링, 소형견/대형견 체급별 분리 운동장 및 안전 펜스 독채 완벽 비교.",
        "date": "2026. 9. 19.",
        "time": "오후 9:55"
    },
    {
        "id": "1896104983532673479",
        "region": "여수",
        "file": "20260918_yeosu_dog_stay.html",
        "title": "2026 여수 반려견 동반 호텔 & 풀빌라 추천 BEST 4: 밤바다 오션뷰 테라스 완벽 비교",
        "labels": "여수 반려견 호텔, 여수 애견동반 풀빌라, 여수 오션뷰 숙소, 반려견 여행, 아토트립",
        "desc": "2026년 최신 여수 반려견 동반 호텔 & 풀빌라 BEST 4 추천! 여수 밤바다 파노라마 오션뷰 테라스, 프라이빗 온수풀 및 KTX 여수엑스포역 이동 팁 정리.",
        "date": "2026. 9. 19.",
        "time": "오후 4:45"
    },
    {
        "id": "8156225837216349819",
        "region": "태안",
        "file": "20260918_taean_dog_stay.html",
        "title": "2026 태안 안면도 반려견 동반 숙소 추천 BEST 4: 서해 낙조 오션뷰 & 갯벌 잔디 펜션",
        "labels": "태안 반려견 숙소, 안면도 애견동반 펜션, 꽃지해수욕장 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 태안 안면도 반려견 동반 숙소 BEST 4 추천! 서해 낙조 오션뷰, 댕댕이 갯벌 체험 및 넓은 천연 잔디 운동장 독채 펜션 완벽 비교.",
        "date": "2026. 9. 19.",
        "time": "오전 11:35"
    },
    {
        "id": "2540509218407138905",
        "region": "경주",
        "file": "20260918_gyeongju_dog_stay.html",
        "title": "2026 경주 반려견 동반 한옥 숙소 추천 BEST 4: 보문단지 독채 마당 & 감성 스테이",
        "labels": "경주 반려견 숙소, 경주 애견동반 한옥, 보문단지 애견 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 경주 반려견 동반 숙소 BEST 4 추천! 고즈넉한 한옥 독채 마당, 보문단지 인근 힐링 펜션 비교 및 KTX 신경주역 반려견 기차 여행 가이드 총정리.",
        "date": "2026. 9. 19.",
        "time": "오전 6:20"
    },
    {
        "id": "1855550191021448765",
        "region": "양양",
        "file": "20260918_yangyang_dog_stay.html",
        "title": "2026 양양 반려견 동반 숙소 추천 BEST 4: 서피비치 멍비치 전용 글램핑 & 힐링 펜션",
        "labels": "양양 반려견 숙소, 양양 애견동반 글램핑, 양양 멍비치 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 양양 반려견 동반 숙소 BEST 4 추천! 국내 최초 댕댕이 전용 해변 멍비치 인근 펜션, 프라이빗 숲속 글램핑 비교 및 반려견 짐싸기 체크리스트 총정리.",
        "date": "2026. 9. 19.",
        "time": "오전 1:05"
    }
]

def run_jxa(code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 and res.stderr:
        print("[JXA ERR]", res.stderr.strip())
    return res.stdout.strip()

def update_single_post(p):
    html_path = os.path.join("/Users/sgk/Posting/Blogger/posts", p["file"])
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    encoded_html = urllib.parse.quote(html_content)
    post_id = p["id"]
    date_str = p["date"]
    time_str = p["time"]

    jxa = f'''
    function updatePost() {{
        var chrome = Application("Google Chrome");
        var tab = null;
        for (var w = 0; w < chrome.windows.length; w++) {{
            for (var t = 0; t < chrome.windows[w].tabs.length; t++) {{
                var u = chrome.windows[w].tabs[t].url();
                if (u.indexOf("3287113241520886880") !== -1) {{
                    tab = chrome.windows[w].tabs[t];
                    break;
                }}
            }}
            if (tab) break;
        }}
        if (!tab) return "NO_TAB";

        // 1. Navigate to editor
        tab.url = "https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}";
        delay(4.0);

        // 2. Inject HTML content
        var resInject = tab.execute({{javascript: `(() => {{
            const raw = decodeURIComponent("{encoded_html}");
            const ifr = document.querySelector("iframe.editable");
            const target = ifr && ifr.contentDocument ? ifr.contentDocument.body : document.querySelector("[contenteditable=true]");
            if (target) {{
                target.innerHTML = raw;
                target.dispatchEvent(new Event("input", {{ bubbles: true }}));
                target.dispatchEvent(new Event("change", {{ bubbles: true }}));
                return "INJECTED";
            }}
            return "NO_TARGET";
        }})()`}});
        delay(1.5);

        // 3. Set Schedule Date & Time
        var resSched = tab.execute({{javascript: `(() => {{
            const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
            if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
                dateHeader.click();
            }}

            const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => (r.innerText && r.innerText.includes("날짜 및 시간 설정")) || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
            if (customRadio) customRadio.click();

            const dateInput = document.querySelector("input[aria-label*='날짜']");
            if (dateInput) {{
                dateInput.value = "{date_str}";
                dateInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
                dateInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
            }}

            const timeInput = document.querySelector("input[aria-label*='시간']");
            if (timeInput) {{
                timeInput.value = "{time_str}";
                timeInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
                timeInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
            }}
            return "SCHEDULE_CONFIGURED";
        }})()`}});
        delay(1.5);

        // 4. Click Publish / Schedule button
        var resClick = tab.execute({{javascript: `(() => {{
            const btn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {{
                const t = (b.innerText || "").trim();
                const a = b.getAttribute("aria-label") || "";
                return t === "게시" || t === "예약" || a === "게시" || a === "예약";
            }});
            if (btn) {{
                btn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                btn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                btn.click();
                return "CLICKED_PUBLISH";
            }}
            return "NO_ACTION_BTN";
        }})()`}});
        delay(1.5);

        // 5. Confirm in modal
        var resConfirm = tab.execute({{javascript: `(() => {{
            const confirmBtn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {{
                const txt = (b.innerText || "").trim();
                return txt === "확인" || txt === "게시" || txt === "예약";
            }});
            if (confirmBtn) {{
                confirmBtn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                confirmBtn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                confirmBtn.click();
                return "CONFIRMED";
            }}
            return "DIRECT_DONE";
        }})()`}});
        delay(3.5);

        return resInject + " | " + resSched + " | " + resClick + " | " + resConfirm;
    }}
    updatePost();
    '''
    return run_jxa(jxa)

def main():
    print("=== [ATOTRIP] 100% Background Overwrite & Schedule Running ===", flush=True)
    for i, p in enumerate(POSTS):
        print(f"\n[{i+1}/{len(POSTS)}] {p['region']} 편 덮어쓰기 및 예약 설정 중...", flush=True)
        print(f"  - 예약 일시: {p['date']} {p['time']}", flush=True)
        res = update_single_post(p)
        print(f"  -> 결과: {res}", flush=True)
        time.sleep(1)

    print("\n=== 8개 글 덮어쓰기 및 예약 처리 완료! ===", flush=True)

if __name__ == "__main__":
    main()
