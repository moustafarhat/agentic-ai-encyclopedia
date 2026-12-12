---
title: Pre-training & Scaling Laws
title_ar: التدريب المسبق وقوانين التوسّع
order: 8
level: intermediate
summary: Loss falls predictably as you add parameters, data and compute — the empirical rule that drove the race to bigger models.
---

# Pre-training & Scaling Laws

🌐 **English** · [العربية](../../ar/01-foundations/pretraining-and-scaling-laws.md)

> **TL;DR** — Pre-training is the expensive first stage where a model learns from trillions of tokens. **Scaling laws** show that its loss improves as a smooth power law in model size, data and compute — so results can be predicted before spending the money.

## The idea

In 2020, researchers at OpenAI found that language-model loss follows simple power laws: plot loss against compute on log-log axes and you get a nearly straight line spanning many orders of magnitude. That turned model building from guesswork into planning: decide the compute budget, then choose model size and data size to match.

In 2022 DeepMind's **Chinchilla** paper corrected the recipe: earlier models were *under-trained*. For a fixed compute budget, parameters and training tokens should grow roughly in proportion — about **20 tokens per parameter**. A 70B model trained on 1.4T tokens beat much larger models.

## How it works

- **Objective:** next-token prediction (cross-entropy loss) over a mixture of web text, books, code, papers and more.
- **Compute:** training cost ≈ `6 × parameters × tokens` floating-point operations.
- **Three levers:** parameters `N`, data `D`, compute `C`. Loss behaves like `L(N, D) ≈ E + A/N^α + B/D^β`, where `E` is the irreducible loss of the data itself.
- **In practice** many labs now train smaller models on far more than 20 tokens/parameter, because a smaller model is cheaper to *serve* for years afterwards.

**Emergent abilities** — some skills appear to jump suddenly at a certain scale. Later work argued that much of this "emergence" is an artifact of all-or-nothing metrics; with smoother metrics, progress looks gradual.

A newer axis is **test-time compute**: spending more computation while answering, not just while training — see [Reasoning models](../02-reasoning/reasoning-models-and-test-time-compute.md).

## Pitfalls

- **Lower loss ≠ better at your task.** Scaling laws predict loss, not specific capabilities.
- **Data is becoming the bottleneck.** High-quality human text is finite; synthetic data and data quality filtering matter more and more.
- **Benchmark gains can be contamination.** See [Benchmarks](../06-evaluation/benchmarks.md).

## Related

- [Large language model](large-language-model.md) · [Fine-tuning & LoRA](fine-tuning-and-lora.md) · [Mixture of experts](mixture-of-experts.md)

## References

1. Kaplan et al., 2020. *Scaling Laws for Neural Language Models.* https://arxiv.org/abs/2001.08361
2. Hoffmann et al., 2022. *Training Compute-Optimal Large Language Models* (Chinchilla). https://arxiv.org/abs/2203.15556
3. Wei et al., 2022. *Emergent Abilities of Large Language Models.* https://arxiv.org/abs/2206.07682
4. Schaeffer, Miranda & Koyejo, 2023. *Are Emergent Abilities of Large Language Models a Mirage?* https://arxiv.org/abs/2304.15004
5. Rich Sutton, 2019. *The Bitter Lesson.* http://www.incompleteideas.net/IncIdeas/BitterLesson.html

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
