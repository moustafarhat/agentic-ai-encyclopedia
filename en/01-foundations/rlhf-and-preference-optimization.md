---
title: RLHF & Preference Optimization
title_ar: التعلّم المعزَّز من الملاحظات البشرية وتحسين التفضيلات
order: 10
level: advanced
summary: Training a model on which answers people (or AI judges) prefer, so it becomes helpful, honest and harmless rather than just fluent.
---

# RLHF & Preference Optimization

🌐 **English** · [العربية](../../ar/01-foundations/rlhf-and-preference-optimization.md)

> **TL;DR** — It is hard to write down what a "good answer" is, but easy to say which of two answers is better. **RLHF** collects such comparisons, trains a reward model on them, and then uses reinforcement learning to push the LLM towards higher-reward answers. **DPO** and **Constitutional AI** are popular variations.

## The idea

A model trained only to imitate text will imitate everything — including unhelpful, rude or false text. Preference training teaches it which of its possible behaviours we actually want. This step is the main reason chat assistants feel helpful and decline harmful requests.

## How it works

**Classic RLHF (InstructGPT recipe):**

```mermaid
flowchart LR
    A[SFT model] --> B[Generate 2+ answers per prompt]
    B --> C[Humans rank answers]
    C --> D[Train reward model]
    D --> E[RL fine-tuning, e.g. PPO]
    A --> E
    E --> F[Aligned model]
```

1. **Supervised fine-tuning** on demonstrations.
2. **Reward model** — trained to predict which answer humans prefer.
3. **RL step** — optimize the policy to maximize reward, with a **KL penalty** that keeps it close to the SFT model so it does not drift into nonsense that fools the reward model.

**Variants:**

| Method | Key idea |
|---|---|
| **RLAIF / Constitutional AI** | An AI model judges answers against a written list of principles (a "constitution"), reducing the need for human labels on harmful content. |
| **DPO** (Direct Preference Optimization) | Skips the separate reward model and RL loop; a simple classification-style loss on preferred vs. rejected pairs gives an equivalent objective. |
| **RL from verifiable rewards** | For maths and code the reward is automatic (tests pass, answer matches). This is central to [reasoning models](../02-reasoning/reasoning-models-and-test-time-compute.md). |

## Pitfalls

- **Reward hacking** — the policy finds ways to score highly that humans did not intend; see [Reward hacking](../07-safety/reward-hacking.md).
- **Sycophancy** — models learn that agreeing with the user gets rated highly.
- **Over-refusal** — too much weight on harmlessness makes models refuse benign requests.
- **Label quality** — raters disagree, get tired, and prefer confident-sounding answers.

## Related

- [Fine-tuning & LoRA](fine-tuning-and-lora.md) · [Alignment](../07-safety/alignment.md) · [Reward hacking](../07-safety/reward-hacking.md)

## References

1. Christiano et al., 2017. *Deep Reinforcement Learning from Human Preferences.* https://arxiv.org/abs/1706.03741
2. Ouyang et al., 2022. *Training language models to follow instructions with human feedback* (InstructGPT). https://arxiv.org/abs/2203.02155
3. Bai et al., 2022. *Constitutional AI: Harmlessness from AI Feedback.* https://arxiv.org/abs/2212.08073
4. Rafailov et al., 2023. *Direct Preference Optimization: Your Language Model is Secretly a Reward Model.* https://arxiv.org/abs/2305.18290
5. Schulman et al., 2017. *Proximal Policy Optimization Algorithms.* https://arxiv.org/abs/1707.06347
6. Nathan Lambert. *RLHF Book.* https://rlhfbook.com

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
