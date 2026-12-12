---
title: Transformer & Attention
title_ar: المحوِّل وآلية الانتباه
order: 4
level: intermediate
summary: The architecture behind nearly every modern LLM; attention lets every token look at every other token to decide what matters.
---

# Transformer & Attention

🌐 **English** · [العربية](../../ar/01-foundations/transformer-and-attention.md)

> **TL;DR** — The Transformer (2017) replaced recurrent networks with **self-attention**: for each token, the model computes how much to "attend" to every other token, then mixes their information accordingly. It parallelizes well on GPUs, which is what made today's large models possible.

## The idea

To understand *"The animal didn't cross the street because **it** was too tired"*, the model must link *it* to *animal*. Attention does exactly that: each token asks a question (**query**), every token offers a label (**key**) and some content (**value**). Tokens whose keys match the query contribute more of their value.

## How it works

For a sequence of token vectors `X`, each attention head learns three projections:

```text
Q = X·Wq    K = X·Wk    V = X·Wv
Attention(Q, K, V) = softmax( Q·Kᵀ / √d ) · V
```

- `Q·Kᵀ` scores every pair of tokens; `√d` keeps the scores in a stable range.
- `softmax` turns scores into weights that sum to 1.
- Multiplying by `V` gives each token a weighted mix of the others.

A **Transformer block** = multi-head attention (several heads in parallel, each learning different relations) + a feed-forward network, with residual connections and normalization. Models stack dozens of blocks.

```mermaid
flowchart TB
    In[Token embeddings + position info] --> A[Multi-head self-attention]
    A --> N1[Add & Norm]
    N1 --> F[Feed-forward network]
    F --> N2[Add & Norm]
    N2 --> Out[To next block]
```

Key details for LLMs:

- **Causal masking** — in decoder-only models (GPT, Claude, Llama) a token can only attend to earlier tokens, so the model can generate left to right.
- **Positional information** — attention alone ignores order, so positions are injected, today usually via **RoPE** (rotary embeddings).
- **Cost** — attention is O(n²) in sequence length, which is why long [context windows](context-window.md) are expensive and why tricks like **FlashAttention** and the **KV cache** ([Inference optimization](inference-optimization.md)) matter.

## Pitfalls

- **Attention weights are not explanations.** High attention to a token does not prove the model "used" it; see [Interpretability](../07-safety/interpretability.md).
- **Quadratic cost** — doubling the context roughly quadruples attention compute (before optimizations).

## Related

- [Large language model](large-language-model.md) · [Context window](context-window.md) · [Mixture of experts](mixture-of-experts.md)

## References

1. Vaswani et al., 2017. *Attention Is All You Need.* https://arxiv.org/abs/1706.03762
2. Bahdanau, Cho & Bengio, 2014. *Neural Machine Translation by Jointly Learning to Align and Translate* (the original attention). https://arxiv.org/abs/1409.0473
3. Su et al., 2021. *RoFormer: Enhanced Transformer with Rotary Position Embedding.* https://arxiv.org/abs/2104.09864
4. Dao et al., 2022. *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.* https://arxiv.org/abs/2205.14135
5. Jay Alammar. *The Illustrated Transformer.* https://jalammar.github.io/illustrated-transformer/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
