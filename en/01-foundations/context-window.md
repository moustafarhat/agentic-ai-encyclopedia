---
title: Context Window
title_ar: نافذة السياق
order: 5
level: beginner
summary: The maximum number of tokens a model can see at once — its entire working memory for a single request.
---

# Context Window

🌐 **English** · [العربية](../../ar/01-foundations/context-window.md)

> **TL;DR** — The context window is everything the model can "see" in one call: system prompt, conversation, documents, tool results and its own output, all counted in [tokens](tokenization.md). Anything outside it does not exist for the model.

## The idea

An LLM is stateless. Each request is processed from scratch, and the context window is its only working memory. Chat apps create the illusion of memory by re-sending the conversation every turn. Agents fill the window with tool calls and results, which is why long agent runs eventually run out of room.

Context sizes grew from ~2k tokens (GPT-3, 2020) to hundreds of thousands and even millions of tokens in current frontier models — but **usable** context is smaller than **advertised** context.

## How it works

A typical request is assembled like this:

```text
┌─────────────────────────── context window ───────────────────────────┐
│ system prompt │ tool definitions │ retrieved docs │ chat history │ … │ output │
└───────────────────────────────────────────────────────────────────────┘
```

- **Input + output share the budget.** A 200k window with 190k of input leaves at most 10k for the answer.
- **Cost and latency grow with length** — every token in the window is processed on every call (unless [cached](../08-production/cost-and-latency-optimization.md)).
- When the window fills up, systems **truncate**, **summarize** older turns ("compaction"), or move information to external [memory](../03-agents/agent-memory.md).

## Pitfalls

- **Lost in the middle.** Models recall information at the start and end of long contexts better than in the middle.
- **Context rot / distraction.** Irrelevant material lowers answer quality even when it fits. More context is not free.
- **Needle-in-a-haystack ≠ understanding.** Finding one planted sentence is much easier than reasoning across many scattered facts.
- See [Context engineering](../02-reasoning/context-engineering.md) for how to decide what goes in.

## Related

- [Context engineering](../02-reasoning/context-engineering.md) · [Agent memory](../03-agents/agent-memory.md) · [RAG](../05-retrieval/retrieval-augmented-generation.md)

## References

1. Liu et al., 2023. *Lost in the Middle: How Language Models Use Long Contexts.* https://arxiv.org/abs/2307.03172
2. Hsieh et al., 2024. *RULER: What's the Real Context Size of Your Long-Context Language Models?* https://arxiv.org/abs/2404.06654
3. Anthropic, 2025. *Effective context engineering for AI agents.* https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
