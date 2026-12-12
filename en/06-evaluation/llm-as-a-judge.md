---
title: LLM-as-a-Judge
title_ar: النموذج اللغوي حَكَمًا
order: 3
level: intermediate
summary: Using a strong model to grade outputs against a rubric — scalable evaluation for tasks with no single right answer.
---

# LLM-as-a-Judge

🌐 **English** · [العربية](../../ar/06-evaluation/llm-as-a-judge.md)

> **TL;DR** — For open-ended outputs (summaries, chat replies, agent reports) there's no exact answer to match. An **LLM judge** reads the output and scores it against criteria you define, or picks the better of two outputs. It's fast and cheap compared with human review — but it has measurable biases you must control for.

## The idea

Human evaluation is the gold standard but slow and expensive. The MT-Bench paper showed that strong LLM judges agree with human preferences about as often as humans agree with each other (over 80% in their setting). That made automated evaluation of free-form outputs practical.

## How it works

Three common setups:

| Setup | Prompt to the judge | Use for |
|---|---|---|
| **Pointwise / rubric** | "Score this answer 1–5 for factual accuracy given the source. Explain, then give the score." | Tracking quality over time |
| **Pairwise** | "Which response better answers the question, A or B?" | Comparing prompts or models |
| **Reference-based** | "Does the answer contain the key facts in this reference answer?" | When a gold answer exists |

Good practice:

- **Specific, binary-ish criteria** ("Does it cite a source for every number? yes/no") beat vague scales ("rate helpfulness 1–10").
- **Reason before scoring** — have the judge explain first, then output the score in a fixed format.
- **Calibrate against humans** — label 50–100 examples by hand and measure judge agreement before trusting it.
- **Swap positions** in pairwise tests and average, to cancel position bias.
- **Use a different/stronger model** than the one being evaluated where possible.

## Pitfalls

Documented biases:

- **Position bias** — preferring the first (or second) option.
- **Verbosity bias** — preferring longer answers.
- **Self-preference** — rating outputs from its own model family higher.
- **Leniency and sycophancy** — being swayed by confident tone or claims of correctness.
- **Limited ability to check facts or maths** it can't verify itself — give the judge the source documents or a reference answer.

## Related

- [Agent evaluation](agent-evaluation.md) · [Benchmarks](benchmarks.md) · [Reflection](../03-agents/reflection.md) · [Multi-agent debate](../04-multi-agent/multi-agent-debate.md)

## References

1. Zheng et al., 2023. *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.* https://arxiv.org/abs/2306.05685
2. Liu et al., 2023. *G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment.* https://arxiv.org/abs/2303.16634
3. Gu et al., 2024. *A Survey on LLM-as-a-Judge.* https://arxiv.org/abs/2411.15594
4. Panickssery, Bowman & Feng, 2024. *LLM Evaluators Recognize and Favor Their Own Generations.* https://arxiv.org/abs/2404.13076
5. Hamel Husain, 2024. *Creating a LLM-as-a-Judge That Drives Business Results.* https://hamel.dev/blog/posts/llm-judge/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
