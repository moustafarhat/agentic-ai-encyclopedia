---
title: Multi-Agent Debate
title_ar: المناظرة بين الوكلاء
order: 3
level: advanced
summary: Several model instances propose answers, critique each other over rounds, and converge — improving factuality and reasoning.
---

# Multi-Agent Debate

🌐 **English** · [العربية](../../ar/04-multi-agent/multi-agent-debate.md)

> **TL;DR** — Instead of trusting one answer, have several agents answer independently, show each the others' answers, and let them revise over a few rounds. The final answer (by consensus or a judge) tends to be more accurate than any single first attempt.

## The idea

A single model can talk itself into an error. Exposure to a different line of reasoning — "Agent B got 42 by including the tax; did you?" — prompts reconsideration. Debate combines the benefits of [Self-consistency](../02-reasoning/self-consistency.md) (diverse samples) and [Reflection](../03-agents/reflection.md) (critique), with the critique coming from outside.

There is also a safety motivation: **AI safety via debate** proposes that a human judge can evaluate complex claims by watching two capable AIs argue opposite sides, because pointing out a flaw is easier than producing a correct answer.

## How it works

```mermaid
flowchart LR
    Q[Question] --> A1[Agent A: answer]
    Q --> B1[Agent B: answer]
    Q --> C1[Agent C: answer]
    A1 & B1 & C1 --> R2[Round 2: each reads others, revises]
    R2 --> R3[Round 3 …]
    R3 --> J{Consensus or judge}
    J --> F[Final answer]
```

Design choices:

- **Number of agents and rounds** — gains usually saturate after ~3 agents and 2–3 rounds.
- **Same or different models** — heterogeneous models add more diversity.
- **Roles** — symmetric peers, or assigned positions (affirmative / negative) with a judge.
- **Aggregation** — majority vote, a judge model, or debate until agreement.

## Pitfalls

- **Conformity** — agents may cave to the majority or to the most confident-sounding agent, even when wrong.
- **Cost** — agents × rounds × tokens.
- **Mixed evidence** — some later studies found debate doesn't reliably beat simpler baselines like self-consistency at equal compute; test on your task.

## Related

- [Self-consistency](../02-reasoning/self-consistency.md) · [Reflection](../03-agents/reflection.md) · [LLM-as-a-judge](../06-evaluation/llm-as-a-judge.md) · [Alignment](../07-safety/alignment.md)

## References

1. Du et al., 2023. *Improving Factuality and Reasoning in Language Models through Multiagent Debate.* https://arxiv.org/abs/2305.14325
2. Irving, Christiano & Amodei, 2018. *AI safety via debate.* https://arxiv.org/abs/1805.00899
3. Liang et al., 2023. *Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate.* https://arxiv.org/abs/2305.19118
4. Khan et al., 2024. *Debating with More Persuasive LLMs Leads to More Truthful Answers.* https://arxiv.org/abs/2402.06782
5. Chan et al., 2023. *ChatEval: Towards Better LLM-based Evaluators through Multi-Agent Debate.* https://arxiv.org/abs/2308.07201

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
