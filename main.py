"""Daily run: collect new posts -> summarize with AI -> save ideas -> rebuild index.

  python main.py          real run (needs OPENAI_API_KEY)
  python main.py --demo   offline test with fake data, writes to demo_output/
"""
import datetime
import json
import sys
from pathlib import Path

import config
from build_index import build_index

ROOT = Path(__file__).parent
DEMO = "--demo" in sys.argv
DATA = ROOT / ("demo_output" if DEMO else "data")


def get_posts(seen):
    if DEMO:
        return [{
            "key": "hn-demo1", "source": "Hacker News", "title": "Ask HN: How do you track stock in a small cafe?",
            "text": "We run out of ingredients and also throw food away.", "url": "https://news.ycombinator.com/item?id=1",
            "score": 40, "comments": 12, "replies": ["We use a shared spreadsheet.", "Count stock every morning."],
        }]
    from collectors import hackernews
    return hackernews.collect(seen, config.MAX_NEW_POSTS_PER_RUN, config.MIN_COMMENTS, config.TOP_COMMENTS)


def analyze(post):
    if DEMO:
        return {"is_problem": True, "problem": "Small cafes struggle to track stock and avoid waste.",
                "solutions": ["Shared spreadsheet", "Daily stock count"], "category": "inventory",
                "who": "cafe owners", "idea": "A simple stock-ordering assistant for small food businesses."}
    from ai.summarize import summarize
    return summarize(post)


def main():
    DATA.mkdir(exist_ok=True)
    seen_file = DATA / "seen.json"
    seen = set(json.loads(seen_file.read_text())) if seen_file.exists() else set()
    today = datetime.date.today()

    posts = get_posts(seen)
    print(f"Found {len(posts)} new posts")
    saved = 0
    for post in posts:
        try:
            a = analyze(post)
        except Exception as e:  # one bad post must not stop the whole run
            print(f"Skipped {post['key']}: {e}")
            continue
        seen.add(post["key"])  # remember it so we never pay for it twice
        if not a.get("is_problem"):
            continue
        folder = DATA / "ideas" / today.strftime("%Y-%m")
        folder.mkdir(parents=True, exist_ok=True)
        record = {
            "id": post["key"], "source": post["source"], "url": post["url"],
            "collected": today.isoformat(), "category": a["category"], "problem": a["problem"],
            "solutions": a.get("solutions", []), "who": a["who"], "idea": a["idea"],
            "pain_score": post["score"] + 2 * post["comments"],
        }
        (folder / f"{post['key']}.json").write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
        saved += 1

    seen_file.write_text(json.dumps(sorted(seen)))
    build_index(DATA)
    print(f"Saved {saved} ideas. Index rebuilt in {DATA / 'INDEX.md'}")


if __name__ == "__main__":
    main()
