"""Rebuild the human-readable list of ideas (INDEX.md), highest pain first."""
import json
from pathlib import Path


def build_index(data_dir: Path):
    ideas = [json.loads(p.read_text(encoding="utf-8")) for p in (data_dir / "ideas").rglob("*.json")]
    ideas.sort(key=lambda i: (i["pain_score"], i["collected"]), reverse=True)
    lines = [
        "# Idea Index",
        "",
        f"{len(ideas)} ideas, sorted by pain score (upvotes + 2 x comments).",
        "",
        "| Pain | Category | Problem | Who has it | Idea | Source |",
        "|---:|---|---|---|---|---|",
    ]
    for i in ideas:
        cell = lambda s: str(s).replace("|", "/").replace("\n", " ")
        lines.append(
            f"| {i['pain_score']} | {cell(i['category'])} | {cell(i['problem'])} | "
            f"{cell(i['who'])} | {cell(i['idea'])} | [{i['source']}]({i['url']}) |"
        )
    (data_dir / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
