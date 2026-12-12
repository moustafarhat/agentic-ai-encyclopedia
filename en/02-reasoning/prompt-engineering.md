---
title: Prompt Engineering
title_ar: هندسة التلقين (هندسة الأوامر)
order: 1
level: beginner
summary: Writing instructions that reliably get the output you want — clear goals, context, examples and an explicit format.
---

# Prompt Engineering

🌐 **English** · [العربية](../../ar/02-reasoning/prompt-engineering.md)

> **TL;DR** — A prompt is the program you give a language model. Prompt engineering is writing it well: say what you want and why, give the context the model can't guess, show examples, and specify the output format. Then test it on real cases and iterate.

## The idea

Models are capable but literal and context-starved. They don't know your audience, your quality bar, or what you'll do with the answer — unless you tell them. Most "the model is bad at X" problems are really "the prompt didn't say Y".

A useful mental model: **brief the model like a smart new colleague who has never seen your project.**

## How it works

Core techniques, from most to least important:

| Technique | Example |
|---|---|
| **Be clear and specific** | "Summarize for a busy CFO in 3 bullets, focus on cash-flow risk" beats "Summarize this". |
| **Give the reason** | "Avoid jargon — readers are high-school students" lets the model generalize the rule. |
| **Provide context** | Paste the relevant documents, data, constraints and definitions. |
| **Show examples** | 2–5 input → output pairs ([few-shot](in-context-learning.md)). Vary them so the model doesn't copy surface details. |
| **Structure the prompt** | Separate instructions, context and data with headings or XML-style tags like `<document>…</document>`. |
| **Specify the output format** | A JSON schema, a template, or "Answer with one word". See [Structured outputs](structured-outputs.md). |
| **Give a role** (system prompt) | "You are a senior security reviewer…" sets tone and expertise. |
| **Let it think** | Ask for step-by-step reasoning before the final answer — see [Chain-of-thought](chain-of-thought.md). |
| **Break big tasks up** | Chain several focused prompts instead of one giant one ([Workflow patterns](../03-agents/workflow-patterns.md)). |

The working loop:

```mermaid
flowchart LR
    D[Define success + test cases] --> W[Write prompt] --> R[Run on test cases] --> E{Good enough?}
    E -- no --> A[Read failures, revise] --> R
    E -- yes --> S[Ship + monitor]
```

## Pitfalls

- **No test set** — tweaking a prompt on one example usually breaks three others. Build a small [eval](../06-evaluation/agent-evaluation.md) first.
- **Negative-only instructions** ("don't do X") work worse than saying what to do instead.
- **Contradictions** between the system prompt, examples and instructions confuse the model.
- **Over-shouting** — ALL-CAPS "MUST" and "NEVER" can make modern models over-apply a rule.
- **Prompts are model-specific** — re-test when you change models.

## Related

- [In-context learning](in-context-learning.md) · [Context engineering](context-engineering.md) · [Chain-of-thought](chain-of-thought.md)

## References

1. Anthropic. *Prompt engineering overview.* https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview
2. OpenAI. *Prompt engineering guide.* https://platform.openai.com/docs/guides/prompt-engineering
3. Schulhoff et al., 2024. *The Prompt Report: A Systematic Survey of Prompting Techniques.* https://arxiv.org/abs/2406.06608
4. DAIR.AI. *Prompt Engineering Guide.* https://www.promptingguide.ai

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
