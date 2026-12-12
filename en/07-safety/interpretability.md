---
title: Interpretability
title_ar: قابلية التفسير
order: 6
level: advanced
summary: Opening the black box — finding the features and circuits inside a neural network that explain what it computes.
---

# Interpretability

🌐 **English** · [العربية](../../ar/07-safety/interpretability.md)

> **TL;DR** — Interpretability research tries to understand *how* a model produces its outputs by examining its internals. **Mechanistic interpretability** reverse-engineers networks into human-understandable **features** (concepts the model represents) and **circuits** (how features combine to compute an answer).

## The idea

We can test a model's behaviour from outside, but we can't test every input. If we could read what a model is "thinking" — whether it's representing deception, a user's identity, or a dangerous plan — we could audit, debug and steer it far more reliably.

Two broad styles:

- **Behavioural / post-hoc** — attribution methods (which input tokens mattered), probing (train a small classifier to detect a concept in activations), and natural-language explanations.
- **Mechanistic** — find the actual internal variables and algorithms.

## How it works

Key ideas in mechanistic interpretability:

| Concept | Meaning |
|---|---|
| **Superposition** | Models represent more concepts than they have neurons by packing them into overlapping directions, so single neurons are often "polysemantic" (fire for unrelated things). |
| **Sparse autoencoders (SAEs) / dictionary learning** | Train a wide, sparse layer to decompose activations into many interpretable **features** — e.g. a feature for "the Golden Gate Bridge", "code with a security vulnerability", or "sycophantic praise". |
| **Circuits** | Paths of features and weights that implement a behaviour (e.g. induction heads that copy patterns; how a model does multi-step reasoning). |
| **Attribution graphs / circuit tracing** | Trace, for a specific prompt, which features influenced which, all the way to the output. |
| **Steering** | Amplify or suppress a feature or direction to change behaviour — evidence that the feature is causal, not just correlated. |

Anthropic's 2024 work extracted millions of features from a production model (Claude 3 Sonnet); clamping a "Golden Gate Bridge" feature made the model obsessively relate everything to the bridge — a vivid demonstration of causal features.

## Pitfalls

- **Attention maps and saliency maps are not explanations** on their own; they can be misleading.
- **Incomplete coverage** — current methods explain only part of a model's computation.
- **Interpretability illusions** — a feature can look clean on top examples and behave differently elsewhere; validate causally.
- **Chain-of-thought is not interpretability** — what a model writes may not match its internal computation.

## Related

- [Alignment](alignment.md) · [Transformer & attention](../01-foundations/transformer-and-attention.md) · [In-context learning](../02-reasoning/in-context-learning.md)

## References

1. Elhage et al., 2022. *Toy Models of Superposition.* https://transformer-circuits.pub/2022/toy_model/index.html
2. Bricken et al., 2023. *Towards Monosemanticity: Decomposing Language Models With Dictionary Learning.* https://transformer-circuits.pub/2023/monosemantic-features
3. Templeton et al., 2024. *Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet.* https://transformer-circuits.pub/2024/scaling-monosemanticity/
4. Lindsey et al., 2025. *On the Biology of a Large Language Model.* https://transformer-circuits.pub/2025/attribution-graphs/biology.html
5. Olah et al., 2020. *Zoom In: An Introduction to Circuits.* https://distill.pub/2020/circuits/zoom-in/
6. Neel Nanda. *A Comprehensive Mechanistic Interpretability Explainer & Glossary.* https://www.neelnanda.io/mechanistic-interpretability/glossary

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
