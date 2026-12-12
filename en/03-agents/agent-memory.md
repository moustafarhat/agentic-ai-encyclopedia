---
title: Agent Memory
title_ar: ذاكرة الوكيل
order: 8
level: intermediate
summary: How agents remember beyond one context window — working memory, long-term stores, and deciding what to keep and recall.
---

# Agent Memory

🌐 **English** · [العربية](../../ar/03-agents/agent-memory.md)

> **TL;DR** — Models are stateless; memory is something the system around them provides. **Short-term memory** is what's in the [context window](../01-foundations/context-window.md). **Long-term memory** lives outside (files, databases, vector stores) and is written and retrieved on purpose. Good memory lets agents personalize, learn from past runs, and work on tasks longer than one window.

## The idea

Borrowing from cognitive science, agent memory is often split into:

| Type | Human analogy | Agent implementation |
|---|---|---|
| **Working (short-term)** | What you're thinking about now | The current context: recent messages, tool results, scratchpad |
| **Episodic** | Memories of past events | Logs or summaries of previous sessions and attempts ("last time the deploy failed because…") |
| **Semantic** | Facts you know | User preferences, project facts, a knowledge base |
| **Procedural** | Skills, how-tos | System prompts, learned instructions, reusable skills/code |

## How it works

```mermaid
flowchart LR
    A[Agent] -->|write: decide what's worth remembering| S[(Long-term store)]
    S -->|read: retrieve relevant memories| A
    A <--> W[Working memory = context window]
```

Key design decisions:

1. **What to write** — everything (cheap, noisy) vs. distilled facts/reflections (costly, clean). Many systems let the agent itself decide via a `save_memory` tool.
2. **How to retrieve** — by recency, by semantic similarity ([embeddings](../01-foundations/embeddings.md)), by importance, or a mix. *Generative Agents* scored memories by **recency + importance + relevance**.
3. **How to manage limits** — **MemGPT** treats the context like RAM and external storage like disk, letting the model page information in and out with function calls.
4. **Where to store** — plain files (simple, inspectable — e.g. a `NOTES.md` or `CLAUDE.md`), key-value stores, vector databases, or knowledge graphs.

## Pitfalls

- **Stale or wrong memories** persist and mislead future runs; support updating and deleting.
- **Memory poisoning** — untrusted content written into memory becomes a persistent [prompt injection](../07-safety/prompt-injection.md).
- **Privacy** — remembering personal data needs consent, retention limits and a way to forget.
- **Retrieval misses** — the right memory exists but isn't retrieved; evaluate recall, not just storage.

## Related

- [Context engineering](../02-reasoning/context-engineering.md) · [RAG](../05-retrieval/retrieval-augmented-generation.md) · [Reflection](reflection.md)

## References

1. Packer et al., 2023. *MemGPT: Towards LLMs as Operating Systems.* https://arxiv.org/abs/2310.08560
2. Park et al., 2023. *Generative Agents: Interactive Simulacra of Human Behavior.* https://arxiv.org/abs/2304.03442
3. Sumers et al., 2023. *Cognitive Architectures for Language Agents* (CoALA). https://arxiv.org/abs/2309.02427
4. Zhang et al., 2024. *A Survey on the Memory Mechanism of Large Language Model based Agents.* https://arxiv.org/abs/2404.13501
5. Wang et al., 2023. *Voyager: An Open-Ended Embodied Agent with Large Language Models* (a growing skill library as procedural memory). https://arxiv.org/abs/2305.16291

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
