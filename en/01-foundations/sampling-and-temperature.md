---
title: Sampling & Temperature
title_ar: أخذ العيّنات ودرجة الحرارة
order: 6
level: beginner
summary: How the model picks one token from its probability distribution, and the knobs (temperature, top-p, top-k) that control randomness.
---

# Sampling & Temperature

🌐 **English** · [العربية](../../ar/01-foundations/sampling-and-temperature.md)

> **TL;DR** — At every step the model outputs probabilities for every possible next token. **Decoding** is how one is chosen. Low temperature → predictable and repetitive; high temperature → varied and more error-prone.

## The idea

Always picking the single most likely token (**greedy decoding**) sounds safe, but it tends to produce bland, repetitive and sometimes looping text. Sampling adds controlled randomness so the output is natural and diverse.

## How it works

The model produces raw scores (**logits**) `z` for every token. They become probabilities with a softmax, scaled by temperature `T`:

```text
p_i = exp(z_i / T) / Σ_j exp(z_j / T)
```

| Knob | What it does | Typical use |
|---|---|---|
| **Temperature** `T` | `T→0` ≈ greedy; `T=1` = the model's own distribution; `T>1` flattens it | 0–0.3 for extraction/code, 0.7–1.0 for creative text |
| **Top-k** | Keep only the k most likely tokens, then sample | Cuts off the long tail of nonsense |
| **Top-p (nucleus)** | Keep the smallest set of tokens whose probabilities add up to p (e.g. 0.9) | Adapts to how confident the model is |
| **Stop sequences / max tokens** | End generation at a string or length | Control format and cost |

Other strategies: **beam search** (keep several candidate sequences — common in translation, rare in chat), **repetition penalties**, and **constrained decoding** that only allows tokens matching a grammar ([Structured outputs](../02-reasoning/structured-outputs.md)).

## Pitfalls

- **Temperature 0 is not fully deterministic** on most hosted APIs: batching and floating-point effects can still change outputs.
- **Tune one knob at a time.** Changing temperature and top-p together makes effects hard to reason about.
- **Reasoning models** may fix or restrict these settings; check the provider's documentation.
- Sampling several answers on purpose is useful — see [Self-consistency](../02-reasoning/self-consistency.md).

## Related

- [Large language model](large-language-model.md) · [Hallucination](hallucination.md) · [Self-consistency](../02-reasoning/self-consistency.md)

## References

1. Holtzman et al., 2019. *The Curious Case of Neural Text Degeneration* (nucleus sampling). https://arxiv.org/abs/1904.09751
2. Fan, Lewis & Dauphin, 2018. *Hierarchical Neural Story Generation* (top-k sampling). https://arxiv.org/abs/1805.04833
3. Hugging Face, 2020. *How to generate text: using different decoding methods.* https://huggingface.co/blog/how-to-generate

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
