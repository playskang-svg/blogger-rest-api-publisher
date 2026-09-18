#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub Actions Blogger REST API v3 Auto Publisher
Runs 100% in GitHub Actions cloud runner without any local machine or browser dependency.
Supports Multi-Blog management via config/blogs.json and GitHub Secrets.
"""

import os
import sys
import json
import argparse
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

CONFIG_PATH = "config/blogs.json"

def get_access_token():
    """Generates a fresh Google OAuth2 Access Token using Refresh Token from GitHub Secrets."""
    refresh_token = os.environ.get("BLOGGER_REFRESH_TOKEN")
    client_id = os.environ.get("BLOGGER_CLIENT_ID")
    client_secret = os.environ.get("BLOGGER_CLIENT_SECRET")

    if not all([refresh_token, client_id, client_secret]):
        print("[ERROR] Missing required GitHub Secrets: BLOGGER_REFRESH_TOKEN, BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET", file=sys.stderr)
        sys.exit(1)

    token_url = "https://oauth2.googleapis.com/token"
    payload = urllib.parse.urlencode({
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": refresh_token,
        "grant_type": "refresh_token"
    }).encode("utf-8")

    req = urllib.request.Request(token_url, data=payload, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["access_token"]
    except Exception as e:
        print(f"[ERROR] Failed to obtain access token from Google: {e}", file=sys.stderr)
        sys.exit(1)

def load_blog_info(blog_key):
    if not os.path.exists(CONFIG_PATH):
        return None
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    blogs = cfg.get("blogs", {})
    return blogs.get(blog_key) or blogs.get(cfg.get("default_blog", "atttrip"))

def publish_or_schedule(blog_id, access_token, title, html_content, labels=None, schedule_iso=None, is_draft=False):
    """Publishes or schedules a post via Blogger REST API v3."""
    url = f"https://www.googleapis.com/blogger/v3/blogs/{blog_id}/posts"
    if is_draft or schedule_iso:
        url += "?isDraft=true"

    body = {
        "kind": "blogger#post",
        "blog": {"id": blog_id},
        "title": title,
        "content": html_content,
        "labels": labels or []
    }
    if schedule_iso:
        body["published"] = schedule_iso

    data_bytes = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data_bytes, headers={
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }, method="POST")

    try:
        with urllib.request.urlopen(req) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            print(f"[SUCCESS] Post created on Blogger!")
            print(f"  - Post ID: {res.get('id')}")
            print(f"  - Title:   {res.get('title')}")
            print(f"  - Status:  {res.get('status', 'SCHEDULED' if schedule_iso else 'PUBLISHED')}")
            print(f"  - URL:     {res.get('url', 'Scheduled (no live URL yet)')}")
            return res
    except urllib.error.HTTPError as e:
        err_msg = e.read().decode("utf-8")
        print(f"[HTTP ERROR {e.code}] {err_msg}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"[FATAL ERROR] {e}", file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="GitHub Actions Blogger Auto Publisher")
    parser.add_argument("--blog", help="Blog key from config/blogs.json (e.g. atttrip, suriwiki)", default="atttrip")
    parser.add_argument("--file", help="Path to post HTML file", required=True)
    parser.add_argument("--title", help="Post title", required=True)
    parser.add_argument("--labels", help="Comma-separated labels", default="")
    parser.add_argument("--schedule-hours", help="Schedule delay in hours from now (e.g. 4)", type=float, default=None)
    parser.add_argument("--schedule-iso", help="Explicit RFC 3339 schedule time (e.g. 2026-09-18T18:45:00+09:00)", default=None)
    parser.add_argument("--draft", help="Save as draft instead of publishing", action="store_true")
    args = parser.parse_args()

    blog_info = load_blog_info(args.blog)
    blog_id = os.environ.get("BLOG_ID") or (blog_info.get("id") if blog_info else None)
    if not blog_id:
        print(f"[ERROR] No blog ID found for blog '{args.blog}'", file=sys.stderr)
        sys.exit(1)

    print(f"=== GITHUB ACTIONS BLOGGER PUBLISHER ===")
    print(f"Target Blog: {blog_info.get('name', args.blog)} (ID: {blog_id})")

    # Read HTML content
    if not os.path.exists(args.file):
        print(f"[ERROR] HTML file does not exist: {args.file}", file=sys.stderr)
        sys.exit(1)

    with open(args.file, "r", encoding="utf-8") as f:
        content = f.read()

    # Calculate schedule time if specified
    schedule_iso = args.schedule_iso
    if not schedule_iso and args.schedule_hours is not None and args.schedule_hours > 0:
        # Korea Standard Time (UTC+9)
        kst = datetime.utcnow() + timedelta(hours=9) + timedelta(hours=args.schedule_hours)
        schedule_iso = kst.strftime("%Y-%m-%dT%H:%M:00+09:00")
        print(f"Calculated schedule time (KST): {schedule_iso}")

    labels_list = [l.strip() for l in args.labels.split(",") if l.strip()]

    token = get_access_token()
    publish_or_schedule(
        blog_id=blog_id,
        access_token=token,
        title=args.title,
        html_content=content,
        labels=labels_list,
        schedule_iso=schedule_iso,
        is_draft=args.draft
    )

if __name__ == "__main__":
    main()
