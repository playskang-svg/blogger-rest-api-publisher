#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Master Batch Overwrite & Irregular ~4-Hour Scheduler
100% Background Execution (off-screen bounds isolation, zero focus stealing)
"""

import sys
import os
import json
import time
import urllib.parse
import subprocess

TARGET_POSTS = [
    {
        "region": "거제",
        "id": "1525309022248788633",
        "file": "20260918_geoje_dog_stay.html",
        "title": "2026 거제 통영 반려견 동반 숙소 추천 BEST 4: 몽돌해변 오션뷰 & 프라이빗 풀빌라",
        "labels": "거제 반려견 풀빌라, 통영 애견동반 펜션, 몽돌해변 애견 숙소, 반려견 여행, 아토트립",
        "desc": "2026년 최신 거제·통영 반려견 동반 숙소 BEST 4 추천! 학동 몽돌해변 파도 소리 오션뷰, 잔디마당 단독 풀빌라 및 남해안 장거리 여행 준비물 완벽 가이드.",
        "date": "2026. 9. 18.",
        "time": "오후 6:45"
    },
    {
        "region": "평창",
        "id": "5122373095902580762",
        "file": "20260918_pyeongchang_dog_stay.html",
        "title": "2026 평창 반려견 동반 리조트 & 숙소 추천 BEST 4: 대관령 청정 숲속 펫캉스",
        "labels": "평창 반려견 리조트, 대관령 애견동반 펜션, 평창 펫캉스, 반려견 여행, 아토트립",
        "desc": "2026년 최신 평창 반려견 동반 숙소 BEST 4 추천! 해발 700m 대관령 청정 숲속 프라이빗 샬레, 넓은 잔디마당 및 사계절 펫캉스 맞춤 편의시설 완벽 정리.",
        "date": "2026. 9. 18.",
        "time": "오후 10:35"
    },
    {
        "region": "남해",
        "id": "634920212075384990",
        "file": "20260918_namhae_dog_stay.html",
        "title": "2026 남해 반려견 동반 숙소 추천 BEST 4: 독일마을 해안 절경 & 이국적인 유럽풍 독채",
        "labels": "남해 반려견 숙소, 남해 애견동반 펜션, 독일마을 애견 숙소, 반려견 여행, 아토트립",
        "desc": "2026년 최신 남해 반려견 동반 숙소 BEST 4 추천! 독일마을 인근 해안 절경 오션뷰, 이국적인 유럽풍 감성 독채 및 장거리 차량 이동 멀미 케어 꿀팁 총정리.",
        "date": "2026. 9. 19.",
        "time": "오전 2:40"
    },
    {
        "region": "포천",
        "id": "6852723344354218151",
        "file": "20260918_pocheon_dog_stay.html",
        "title": "2026 포천 반려견 동반 숙소 추천 BEST 4: 산정호수 숲속 힐링 & 체급별 분리 운동장",
        "labels": "포천 반려견 펜션, 포천 애견동반 숙소, 산정호수 애견 글램핑, 반려견 여행, 아토트립",
        "desc": "2026년 최신 포천 반려견 동반 숙소 BEST 4 추천! 산정호수 청정 잣나무 숲속 힐링, 소형견/대형견 체급별 분리 운동장 및 안전 펜스 독채 완벽 비교.",
        "date": "2026. 9. 19.",
        "time": "오전 6:55"
    },
    {
        "region": "여수",
        "id": "1896104983532673479",
        "file": "20260918_yeosu_dog_stay.html",
        "title": "2026 여수 반려견 동반 호텔 & 풀빌라 추천 BEST 4: 밤바다 오션뷰 테라스 완벽 비교",
        "labels": "여수 반려견 호텔, 여수 애견동반 풀빌라, 여수 오션뷰 숙소, 반려견 여행, 아토트립",
        "desc": "2026년 최신 여수 반려견 동반 호텔 & 풀빌라 BEST 4 추천! 여수 밤바다 파노라마 오션뷰 테라스, 프라이빗 온수풀 및 KTX 여수엑스포역 이동 팁 정리.",
        "date": "2026. 9. 19.",
        "time": "오전 11:10"
    },
    {
        "region": "태안",
        "id": "8156225837216349819",
        "file": "20260918_taean_dog_stay.html",
        "title": "2026 태안 안면도 반려견 동반 숙소 추천 BEST 4: 서해 낙조 오션뷰 & 갯벌 잔디 펜션",
        "labels": "태안 반려견 숙소, 안면도 애견동반 펜션, 꽃지해수욕장 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 태안 안면도 반려견 동반 숙소 BEST 4 추천! 서해 낙조 오션뷰, 댕댕이 갯벌 체험 및 넓은 천연 잔디 운동장 독채 펜션 완벽 비교.",
        "date": "2026. 9. 19.",
        "time": "오후 3:20"
    },
    {
        "region": "경주",
        "id": "2540509218407138905",
        "file": "20260918_gyeongju_dog_stay.html",
        "title": "2026 경주 반려견 동반 한옥 숙소 추천 BEST 4: 보문단지 독채 마당 & 감성 스테이",
        "labels": "경주 반려견 숙소, 경주 애견동반 한옥, 보문단지 애견 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 경주 반려견 동반 숙소 BEST 4 추천! 고즈넉한 한옥 독채 마당, 보문단지 인근 힐링 펜션 비교 및 KTX 신경주역 반려견 기차 여행 가이드 총정리.",
        "date": "2026. 9. 19.",
        "time": "오후 7:15"
    },
    {
        "region": "양양",
        "id": "1855550191021448765",
        "file": "20260918_yangyang_dog_stay.html",
        "title": "2026 양양 반려견 동반 숙소 추천 BEST 4: 서피비치 멍비치 전용 글램핑 & 힐링 펜션",
        "labels": "양양 반려견 숙소, 양양 애견동반 글램핑, 양양 멍비치 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 양양 반려견 동반 숙소 BEST 4 추천! 국내 최초 댕댕이 전용 해변 멍비치 인근 펜션, 프라이빗 숲속 글램핑 비교 및 반려견 짐싸기 체크리스트 총정리.",
        "date": "2026. 9. 19.",
        "time": "오후 11:30"
    },
    {
        "region": "강릉",
        "id": None, # New Post
        "file": "20260918_gangneung_dog_stay.html",
        "title": "2026 강릉 반려견 동반 숙소 추천 BEST 4: 경포대 오션뷰 호텔부터 숲속 펜션까지",
        "labels": "강릉 반려견 숙소, 강릉 애견동반 호텔, 경포대 애견 펜션, 반려견 여행, 아토트립",
        "desc": "2026년 최신 강릉 반려견 동반 숙소 BEST 4 추천! 경포대 파노라마 오션뷰, 울창한 소나무 숲속 독채 및 KTX 강릉역 반려견 동반 팁 완벽 정리.",
        "date": "2026. 9. 20.",
        "time": "오전 3:45"
    }
]

def run_jxa(code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    return res.stdout.strip()

def process_post(p):
    region = p["region"]
    post_id = p["id"]
    date_val = p["date"]
    time_val = p["time"]
    title = p["title"]
    labels = p["labels"]
    desc = p["desc"]
    html_path = os.path.join("/Users/sgk/Posting/Blogger/posts", p["file"])

    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()

    encoded_html = urllib.parse.quote(html)

    print(f"\n==========================================")
    print(f"[{region}] Starting Overwrite & Schedule -> {date_val} {time_val}")
    print(f"==========================================")

    # 1. If post already published, go to posts list and revert to draft
    if post_id:
        print(f"[{region}] Step 1: Navigating to posts list to revert to draft...")
        nav_list_jxa = '''
        var chrome = Application("Google Chrome");
        var tab = chrome.windows[0].tabs[1];
        tab.url = "https://www.blogger.com/blog/posts/3287113241520886880";
        '''
        run_jxa(nav_list_jxa)
        time.sleep(3.5)

        revert_js = f'''
        (() => {{
            const items = Array.from(document.querySelectorAll("div.yGrhUb[role=listitem]"));
            for (let it of items) {{
                if (it.outerHTML.includes("{post_id}")) {{
                    const draftBtn = it.querySelector("[aria-label*='초안으로 되돌리기']");
                    if (draftBtn) {{
                        draftBtn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                        draftBtn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                        draftBtn.click();
                        return "REVERTED_TO_DRAFT";
                    }}
                    return "ALREADY_DRAFT_OR_NO_BTN";
                }}
            }}
            return "POST_NOT_FOUND_ON_LIST";
        }})()
        '''
        from scripts.run_clean_js import exec_js
        rev_res = exec_js(revert_js)
        print(f"[{region}] Revert res: {rev_res}")
        time.sleep(2.5)

    # 2. Navigate to editor
    print(f"[{region}] Step 2: Opening editor...")
    if post_id:
        edit_url = f"https://www.blogger.com/blog/post/edit/3287113241520886880/{post_id}"
    else:
        edit_url = "https://www.blogger.com/blog/post/edit/3287113241520886880"

    nav_edit_jxa = f'''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];
    tab.url = "{edit_url}";
    '''
    run_jxa(nav_edit_jxa)
    time.sleep(4.5)

    from scripts.run_clean_js import exec_js

    # 3. Inject Metadata (Title, Labels, Search Desc) and ensure HTML view
    print(f"[{region}] Step 3: Setting metadata and ensuring HTML view...")
    meta_js = f'''(() => {{
        // Title
        const titleInput = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
        if (titleInput) {{
            titleInput.value = "{title}";
            titleInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            titleInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        // Labels
        const labelInput = document.querySelector("textarea[aria-label*='라벨'], input[aria-label*='라벨']");
        if (labelInput) {{
            labelInput.value = "{labels}";
            labelInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            labelInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        // Description
        const descHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("검색 설명"));
        if (descHeader && !document.querySelector("textarea[aria-label*='검색 설명']")) {{
            descHeader.click();
        }}
        const descInput = document.querySelector("textarea[aria-label*='검색 설명'], textarea[aria-label*='Search description']");
        if (descInput) {{
            descInput.value = "{desc}";
            descInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            descInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
        }}

        // Switch to HTML view if not already
        const cm = document.querySelector(".CodeMirror");
        if (!cm || window.getComputedStyle(cm).display === "none") {{
            const toggleBtn = document.querySelector("[aria-label*='보기 전환']");
            if (toggleBtn) {{
                toggleBtn.click();
                const htmlItem = Array.from(document.querySelectorAll("div.MocG8c")).find(d => d.innerText.includes("HTML 보기"));
                if (htmlItem) htmlItem.click();
            }}
        }}

        return "META_SET_HTML_MODE_CHECKED";
    }})()'''
    meta_res = exec_js(meta_js)
    print(f"[{region}] Meta res: {meta_res}")
    time.sleep(2.0)

    # 4. Inject Full HTML into CodeMirror via main world javascript: url
    print(f"[{region}] Step 4: Injecting full HTML into CodeMirror...")
    inject_jxa = f'''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];

    tab.execute({{javascript: `document.body.setAttribute("data-raw-html", decodeURIComponent("{encoded_html}"));`}});
    delay(0.5);

    tab.url = "javascript:void((() => {{ const h = document.body.getAttribute('data-raw-html'); const cm = document.querySelector('.CodeMirror'); if (cm && cm.CodeMirror && h) {{ cm.CodeMirror.setValue(h); cm.CodeMirror.save(); document.body.setAttribute('data-inject-status', 'SUCCESS_' + h.length); }} else {{ document.body.setAttribute('data-inject-status', 'ERR_NO_CM'); }} }})())";
    delay(1.5);

    var status = tab.execute({{javascript: "document.body.getAttribute('data-inject-status')"}});
    status;
    '''
    inject_res = run_jxa(inject_jxa)
    print(f"[{region}] Main world HTML Inject status: {inject_res}")
    time.sleep(1.5)

    # 5. Set Schedule Date & Time
    print(f"[{region}] Step 5: Configuring Schedule -> {date_val} {time_val}...")
    sched_js = f'''(() => {{
        const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
        if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
            dateHeader.click();
        }}

        const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => (r.innerText && r.innerText.includes("날짜 및 시간 설정")) || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
        if (customRadio) customRadio.click();

        const dateInput = document.querySelector("input[aria-label*='날짜']");
        if (dateInput) {{
            dateInput.focus();
            dateInput.value = "{date_val}";
            dateInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            dateInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
            dateInput.dispatchEvent(new KeyboardEvent("keydown", {{ key: "Enter", keyCode: 13, bubbles: true }}));
            dateInput.dispatchEvent(new Event("blur", {{ bubbles: true }}));
        }}

        const timeInput = document.querySelector("input[aria-label*='시간']");
        if (timeInput) {{
            timeInput.focus();
            timeInput.value = "{time_val}";
            timeInput.dispatchEvent(new Event("input", {{ bubbles: true }}));
            timeInput.dispatchEvent(new Event("change", {{ bubbles: true }}));
            timeInput.dispatchEvent(new KeyboardEvent("keydown", {{ key: "Enter", keyCode: 13, bubbles: true }}));
            timeInput.dispatchEvent(new Event("blur", {{ bubbles: true }}));
        }}

        return "SCHEDULE_CONFIGURED";
    }})()'''
    sched_res = exec_js(sched_js)
    print(f"[{region}] Sched res: {sched_res}")
    time.sleep(2.0)

    # 6. Click Publish / Schedule button
    print(f"[{region}] Step 6: Clicking Publish / Schedule...")
    click_js = '''(() => {
        const btn = Array.from(document.querySelectorAll("div[role=button], button")).find(b => {
            const t = (b.innerText || "").trim();
            const a = b.getAttribute("aria-label") || "";
            return t === "게시" || t === "예약" || a === "게시" || a === "예약";
        });
        if (btn) {
            btn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            btn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            btn.click();
            return "CLICKED_PUBLISH";
        }
        return "NO_PUB_BTN";
    })()'''
    pub_res = exec_js(click_js)
    print(f"[{region}] Publish click: {pub_res}")
    time.sleep(2.5)

    # 7. Confirm in modal
    print(f"[{region}] Step 7: Confirming modal...")
    conf_js = '''(() => {
        const dialog = document.querySelector("div[role=dialog]");
        const btns = Array.from((dialog || document).querySelectorAll("div[role=button], button"));
        const confirmBtn = btns.find(b => {
            const txt = (b.innerText || "").trim();
            return txt === "확인" || txt === "게시" || txt === "예약";
        });
        if (confirmBtn) {
            confirmBtn.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
            confirmBtn.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
            confirmBtn.click();
            return "CONFIRMED";
        }
        return "NO_MODAL_CONFIRM";
    })()'''
    conf_res = exec_js(conf_js)
    print(f"[{region}] Confirm res: {conf_res}")
    time.sleep(4.0)

def main():
    print("=== STARTING MASTER BATCH SCHEDULER ===")
    for p in TARGET_POSTS:
        try:
            process_post(p)
        except Exception as e:
            print(f"[ERROR on {p['region']}] {e}")
        time.sleep(2.0)

    # Final Verification on post list
    print("\n=== FINAL VERIFICATION ON POSTS LIST ===")
    nav_list_jxa = '''
    var chrome = Application("Google Chrome");
    var tab = chrome.windows[0].tabs[1];
    tab.url = "https://www.blogger.com/blog/posts/3287113241520886880";
    '''
    run_jxa(nav_list_jxa)
    time.sleep(4.0)

    from scripts.run_clean_js import exec_js
    check_js = '''(() => {
        const text = document.body.innerText;
        const m = text.match(/(전체\\(\\d+개\\)[\\s\\S]*?휴지통\\(\\d+개\\))/);
        return m ? m[1] : "NO_COUNTS";
    })()'''
    counts = exec_js(check_js)
    print("COUNTS:\n", counts)

if __name__ == "__main__":
    main()
