# Google Blogger REST API v3 연동 가이드

## 개요
브라우저 창을 0.001초도 띄우지 않고 100% 백엔드 HTTP 비동기 통신으로 글 등록, 수정, 덮어쓰기, 예약발행을 처리하기 위한 공식 Google Cloud OAuth2 설정 안내입니다.

---

## 1. Google Cloud Console 설정 (최초 1회, 3분 소요)
1. [Google Cloud Console](https://console.cloud.google.com/) 접속 및 로그인
2. 상단 프로젝트 선택 드롭다운에서 새 프로젝트 생성 (예: `Blogger-Automation`)
3. 좌측 메뉴 **[API 및 서비스]** -> **[라이브러리]** 이동
4. 검색창에 **`Blogger API v3`** 검색 후 **[사용 설정(Enable)]** 클릭
5. **[API 및 서비스]** -> **[OAuth 동의 화면]**:
   - 사용자 유형: **외부(External)** 선택 후 [만들기]
   - 앱 이름: `Blogger Poster`
   - 사용자 지원 이메일 / 개발자 연락처 이메일 입력 후 저장
   - **범위(Scopes)** 추가: `.../auth/blogger` (Blogger 블로그 관리) 추가 후 저장
   - **테스트 사용자**: 블로그를 운영 중인 본인 구글 계정(예: `psaksg@gmail.com`) 추가
6. **[API 및 서비스]** -> **[사용자 인증 정보]** -> **[+ 사용자 인증 정보 만들기]**:
   - **OAuth 클라이언트 ID** 선택
   - 애플리케이션 유형: **데스크톱 앱(Desktop App)**
   - 이름: `Blogger CLI`
   - [만들기] 클릭 후 생성된 창에서 **[JSON 다운로드]** 클릭

---

## 2. 프로젝트 폴더에 인증 파일 배치
다운로드받은 JSON 파일의 이름을 `client_secret.json`으로 변경하고 아래 경로에 저장합니다:
```bash
/Users/sgk/Posting/Blogger/client_secret.json
```

---

## 3. 최초 인증 토큰 발급 (1회 브라우저 로그인)
터미널에서 아래 인증 스크립트를 1회 실행하여 구글 계정 권한을 승인합니다:
```bash
python3 scripts/auth_blogger_api.py
```
- 브라우저 창에서 계정 선택 및 '계속'을 누르면 자동으로 `/Users/sgk/Posting/Blogger/token.json` 파일이 영구 저장됩니다.
- 이후에는 **브라우저 창이 일체 뜨지 않고 100% REST API로 초고속 자동 실행**됩니다.

---

## 4. 다중 블로그 등록 및 관리 방법
`/Users/sgk/Posting/Blogger/config/blogs.json` 파일에 블로그 ID를 추가하기만 하면 무제한 블로그를 통합 관리할 수 있습니다:

```json
{
  "default_blog": "atttrip",
  "blogs": {
    "atttrip": {
      "id": "3287113241520886880",
      "name": "아토트립 (반려견 동반 여행정보)",
      "domain": "https://www.atttrip.com"
    },
    "suriwiki": {
      "id": "5571572496232571585",
      "name": "수리위키",
      "domain": "https://suriwiki.com"
    },
    "new_blog": {
      "id": "블로그_ID_입력",
      "name": "새 블로그 이름"
    }
  }
}
```

---

## 5. CLI 명령어 요약
```bash
# 1. 등록된 모든 블로그 목록 및 상태 보기
python3 scripts/multi_blogger_manager.py --list

# 2. 특정 블로그 포스팅 상태 조회
python3 scripts/multi_blogger_manager.py --blog suriwiki --status

# 3. 필요할 때만 화면에 브라우저 창 띄워서 수동 검수
python3 scripts/multi_blogger_manager.py --blog atttrip --show-ui

# 4. 검수 완료 후 다시 화면 밖으로 완벽 숨기기
python3 scripts/multi_blogger_manager.py --blog atttrip --hide-ui
```
