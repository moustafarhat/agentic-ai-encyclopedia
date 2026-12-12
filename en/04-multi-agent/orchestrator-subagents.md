---
title: Orchestrator & Sub-agents
title_ar: المنسِّق والوكلاء الفرعيون
order: 2
level: intermediate
summary: A lead agent plans, spawns focused sub-agents with fresh contexts, and merges their condensed results.
---

# Orchestrator & Sub-agents

🌐 **English** · [العربية](../../ar/04-multi-agent/orchestrator-subagents.md)

> **TL;DR** — The lead (orchestrator) agent breaks a task into parts and hands each to a **sub-agent** with its own clean context window and tools. Sub-agents explore in depth and return only a **short summary**. The lead never sees their messy intermediate steps — that's the point.

## The idea

This is the most widely used multi-agent pattern, because it attacks the main bottleneck of single agents: a context window that fills up with search results, file contents and dead ends. A sub-agent can burn through 50k tokens exploring and hand back 1–2k tokens of distilled findings.

## How it works

```mermaid
flowchart TB
    U[User task] --> L[Lead agent: plan & delegate]
    L -->|brief: goal, scope, output format| S1[Sub-agent 1]
    L -->|brief| S2[Sub-agent 2]
    L -->|brief| S3[Sub-agent 3]
    S1 -->|condensed findings| L
    S2 -->|condensed findings| L
    S3 -->|condensed findings| L
    L --> R[Synthesized answer]
```

Lessons reported by teams building these systems:

- **Write real briefs.** Each sub-agent needs an objective, boundaries, the expected output format, and which tools/sources to use. Vague delegation ("research X") leads to duplicated or off-target work.
- **Scale effort to the task.** Simple questions: one agent, few calls. Broad research: many sub-agents in parallel.
- **Parallelize** independent sub-tasks — this is where the speed gain comes from.
- **Return artifacts, not transcripts.** Sub-agents can write results to files and return a pointer, avoiding a "game of telephone".
- **Read-only sub-agents are safer** — let exploration happen in parallel, but keep writes (edits, actions) with one agent to avoid conflicts.

In coding agents, sub-agents are commonly used for searching a large codebase, reviewing a change, or running tests while the main agent keeps its context focused.

## Pitfalls

- **Context gaps** — sub-agents make decisions without knowing what others are doing; conflicting choices are hard to merge.
- **Token cost** multiplies with each sub-agent.
- **Debugging is harder** — you need traces of every agent ([Observability](../08-production/observability.md)).
- **Over-delegation** — spawning sub-agents for trivial lookups is slower than doing it directly.

## Related

- [Multi-agent systems](multi-agent-systems.md) · [Context engineering](../02-reasoning/context-engineering.md) · [Workflow patterns](../03-agents/workflow-patterns.md) · [Planning](../03-agents/planning.md)

## References

1. Anthropic, 2025. *How we built our multi-agent research system.* https://www.anthropic.com/engineering/multi-agent-research-system
2. Anthropic, 2024. *Building effective agents* (orchestrator–workers). https://www.anthropic.com/engineering/building-effective-agents
3. Anthropic. *Claude Code sub-agents documentation.* https://docs.anthropic.com/en/docs/claude-code/sub-agents
4. Shen et al., 2023. *HuggingGPT: Solving AI Tasks with ChatGPT and its Friends in Hugging Face.* https://arxiv.org/abs/2303.17580

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
