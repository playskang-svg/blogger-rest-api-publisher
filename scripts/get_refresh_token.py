#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
One-click Google OAuth2 Refresh Token Generator for GitHub Actions
Run locally ONCE to obtain BLOGGER_REFRESH_TOKEN for GitHub Secrets.
"""

import os
import sys
import json
import urllib.parse
import urllib.request
import http.server
import socketserver
import webbrowser

PORT = 8080
REDIRECT_URI = f"http://localhost:{PORT}"
SCOPES = "https://www.googleapis.com/auth/blogger"

auth_code = None

class OAuthHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        global auth_code
        query = urllib.parse.urlparse(self.path).query
        params = urllib.parse.parse_qs(query)
        if "code" in params:
            auth_code = params["code"][0]
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("""
                <html><body style="font-family: sans-serif; text-align: center; padding: 50px;">
                <h1 style="color: #4CAF50;">Google OAuth 인증 성공!</h1>
                <p>터미널로 돌아가서 출력된 Refresh Token을 확인하세요. 이 창을 닫으셔도 됩니다.</p>
                </body></html>
            """.encode("utf-8"))
        else:
            self.send_response(400)
            self.end_headers()

def main():
    client_secret_path = os.path.expanduser("~/Posting/Blogger/client_secret.json")
    if not os.path.exists(client_secret_path):
        print(f"\n[오류] {client_secret_path} 파일이 없습니다!")
        print("Google Cloud Console에서 OAuth 2.0 클라이언트 ID (데스크톱 앱) JSON을 다운로드하여 해당 위치에 넣어주세요.")
        sys.exit(1)

    with open(client_secret_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    cfg = data.get("installed") or data.get("web")
    client_id = cfg["client_id"]
    client_secret = cfg["client_secret"]

    auth_url = (
        "https://accounts.google.com/o/oauth2/v2/auth?"
        + urllib.parse.urlencode({
            "client_id": client_id,
            "redirect_uri": REDIRECT_URI,
            "response_type": "code",
            "scope": SCOPES,
            "access_type": "offline",
            "prompt": "consent"
        })
    )

    print("\n========================================================")
    print("          GOOGLE OAUTH2 REFRESH TOKEN 발급 도구          ")
    print("========================================================")
    print("브라우저를 열어 구글 계정 권한 승인을 진행합니다...")
    webbrowser.open(auth_url)

    with socketserver.TCPServer(("", PORT), OAuthHandler) as httpd:
        httpd.handle_request()

    if not auth_code:
        print("[오류] 인증 코드를 수신하지 못했습니다.")
        sys.exit(1)

    # Exchange code for tokens
    token_url = "https://oauth2.googleapis.com/token"
    payload = urllib.parse.urlencode({
        "code": auth_code,
        "client_id": client_id,
        "client_secret": client_secret,
        "redirect_uri": REDIRECT_URI,
        "grant_type": "authorization_code"
    }).encode("utf-8")

    req = urllib.request.Request(token_url, data=payload, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            token_data = json.loads(resp.read().decode("utf-8"))
            refresh_token = token_data.get("refresh_token")

            # Save local token.json
            token_path = os.path.expanduser("~/Posting/Blogger/token.json")
            with open(token_path, "w", encoding="utf-8") as tf:
                json.dump(token_data, tf, indent=2)

            print("\n🎉 [성공] 토큰 발급이 완료되었습니다!")
            print("--------------------------------------------------------")
            print("GitHub Repository > Settings > Secrets and variables > Actions 에 아래 3개의 Secret을 등록하세요:\n")
            print(f"1. BLOGGER_CLIENT_ID:\n{client_id}\n")
            print(f"2. BLOGGER_CLIENT_SECRET:\n{client_secret}\n")
            print(f"3. BLOGGER_REFRESH_TOKEN:\n{refresh_token}\n")
            print("--------------------------------------------------------")
            print(f"로컬 토큰 파일도 저장되었습니다: {token_path}")
    except Exception as e:
        print(f"[오류] 토큰 교환 실패: {e}")

if __name__ == "__main__":
    main()
