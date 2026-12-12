---
title: ReAct (Reason + Act)
title_ar: ReAct — الاستدلال ثم الفعل
order: 5
level: intermediate
summary: Interleave reasoning traces with tool actions so the model plans, acts, observes and adjusts — the pattern behind most agents.
---

# ReAct (Reason + Act)

🌐 **English** · [العربية](../../ar/03-agents/react.md)

> **TL;DR** — ReAct prompts a model to alternate **Thought → Action → Observation** steps. Reasoning helps it decide which action to take; observations from real tools keep its reasoning grounded in facts. Most modern agents are descendants of this 2022 pattern.

## The idea

Two earlier lines of work had complementary weaknesses:

- **[Chain-of-thought](../02-reasoning/chain-of-thought.md) only** — reasons well but can't check facts, so it hallucinates.
- **Acting only** — calls tools but without a plan, so it flails.

ReAct combines them: think about what you need, act to get it, read what came back, think again.

## How it works

```text
Question: Which country hosted the 2022 FIFA World Cup, and what is its capital?

Thought 1: I need the host country of the 2022 World Cup.
Action 1: search["2022 FIFA World Cup host"]
Observation 1: The 2022 FIFA World Cup was held in Qatar…
Thought 2: The host is Qatar. Now I need Qatar's capital.
Action 2: search["capital of Qatar"]
Observation 2: Doha is the capital of Qatar…
Thought 3: I have both facts.
Action 3: finish["Qatar; its capital is Doha"]
```

```mermaid
flowchart LR
    T[Thought] --> A[Action]
    A --> O[Observation]
    O --> T
    T -->|enough info| F[Final answer]
```

In the original paper the format was taught with a few in-context examples. Today, models are trained for this behaviour natively: the "Thought" is the model's reasoning (or hidden thinking), the "Action" is a [tool call](tool-use.md), and the "Observation" is the tool result.

## Pitfalls

- **Repetitive loops** — searching the same query again and again. Detect repeats; cap steps.
- **Bad observations derail reasoning** — a misleading search result is trusted too much. Encourage cross-checking.
- **Greedy, step-by-step** — ReAct doesn't plan far ahead; for long tasks combine it with [Planning](planning.md) or [Reflection](reflection.md).

## Related

- [The agent loop](agent-loop.md) · [Chain-of-thought](../02-reasoning/chain-of-thought.md) · [Planning](planning.md) · [Reflection](reflection.md)

## References

1. Yao et al., 2022. *ReAct: Synergizing Reasoning and Acting in Language Models.* https://arxiv.org/abs/2210.03629
2. Project page with prompts and code. https://react-lm.github.io
3. Press et al., 2022. *Measuring and Narrowing the Compositionality Gap in Language Models* (Self-Ask). https://arxiv.org/abs/2210.03350
4. Karpas et al., 2022. *MRKL Systems: A modular, neuro-symbolic architecture.* https://arxiv.org/abs/2205.00445

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
