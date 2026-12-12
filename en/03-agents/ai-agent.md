---
title: AI Agent
title_ar: الوكيل الذكي
order: 1
level: beginner
summary: An LLM that decides its own next steps — calling tools, observing results and looping — until a goal is reached.
---

# AI Agent

🌐 **English** · [العربية](../../ar/03-agents/ai-agent.md)

> **TL;DR** — An AI agent is a system where an LLM **directs its own process**: it chooses which actions to take, uses [tools](tool-use.md) to act on the world, looks at the results, and keeps going until the task is done. Put simply: **an agent is an LLM using tools in a loop.**

## The idea

A chatbot answers. An agent *does*: it searches, runs code, edits files, books meetings, fixes bugs. The key difference is **who controls the control flow**:

| | Who decides the steps? | Example |
|---|---|---|
| **Single LLM call** | Nobody — one shot | Summarize this email |
| **Workflow** | The developer, in code | Extract → translate → format, always in that order |
| **Agent** | The model, at run time | "Fix the failing test" — it decides what to read, run and change |

Agents are best for open-ended tasks where the number and order of steps can't be known in advance. They trade predictability, latency and cost for flexibility, so start with the simplest thing that works: often a [workflow](workflow-patterns.md) is enough.

## How it works

The classic components of an LLM agent:

```mermaid
flowchart LR
    U[Goal] --> B[LLM brain]
    B <--> M[Memory]
    B <--> P[Planning]
    B --> T[Tools / actions]
    T --> E[Environment]
    E -->|observations| B
```

- **Model (brain)** — reasons about what to do next.
- **Tools** — functions, APIs, code execution, browsers, other agents. See [Tool use](tool-use.md).
- **Memory** — short-term (the context) and long-term (stored outside). See [Agent memory](agent-memory.md).
- **Planning** — breaking goals into steps and revising them. See [Planning](planning.md) and [Reflection](reflection.md).
- **Loop & stopping condition** — see [The agent loop](agent-loop.md).

Levels of autonomy range from "suggests an action, a human approves" ([Human-in-the-loop](human-in-the-loop.md)) to fully autonomous runs lasting hours.

## Pitfalls

- **Compounding errors** — 95% accuracy per step is only ~36% success over 20 steps. Reliability per step matters enormously.
- **Over-engineering** — many "agents" would be cheaper and more reliable as a fixed workflow.
- **Security** — an agent with tools has real power; [prompt injection](../07-safety/prompt-injection.md) turns untrusted text into actions. Apply least privilege and [sandboxing](../07-safety/guardrails-and-sandboxing.md).
- **Evaluation is hard** — success depends on whole trajectories, not single answers. See [Agent evaluation](../06-evaluation/agent-evaluation.md).

## Related

- [The agent loop](agent-loop.md) · [Tool use](tool-use.md) · [ReAct](react.md) · [Workflow patterns](workflow-patterns.md) · [Multi-agent systems](../04-multi-agent/multi-agent-systems.md)

## References

1. Anthropic, 2024. *Building effective agents.* https://www.anthropic.com/engineering/building-effective-agents
2. Lilian Weng, 2023. *LLM Powered Autonomous Agents.* https://lilianweng.github.io/posts/2023-06-23-agent/
3. Wang et al., 2023. *A Survey on Large Language Model based Autonomous Agents.* https://arxiv.org/abs/2308.11432
4. Xi et al., 2023. *The Rise and Potential of Large Language Model Based Agents: A Survey.* https://arxiv.org/abs/2309.07864
5. Russell & Norvig. *Artificial Intelligence: A Modern Approach* (the classical definition of an agent). https://aima.cs.berkeley.edu

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
