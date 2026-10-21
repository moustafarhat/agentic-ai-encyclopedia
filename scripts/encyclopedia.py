#!/usr/bin/env python3
"""Validate concept entries and regenerate the indexes.

Usage:
    python scripts/encyclopedia.py validate   # check every entry
    python scripts/encyclopedia.py build      # rewrite README indexes + REFERENCES.md
    python scripts/encyclopedia.py check      # validate, and fail if build would change files

No third-party dependencies, so contributors can run it anywhere Python 3.9+ exists.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("en", "ar")

PARTS = {
    "01-foundations": ("Foundations of LLMs", "أساسيات النماذج اللغوية"),
    "02-reasoning": ("Prompting & Reasoning", "التلقين والاستدلال"),
    "03-agents": ("Agents", "الوكلاء"),
    "04-multi-agent": ("Multi-Agent Systems & Protocols", "الأنظمة متعددة الوكلاء والبروتوكولات"),
    "05-retrieval": ("Retrieval & Knowledge (RAG)", "الاسترجاع والمعرفة (RAG)"),
    "06-evaluation": ("Evaluation", "التقييم"),
    "07-safety": ("Safety & Security", "الأمان والسلامة"),
    "08-production": ("Production", "الإنتاج والتشغيل"),
}

LEVELS = {
    "beginner": ("🟢 Beginner", "🟢 مبتدئ"),
    "intermediate": ("🟡 Intermediate", "🟡 متوسط"),
    "advanced": ("🔴 Advanced", "🔴 متقدم"),
}

REQUIRED_FIELDS = ("title", "title_ar", "level", "summary")

# Section headings each language must contain, in this order.
REQUIRED_SECTIONS = {
    "en": ("## The idea", "## How it works", "## Pitfalls", "## Related", "## References"),
    "ar": ("## الفكرة", "## كيف يعمل", "## مزالق", "## مفاهيم مرتبطة", "## المراجع"),
}

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
REF_ITEM_RE = re.compile(r"^\s*(?:\d+\.|[-*])\s+(.+)$")


@dataclass
class Entry:
    path: Path
    lang: str
    part: str
    slug: str
    meta: dict
    body: str
    errors: list = field(default_factory=list)

    @property
    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()


def parse_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            meta[key.strip()] = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
        else:
            meta[key.strip()] = value.strip("\"'")
    return meta, text[end + 5 :]


def load_entries() -> list[Entry]:
    entries = []
    for lang in LANGS:
        for part in PARTS:
            for path in sorted((ROOT / lang / part).glob("*.md")):
                meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
                entries.append(Entry(path, lang, part, path.stem, meta, body))
    # Within a part, entries are listed in reading order (`order:`), then by name.
    def reading_order(e: Entry):
        order = e.meta.get("order", "")
        return (e.lang, list(PARTS).index(e.part), int(order) if order.isdigit() else 999, e.slug)
    return sorted(entries, key=reading_order)


def section(body: str, heading: str) -> str:
    start = body.find(heading + "\n")
    if start == -1:
        return ""
    rest = body[start + len(heading) + 1 :]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def validate(entries: list[Entry], allow_missing_translation: bool = False) -> int:
    by_key = {(e.lang, e.part, e.slug) for e in entries}
    for e in entries:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", e.slug):
            e.errors.append("file name must be kebab-case, e.g. chain-of-thought.md")
        for f in REQUIRED_FIELDS:
            if not e.meta.get(f):
                e.errors.append(f"front matter is missing '{f}'")
        if e.meta.get("order") and not e.meta["order"].isdigit():
            e.errors.append("order must be a whole number (position within its part)")
        if e.meta.get("level") and e.meta["level"] not in LEVELS:
            e.errors.append(f"level must be one of {', '.join(LEVELS)}")
        if not e.body.lstrip().startswith("# "):
            e.errors.append("body must start with a '# Title' heading")

        last = -1
        for heading in REQUIRED_SECTIONS[e.lang]:
            pos = e.body.find(heading + "\n")
            if pos == -1:
                e.errors.append(f"missing section '{heading}'")
            elif pos < last:
                e.errors.append(f"section '{heading}' is out of order")
            last = max(last, pos)

        refs_heading = REQUIRED_SECTIONS[e.lang][-1]
        refs = [m for m in (REF_ITEM_RE.match(l) for l in section(e.body, refs_heading).splitlines()) if m]
        if not refs:
            e.errors.append("needs at least one reference")
        for m in refs:
            if "http" not in m.group(1):
                e.errors.append(f"reference has no link: {m.group(1)[:60]}")

        for target in LINK_RE.findall(e.body):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            resolved = (e.path.parent / target.split("#")[0]).resolve()
            if not resolved.exists():
                e.errors.append(f"broken relative link: {target}")

        other = "ar" if e.lang == "en" else "en"
        if (other, e.part, e.slug) not in by_key and not allow_missing_translation:
            e.errors.append(f"no {other} counterpart at {other}/{e.part}/{e.slug}.md")

    failed = [e for e in entries if e.errors]
    for e in failed:
        print(f"✗ {e.rel}")
        for err in e.errors:
            print(f"    - {err}")
    n = len(entries) // 2
    print(f"\n{n} concepts, {len(entries)} files, {len(failed)} with problems.")
    return 1 if failed else 0


def render_index(entries: list[Entry], lang: str) -> str:
    i = 0 if lang == "en" else 1
    out = []
    for part, names in PARTS.items():
        items = [e for e in entries if e.lang == lang and e.part == part]
        if not items:
            continue
        out.append(f"### {names[i]}\n")
        if lang == "en":
            out.append("| Concept | العربية | Level | In one line |\n|---|---|---|---|")
            for e in items:
                out.append(
                    f"| [{e.meta['title']}]({e.rel}) | {e.meta['title_ar']} | "
                    f"{LEVELS[e.meta['level']][0]} | {e.meta['summary']} |"
                )
        else:
            out.append("| المفهوم | English | المستوى | باختصار |\n|---|---|---|---|")
            for e in items:
                out.append(
                    f"| [{e.meta['title_ar']}]({e.rel}) | {e.meta['title']} | "
                    f"{LEVELS[e.meta['level']][1]} | {e.meta['summary']} |"
                )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def render_references(entries: list[Entry]) -> str:
    seen: dict[str, tuple[str, list[str]]] = {}
    for e in entries:
        if e.lang != "en":
            continue
        for line in section(e.body, "## References").splitlines():
            m = REF_ITEM_RE.match(line)
            if not m:
                continue
            urls = re.findall(r"https?://[^\s)>\]]+", m.group(1))
            key = urls[0] if urls else m.group(1)
            text, used = seen.setdefault(key, (m.group(1).strip(), []))
            link = f"[{e.meta['title']}]({e.rel})"
            if link not in used:
                used.append(link)
    lines = [
        "# 📚 All references",
        "",
        "<!-- Generated by `python scripts/encyclopedia.py build`. Do not edit by hand. -->",
        "",
        f"Every paper, post and spec cited in the encyclopedia — **{len(seen)} sources**, "
        "sorted alphabetically, each with the entries that cite it.",
        "",
    ]
    for text, used in sorted(seen.values(), key=lambda v: v[0].lstrip("[*_").lower()):
        lines.append(f"- {text}  \n  ↳ {', '.join(used)}")
    return "\n".join(lines) + "\n"


def replace_block(text: str, name: str, content: str) -> str:
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if not pattern.search(text):
        raise SystemExit(f"marker {start} not found")
    return pattern.sub(lambda _: f"{start}\n{content}{end}", text)


def build(entries: list[Entry], write: bool) -> list[str]:
    n = len([e for e in entries if e.lang == "en"])
    targets = {
        ROOT / "README.md": render_index(entries, "en"),
        ROOT / "README.ar.md": render_index(entries, "ar"),
    }
    changed = []
    for path, index in targets.items():
        old = path.read_text(encoding="utf-8")
        new = replace_block(old, "INDEX", index)
        new = re.sub(r"concepts-\d+-", f"concepts-{n}-", new)
        if new != old:
            changed.append(path.name)
            if write:
                path.write_text(new, encoding="utf-8")
    refs_path = ROOT / "REFERENCES.md"
    refs = render_references(entries)
    if not refs_path.exists() or refs_path.read_text(encoding="utf-8") != refs:
        changed.append(refs_path.name)
        if write:
            refs_path.write_text(refs, encoding="utf-8")
    return changed


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "validate"
    entries = load_entries()
    if cmd == "validate":
        return validate(entries)
    if cmd == "build":
        if validate(entries, allow_missing_translation=True):
            print("✗ fix the problems above before building the indexes")
            return 1
        changed = build(entries, write=True)
        print("updated: " + (", ".join(changed) if changed else "nothing"))
        return 0
    if cmd == "check":
        if validate(entries):
            return 1
        changed = build(entries, write=False)
        if changed:
            print(f"✗ out of date: {', '.join(changed)} — run `python scripts/encyclopedia.py build`")
            return 1
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
