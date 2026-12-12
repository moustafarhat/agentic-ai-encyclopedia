#!/usr/bin/env python3
"""Credit everyone who helps, by name, on the entries they touched.

Usage:
    python scripts/contributors.py          # update entries, README files and CONTRIBUTORS.md

It reads the git history of every entry (authors and Co-authored-by trailers)
and writes:

  * a contributors line at the end of every entry, naming who wrote the English
    and who wrote the Arabic version;
  * CONTRIBUTORS.md, the full list with names, roles and counts;
  * the contributors block in README.md and README.ar.md.

With GITHUB_TOKEN and GITHUB_REPOSITORY set (as in GitHub Actions) it also looks
up GitHub logins and display names, and credits people whose issues (corrections,
ideas, translations) were closed as completed. Without them it still works,
using what git knows. Settings live in .github/contributors.json.

No third-party dependencies. Python 3.9+.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from encyclopedia import LANGS, load_entries  # noqa: E402

CONFIG = json.loads((ROOT / ".github" / "contributors.json").read_text(encoding="utf-8"))
REPO = os.environ.get("GITHUB_REPOSITORY", CONFIG.get("repository", ""))
TOKEN = os.environ.get("GITHUB_TOKEN", "")
NOREPLY_RE = re.compile(r"^(?:\d+\+)?([A-Za-z0-9-]+)@users\.noreply\.github\.com$", re.I)
TRAILER_RE = re.compile(r"^co-authored-by:\s*(.+?)\s*<([^>]+)>\s*$", re.I | re.M)


# --- GitHub API (optional) -------------------------------------------------

def api(path: str):
    if not TOKEN or not REPO:
        return None
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except Exception as exc:  # network or permission problem: degrade, don't fail
        print(f"  (GitHub API {path} unavailable: {exc})")
        return None


def paged(path: str) -> list:
    out, page = [], 1
    sep = "&" if "?" in path else "?"
    while True:
        batch = api(f"{path}{sep}per_page=100&page={page}")
        if not batch:
            return out
        out.extend(batch)
        if len(batch) < 100:
            return out
        page += 1


_names: dict[str, str] = {}


def display_name(login: str, fallback: str) -> str:
    if login not in _names:
        user = api(f"/users/{login}") or {}
        _names[login] = user.get("name") or fallback or login
    return _names[login]


# --- People -----------------------------------------------------------------

@dataclass
class Person:
    key: str                     # GitHub login, or the git name when unknown
    name: str
    login: str | None
    en: set = field(default_factory=set)      # entry slugs, English
    ar: set = field(default_factory=set)      # entry slugs, Arabic
    issues: list = field(default_factory=list)
    commits: set = field(default_factory=set)

    @property
    def link(self) -> str:
        return f"https://github.com/{self.login}" if self.login else ""

    def mention(self) -> str:
        return f"[@{self.login}]({self.link})" if self.login else self.name


def ignored(name: str, email: str) -> bool:
    ign = [i.lower() for i in CONFIG.get("ignore", [])]
    return name.lower() in ign or email.lower() in ign or name.lower().endswith("[bot]")


class People:
    def __init__(self) -> None:
        self.by_key: dict[str, Person] = {}
        self.sha_login: dict[str, str] = {}
        for c in paged(f"/repos/{REPO}/commits") if TOKEN else []:
            if c.get("author") and c["author"].get("login"):
                self.sha_login[c["sha"]] = c["author"]["login"]

    def get(self, name: str, email: str, sha: str | None = None) -> Person | None:
        if ignored(name, email):
            return None
        m = NOREPLY_RE.match(email)
        login = (m.group(1) if m else None) or (self.sha_login.get(sha) if sha else None)
        login = CONFIG.get("aliases", {}).get(email.lower(), login)
        key = (login or name).lower()
        if key not in self.by_key:
            shown = display_name(login, name) if login else name
            self.by_key[key] = Person(key, shown, login)
        return self.by_key[key]

    def from_login(self, login: str) -> Person:
        key = login.lower()
        if key not in self.by_key:
            self.by_key[key] = Person(key, display_name(login, login), login)
        return self.by_key[key]


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


def commit_people(people: People, path: Path) -> list[tuple[Person, str]]:
    """Everyone credited on the commits that touched `path`, oldest first."""
    log = git("log", "--follow", "--reverse", "--format=%H%x1f%aN%x1f%aE%x1f%B%x1e", "--",
              str(path.relative_to(ROOT)))
    found = []
    credit = {k.lower(): v for k, v in CONFIG.get("credit_commits", {}).items()}
    for record in filter(str.strip, log.split("\x1e")):
        sha, name, email, body = record.strip("\n").split("\x1f", 3)
        if sha.lower() in credit or sha[:7].lower() in credit:
            login = credit.get(sha.lower()) or credit[sha[:7].lower()]
            found.append((people.from_login(login), sha))
            continue
        p = people.get(name, email, sha)
        if p:
            found.append((p, sha))
        for co_name, co_email in TRAILER_RE.findall(body):
            p = people.get(co_name, co_email)
            if p:
                found.append((p, sha))
    return found


# --- Rendering --------------------------------------------------------------

def unique(seq):
    seen = []
    for x in seq:
        if x not in seen:
            seen.append(x)
    return seen


def entry_block(lang: str, en_people: list[Person], ar_people: list[Person]) -> str:
    en = " · ".join(p.mention() for p in en_people) or "—"
    ar = " · ".join(p.mention() for p in ar_people) or "—"
    same = en_people == ar_people
    if lang == "en":
        line = f"✍️ **Written by** {en}" + ("" if same else f" &nbsp;·&nbsp; 🌐 **Arabic by** {ar}")
        cta = "[Improve this entry](../../CONTRIBUTING.md) and your name appears here."
    else:
        line = (f"✍️ **كتابة:** {ar}" if same else
                f"✍️ **كتابة النسخة العربية:** {ar} &nbsp;·&nbsp; 🌐 **النسخة الإنجليزية:** {en}")
        cta = "[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا."
    return f"---\n\n<sub>{line}<br>{cta}</sub>\n"


def replace_or_append(text: str, name: str, content: str) -> str:
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    block = f"{start}\n{content}{end}"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    return text.rstrip("\n") + "\n\n" + block + "\n"


def avatar(p: Person, size: int = 64) -> str:
    if not p.login:
        return ""
    return f'<img src="https://github.com/{p.login}.png?size={size*2}" width="{size}" height="{size}" alt="{p.login}">'


def ranked(people: People) -> list[Person]:
    def score(p: Person):
        return (-(len(p.en) + len(p.ar) + len(p.issues)), -len(p.commits), p.name.lower())
    return sorted(people.by_key.values(), key=score)


def roles(p: Person, lang: str) -> str:
    out = []
    if lang == "en":
        if p.en: out.append(f"✍️ {len(p.en)} written")
        if p.ar: out.append(f"🌐 {len(p.ar)} in Arabic")
        if p.issues: out.append(f"💡 {len(p.issues)} ideas & fixes")
    else:
        if p.ar: out.append(f"🌐 {len(p.ar)} بالعربية")
        if p.en: out.append(f"✍️ {len(p.en)} بالإنجليزية")
        if p.issues: out.append(f"💡 {len(p.issues)} أفكار وتصحيحات")
    return " · ".join(out)


def readme_block(people: list[Person], lang: str) -> str:
    cells = []
    for p in people:
        who = f"<a href=\"{p.link}\">{avatar(p)}<br><sub><b>{p.name}</b></sub></a>" if p.login else f"<sub><b>{p.name}</b></sub>"
        cells.append(f'<td align="center" valign="top" width="14%">{who}<br><sub>{roles(p, lang)}</sub></td>')
    rows = ["<tr>" + "".join(cells[i:i + 7]) + "</tr>" for i in range(0, len(cells), 7)]
    if lang == "en":
        intro = (f"**Contributors: {len(people)}** — the people who write, translate and correct this "
                 "encyclopedia. Every entry names who wrote it, and your name is added automatically "
                 "once your pull request is merged — [see everyone and what they did →](CONTRIBUTORS.md)\n\n")
    else:
        intro = (f"**عدد المساهمين: {len(people)}** — من يكتبون هذه الموسوعة ويترجمونها ويصحّحونها. "
                 "كل مدخل يذكر أسماء من كتبه، ويُضاف اسمك تلقائيًا بعد دمج طلبك — "
                 "[شاهد الجميع وما قدّموه ←](CONTRIBUTORS.md)\n\n")
    return intro + "<table>\n" + "\n".join(rows) + "\n</table>\n\n"


def contributors_md(people: list[Person], titles: dict[str, str], paths: dict[str, str]) -> str:
    lines = [
        "# 👥 Contributors · المساهمون",
        "",
        "<!-- Generated daily by .github/workflows/update-contributors.yml. Do not edit by hand. -->",
        "",
        "Everyone who wrote, translated or corrected the Agentic AI Encyclopedia, with the entries "
        "they worked on. Your name is added automatically after your pull request is merged, "
        "or after an issue you opened is fixed.",
        "",
        "كل من كتب أو ترجم أو صحّح في الموسوعة، مع المداخل التي عمل عليها. يُضاف اسمك تلقائيًا "
        "بعد دمج طلبك، أو بعد إصلاح مشكلة أبلغت عنها.",
        "",
        f"**Contributors · عدد المساهمين: {len(people)}**",
        "",
        "| | Contributor · المساهم | ✍️ English | 🌐 العربية | 💡 Ideas & fixes · أفكار وتصحيحات |",
        "|---|---|---|---|---|",
    ]

    def links(slugs, lang):
        items = sorted(slugs, key=lambda s: titles.get(s, s).lower())
        if not items:
            return "—"
        shown = ", ".join(f"[{titles.get(s, s)}]({lang}/{paths[s]})" for s in items[:8])
        more = f" … +{len(items) - 8}" if len(items) > 8 else ""
        return f"**{len(items)}** — {shown}{more}"

    for p in people:
        who = f"**[{p.name}]({p.link})**<br>@{p.login}" if p.login else f"**{p.name}**"
        issues = ", ".join(f"[#{n}](https://github.com/{REPO}/issues/{n})" for n in p.issues) or "—"
        lines.append(f"| {avatar(p, 48)} | {who} | {links(p.en, 'en')} | {links(p.ar, 'ar')} | {issues} |")
    lines += ["", "**Want to be on this list?** See [CONTRIBUTING.md](CONTRIBUTING.md) · "
              "**تريد أن يظهر اسمك هنا؟** راجع [دليل المساهمة](CONTRIBUTING.md)", ""]
    return "\n".join(lines)


# --- Main -------------------------------------------------------------------

def main() -> int:
    people = People()
    entries = load_entries()
    per_entry: dict[tuple[str, str], list[Person]] = {}
    titles, paths = {}, {}
    for e in entries:
        key = f"{e.part}/{e.slug}"
        if e.lang == "en":
            titles[key] = e.meta.get("title", e.slug)
        paths[key] = f"{e.part}/{e.slug}.md"
        found = commit_people(people, e.path)
        for p, sha in found:
            (p.en if e.lang == "en" else p.ar).add(key)
            p.commits.add(sha)
        per_entry[(e.lang, key)] = unique(p for p, _ in found)

    # People whose issues were fixed: ideas, corrections, translations.
    if TOKEN:
        for issue in paged(f"/repos/{REPO}/issues?state=closed"):
            if "pull_request" in issue or issue.get("state_reason") != "completed":
                continue
            user = issue.get("user") or {}
            if user.get("type") == "Bot" or ignored(user.get("login", ""), ""):
                continue
            people.from_login(user["login"]).issues.append(issue["number"])

    changed = []
    for e in entries:
        key = f"{e.part}/{e.slug}"
        block = entry_block(e.lang, per_entry.get(("en", key), []), per_entry.get(("ar", key), []))
        old = e.path.read_text(encoding="utf-8")
        new = replace_or_append(old, "CONTRIBUTORS", block)
        if new != old:
            e.path.write_text(new, encoding="utf-8")
            changed.append(e.rel)

    everyone = ranked(people)
    for name, lang in (("README.md", "en"), ("README.ar.md", "ar")):
        path = ROOT / name
        old = path.read_text(encoding="utf-8")
        new = replace_or_append(old, "CONTRIBUTORS", readme_block(everyone, lang))
        if new != old:
            path.write_text(new, encoding="utf-8")
            changed.append(name)

    path = ROOT / "CONTRIBUTORS.md"
    content = contributors_md(everyone, titles, paths)
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.write_text(content, encoding="utf-8")
        changed.append("CONTRIBUTORS.md")

    print(f"{len(everyone)} contributors; updated {len(changed)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
