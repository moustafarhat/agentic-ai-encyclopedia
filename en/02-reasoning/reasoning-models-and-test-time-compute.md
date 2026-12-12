---
title: Reasoning Models & Test-Time Compute
title_ar: نماذج الاستدلال والحوسبة وقت الاختبار
order: 7
level: intermediate
summary: Models trained with reinforcement learning to think at length before answering — trading more compute per question for better answers.
---

# Reasoning Models & Test-Time Compute

🌐 **English** · [العربية](../../ar/02-reasoning/reasoning-models-and-test-time-compute.md)

> **TL;DR** — Reasoning models (OpenAI o-series, DeepSeek-R1, Claude and Gemini with extended thinking, and others) generate a long internal chain of thought before the final answer. They are trained with **reinforcement learning on verifiable tasks**, and their accuracy keeps rising the more "thinking tokens" they are allowed — a new scaling axis called **test-time compute**.

## The idea

For years, the way to a smarter model was a bigger pre-training run. Reasoning models add a second lever: **let the model think longer at inference time**. On competition maths, coding and science questions this produced large jumps in accuracy.

The key insight of DeepSeek-R1 was that behaviours like self-verification, trying alternative approaches, and "wait, let me re-check" **emerge on their own** when a model is rewarded only for getting verifiable answers right.

## How it works

**Training**

1. Start from a strong base or instruction-tuned model.
2. Give it problems with automatically checkable answers (maths with known results, code with unit tests).
3. Reward correct final answers (and sometimes correct format); optimize with RL (e.g. PPO or GRPO).
4. Over training, the model's chains of thought grow longer and more self-correcting.

Earlier ideas that feed into this: **STaR** (train on the model's own successful rationales) and **process reward models** that grade each step rather than only the final answer.

**Using test-time compute**

| Strategy | How |
|---|---|
| **Longer thinking** | Raise the model's thinking budget / reasoning effort setting. |
| **Parallel sampling** | Generate many answers; vote ([Self-consistency](self-consistency.md)) or pick with a verifier (best-of-N). |
| **Search** | [Tree of Thoughts](tree-of-thoughts.md)-style exploration guided by a reward model. |

## Pitfalls

- **Slower and pricier** — thinking tokens are billed and add latency. Use the lowest effort that solves the task.
- **Overthinking** — simple questions can get worse or waste tokens.
- **Hidden or summarized reasoning** — some providers don't show the raw chain of thought, and visible reasoning may not faithfully reflect how the answer was reached.
- **Gains are uneven** — biggest on verifiable domains (maths, code), smaller on open-ended writing.

## Related

- [Chain-of-thought](chain-of-thought.md) · [RLHF & preference optimization](../01-foundations/rlhf-and-preference-optimization.md) · [Pre-training & scaling laws](../01-foundations/pretraining-and-scaling-laws.md)

## References

1. OpenAI, 2024. *Learning to Reason with LLMs.* https://openai.com/index/learning-to-reason-with-llms/
2. DeepSeek-AI, 2025. *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning.* https://arxiv.org/abs/2501.12948
3. Snell et al., 2024. *Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters.* https://arxiv.org/abs/2408.03314
4. Lightman et al., 2023. *Let's Verify Step by Step* (process reward models). https://arxiv.org/abs/2305.20050
5. Zelikman et al., 2022. *STaR: Bootstrapping Reasoning With Reasoning.* https://arxiv.org/abs/2203.14465
6. Shao et al., 2024. *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models* (introduces GRPO). https://arxiv.org/abs/2402.03300

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
