# Idea Base

An automatically updated collection of real problems people raise online, the solutions
they suggest, and product/service ideas that could solve them.

**Browse the ideas:** [data/INDEX.md](data/INDEX.md) (sorted by "pain score").

## How it works
1. Every day, GitHub Actions runs `main.py`.
2. It reads new "Ask HN" posts from the official Hacker News API.
3. An OpenAI model summarizes each post into a problem, suggested solutions, who has the problem, and an idea.
4. Results are saved as small JSON files in `data/ideas/` and the index is rebuilt.

## What is (and is not) stored
Only short AI-written summaries, a category, a score, and a **link back to the original post**.
Original post text and usernames are not stored. Ideas stay the property of the people who raised them:
follow the link to read the full discussion.

## Sources
- Hacker News (official public API). More sources (Stack Exchange, GitHub Issues) can be added in `collectors/`.
  Stack Exchange content is CC BY-SA, so it must be credited if added.

## Setup (once)
1. Add a repository secret named `OPENAI_API_KEY` (Settings > Secrets and variables > Actions).
2. Go to the Actions tab, pick "Collect ideas daily", and press "Run workflow" to test.

## Test locally without an API key
    pip install -r requirements.txt
    python main.py --demo
