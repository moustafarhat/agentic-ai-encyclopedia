---
title: LLM Benchmarks
title_ar: المعايير القياسية لتقييم النماذج
order: 1
level: beginner
summary: Standard test sets (MMLU, GSM8K, HumanEval, GPQA…) used to compare models — what they measure and why scores mislead.
---

# LLM Benchmarks

🌐 **English** · [العربية](../../ar/06-evaluation/benchmarks.md)

> **TL;DR** — Benchmarks are shared test sets that let us compare models on the same questions. They're useful for tracking progress, but they **saturate** quickly, can **leak** into training data, and rarely match your actual use case. Treat public scores as a rough filter, then evaluate on your own tasks.

## The idea

Without a common yardstick, "model A is smarter than model B" is just marketing. Benchmarks provide that yardstick — until models get so good that the yardstick stops discriminating, and a harder one replaces it.

## How it works

A sample of influential benchmarks:

| Benchmark | Measures | Format |
|---|---|---|
| **MMLU** / MMLU-Pro | Broad knowledge across 57 subjects | Multiple choice |
| **GSM8K**, **MATH** | Grade-school and competition maths | Free answer, exact match |
| **HumanEval**, **MBPP** | Writing Python functions | Unit tests (pass@k) |
| **GPQA** (Diamond) | Graduate-level science, "Google-proof" | Multiple choice |
| **HellaSwag**, **ARC** | Commonsense and science reasoning | Multiple choice |
| **TruthfulQA** | Avoiding common misconceptions | Multiple choice / generation |
| **Humanity's Last Exam** | Frontier expert questions across fields | Mixed |
| **Chatbot Arena (LMArena)** | Human preference in blind head-to-head chats | Elo-style ratings |
| **HELM** | Holistic: many scenarios × metrics (accuracy, calibration, robustness, bias…) | Framework |

For agent-specific benchmarks see [Agent benchmarks](agent-benchmarks.md).

Common metrics: **accuracy**, **exact match**, **pass@k** (probability that at least one of k samples passes the tests), **win rate** in pairwise comparisons.

## Pitfalls

- **Contamination** — test questions end up in pre-training data, inflating scores. Newer benchmarks use held-out, private, or regularly refreshed questions.
- **Saturation** — when top models all score 90%+, differences are noise.
- **Prompt sensitivity** — few-shot vs. zero-shot, CoT or not, and answer-extraction details can swing scores by several points. Compare only like-for-like setups.
- **Goodhart's law** — "when a measure becomes a target, it ceases to be a good measure." Optimizing for leaderboards doesn't equal usefulness.
- **Your task is not on the leaderboard** — build your own eval set ([Agent evaluation](agent-evaluation.md)).

## Related

- [Agent benchmarks](agent-benchmarks.md) · [LLM-as-a-judge](llm-as-a-judge.md) · [Agent evaluation](agent-evaluation.md)

## References

1. Hendrycks et al., 2020. *Measuring Massive Multitask Language Understanding* (MMLU). https://arxiv.org/abs/2009.03300
2. Cobbe et al., 2021. *Training Verifiers to Solve Math Word Problems* (GSM8K). https://arxiv.org/abs/2110.14168
3. Chen et al., 2021. *Evaluating Large Language Models Trained on Code* (HumanEval). https://arxiv.org/abs/2107.03374
4. Rein et al., 2023. *GPQA: A Graduate-Level Google-Proof Q&A Benchmark.* https://arxiv.org/abs/2311.12022
5. Liang et al., 2022. *Holistic Evaluation of Language Models* (HELM). https://arxiv.org/abs/2211.09110
6. Chiang et al., 2024. *Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference.* https://arxiv.org/abs/2403.04132
7. Phan et al., 2025. *Humanity's Last Exam.* https://arxiv.org/abs/2501.14249

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
