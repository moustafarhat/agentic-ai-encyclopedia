---
title: Mixture of Experts (MoE)
title_ar: خليط الخبراء
order: 12
level: advanced
summary: A model with many expert sub-networks where each token only uses a few, giving the capacity of a huge model at a fraction of the compute.
---

# Mixture of Experts (MoE)

🌐 **English** · [العربية](../../ar/01-foundations/mixture-of-experts.md)

> **TL;DR** — In an MoE model, the feed-forward part of each Transformer layer is split into many "experts". A small **router** sends each token to just the top 1–2 (or a handful of) experts. Total parameters can be enormous while the compute per token stays small.

## The idea

In a normal ("dense") model every parameter is used for every token. MoE makes the model **sparse**: it has a big library of specialists but consults only a few at a time. This decouples *knowledge capacity* (total parameters) from *cost per token* (active parameters).

Example of the trade-off: a model might have hundreds of billions of total parameters but only tens of billions *active* per token, so it runs closer to the speed of the smaller number. Mixtral, DeepSeek-V3 and many frontier models use MoE.

## How it works

```mermaid
flowchart LR
    T[Token vector] --> R{Router}
    R -->|weight 0.7| E2[Expert 2]
    R -->|weight 0.3| E5[Expert 5]
    R -.unused.-> E1[Expert 1]
    R -.unused.-> E3[Expert 3…N]
    E2 --> S[Weighted sum]
    E5 --> S
    S --> O[Output]
```

1. The router (a small learned layer) scores every expert for the current token.
2. The **top-k** experts are selected and run.
3. Their outputs are combined, weighted by the router scores.
4. A **load-balancing** loss (or bias adjustment) keeps tokens from all crowding onto the same few experts.

## Pitfalls

- **Memory is still huge.** All experts must be loaded, even if few are active — MoE saves compute, not RAM/VRAM.
- **Training instability and routing collapse** if load balancing is poor.
- **"Expert" is a loose word.** Experts rarely map to clean human topics like "maths" or "French".
- **Harder to fine-tune and serve** efficiently (expert parallelism, uneven load).

## Related

- [Transformer & attention](transformer-and-attention.md) · [Pre-training & scaling laws](pretraining-and-scaling-laws.md) · [Inference optimization](inference-optimization.md)

## References

1. Shazeer et al., 2017. *Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.* https://arxiv.org/abs/1701.06538
2. Fedus, Zoph & Shazeer, 2021. *Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity.* https://arxiv.org/abs/2101.03961
3. Jiang et al., 2024. *Mixtral of Experts.* https://arxiv.org/abs/2401.04088
4. DeepSeek-AI, 2024. *DeepSeek-V3 Technical Report.* https://arxiv.org/abs/2412.19437
5. Hugging Face, 2023. *Mixture of Experts Explained.* https://huggingface.co/blog/moe

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
