---
title: Context Engineering
title_ar: هندسة السياق
order: 8
level: intermediate
summary: Deciding what information goes into the model's limited context at each step — the core skill of building reliable agents.
---

# Context Engineering

🌐 **English** · [العربية](../../ar/02-reasoning/context-engineering.md)

> **TL;DR** — [Prompt engineering](prompt-engineering.md) is about writing good instructions. **Context engineering** is about the whole payload: which instructions, tools, documents, memories and past steps go into the [context window](../01-foundations/context-window.md) on *each* call — and what gets left out. For agents running dozens of steps, it is the main lever on quality.

## The idea

Context is a finite resource with diminishing returns. Every token competes for the model's attention, and irrelevant or stale tokens actively degrade performance ("context rot"). The goal is **the smallest set of high-signal tokens that makes the desired outcome likely.**

Agents make this hard because their context grows on its own: every tool result and every thought is appended. Without management, a long-running agent drowns in its own history.

## How it works

Four families of techniques:

| Strategy | Examples |
|---|---|
| **Write** — keep information outside the window | Scratchpad files, to-do lists, notes, long-term [memory](../03-agents/agent-memory.md) |
| **Select** — pull in only what's relevant now | [RAG](../05-retrieval/retrieval-augmented-generation.md), loading tool definitions on demand, "just-in-time" file reads instead of pasting everything up front |
| **Compress** — shrink what's there | Summarize old turns ("compaction"), trim verbose tool outputs, clear stale tool results |
| **Isolate** — split work across contexts | [Sub-agents](../04-multi-agent/orchestrator-subagents.md) with clean windows that return only a short summary |

Practical guidelines:

- **System prompt at the right altitude** — specific enough to guide behaviour, general enough not to be a brittle list of if-then rules.
- **Few, well-described tools** with non-overlapping purposes; ambiguous tool sets confuse agents.
- **Return concise tool results** — paginate, truncate, and include identifiers the agent can use to fetch more.
- **Canonical examples** over exhaustive rule lists.
- **Progressive disclosure** — load skill instructions or documentation only when the task needs them.

## Pitfalls

- **"Just use the 1M-token window"** — longer contexts are slower, costlier and often less accurate.
- **Summaries lose details** that turn out to matter later; keep pointers (file paths, IDs) back to the originals.
- **Cache-unfriendly ordering** — changing early parts of the context breaks [prompt caching](../08-production/cost-and-latency-optimization.md).

## Related

- [Context window](../01-foundations/context-window.md) · [Agent memory](../03-agents/agent-memory.md) · [Orchestrator & sub-agents](../04-multi-agent/orchestrator-subagents.md)

## References

1. Anthropic, 2025. *Effective context engineering for AI agents.* https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
2. LangChain, 2025. *Context Engineering for Agents.* https://www.langchain.com/blog/context-engineering-for-agents
3. Liu et al., 2023. *Lost in the Middle: How Language Models Use Long Contexts.* https://arxiv.org/abs/2307.03172
4. Anthropic, 2025. *Writing effective tools for agents — with agents.* https://www.anthropic.com/engineering/writing-tools-for-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
