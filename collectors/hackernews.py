"""Collector for Hacker News 'Ask HN' posts (official free API, no key needed)."""
import html
import re

import requests

BASE = "https://hacker-news.firebaseio.com/v0"


def _get(path):
    r = requests.get(f"{BASE}/{path}.json", timeout=20)
    r.raise_for_status()
    return r.json()


def _clean(text):
    """Turn HN's HTML into plain text."""
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def collect(seen_ids, limit, min_comments, top_comments):
    """Return up to `limit` new Ask HN posts as plain dictionaries."""
    posts = []
    for story_id in _get("askstories"):
        key = f"hn-{story_id}"
        if key in seen_ids:
            continue
        item = _get(f"item/{story_id}")
        if not item or item.get("dead") or item.get("deleted"):
            continue
        if item.get("descendants", 0) < min_comments:
            continue  # not seen yet; may gain comments by tomorrow

        replies = []
        for comment_id in item.get("kids", [])[:top_comments]:
            c = _get(f"item/{comment_id}")
            if c and not c.get("dead") and not c.get("deleted") and c.get("text"):
                replies.append(_clean(c["text"])[:600])

        posts.append({
            "key": key,
            "source": "Hacker News",
            "title": item.get("title", ""),
            "text": _clean(item.get("text"))[:1500],
            "url": f"https://news.ycombinator.com/item?id={story_id}",
            "score": item.get("score", 0),
            "comments": item.get("descendants", 0),
            "replies": replies,
        })
        if len(posts) >= limit:
            break
    return posts
