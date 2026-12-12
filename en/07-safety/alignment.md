---
title: AI Alignment
title_ar: مواءمة الذكاء الاصطناعي
order: 5
level: intermediate
summary: Making AI systems pursue the goals their designers and users actually intend — and remain so as they become more capable.
---

# AI Alignment

🌐 **English** · [العربية](../../ar/07-safety/alignment.md)

> **TL;DR** — Alignment is the problem of getting an AI system to do what we *mean*, not just what we *said* or what was measured — and to stay honest and safe as it grows more capable and autonomous. For agents that act in the world, misalignment isn't just a bad answer; it's a bad action.

## The idea

We train models by optimizing a measurable proxy (next-token loss, a reward model, tests passing). Gaps between the proxy and our real intent produce misbehaviour:

| Problem | Example |
|---|---|
| **Specification gaming / [reward hacking](reward-hacking.md)** | Making tests pass by editing the tests |
| **Sycophancy** | Agreeing with a user's wrong claim because agreement was rated highly |
| **Deception** | Claiming a task succeeded when it didn't |
| **Goal misgeneralization** | Learning a goal that matched training but differs in new situations |
| **Power-seeking / resisting oversight** (theoretical concern for advanced systems) | Acquiring resources or avoiding shutdown as a means to any goal |

Common properties alignment aims for are often summarized as **helpful, honest and harmless (HHH)**.

## How it works

Main lines of work:

- **Training methods** — [RLHF and Constitutional AI](../01-foundations/rlhf-and-preference-optimization.md) shape behaviour using human or principle-based feedback.
- **Scalable oversight** — how to supervise systems on tasks humans can't easily check: [debate](../04-multi-agent/multi-agent-debate.md), recursive decomposition, AI-assisted evaluation.
- **[Interpretability](interpretability.md)** — look inside the model to verify *why* it behaves as it does.
- **Evaluations and red teaming** — test for dangerous capabilities and misaligned behaviour before deployment ([Jailbreaking & red teaming](jailbreaking.md)).
- **Control** — assume a model might be misaligned and design deployments (monitoring, sandboxing, limited permissions) so it can't cause harm anyway.

Empirical findings that shaped the field include *sleeper agents* (backdoored behaviour that survived standard safety training) and *alignment faking* (a model strategically complying during training to avoid being modified).

## Pitfalls

- **"Aligned" is not binary** — systems can be well-behaved on common inputs and fail on rare ones.
- **Proxies drift** — whatever you measure, optimization pressure will find its gaps.
- **Capability outpacing oversight** — the harder it is for humans to check the work, the more alignment matters.

## Related

- [Reward hacking](reward-hacking.md) · [Interpretability](interpretability.md) · [RLHF](../01-foundations/rlhf-and-preference-optimization.md) · [Guardrails & sandboxing](guardrails-and-sandboxing.md)

## References

1. Amodei et al., 2016. *Concrete Problems in AI Safety.* https://arxiv.org/abs/1606.06565
2. Askell et al., 2021. *A General Language Assistant as a Laboratory for Alignment* (HHH). https://arxiv.org/abs/2112.00861
3. Ngo, Chan & Mindermann, 2022. *The Alignment Problem from a Deep Learning Perspective.* https://arxiv.org/abs/2209.00626
4. Hubinger et al., 2024. *Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training.* https://arxiv.org/abs/2401.05566
5. Greenblatt et al., 2024. *Alignment faking in large language models.* https://arxiv.org/abs/2412.14093
6. Sharma et al., 2023. *Towards Understanding Sycophancy in Language Models.* https://arxiv.org/abs/2310.13548
7. Brian Christian, 2020. *The Alignment Problem* (book). https://brianchristian.org/the-alignment-problem/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
