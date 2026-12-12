---
title: Inference Optimization
title_ar: تحسين الاستدلال (التشغيل)
order: 14
level: advanced
summary: The engineering that makes generation fast and cheap — KV cache, batching, PagedAttention and speculative decoding.
---

# Inference Optimization

🌐 **English** · [العربية](../../ar/01-foundations/inference-optimization.md)

> **TL;DR** — Generating text one token at a time is slow and memory-bound. Serving systems speed it up by **caching** past computations (KV cache), **batching** many users together, managing memory like an operating system (**PagedAttention**), and letting a small model **draft** tokens that a big model verifies (**speculative decoding**).

## The idea

Generation has two phases with very different profiles:

- **Prefill** — process the whole prompt at once. Compute-heavy, highly parallel. Determines *time to first token*.
- **Decode** — produce output tokens one by one. Each step reads all the model weights from memory to emit a single token, so it is limited by memory bandwidth. Determines *tokens per second*.

Most optimizations attack the decode phase.

## How it works

| Technique | What it does |
|---|---|
| **KV cache** | Store each layer's attention keys and values for previous tokens so they are not recomputed at every step. Turns quadratic re-work into linear. The cache itself becomes the main memory cost for long contexts. |
| **Continuous batching** | Add and remove requests from the running batch at every step instead of waiting for the whole batch to finish. Big throughput gains. |
| **PagedAttention** (vLLM) | Store the KV cache in fixed-size blocks, like virtual-memory pages, to avoid fragmentation and share prefixes between requests. |
| **Prefix / prompt caching** | Reuse the KV cache of a shared prefix (system prompt, tool list, documents) across requests. Exposed by API providers as cheaper "cached input tokens". |
| **Speculative decoding** | A small draft model proposes several tokens; the large model checks them in one parallel pass and keeps the longest correct prefix. The output distribution is unchanged, but it runs faster. |
| **FlashAttention** | Reorders attention computation to minimize slow memory reads — exact, just faster. |
| **Quantization** | Fewer bits per weight = less memory to read per token. See [Quantization & distillation](quantization-and-distillation.md). |

## Pitfalls

- **Throughput vs. latency** — bigger batches serve more users but make each one wait longer.
- **Long contexts eat memory** — KV cache grows with sequence length × batch size; techniques like grouped-query attention reduce it.
- **Cache invalidation** — prompt caching only works if the cached prefix is byte-for-byte identical; put dynamic content at the end.

## Related

- [Transformer & attention](transformer-and-attention.md) · [Cost & latency optimization](../08-production/cost-and-latency-optimization.md) · [Mixture of experts](mixture-of-experts.md)

## References

1. Kwon et al., 2023. *Efficient Memory Management for Large Language Model Serving with PagedAttention* (vLLM). https://arxiv.org/abs/2309.06180
2. Leviathan, Kalman & Matias, 2022. *Fast Inference from Transformers via Speculative Decoding.* https://arxiv.org/abs/2211.17192
3. Dao et al., 2022. *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness.* https://arxiv.org/abs/2205.14135
4. Ainslie et al., 2023. *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints.* https://arxiv.org/abs/2305.13245
5. Pope et al., 2022. *Efficiently Scaling Transformer Inference.* https://arxiv.org/abs/2211.05102

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
