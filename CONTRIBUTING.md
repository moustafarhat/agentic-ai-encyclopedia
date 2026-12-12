# Contributing

Thank you for helping make AI concepts understandable for everyone. This guide covers the most common contributions. For anything else, open an issue and ask.

> **بالعربية:** المساهمات بالعربية مرحّب بها جدًا — سواء تحسين الترجمة أو المصطلحات أو كتابة مداخل جديدة. يمكنك فتح Issue أو Pull Request بالعربية.

## 🏅 You get credit, by name

Every contribution is credited automatically — no need to add yourself anywhere:

- **On the entry itself.** Each entry ends with a line naming who wrote the English version and who wrote the Arabic one. Merge a change to an entry and your GitHub name appears there.
- **In [CONTRIBUTORS.md](CONTRIBUTORS.md)**, with your photo, your name and every entry you worked on.
- **In the README**, on the contributors wall.
- **Reported a mistake or suggested a concept?** When your issue is fixed, you're listed under *Ideas & fixes*.

A workflow updates this every day from the git history, so use the GitHub account you want to be credited with. Co-authors (`Co-authored-by:` in the commit) are credited too. Don't edit the block between `<!-- CONTRIBUTORS:START -->` and `<!-- CONTRIBUTORS:END -->` by hand — it is regenerated.

> **بالعربية:** يُذكر اسمك تلقائيًا في آخر كل مدخل تساهم فيه، وفي [قائمة المساهمين](CONTRIBUTORS.md) وفي الصفحة الرئيسية. ومن يبلّغ عن خطأ أو يقترح مفهومًا يُذكر أيضًا عند إصلاحه.

## Ground rules

1. **Accuracy over hype.** Explain what a technique does, when it works, and when it doesn't. No marketing language.
2. **Every claim is traceable.** Each entry needs at least one reference with a link — preferably the original paper or specification, then high-quality engineering posts. Don't cite something you haven't checked.
3. **Intuition first, maths second.** Lead with the idea, then the mechanism. Keep formulas short and explained.
4. **Vendor-neutral.** Mention products as examples, not as recommendations. Prefer concepts that will still be true in two years.
5. **Original writing.** Don't copy text from papers or blogs; quote briefly and cite if you must.

## Add a new concept (5 steps)

1. **Check it's missing** — search the [index](README.md#-the-encyclopedia) and open issues. If it's a variant of an existing concept, improve that entry instead.
2. **Pick the part** — `01-foundations`, `02-reasoning`, `03-agents`, `04-multi-agent`, `05-retrieval`, `06-evaluation`, `07-safety` or `08-production`.
3. **Create the English file** `en/<part>/<kebab-case-name>.md` from the template below.
4. **Create the Arabic file** at the same path under `ar/`. Can't write Arabic? Open the PR anyway with just the English file, and say so in the PR — a maintainer or translator will add it before merge. (The check will flag the missing translation; that's expected.)
5. **Regenerate the indexes and validate:**

   ```sh
   python scripts/encyclopedia.py build   # updates README tables + REFERENCES.md
   python scripts/encyclopedia.py check   # what CI runs
   ```

### Template (English)

```markdown
---
title: Concept Name
title_ar: اسم المفهوم بالعربية
order: 99                  # position within its part (reading order)
level: beginner            # beginner | intermediate | advanced
summary: One sentence — what it is and why it matters.
---

# Concept Name

🌐 **English** · [العربية](../../ar/<part>/<file>.md)

> **TL;DR** — Two sentences a busy engineer can remember.

## The idea

Why does this exist? What problem does it solve? Intuition and a concrete example.

## How it works

The mechanism. A Mermaid diagram, table, pseudo-code or worked example.

## Pitfalls

- Where it breaks, what people get wrong, what it costs.

## Related

- [Another concept](../<part>/<file>.md) · [Another](<file>.md)

## References

1. Author et al., Year. *Title.* https://link
```

### Template (Arabic)

Same front matter (keep `title` in English). Use these section headings, in this order:

```markdown
# اسم المفهوم (English Name)

🌐 [English](../../en/<part>/<file>.md) · **العربية**

> **باختصار** — …

## الفكرة
## كيف يعمل
## مزالق
## مفاهيم مرتبطة
## المراجع
```

Arabic style: Modern Standard Arabic, the terms in [GLOSSARY.md](GLOSSARY.md), and the English term in parentheses the first time a technical term appears — e.g. «التوليد المعزَّز بالاسترجاع (RAG)». References stay in their original language.

## Improve an existing entry

Small fixes (typos, a broken link, a clearer sentence) can be a direct PR. For larger rewrites, open an issue first so we can agree on direction. If you change the meaning of an English entry, update the Arabic one too (or note in the PR that it needs translating).

## Add a language

Copy the `en/` tree to a new folder named with the ISO 639-1 code (`fr/`, `es/`, `tr/`…), translate, and open an issue to coordinate — we'll extend the validator and add a README for the language.

## What the checks verify

`python scripts/encyclopedia.py check` fails if any entry:

- has missing front-matter fields or an invalid `level`
- is missing a required section, or has sections out of order
- has no reference, or a reference without a link
- contains a relative link to a file that doesn't exist
- has no counterpart in the other language
- or if the README indexes / `REFERENCES.md` are out of date

CI also runs a link checker over all external links weekly and on every pull request.

## Pull request checklist

- [ ] One concept (or one focused change) per PR
- [ ] References checked — the links work and say what the entry claims
- [ ] `python scripts/encyclopedia.py build` run, and `check` passes
- [ ] English and Arabic both updated (or the PR says which is missing)
