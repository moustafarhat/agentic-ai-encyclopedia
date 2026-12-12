---
title: Self-Consistency
title_ar: الاتساق الذاتي
order: 5
level: intermediate
summary: Sample several independent reasoning paths and take the majority answer — a simple, strong accuracy boost.
---

# Self-Consistency

🌐 **English** · [العربية](../../ar/02-reasoning/self-consistency.md)

> **TL;DR** — Ask the same question several times with [sampling](../01-foundations/sampling-and-temperature.md) turned on, let each run reason independently, and pick the answer that appears most often. Correct reasoning tends to converge; mistakes tend to scatter.

## The idea

There are usually many valid ways to solve a problem, but they all reach the same answer. Wrong paths fail in *different* ways. So if 7 out of 10 independent [chains of thought](chain-of-thought.md) say "18", that is much more trustworthy than a single greedy answer.

## How it works

```mermaid
flowchart LR
    Q[Question] --> A1[Reasoning path 1 → 18]
    Q --> A2[Reasoning path 2 → 18]
    Q --> A3[Reasoning path 3 → 26]
    Q --> A4[Reasoning path 4 → 18]
    Q --> A5[Reasoning path 5 → 14]
    A1 & A2 & A3 & A4 & A5 --> V{Majority vote}
    V --> F[18]
```

1. Use a CoT prompt and a non-zero temperature (e.g. 0.7).
2. Generate *N* samples (5–40 in the paper; diminishing returns after that).
3. Extract the final answer from each sample.
4. Return the most common answer. The **agreement rate** doubles as a confidence score.

**Variants**

- **Universal self-consistency** — for free-form answers that can't be exactly matched, ask an LLM to pick the most consistent response.
- **Best-of-N with a verifier** — score each sample with a reward model or test suite instead of voting (see [Reasoning models](reasoning-models-and-test-time-compute.md)).

## Pitfalls

- **N× the cost.** Use it where accuracy matters more than price.
- **Needs comparable answers** — works best for numbers, labels, multiple-choice.
- **Systematic errors survive** — if the model consistently misunderstands the question, all samples agree on the wrong answer.

## Related

- [Chain-of-thought](chain-of-thought.md) · [Tree of Thoughts](tree-of-thoughts.md) · [Multi-agent debate](../04-multi-agent/multi-agent-debate.md)

## References

1. Wang et al., 2022. *Self-Consistency Improves Chain of Thought Reasoning in Language Models.* https://arxiv.org/abs/2203.11171
2. Chen et al., 2023. *Universal Self-Consistency for Large Language Model Generation.* https://arxiv.org/abs/2311.17311
3. Cobbe et al., 2021. *Training Verifiers to Solve Math Word Problems* (best-of-N with a verifier; GSM8K). https://arxiv.org/abs/2110.14168

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
