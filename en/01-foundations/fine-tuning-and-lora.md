---
title: Fine-tuning & LoRA
title_ar: الضبط الدقيق وتقنية LoRA
order: 9
level: intermediate
summary: Continuing training on your own examples to specialize a model; LoRA does it cheaply by learning small add-on matrices.
---

# Fine-tuning & LoRA

🌐 **English** · [العربية](../../ar/01-foundations/fine-tuning-and-lora.md)

> **TL;DR** — Fine-tuning adapts a pre-trained model to a task, style or format by training it further on a smaller, targeted dataset. **LoRA** freezes the original weights and learns tiny low-rank "adapter" matrices instead, cutting memory and storage by orders of magnitude.

## The idea

Pre-training gives broad knowledge; fine-tuning shapes behaviour. Common goals:

- **Instruction tuning (SFT)** — turn a base model into an assistant using instruction → response examples.
- **Specialization** — a consistent output format, a house style, a domain vocabulary, a narrow classification task.
- **Distilling** a large model's behaviour into a smaller, cheaper one (see [Quantization & distillation](quantization-and-distillation.md)).

Before fine-tuning, try [prompting](../02-reasoning/prompt-engineering.md), [few-shot examples](../02-reasoning/in-context-learning.md) and [RAG](../05-retrieval/retrieval-augmented-generation.md). Fine-tuning is good at teaching **form and behaviour**; it is a poor way to add **fresh facts**, which retrieval handles better.

## How it works

**Full fine-tuning** updates every parameter — expensive, and you must store a full copy of the model per task.

**LoRA (Low-Rank Adaptation)** observes that the *change* to a weight matrix during fine-tuning has low rank. So instead of learning a full update `ΔW` (d × d), it learns two thin matrices:

```text
W' = W + ΔW = W + B·A        where A is r × d, B is d × r, and r ≪ d (e.g. 8–64)
```

- `W` stays frozen; only `A` and `B` are trained (often <1% of parameters).
- Adapters are a few megabytes, can be swapped per customer or task, and can be merged into `W` for zero extra inference cost.
- **QLoRA** goes further: keep the frozen base model in 4-bit precision and train LoRA adapters on top, making it possible to fine-tune very large models on a single GPU.

Other **parameter-efficient fine-tuning (PEFT)** methods include adapters, prefix tuning and prompt tuning.

## Pitfalls

- **Catastrophic forgetting** — narrow training can degrade general abilities or safety behaviour.
- **Garbage in, garbage out** — a few hundred high-quality examples usually beat thousands of noisy ones.
- **Overfitting to format** — the model may copy surface patterns of the training set.
- **Evaluation first** — build an [eval set](../06-evaluation/agent-evaluation.md) before training so you can tell whether it helped.

## Related

- [RLHF & preference optimization](rlhf-and-preference-optimization.md) · [In-context learning](../02-reasoning/in-context-learning.md) · [Quantization & distillation](quantization-and-distillation.md)

## References

1. Hu et al., 2021. *LoRA: Low-Rank Adaptation of Large Language Models.* https://arxiv.org/abs/2106.09685
2. Dettmers et al., 2023. *QLoRA: Efficient Finetuning of Quantized LLMs.* https://arxiv.org/abs/2305.14314
3. Wei et al., 2021. *Finetuned Language Models Are Zero-Shot Learners* (FLAN, instruction tuning). https://arxiv.org/abs/2109.01652
4. Zhou et al., 2023. *LIMA: Less Is More for Alignment.* https://arxiv.org/abs/2305.11206
5. Hugging Face. *PEFT documentation.* https://huggingface.co/docs/peft

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
