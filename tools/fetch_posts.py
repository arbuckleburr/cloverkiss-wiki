#!/usr/bin/env python3
"""Fetch the account's own posts (and its own replies) and merge them into data/posts.json.

Usage: python3 tools/fetch_posts.py [--since YYYY-MM-DD]
Prints the new posts it added, oldest first. Reposts are ignored.
"""
import json, sys, time, urllib.request, urllib.parse, pathlib, argparse

ACTOR = "cloverkisscinema.club"
BASE = "https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed"
DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "posts.json"

def get(cursor=None):
    q = {"actor": ACTOR, "limit": 100, "filter": "posts_with_replies"}
    if cursor:
        q["cursor"] = cursor
    with urllib.request.urlopen(BASE + "?" + urllib.parse.urlencode(q), timeout=30) as r:
        return json.load(r)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="stop paging once posts are older than this date")
    args = ap.parse_args()
    existing = json.loads(DATA.read_text()) if DATA.exists() else []
    seen = {p["rkey"] for p in existing}
    new, cursor, did, done = [], None, None, False
    while not done:
        d = get(cursor)
        for it in d.get("feed", []):
            p = it["post"]
            if "reason" in it:
                continue
            did = did or p["author"]["did"]
            if p["author"]["did"] != did:
                continue
            rec = p["record"]
            created = rec.get("createdAt", "")
            if args.since and created[:10] < args.since:
                done = True
                continue
            rkey = p["uri"].rsplit("/", 1)[1]
            if rkey in seen:
                continue
            seen.add(rkey)
            new.append({
                "uri": p["uri"], "rkey": rkey, "createdAt": created,
                "text": rec.get("text", ""), "reply": bool(rec.get("reply")),
                "hasImages": "images" in json.dumps(rec.get("embed", {})),
                "embedType": rec.get("embed", {}).get("$type"),
                "replyParent": rec.get("reply", {}).get("parent", {}).get("uri"),
                "likes": p.get("likeCount"), "reposts": p.get("repostCount"),
            })
        cursor = d.get("cursor")
        if not cursor:
            break
        time.sleep(0.2)
    new.sort(key=lambda x: x["createdAt"])
    merged = sorted(existing + new, key=lambda x: x["createdAt"])
    DATA.write_text(json.dumps(merged, ensure_ascii=False, indent=1))
    for p in new:
        print(f"[{p['createdAt'][:10]} {p['rkey']}{' R' if p['reply'] else ''}] {p['text']}")
    print(f"\n{len(new)} new posts; {len(merged)} total.", file=sys.stderr)

if __name__ == "__main__":
    main()
