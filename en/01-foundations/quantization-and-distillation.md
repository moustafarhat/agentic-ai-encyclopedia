---
title: Quantization & Distillation
title_ar: التكميم والتقطير
order: 13
level: intermediate
summary: Two ways to make models smaller and cheaper — store weights in fewer bits, or train a small student to imitate a big teacher.
---

# Quantization & Distillation

🌐 **English** · [العربية](../../ar/01-foundations/quantization-and-distillation.md)

> **TL;DR** — **Quantization** shrinks a model by storing its numbers with fewer bits (16 → 8 → 4). **Distillation** trains a smaller "student" model to copy a larger "teacher". Both trade a little quality for large savings in memory, cost and latency — and both are why capable models now run on laptops and phones.

## The idea

A 70-billion-parameter model in 16-bit precision needs about 140 GB just for its weights. At 4 bits it needs about 35 GB. Many tasks also don't need the biggest model at all — a small model that learned from a big one can be good enough at a fraction of the price.

## How it works

**Quantization**

- **Post-training quantization (PTQ)** converts trained weights to lower precision, often with a small calibration set to minimize error. Methods such as GPTQ and AWQ make 4-bit weights work well.
- **Outliers matter** — a few very large activation values break naive quantization; LLM.int8() keeps those in higher precision.
- **Formats you will meet:** FP16/BF16 (training standard), FP8/INT8 (fast serving on modern GPUs), 4-bit (local inference, e.g. GGUF files for llama.cpp).
- **Quantization-aware training** simulates low precision during training for better results.

**Distillation**

- The student is trained on the teacher's outputs — either its full probability distribution ("soft labels", which carry more information than one right answer) or simply text the teacher generated.
- Modern practice: generate large synthetic datasets (including step-by-step reasoning) with a frontier model and fine-tune a small model on them.

## Pitfalls

- **Quality loss is uneven** — maths, code and long-context tasks often degrade first. Always evaluate on your task.
- **Below ~4 bits** quality usually drops sharply.
- **Licences** — many model providers' terms forbid using their outputs to train competing models.
- **Students inherit teacher errors** and biases.

## Related

- [Inference optimization](inference-optimization.md) · [Fine-tuning & LoRA](fine-tuning-and-lora.md) · [Cost & latency optimization](../08-production/cost-and-latency-optimization.md)

## References

1. Hinton, Vinyals & Dean, 2015. *Distilling the Knowledge in a Neural Network.* https://arxiv.org/abs/1503.02531
2. Dettmers et al., 2022. *LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale.* https://arxiv.org/abs/2208.07339
3. Frantar et al., 2022. *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers.* https://arxiv.org/abs/2210.17323
4. Lin et al., 2023. *AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration.* https://arxiv.org/abs/2306.00978
5. llama.cpp (local inference and GGUF format). https://github.com/ggml-org/llama.cpp

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
