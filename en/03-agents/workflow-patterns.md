---
title: Agentic Workflow Patterns
title_ar: أنماط سير العمل الوكيلية
order: 4
level: beginner
summary: Five reusable building blocks — chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer — that cover most LLM applications.
---

# Agentic Workflow Patterns

🌐 **English** · [العربية](../../ar/03-agents/workflow-patterns.md)

> **TL;DR** — Before building a fully autonomous [agent](ai-agent.md), check whether a **workflow** — LLM calls wired together by code along a predefined path — does the job. Five patterns cover most real systems and are easier to test, cheaper, and more predictable than open-ended agents.

## The idea

"Agentic" is a spectrum. At one end are fixed pipelines; at the other, agents that decide everything. Most production value sits in between. These patterns (popularized by Anthropic's *Building effective agents*) are composable building blocks.

## How it works

**1. Prompt chaining** — split a task into sequential steps; each LLM call processes the previous output. Add programmatic checks ("gates") between steps.

```mermaid
flowchart LR
    In --> L1[Outline] --> G{Gate: valid?} --> L2[Write] --> L3[Translate] --> Out
```

**2. Routing** — classify the input, then send it to a specialized prompt, tool set or model (e.g. cheap model for FAQs, strong model for complex cases).

```mermaid
flowchart LR
    In --> R{Router} --> A[Refunds handler]
    R --> B[Tech-support handler]
    R --> C[General handler]
```

**3. Parallelization** — run calls at the same time. *Sectioning:* split independent sub-tasks (e.g. one call checks safety while another answers). *Voting:* run the same task several times and aggregate ([Self-consistency](../02-reasoning/self-consistency.md)).

**4. Orchestrator–workers** — a central LLM decides at run time how to split the task, delegates sub-tasks to workers, and synthesizes their results. Unlike parallelization, the sub-tasks aren't fixed in advance. See [Orchestrator & sub-agents](../04-multi-agent/orchestrator-subagents.md).

**5. Evaluator–optimizer** — one LLM generates, another evaluates against clear criteria and gives feedback, in a loop. See [Reflection](reflection.md).

**And then: the autonomous agent** — the model drives its own loop with tools until done ([The agent loop](agent-loop.md)).

| Pattern | Use when |
|---|---|
| Chaining | Steps are known and fixed |
| Routing | Inputs fall into distinct categories |
| Parallelization | Sub-tasks are independent, or you want multiple opinions |
| Orchestrator–workers | Sub-tasks depend on the input and can't be predicted |
| Evaluator–optimizer | There are clear quality criteria and iteration helps |
| Agent | Open-ended, many steps, unpredictable path |

## Pitfalls

- **Framework over-abstraction** — hidden prompts and layers make debugging hard. Start with direct API calls; adopt a framework when you understand what it does.
- **Agent by default** — reaching for autonomy when a chain would do adds cost and failure modes.
- **No gates** — chains without validation pass errors downstream silently.

## Related

- [AI agent](ai-agent.md) · [Reflection](reflection.md) · [Orchestrator & sub-agents](../04-multi-agent/orchestrator-subagents.md) · [Agent frameworks](../08-production/agent-frameworks.md)

## References

1. Anthropic, 2024. *Building effective agents.* https://www.anthropic.com/engineering/building-effective-agents
2. Anthropic. *Agent patterns cookbook.* https://github.com/anthropics/anthropic-cookbook/tree/main/patterns/agents
3. LangGraph documentation. *Workflows and agents.* https://langchain-ai.github.io/langgraph/tutorials/workflows/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
