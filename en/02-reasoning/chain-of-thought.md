---
title: Chain-of-Thought (CoT)
title_ar: سلسلة الأفكار (التفكير خطوة بخطوة)
order: 3
level: beginner
summary: Asking the model to reason step by step before answering, which sharply improves maths, logic and multi-step problems.
---

# Chain-of-Thought (CoT)

🌐 **English** · [العربية](../../ar/02-reasoning/chain-of-thought.md)

> **TL;DR** — Instead of jumping straight to the answer, the model writes out intermediate reasoning steps. Because each generated token adds computation, "thinking out loud" lets it solve problems it would otherwise get wrong.

## The idea

A model produces each token with a fixed amount of computation. A hard multi-step problem may need more computation than a single token allows. Writing intermediate steps gives the model a **scratchpad**: every step becomes context for the next one.

## How it works

**Few-shot CoT** — show examples whose answers include the reasoning:

```text
Q: Roger has 5 tennis balls. He buys 2 cans of 3 balls each. How many does he have?
A: He starts with 5. 2 cans × 3 balls = 6. 5 + 6 = 11. The answer is 11.

Q: The cafeteria had 23 apples, used 20, then bought 6. How many now?
A:
```

**Zero-shot CoT** — simply add *"Let's think step by step."* This one sentence substantially improved accuracy on arithmetic and logic benchmarks in the original study.

**Structured CoT** — ask the model to reason inside `<thinking>` tags and put the final answer inside `<answer>` tags, so your code can extract just the answer.

CoT is the foundation for many later techniques: [Self-consistency](self-consistency.md), [Tree of Thoughts](tree-of-thoughts.md), [ReAct](../03-agents/react.md), and modern [reasoning models](reasoning-models-and-test-time-compute.md) that are *trained* to produce long chains of thought.

## Pitfalls

- **Unfaithful reasoning** — the written explanation is not guaranteed to be the real cause of the answer. Models can reach an answer for one reason and narrate another.
- **Costs tokens and latency** — skip it for simple lookups and classification.
- **Small models benefit less** — CoT gains were strongest in large models.
- **Reasoning models already think** — adding "think step by step" to them is often redundant; give them goals and constraints instead.

## Related

- [Self-consistency](self-consistency.md) · [Tree of Thoughts](tree-of-thoughts.md) · [Reasoning models](reasoning-models-and-test-time-compute.md) · [ReAct](../03-agents/react.md)

## References

1. Wei et al., 2022. *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models.* https://arxiv.org/abs/2201.11903
2. Kojima et al., 2022. *Large Language Models are Zero-Shot Reasoners.* https://arxiv.org/abs/2205.11916
3. Nye et al., 2021. *Show Your Work: Scratchpads for Intermediate Computation with Language Models.* https://arxiv.org/abs/2112.00114
4. Turpin et al., 2023. *Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.* https://arxiv.org/abs/2305.04388
5. Zhou et al., 2022. *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models.* https://arxiv.org/abs/2205.10625

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
