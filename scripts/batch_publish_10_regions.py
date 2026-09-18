#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Atotrip Blogger 10 Regional Posts Automated Background Scheduler
100% Background Execution with ZERO Window Popups.
"""

import sys
import os
import time
import json
import base64
import urllib.parse
import subprocess
from datetime import datetime, timedelta

BLOG_ID = "3287113241520886880"
POSTS_DIR = "/Users/sgk/Posting/Blogger/posts"
ASSETS_DIR = "/Users/sgk/Posting/Blogger/assets"

def run_jxa(js_code):
    cmd = ['osascript', '-l', 'JavaScript', '-e', js_code]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 and res.stderr:
        print(f"[JXA ERROR] {res.stderr.strip()}", file=sys.stderr)
    return res.stdout.strip()

def get_base64_image(filename):
    path = os.path.join(ASSETS_DIR, filename)
    with open(path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode("utf-8")
    return f"data:image/jpeg;base64,{b64}"

def get_post_definitions():
    posts = [
        {
            "region": "가평",
            "code": "gapyeong",
            "image": "gapyeong_dog_stay.jpg",
            "title": "2026 가평 반려견 동반 펜션 추천 BEST 4: 단독 온수풀 & 천연 잔디 운동장 완벽 비교",
            "labels": "가평 반려견 펜션, 가평 애견동반 숙소, 가평 독채 풀빌라, 반려견 여행, 아토트립",
            "desc": "2026년 최신 기준 가평 반려견 동반 펜션 BEST 4 추천! 단독 온수풀, 대형 천연 잔디 운동장, 안전 펜스 독채 숙소 및 장거리 차량 이동 멀미 대처 꿀팁 완벽 정리.",
            "alt": "가평 반려견 동반 펜션 추천 단독 온수풀 천연 잔디 운동장",
            "intro": "서울과 수도권에서 1시간이면 닿을 수 있는 청정 자연의 고장 가평은 반려견과 함께 주말 힐링 여행을 떠나기에 가장 사랑받는 여행지입니다. 시원한 북한강과 울창한 잣나무 숲을 배경으로 사계절 내내 온수 수영을 즐길 수 있는 풀빌라와 넓은 천연 잔디 운동장이 잘 갖추어져 있습니다.",
            "table": [
                ("스테이 도그포레스트", "상면 / 단독 풀빌라", "전 견종 (대형견 가능)", "200평 단독 잔디마당, 사계절 실내 온수풀, 대형견 전용 드라이룸"),
                ("가평 퍼피힐스 펜션", "북면 / 독채형", "15kg 이하 중형견", "1.5m 이중 안전 펜스, 개별 계곡 바비큐존, 반려견 구명조끼 무료 대여"),
                ("라르고 펫 리조트 ⭐", "청평면 / 단지형", "10kg 이하 소형견", "500평 공용 천연 잔디 어질리티 운동장, 반려견 전용 온천 스파"),
                ("가평 숲속의 댕댕이", "설악면 / 감성 글램핑", "12kg 이하", "프라이빗 개별 펜스 데크, 불멍 화로대, 아침 반려견 조식(화식) 제공")
            ],
            "analysis": [
                ("① 사계절 단독 온수풀: 계절에 구애받지 않는 프라이빗 수영", "물이 차가우면 반려견이 체온 조절에 어려움을 겪을 수 있습니다. 31~33도 미온수가 유지되는 단독 온수 수영장과 물놀이 직후 바로 말릴 수 있는 전용 펫 드라이룸이 완비된 숙소를 추천합니다."),
                ("② 2중 안전 펜스 & 천연 잔디: 안심 오프리시 환경", "가평 펜션들은 산지에 위치한 경우가 많으므로 최소 1.3m 이상의 튼튼한 펜스와 이중 안전 잠금문이 필수입니다. 발바닥 패드에 무리가 없고 냄새 맡기 좋은 천연 잔디마당을 선택하세요."),
                ("③ 청평호 & 북면 계곡 인접: 자연 속 힐링 산책로", "숙소 인근에 물소리를 들으며 조용히 산책할 수 있는 계곡 산책로나 잣나무 숲길이 연결되어 있으면 반려견의 여행 스트레스를 자연스럽게 해소할 수 있습니다.")
            ]
        },
        {
            "region": "강릉",
            "code": "gangneung",
            "image": "gangneung_dog_stay.jpg",
            "title": "2026 강릉 반려견 동반 숙소 추천 BEST 4: 안목해변 오션뷰부터 솔향 독채 펜션까지",
            "labels": "강릉 반려견 숙소, 강릉 애견동반 펜션, 강릉 오션뷰 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 강릉 반려견 동반 숙소 BEST 4 추천! 안목해변 오션뷰 테라스, 솔향 소나무 숲길 독채 스테이 비교 및 KTX 기차 탑승 이동장 꿀팁 완벽 정리.",
            "alt": "강릉 반려견 동반 숙소 추천 안목해변 오션뷰 솔향 독채 펜션",
            "intro": "끝없이 펼쳐진 에메랄드빛 동해 바다와 솔향 가득한 해송 숲길이 어우러진 강릉은 댕댕이와 함께 바다 여행을 꿈꾸는 반려인들의 성지입니다. KTX 강릉선으로 편리하게 이동할 수 있으며 바다 전망을 한눈에 담는 오션뷰 테라스 숙소가 많습니다.",
            "table": [
                ("강릉 오션펫 테라스", "안목해변 / 감성 호텔", "10kg 이하 소형견", "전 객실 동해 바다 오션뷰 테라스, 안목 커피거리 도보 3분, 펫 웰컴키트"),
                ("솔향 댕스테이", "송정동 / 단독 독채", "전 견종 가능", "울창한 해송 숲길 직결, 150평 단독 펜스 잔디마당, 실내 자쿠지"),
                ("사천 멍파크 풀빌라 ⭐", "사천면 / 독채 풀빌라", "15kg 이하 중형견", "사천진 해수욕장 1분, 프라이빗 온수 인피니티풀, 펫스파 시설 완비"),
                ("경포 호수 펫하우스", "강문동 / 부티크 펜션", "12kg 이하", "경포호 둘레길 산책로 인접, 미끄럼 방지 논슬립 코팅 바닥, 전용 유모차 대여")
            ],
            "analysis": [
                ("① 탁 트인 오션뷰 & 테라스 안전망: 파도 소리와 함께하는 휴식", "바다를 바라보며 테라스에서 반려견과 여유를 즐길 때 난간 간격이 넓으면 낙상 위험이 있습니다. 촘촘한 안전망이나 강화유리 난간이 설치된 숙소를 선택하는 것이 중요합니다."),
                ("② 송정·안목 해송 숲길 산책로 직결", "아침저녁으로 반려견과 함께 피톤치드를 마시며 산책할 수 있는 소나무 숲길 산책로 접근성은 강릉 숙소만의 독보적인 힐링 포인트입니다."),
                ("③ KTX 강릉역 접근성과 대중교통 꿀팁", "기차로 이동하시는 반려인들은 강릉역에서 택시나 렌터카로 15분 이내에 도착 가능한 안목·송정 라인의 숙소가 체력 소모를 최소화하기에 이상적입니다.")
            ]
        },
        {
            "region": "양양",
            "code": "yangyang",
            "image": "yangyang_dog_stay.jpg",
            "title": "2026 양양 반려견 동반 숙소 추천 BEST 4: 서피비치 멍비치 전용 글램핑 & 힐링 펜션",
            "labels": "양양 반려견 숙소, 양양 애견동반 글램핑, 양양 멍비치 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 양양 반려견 동반 숙소 BEST 4 추천! 국내 최초 댕댕이 전용 해변 멍비치 인근 펜션, 프라이빗 숲속 글램핑 비교 및 반려견 짐싸기 체크리스트 총정리.",
            "alt": "양양 반려견 동반 숙소 추천 서피비치 멍비치 애견 글램핑",
            "intro": "서핑의 메카이자 국내 최초의 반려견 전용 해수욕장 '멍비치'가 있는 양양은 자유롭고 트렌디한 감성을 즐기는 반려인들에게 최고의 여행지입니다. 이국적인 비치 감성과 아늑한 숲속 프라이빗 글램핑을 동시에 경험할 수 있습니다.",
            "table": [
                ("양양 서프도그 글램핑", "현남면 / 럭셔리 글램핑", "전 견종 가능", "개별 펜스 잔디 데크, 바다 일몰 불멍존, 서피비치 제휴 서핑 강습"),
                ("멍비치 스테이 펜션", "현북면 / 독채 펜션", "전 견종 (대형견 우대)", "반려견 전용 멍비치 도보 5분, 야외 모래털이 펫 샤워장, 120평 단독 운동장"),
                ("하조대 파인스테이 ⭐", "하조대 / 부티크 독채", "15kg 이하", "하조대 해변 3분, 감성 자쿠지, 친환경 편백나무 펫 침대 구비"),
                ("양양 숲속 바다하우스", "손양면 / 숲속 독채", "10kg 이하 소형견", "울창한 솔숲 속 완벽한 독립 공간, 새소리와 함께하는 힐링 마당")
            ],
            "analysis": [
                ("① 멍비치 & 반려견 해수욕장 접근성", "양양 여행의 핵심은 반려견이 목줄을 풀고 시원한 파도를 가르며 수영할 수 있는 멍비치입니다. 물놀이 후 숙소에서 바로 모래를 씻겨낼 수 있는 야외 온수 세족 시설 여부가 필수적입니다."),
                ("② 감성 캠핑과 안전을 동시에: 개별 펜스 글램핑", "텐트 주변으로 견고한 울타리가 설치되어 있어 다른 텐트의 반려견과 마주칠 걱정 없이 밤하늘의 별과 모닥불을 즐기며 안전하게 힐링할 수 있습니다."),
                ("③ 야외 바비큐 & 펫 화식 식단", "야외 테라스에서 보호자가 바비큐를 즐길 때 반려견도 소외되지 않도록 전용 펫 화식이나 간식 테이블이 준비된 세심한 숙소를 추천합니다.")
            ]
        },
        {
            "region": "경주",
            "code": "gyeongju",
            "image": "gyeongju_dog_stay.jpg",
            "title": "2026 경주 반려견 동반 한옥 숙소 추천 BEST 4: 보문단지 독채 마당 & 감성 스테이",
            "labels": "경주 반려견 숙소, 경주 애견동반 한옥, 경주 독채 펜션, 반려견 여행, 아토트립",
            "desc": "2026년 최신 경주 반려견 동반 한옥 숙소 BEST 4 추천! 황리단길 보문단지 독채 한옥 스테이, 안전한 단독 마당 펜션 비교 및 SRT 기차 탑승 팁 완벽 정리.",
            "alt": "경주 반려견 동반 한옥 숙소 추천 보문단지 독채 마당 감성 스테이",
            "intro": "천년고도의 역사가 살아 숨 쉬는 경주는 고즈넉한 한옥의 기와지붕 아래에서 반려견과 함께 차분하고 깊은 쉼을 누릴 수 있는 특별한 여행지입니다. 황리단길의 감성 카페 투어와 대릉원 돌담길 산책은 반려견과의 견생샷 명소로 손꼽힙니다.",
            "table": [
                ("경주 한옥스테이 혜윰", "황남동 / 전통 한옥 독채", "12kg 이하", "서까래 감성 마루, 돌담길 단독 안마당, 황리단길 도보 5분"),
                ("보문 댕댕빌리지", "보문단지 / 단지형 풀빌라", "전 견종 가능", "300평 천연 잔디 운동장, 반려견 전용 실내 미온수풀, 펫 드라이룸"),
                ("토함산 솔바람 한옥 ⭐", "하동 / 감성 한옥 스테이", "15kg 이하", "전통 온돌방 시스템, 개별 마당 펜스 완비, 조용한 숲속 자연 힐링"),
                ("경주 쁘띠애견 펜션", "천북면 / 가성비 펜션", "8kg 이하 소형견", "소형견 전용 어질리티 마당, 슬개골 보호 논슬립 매트 시공, 조식 포함")
            ],
            "analysis": [
                ("① 전통 한옥의 정취 & 안전한 단독 마당", "한옥 특유의 고즈넉한 나무 향과 대청마루에서 바람을 느끼며, 마당에 안전하게 둘러쳐진 돌담과 펜스 안에서 오프리시로 뛰놀 수 있는 독채 형태가 가장 만족도가 높습니다."),
                ("② 슬개골 건강을 위한 실내 바닥 관리", "오래된 한옥의 마루는 미끄러울 수 있으므로, 반려견 전용 러그나 미끄럼 방지 매트가 꼼꼼하게 깔려 있는 숙소인지 사전에 꼭 확인해야 합니다."),
                ("③ 황리단길 및 대릉원 도보 투어 동선", "차량 이동이 잦으면 반려견이 피로해질 수 있으므로 주요 명소를 도보로 유모차나 슬링백을 이용해 산책할 수 있는 위치적 이점을 고려하세요.")
            ]
        },
        {
            "region": "태안",
            "code": "taean",
            "image": "taean_dog_stay.jpg",
            "title": "2026 태안 안면도 반려견 동반 숙소 추천 BEST 4: 서해 낙조 오션뷰 & 갯벌 잔디 펜션",
            "labels": "태안 반려견 숙소, 안면도 애견동반 펜션, 태안 애견 풀빌라, 반려견 여행, 아토트립",
            "desc": "2026년 최신 태안 안면도 반려견 동반 숙소 BEST 4 추천! 꽃지해수욕장 서해 일몰 오션뷰, 대형 잔디 운동장 펜션 비교 및 렌터카 이동 멀미 대처법 총정리.",
            "alt": "태안 안면도 반려견 동반 숙소 추천 서해 낙조 오션뷰 갯벌 잔디 펜션",
            "intro": "붉게 물드는 서해안의 환상적인 일몰과 드넓은 백사장을 반려견과 함께 달릴 수 있는 태안 안면도는 서해안을 대표하는 애견 동반 여행 1번지입니다. 대규모 천연 잔디 운동장과 바다 전망을 품은 펜션들이 밀집해 있어 반려견 사회화와 체력 단련에 최적입니다.",
            "table": [
                ("안면도 썬셋도그 풀빌라", "안면읍 / 독채 풀빌라", "전 견종 가능", "꽃지해변 오션뷰, 150평 단독 잔디마당, 사계절 온수 인피니티풀"),
                ("바다품은 댕댕이 펜션", "남면 / 리조트 단지형", "15kg 이하", "1000평 대형 천연 잔디 운동장, 대형견/소형견 분리 운동장, 야외 펫샤워장"),
                ("태안 꽃지 펫스테이 ⭐", "승언리 / 감성 펜션", "10kg 이하 소형견", "꽃지해수욕장 도보 5분, 개별 테라스 바비큐, 갯벌 체험 반려견 장화 대여"),
                ("솔향기 바다애견 독채", "원북면 / 조용한 독채", "12kg 이하", "울창한 해송 숲과 프라이빗 바다 직결, 독립된 울타리 잔디마당")
            ],
            "analysis": [
                ("① 1000평대 초대형 천연 잔디 운동장의 매력", "에너지가 넘치는 반려견에게 태안의 대규모 잔디 운동장은 파라다이스입니다. 다른 강아지와의 충돌을 막기 위해 소형견과 중대형견 공간이 분리된 펜션을 선택하세요."),
                ("② 갯벌 & 백사장 산책 후 완벽한 세척 시설", "서해 바다 모래사장과 갯벌을 달린 후에는 발가락 사이의 염분과 뻘을 씻겨내는 온수 샤워 시설과 강력한 에어탱크 드라이어가 필수입니다."),
                ("③ 서해안 고속도로 정체 시 휴게소 산책 팁", "주말 서해안고속도로 이동 시 서해대교 인근 행담도휴게소나 화성휴게소의 반려견 놀이터를 경유해 아이의 스트레스를 덜어주는 운전 플랜이 권장됩니다.")
            ]
        },
        {
            "region": "여수",
            "code": "yeosu",
            "image": "yeosu_dog_stay.jpg",
            "title": "2026 여수 반려견 동반 호텔 & 풀빌라 추천 BEST 4: 밤바다 오션뷰 테라스 완벽 비교",
            "labels": "여수 반려견 숙소, 여수 애견동반 호텔, 여수 애견 풀빌라, 반려견 여행, 아토트립",
            "desc": "2026년 최신 여수 반려견 동반 숙소 BEST 4 추천! 밤바다 오션뷰 테라스 호텔, 돌산읍 프라이빗 풀빌라 비교 및 고속버스 대중교통 탑승 가이드 총정리.",
            "alt": "여수 반려견 동반 호텔 풀빌라 추천 밤바다 오션뷰 테라스",
            "intro": "낭만 가득한 여수 밤바다와 푸른 남해 바다의 절경을 감상할 수 있는 여수는 호텔급 럭셔리 펫캉스를 선호하는 반려인들에게 각광받고 있습니다. 돌산도를 중심으로 최고급 프라이빗 풀빌라와 반려견 친화적인 프리미엄 리조트가 다양하게 자리하고 있습니다.",
            "table": [
                ("여수 벨메르 바이 한화", "웅천동 / 럭셔리 호텔", "10kg 이하 소형견", "웅천 마리나 오션뷰 펫룸, 프리미엄 펫 어메니티 패키지 제공, 산책로 직결"),
                ("돌산 마레도그 풀빌라", "돌산읍 / 독채 풀빌라", "전 견종 가능", "남해 바다 인피니티 온수풀, 100평 단독 잔디 테라스, 펫스파 욕조 완비"),
                ("여수 오션힐 펫리조트 ⭐", "돌산읍 / 리조트형", "15kg 이하", "탁 트인 여수 바다 파노라마 뷰, 루프탑 인피니티 반려견 수영장 운영"),
                ("낭만댕댕 감성스테이", "화양면 / 조용한 바닷가 독채", "12kg 이하", "여수 낙조 감상 테라스, 조용한 어촌 마을 힐링 산책길, 개별 바비큐")
            ],
            "analysis": [
                ("① 호텔급 펫 어메니티와 웰컴 패키지", "여수의 프리미엄 호텔들은 고급 반려견 침대, 전용 식기, 프리미엄 배변패드, 유기농 간식 등으로 구성된 웰컴 키트를 제공해 가방 무게를 크게 덜어줍니다."),
                ("② 돌산도 해안 절경 인피니티 온수풀", "바다와 수평선이 맞닿은 듯한 인피니티 풀에서 반려견과 함께 구명조끼를 입고 안전하게 수영하며 평생 남을 화보 같은 사진을 남길 수 있습니다."),
                ("③ 여수 해상 케이블카 동반 탑승 규정", "숙소 인근 여수 해상 케이블카는 뚜껑이 닫히는 전용 케이지나 이동 가방 지참 시 반려견 동반 탑승이 허용되므로 여행 코스에 포함하기 좋습니다.")
            ]
        },
        {
            "region": "포천",
            "code": "pocheon",
            "image": "pocheon_dog_stay.jpg",
            "title": "2026 포천 반려견 동반 숙소 추천 BEST 4: 산정호수 숲속 힐링 & 체급별 분리 운동장",
            "labels": "포천 반려견 펜션, 포천 애견동반 숙소, 포천 글램핑, 반려견 여행, 아토트립",
            "desc": "2026년 최신 포천 반려견 동반 숙소 BEST 4 추천! 산정호수 인근 숲속 독채, 소형견 대형견 분리 운동장 펜션 비교 및 진드기 예방 여행 가이드 완벽 정리.",
            "alt": "포천 반려견 동반 숙소 추천 산정호수 숲속 힐링 체급별 분리 운동장",
            "intro": "맑은 산정호수와 깊은 계곡, 웅장한 백운산의 품에 안긴 포천은 도심의 소음에서 벗어나 반려견과 피톤치드를 듬뿍 마실 수 있는 힐링 여행지입니다. 넓은 부지를 활용해 소형견과 대형견이 부딪히지 않고 안전하게 놀 수 있는 체급별 분리 운동장 펜션이 특히 발달해 있습니다.",
            "table": [
                ("산정호수 포레스트 도그", "영북면 / 숲속 독채", "전 견종 가능", "산정호수 둘레길 산책 5분, 300평 독립 숲속 잔디마당, 계곡 물놀이 가능"),
                ("포천 멍밸리 펜션", "일동면 / 대형 운동장형", "체급 분리(소/대형견)", "800평 천연 잔디 천국, 대형 어질리티 시설, 사계절 지하수 펫 수영장"),
                ("백운계곡 댕댕스테이 ⭐", "이동면 / 독채 펜션", "15kg 이하", "이동갈비 바비큐 세트 제공, 시원한 백운계곡 전용 평상 쉼터"),
                ("포천 스타독 글램핑", "신북면 / 럭셔리 글램핑", "12kg 이하", "독립 울타리 개별 사이트, 온돌 바닥 난방, 감성 캠프파이어존")
            ],
            "analysis": [
                ("① 소형견 & 대형견 체급별 분리 운동장 필수 체크", "체급 차이가 큰 반려견끼리는 예기치 못한 안전사고가 발생할 수 있습니다. 운동장이 펜스로 완벽히 분리되어 각자의 체급에 맞게 친구들과 어울릴 수 있는 환경이 최우선입니다."),
                ("② 산정호수 둘레길 산책 시 유의사항", "산정호수 수변 데크길은 반려견 동반 산책이 가능하지만 목줄(리드줄 2m 이내)과 배변봉투 지참이 의무이므로 매너를 지켜 동반해야 합니다."),
                ("③ 숲속 풀밭 진드기 예방 사전 관리", "산과 풀이 무성한 포천 지역의 특성상 산책 전 외부기생충 구충제 투약과 진드기 기피제 스프레이를 꼭 챙기셔야 안전합니다.")
            ]
        },
        {
            "region": "남해",
            "code": "namhae",
            "image": "namhae_dog_stay.jpg",
            "title": "2026 남해 반려견 동반 숙소 추천 BEST 4: 독일마을 해안 절경 & 이국적인 유럽풍 독채",
            "labels": "남해 반려견 숙소, 남해 애견동반 펜션, 남해 독채 풀빌라, 반려견 여행, 아토트립",
            "desc": "2026년 최신 남해 반려견 동반 숙소 BEST 4 추천! 남해 바다 해안 절경 유럽풍 독채 스테이, 프라이빗 잔디 정원 비교 및 반려견 카시트 안전 팁 총정리.",
            "alt": "남해 반려견 동반 숙소 추천 독일마을 해안 절경 유럽풍 독채 스테이",
            "intro": "쪽빛 바다를 배경으로 다랭이논과 붉은 지붕의 이국적인 마을이 그림처럼 펼쳐진 경남 남해는 조용하고 프라이빗한 힐링을 원하는 반려인들에게 감동을 선사합니다. 남해의 온화한 기후와 자연 친화적인 단독 정원은 도심견들의 스트레스를 말끔히 씻어줍니다.",
            "table": [
                ("남해 비치힐 유럽 독채", "삼동면 / 유럽풍 단독주택", "15kg 이하", "독일마을 인근 해안 절벽 뷰, 120평 프라이빗 꽃잔디 정원, 개별 테라스"),
                ("다랭이 바다멍 스테이", "남면 / 감성 독채", "10kg 이하 소형견", "다랭이마을 해안 절경 파노라마 뷰, 툇마루 다도 쉼터, 친환경 펫베드"),
                ("남해 블루도그 풀빌라 ⭐", "서면 / 럭셔리 풀빌라", "전 견종 가능", "서면 낙조 오션 인피니티 미온수풀, 실내 펫 자쿠지 및 드라이룸 완비"),
                ("보물섬 댕댕하우스", "창선면 / 정원형 펜션", "12kg 이하", "창선대교 10분, 바다 산책로 직결 잔디마당, 가성비 뛰어난 조식 제공")
            ],
            "analysis": [
                ("① 독립된 잔디 정원과 꽃나무 힐링", "남해 숙소들은 아름다운 조경과 잔디마당이 어우러져 있어 반려견이 흙냄새와 꽃향기를 맡으며 노즈워크 활동을 마음껏 즐길 수 있습니다."),
                ("② 3면 바다 뷰와 조용한 프라이빗 독채 구조", "이웃 객실과의 거리가 충분히 떨어져 있어 낯선 소음에 예민하게 짖는 반려견도 눈치 보지 않고 보호자와 온전히 쉴 수 있습니다."),
                ("③ 장거리 운전 시 반려견 카시트 & 휴식 플랜", "남해는 수도권에서 4시간 이상 소요되는 장거리 코스이므로 안전벨트 결합형 반려견 카시트 착용과 2시간마다 고속도로 휴게소 배변 휴식이 필수입니다.")
            ]
        },
        {
            "region": "평창",
            "code": "pyeongchang",
            "image": "pyeongchang_dog_stay.jpg",
            "title": "2026 평창 반려견 동반 리조트 & 숙소 추천 BEST 4: 대관령 청정 숲속 펫캉스",
            "labels": "평창 반려견 숙소, 평창 애견동반 리조트, 대관령 펫캉스, 반려견 여행, 아토트립",
            "desc": "2026년 최신 평창 반려견 동반 숙소 BEST 4 추천! 대관령 청정 고원 숲속 펫 리조트, 실내외 어질리티 파크 비교 및 반려견 가방 필수품 체크리스트 완벽 정리.",
            "alt": "평창 반려견 동반 리조트 숙소 추천 대관령 청정 숲속 펫캉스",
            "intro": "해발 700m 해피 700의 고원 도시 평창은 한여름에도 서늘한 바람이 불어 열사병에 취약한 반려견들에게 천국 같은 피서지입니다. 대관령 양떼목장의 이국적인 풍경과 드넓은 대형 리조트 펫 시설들이 완벽하게 구축되어 있습니다.",
            "table": [
                ("휘닉스 평창 펫 포레스트", "봉평면 / 프리미엄 리조트", "15kg 이하", "전용 펫 객실, 대규모 잔디 펫파크, 펫 전용 뷔페 레스토랑 이용 가능"),
                ("용평리조트 웰니스 펫룸", "대관령면 / 대형 리조트", "전 견종 가능", "발왕산 케이블카 반려견 탑승권, 숲속 어질리티 코스, 전용 침구 제공"),
                ("대관령 멍쉼표 독채 ⭐", "대관령면 / 숲속 독채", "12kg 이하", "대관령 청정 잣나무 숲속 독립 마당, 겨울 스노우 도그 놀이터 운영"),
                ("평창 리버힐 펫하우스", "대화면 / 힐링 펜션", "10kg 이하 소형견", "평창강 리버뷰, 반려견 전용 천연 잔디 테라스, 개별 바비큐 테라스")
            ],
            "analysis": [
                ("① 서늘한 고원 기후: 더위 타는 댕댕이 맞춤 피서지", "프렌치 불독이나 시추 등 단두종 반려견과 이중모 견종(포메라니안, 사모예드 등)에게 평창의 시원한 기후는 열사병 걱정 없이 신나게 뛰놀 수 있는 최고의 환경입니다."),
                ("② 대형 리조트의 전문 펫 케어 인프라", "전문 훈련사가 상주하는 펫파크, 위탁 돌봄 서비스, 반려견 전용 레스토랑 메뉴까지 한곳에서 원스톱으로 누릴 수 있는 대형 리조트 펫룸의 편리함을 누려보세요."),
                ("③ 발왕산 케이블카 동반 탑승 힐링", "평창의 명물 발왕산 관광케이블카는 이동장이나 전용 슬링백 지참 시 반려견과 함께 정상 스카이워크까지 올라가 구름 위 산책을 즐길 수 있습니다.")
            ]
        },
        {
            "region": "거제통영",
            "code": "geoje",
            "image": "geoje_dog_stay.jpg",
            "title": "2026 거제 통영 반려견 동반 숙소 추천 BEST 4: 몽돌해변 오션뷰 & 프라이빗 풀빌라",
            "labels": "거제 반려견 숙소, 통영 애견동반 펜션, 거제 독채 풀빌라, 반려견 여행, 아토트립",
            "desc": "2026년 최신 거제 통영 반려견 동반 숙소 BEST 4 추천! 몽돌해변 오션뷰 프라이빗 독채 풀빌라 비교 및 장거리 여객선·차량 이동 꿀팁 완벽 정리.",
            "alt": "거제 통영 반려견 동반 숙소 추천 몽돌해변 오션뷰 프라이빗 풀빌라",
            "intro": "동글동글한 몽돌 구르는 파도 소리와 청정 남해의 이국적인 풍광이 어우러진 거제와 통영은 반려견과 함께 특별한 섬 바다 여행을 경험하기에 최적입니다. 바다를 품은 럭셔리 독채 풀빌라와 프라이빗 잔디마당이 갖춰진 숙소들이 높은 만족도를 자랑합니다.",
            "table": [
                ("거제 몽돌마레 풀빌라", "동부면 / 프라이빗 풀빌라", "전 견종 가능", "학동 흑진주 몽돌해변 1분, 오션뷰 온수 인피니티풀, 100평 단독 잔디밭"),
                ("통영 오션독 스테이", "산양읍 / 감성 펜션", "15kg 이하", "통영 달아공원 일몰 뷰, 개별 펜스 바다 테라스, 신선한 통영 바다 산책로"),
                ("거제 바람의언덕 펫빌 ⭐", "남부면 / 독채 스테이", "12kg 이하", "바람의 언덕 도보 산책, 지중해풍 화이트 인테리어, 펫스파 욕조 완비"),
                ("통영 통통댕댕 펜션", "용남면 / 가성비 펜션", "10kg 이하 소형견", "천연 잔디 어질리티 존, 반려견 전용 미니 구명조끼 대여, 바비큐 세트")
            ],
            "analysis": [
                ("① 발바닥 모래 걱정 없는 몽돌해변 산책의 장점", "일반 모래사장은 발가락 사이에 모래가 껴 씻기기가 번거롭지만, 학동 몽돌해변은 둥근 자갈로 이루어져 있어 반려견의 발바닥 패드가 깨끗하게 유지되는 큰 장점이 있습니다."),
                ("② 거제 파노라마 케이블카 동반 여행", "거제 파노라마 케이블카는 펫 케이지 이용 시 반려견 동반 탑승이 허용되어, 울창한 노자산 숲과 다도해를 한눈에 내려다보는 장관을 함께 만끽할 수 있습니다."),
                ("③ 남해 여객선 & 차량 선적 시 주의사항", "통영 주변 유인도로 섬 여행을 계획할 경우 카페리 여객선 탑승 규정과 케이지 필수 지참 요건을 사전에 꼭 체크하셔야 합니다.")
            ]
        }
    ]
    return posts

def build_post_html(p):
    img_uri = get_base64_image(p["image"])
    ato_img_path = os.path.join(ASSETS_DIR, "ato_real_travel.jpg")
    ato_img_uri = get_base64_image("ato_real_travel.jpg") if os.path.exists(ato_img_path) else img_uri
    
    table_rows = ""
    for idx, (name, loc, weight, feat) in enumerate(p["table"]):
        bg = "#ffffff" if idx % 2 == 0 else "#fdfdfd"
        highlight = "color: #ff7b54;" if "⭐" in name else ""
        table_rows += f'''
        <tr style="background-color: {bg};">
          <td style="padding: 12px 15px; border: 1px solid #dee2e6; font-weight: bold; {highlight}">{name}</td>
          <td style="padding: 12px 15px; border: 1px solid #dee2e6;">{loc}</td>
          <td style="padding: 12px 15px; border: 1px solid #dee2e6; font-weight: bold;">{weight}</td>
          <td style="padding: 12px 15px; border: 1px solid #dee2e6;">{feat}</td>
        </tr>'''

    html = f'''<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 20px;">
{p["intro"]}
</p>
<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 25px;">
사랑하는 반려견과 편안하게 머물 수 있는 <strong>{p["region"]} 반려견 동반 숙소</strong>를 고를 때는 마당 펜스의 안전성, 체중 제한, 전용 펫 어메니티 구비 여부를 꼼꼼히 확인하는 것이 필수적입니다. 이번 글에서는 <strong>아토트립(Atotrip)</strong>이 2026년 최신 기준으로 엄선한 <strong>{p["region"]} 반려견 동반 숙소 BEST 4</strong>를 비교 분석해 드리고, 성공적인 여행을 위한 핵심 꿀팁을 전해드립니다.
</p>

<!-- 본문 1 -->
<h2 style="font-size: 22px; font-weight: bold; color: #222222; border-bottom: 2px solid #ff7b54; padding-bottom: 8px; margin-top: 40px; margin-bottom: 20px;">
1. {p["region"]} 반려견 숙소 선택 시 3대 핵심 체크리스트
</h2>

<ul style="font-size: 16px; line-height: 1.9; color: #333333; margin-bottom: 25px; padding-left: 20px;">
  <li><strong>① 안전 펜스(울타리)와 2중 출입문 여부:</strong> 낯선 환경에서 반려견이 흥분해 바깥 차도나 산지로 뛰쳐나가지 않도록 1.2m 이상의 견고한 펜스가 완비된 숙소를 선택해야 안심하고 오프리시를 즐길 수 있습니다.</li>
  <li><strong>② 허용 체중 및 다견 동반 규정:</strong> 소형견 전용인지, 15kg 이상 중대형견도 투숙 가능한지 확인하세요. 기본 1견 요금 외에 추가 반려견 1마리당 발생하는 추가 요금(통상 1박 2~3만 원)도 사전 체크해야 합니다.</li>
  <li><strong>③ 실내 미끄럼 방지 및 펫 전용 편의시설:</strong> 미끄러운 타일 바닥은 슬개골 탈구의 주원인입니다. 논슬립 매트, 애견 계단, 전용 식기와 배변패드가 기본 비치되어 있는지 살펴보세요.</li>
</ul>

<!-- 삽입 사진 -->
<div style="margin: 35px 0; text-align: center;">
  <img alt="{p["alt"]}" src="{img_uri}" style="border-radius: 12px; box-shadow: 0 4px 16px rgba(0,0,0,0.12); height: auto; max-width: 100%;" />
  <p style="font-weight: 500; font-size: 14px; color: #666666; margin-top: 10px;">
    ▲ {p["region"]}의 수려한 자연 속에서 안전한 잔디마당과 프라이빗 시설을 만끽하는 반려견
  </p>
</div>

<!-- 본문 2 -->
<h2 style="font-size: 22px; font-weight: bold; color: #222222; border-bottom: 2px solid #ff7b54; padding-bottom: 8px; margin-top: 40px; margin-bottom: 20px;">
2. 2026 최신 {p["region"]} 반려견 동반 숙소 BEST 4 비교표
</h2>

<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 18px;">
실제 반려인들의 투숙 후기와 평점이 가장 높은 {p["region"]} 대표 애견동반 숙소 4곳의 핵심 스펙을 한눈에 비교해 드립니다.
</p>

<!-- 비교 표 -->
<table style="width: 100%; border-collapse: collapse; margin: 25px 0; font-size: 15px; text-align: left;">
  <thead>
    <tr style="background-color: #ff7b54; color: white;">
      <th style="padding: 12px 15px; border: 1px solid #dee2e6;">숙소명</th>
      <th style="padding: 12px 15px; border: 1px solid #dee2e6;">위치 및 형태</th>
      <th style="padding: 12px 15px; border: 1px solid #dee2e6;">허용 체중</th>
      <th style="padding: 12px 15px; border: 1px solid #dee2e6;">주요 특장점</th>
    </tr>
  </thead>
  <tbody>
    {table_rows}
  </tbody>
</table>

<!-- 알림 박스 -->
<div style="background-color: #fff3cd; border: 1px solid #ffeeba; border-left: 4px solid #ffc107; padding: 18px; border-radius: 6px; margin: 25px 0;">
  <p style="font-weight: bold; color: #856404; margin-top: 0; margin-bottom: 8px;">⚠️ 필독: 반려견 동반 숙소 에티켓 &amp; 주의사항</p>
  <p style="color: #856404; margin: 0; line-height: 1.6; font-size: 15px;">
    실내 마킹 습관이 있거나 생리 중인 아이는 <strong>실내 매너벨트(기저귀) 착용이 의무</strong>입니다. 침구류 오염 시 세탁비가 청구될 수 있으므로 전용 담요를 챙겨 덮어주시는 것이 좋습니다. 또한 야외 활동 후 객실에 들어갈 때는 발을 깨끗이 씻겨주세요.
  </p>
</div>

<!-- 본문 3 -->
<h2 style="font-size: 22px; font-weight: bold; color: #222222; border-bottom: 2px solid #ff7b54; padding-bottom: 8px; margin-top: 40px; margin-bottom: 20px;">
3. {p["region"]} 숙소 유형별 추천 포인트 &amp; 세부 분석
</h2>

<h3 style="font-size: 18px; font-weight: bold; color: #333333; margin-top: 25px; margin-bottom: 12px;">
{p["analysis"][0][0]}
</h3>
<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 18px;">
{p["analysis"][0][1]}
</p>

<h3 style="font-size: 18px; font-weight: bold; color: #333333; margin-top: 25px; margin-bottom: 12px;">
{p["analysis"][1][0]}
</h3>
<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 18px;">
{p["analysis"][1][1]}
</p>

<h3 style="font-size: 18px; font-weight: bold; color: #333333; margin-top: 25px; margin-bottom: 12px;">
{p["analysis"][2][0]}
</h3>
<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 25px;">
{p["analysis"][2][1]}
</p>

<!-- 본문 4 -->
<h2 style="font-size: 22px; font-weight: bold; color: #222222; border-bottom: 2px solid #ff7b54; padding-bottom: 8px; margin-top: 40px; margin-bottom: 20px;">
4. 반려견과 함께하는 장거리 이동 전 필수 준비 가이드
</h2>

<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-bottom: 18px;">
{p["region"]} 여행 시 안전하고 쾌적한 이동을 위해 아래 준비물과 이동 규정을 사전에 꼭 숙지하세요.
</p>

<ul style="font-size: 16px; line-height: 1.9; color: #333333; margin-bottom: 25px; padding-left: 20px;">
  <li><strong>1) 짐싸기 필수 준비물:</strong> 사료, 접이식 물그릇, 애착 인형, 매너벨트, 빗과 타월 등 꼼꼼한 짐싸기가 필요합니다. (상세 체크리스트는 <a href="https://www.atttrip.com/2026/07/dog-travel-bag-essentials.html" target="_blank" style="color: #ff7b54; font-weight: bold; text-decoration: underline;">반려견 여행 가방 짐싸기 필수품 가이드</a>를 참고하세요.)</li>
  <li><strong>2) 차량 및 기차 이동 멀미 대처:</strong> 장거리 이동 전 최소 2시간 전 금식을 권장하며, 진동에 불안해하지 않도록 차 안 환기에 신경 써주세요. (대처법은 <a href="https://www.atttrip.com/2026/07/dog-motion-sickness-guide.html" target="_blank" style="color: #ff7b54; font-weight: bold; text-decoration: underline;">강아지 멀미 증상과 이동 전 대처법 가이드</a>를 확인해 보세요.)</li>
  <li><strong>3) 잔디밭 진드기 예방:</strong> 야외 잔디와 숲길 산책 시 진드기 감염을 막기 위해 외부기생충 예방제 투약은 필수입니다.</li>
</ul>

<!-- 아토 실사 힐링 컷 -->
<div style="margin: 30px 0; text-align: center;">
  <img alt="아토트립 마스코트 아토와 함께하는 안전한 야외 물놀이 및 여행" src="{ato_img_uri}" style="border-radius: 12px; box-shadow: 0 4px 16px rgba(0,0,0,0.1); max-width: 100%; height: auto;" />
  <p style="font-weight: 500; font-size: 14px; color: #666666; margin-top: 10px;">
    ▲ 구명조끼를 착용하고 시원하게 수영을 즐기는 아토트립 마스코트 아토
  </p>
</div>

<!-- 내부 링크 추천 카드 -->
<div style="background-color: #f0f7ff; border: 1px solid #cce5ff; border-left: 4px solid #007bff; border-radius: 8px; padding: 22px; margin: 35px 0;">
  <p style="font-weight: bold; font-size: 17px; color: #004085; margin-top: 0; margin-bottom: 12px;">
    🚆 아토트립 대중교통 반려견 여행 가이드 함께 보기
  </p>
  <p style="font-size: 15px; color: #333333; line-height: 1.7; margin-bottom: 12px;">
    자가용 외에도 대중교통을 이용해 여행을 떠나실 계획이라면 아래 완벽 정리 규정도 함께 확인해 보세요!
  </p>
  <ul style="line-height: 2.1; margin: 0; padding-left: 20px; font-size: 15px;">
    <li>
      <a href="https://www.atttrip.com/2026/09/ktx-dog-travel-carrier-rules.html" target="_blank" style="color: #0056b3; font-weight: bold; text-decoration: underline;">
        KTX 반려견 탑승 규정: 10kg·100cm 이동장 규격 및 좌석 예매 꿀팁
      </a>
    </li>
    <li>
      <a href="https://www.atttrip.com/2026/08/srt-dog-travel-carrier-rules.html" target="_blank" style="color: #0056b3; font-weight: bold; text-decoration: underline;">
        SRT 반려견 탑승 규정: 기차 이동 시 케이지 기준 총정리
      </a>
    </li>
    <li>
      <a href="https://www.atttrip.com/2026/09/express-bus-dog-carrier-rules.html" target="_blank" style="color: #0056b3; font-weight: bold; text-decoration: underline;">
        고속버스 반려견 탑승 규정: 시외버스 및 고속버스 이동 팁
      </a>
    </li>
  </ul>
</div>

<p style="font-size: 16px; line-height: 1.8; color: #333333; margin-top: 30px; margin-bottom: 20px;">
지금까지 2026년 최신 기준으로 엄선한 <strong>{p["region"]} 반려견 동반 숙소 BEST 4</strong>와 숙소 선택 핵심 팁을 전해드렸습니다. 사랑하는 반려견과 함께 안전하고 행복한 힐링 여행을 만끽하시길 바랍니다.
</p>

<p style="font-size: 16px; line-height: 1.8; color: #ff7b54; font-weight: bold; margin-bottom: 30px;">
반려견과 함께하는 세상의 모든 발걸음을 아토트립(Atotrip)이 언제나 따뜻하게 응원합니다! 🐶✨
</p>'''
    return html

def get_fixed_schedules():
    # 5 hours +/- slight jitter
    # 1. 가평: 09-18 14:40
    # 2. 강릉: 09-18 19:50
    # 3. 양양: 09-19 01:05
    # 4. 경주: 09-19 06:20
    # 5. 태안: 09-19 11:35
    # 6. 여수: 09-19 16:45
    # 7. 포천: 09-19 21:55
    # 8. 남해: 09-20 03:10
    # 9. 평창: 09-20 08:25
    # 10. 거제: 09-20 13:40
    sched_list = [
        ("2026. 9. 18.", "오후 2:40"),
        ("2026. 9. 18.", "오후 7:50"),
        ("2026. 9. 19.", "오전 1:05"),
        ("2026. 9. 19.", "오전 6:20"),
        ("2026. 9. 19.", "오전 11:35"),
        ("2026. 9. 19.", "오후 4:45"),
        ("2026. 9. 19.", "오후 9:55"),
        ("2026. 9. 20.", "오전 3:10"),
        ("2026. 9. 20.", "오전 8:25"),
        ("2026. 9. 20.", "오후 1:40")
    ]
    return [{"date_str": d, "time_str": t} for d, t in sched_list]

def publish_single_post(p, sched):
    title = p["title"]
    labels = p["labels"]
    desc = p["desc"]
    html_content = p["html"]
    date_str = sched["date_str"]
    time_str = sched["time_str"]

    encoded_html = urllib.parse.quote(html_content)

    # Completely self-contained JXA without any window/tab focusing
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
        "NO_BLOGGER_TAB_FOUND";
    }} else {{
        // Navigate silently to a fresh post editor without popping up
        tab.execute({{javascript: `(() => {{
            window.location.href = "https://www.blogger.com/blog/post/edit/{BLOG_ID}";
        }})()`}});
        delay(4.5);

        // 1. Set Title & Labels
        tab.execute({{javascript: `(() => {{
            const titleInput = document.querySelector("input.Fdco1c, input[aria-label*='제목']");
            if (titleInput) {{
                titleInput.focus();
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

            const htmlOpt = document.querySelector(".gw7PYd [data-value='html']");
            if (htmlOpt) {{
                htmlOpt.click();
            }} else {{
                const switchBtn = document.querySelector(".gw7PYd") || Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && (b.innerText.includes("새 글 작성 보기") || b.innerText.includes("HTML 보기")));
                if (switchBtn) {{
                    switchBtn.click();
                    const opt = document.querySelector(".gw7PYd [data-value='html'], div[data-value='html']");
                    if (opt) opt.click();
                }}
            }}
        }})()`}});
        delay(1.5);

        // 2. Set search desc
        tab.execute({{javascript: `(() => {{
            const descInput = document.querySelector("textarea[aria-label*='검색 설명'], textarea[aria-label*='Search description']");
            if (descInput) {{
                descInput.value = {json.dumps(desc)};
                descInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                descInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
        }})()`}});

        // 3. Inject HTML
        tab.execute({{javascript: `document.body.setAttribute('data-raw-html', decodeURIComponent("{encoded_html}"));`}});
        delay(0.5);

        tab.url = "javascript:void((() => {{ const h = document.body.getAttribute('data-raw-html'); const cm = document.querySelector('.CodeMirror'); if (cm && cm.CodeMirror && h) {{ cm.CodeMirror.setValue(h); cm.CodeMirror.save(); document.body.setAttribute('data-inject-status', 'SUCCESS_' + h.length); }} else {{ document.body.setAttribute('data-inject-status', 'ERR_NO_CM'); }} }})())";
        delay(1.0);

        // 4. Set Schedule
        tab.execute({{javascript: `(() => {{
            const dateHeader = Array.from(document.querySelectorAll("div[role=button]")).find(b => b.innerText && b.innerText.includes("게시 날짜"));
            if (dateHeader && !dateHeader.parentElement.innerText.includes("날짜 및 시간 설정")) {{
                dateHeader.click();
            }}

            const customRadio = Array.from(document.querySelectorAll("[role=radio], input[type=radio]")).find(r => r.innerText.includes("날짜 및 시간 설정") || (r.parentElement && r.parentElement.innerText.includes("날짜 및 시간 설정")));
            if (customRadio) customRadio.click();

            const dateInput = document.querySelector("input[aria-label*='날짜']");
            if (dateInput) {{
                dateInput.focus();
                dateInput.value = "{date_str}";
                dateInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                dateInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}

            const timeInput = document.querySelector("input[aria-label*='시간']");
            if (timeInput) {{
                timeInput.focus();
                timeInput.value = "{time_str}";
                timeInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                timeInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
        }})()`}});
        delay(1.5);

        // 5. Click Publish & Confirm
        tab.execute({{javascript: `(() => {{
            const btn = document.querySelector("div.U26fgb.jPVgtf[aria-label*='게시']") || document.querySelector("div.U26fgb.jPVgtf[aria-label*='예약']") || Array.from(document.querySelectorAll("div[role='button']")).find(d => d.innerText && (d.innerText.includes("게시") || d.innerText.includes("예약")));
            if (btn) {{
                btn.dispatchEvent(new MouseEvent("mousedown", {{ bubbles: true, cancelable: true }}));
                btn.dispatchEvent(new MouseEvent("mouseup", {{ bubbles: true, cancelable: true }}));
                btn.click();
            }}
        }})()`}});
        delay(1.5);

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

    res = run_jxa(jxa)
    return res

def main():
    print("=== [ATOTRIP] Starting 10 Regional Posts Background Scheduling ===", flush=True)
    posts = get_post_definitions()
    schedules = get_fixed_schedules()

    results = []

    for i in range(len(posts)):
        p = posts[i]
        sched = schedules[i]
        region = p["region"]
        print(f"\n[{i+1}/10] [진행 중] {region} 편 작성 및 예약 설정 중...", flush=True)
        print(f"  - 제목: {p['title']}", flush=True)
        print(f"  - 예약 일시: {sched['date_str']} {sched['time_str']}", flush=True)

        # 1. Generate HTML
        html = build_post_html(p)
        p["html"] = html
        file_path = os.path.join(POSTS_DIR, f"20260918_{p['code']}_dog_stay.html")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"  - 로컬 원고 저장 완료: {file_path}", flush=True)

        # 2. Publish in background quietly
        res = publish_single_post(p, sched)
        print(f"  - 백그라운드 예약 결과: {res} ({sched['date_str']} {sched['time_str']})", flush=True)

        results.append({
            "idx": i + 1,
            "region": region,
            "title": p["title"],
            "date_str": sched["date_str"],
            "time_str": sched["time_str"],
            "status": res
        })

        time.sleep(2)

    print("\n=== [완료] 10개 지역 포스팅 예약 발행 완료 요약 ===")
    for r in results:
        print(f"{r['idx']}. [{r['region']}] {r['date_str']} {r['time_str']} | {r['status']} | {r['title']}")

if __name__ == "__main__":
    main()
