#!/usr/bin/env python3
"""Export the encyclopedia as a dataset (JSONL + CSV + dataset card).

Usage:
    python scripts/export_dataset.py dist

One row per entry and language. No third-party dependencies.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from encyclopedia import PARTS, load_entries  # noqa: E402

REPO_URL = "https://github.com/moustafarhat/agentic-ai-encyclopedia"
FIELDS = ["id", "lang", "part", "title", "title_ar", "level", "summary", "url", "text"]


def clean(body: str) -> str:
    """Drop the generated contributors block; keep the entry text."""
    return re.sub(r"<!-- CONTRIBUTORS:START -->.*?<!-- CONTRIBUTORS:END -->", "", body, flags=re.S).strip() + "\n"


def main() -> int:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
    (out / "data").mkdir(parents=True, exist_ok=True)
    rows = []
    for e in load_entries():
        rows.append({
            "id": f"{e.part}/{e.slug}",
            "lang": e.lang,
            "part": PARTS[e.part][0],
            "title": e.meta.get("title", ""),
            "title_ar": e.meta.get("title_ar", ""),
            "level": e.meta.get("level", ""),
            "summary": e.meta.get("summary", ""),
            "url": f"{REPO_URL}/blob/main/{e.rel}",
            "text": clean(e.body),
        })
    with open(out / "data" / "encyclopedia.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(out / "data" / "encyclopedia.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    n = len({r["id"] for r in rows})
    card = f"""---
license: cc-by-4.0
language: [en, ar]
pretty_name: Agentic AI Encyclopedia
task_categories: [question-answering, text-generation, translation]
tags: [llm, ai-agents, rag, mcp, prompt-engineering, arabic, education]
size_categories: [n<1K]
configs:
  - config_name: default
    data_files: data/encyclopedia.jsonl
---

# Agentic AI Encyclopedia

Every core concept behind LLMs and AI agents — {n} concepts, each explained in English **and** Arabic,
with diagrams and links to the original papers. Synced automatically from
[GitHub]({REPO_URL}), where you can read it, contribute, and see who wrote each entry.

| Column | Meaning |
|---|---|
| `id` | `part/slug`, shared by the English and Arabic version of a concept |
| `lang` | `en` or `ar` |
| `part` | Section of the encyclopedia |
| `title`, `title_ar` | Concept name in English and Arabic |
| `level` | beginner, intermediate or advanced |
| `summary` | One-line definition |
| `url` | The entry on GitHub |
| `text` | The full entry in Markdown |

Good for: RAG demos and tutorials, evaluation sets about AI concepts, and parallel English–Arabic
technical text.

**License:** CC BY 4.0 — please credit "Agentic AI Encyclopedia contributors" with a link to {REPO_URL}.
"""
    (out / "README.md").write_text(card, encoding="utf-8")
    print(f"{len(rows)} rows ({n} concepts) written to {out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
