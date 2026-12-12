---
title: In-Context Learning (Few-Shot)
title_ar: التعلّم ضمن السياق (التعلّم بأمثلة قليلة)
order: 2
level: beginner
summary: A model picks up a new task from a few examples placed in the prompt — no training, no weight updates.
---

# In-Context Learning (Few-Shot)

🌐 **English** · [العربية](../../ar/02-reasoning/in-context-learning.md)

> **TL;DR** — Put a few input → output examples in the prompt and the model continues the pattern on a new input. This is **in-context learning (ICL)**: the model "learns" the task during a single forward pass, without changing any weights.

## The idea

The GPT-3 paper (2020) showed that a large enough model can do translation, classification or arithmetic just from a handful of demonstrations. This made LLMs general-purpose: instead of training a model per task, you write a prompt per task.

| Setting | What the prompt contains |
|---|---|
| **Zero-shot** | Only an instruction. |
| **One-shot** | Instruction + one example. |
| **Few-shot** | Instruction + several examples (typically 2–10). |
| **Many-shot** | Hundreds of examples, possible with long [context windows](../01-foundations/context-window.md). |

## How it works

```text
Classify the sentiment.

Review: "Arrived broken, never again."   → negative
Review: "Does exactly what it says."     → positive
Review: "Fine, but shipping was slow."   → mixed
Review: "Best purchase this year!"       →
```

The examples tell the model the **label set**, the **format**, and the **decision boundary** — often more precisely than words could.

Research suggests that much of the benefit comes from showing the *format and label space*, and that larger models rely more on the actual input → label mapping. Mechanistically, "induction heads" — attention circuits that copy patterns seen earlier in the context — appear to be one of the building blocks.

## Pitfalls

- **Order and recency effects** — the last example has outsized influence; shuffle and test.
- **Label imbalance** — three "positive" examples and one "negative" biases the output.
- **Surface copying** — the model may copy length, style or wording of the examples. Make examples diverse.
- **Examples beat instructions when they conflict** — keep them consistent.

## Related

- [Prompt engineering](prompt-engineering.md) · [Chain-of-thought](chain-of-thought.md) · [Fine-tuning & LoRA](../01-foundations/fine-tuning-and-lora.md)

## References

1. Brown et al., 2020. *Language Models are Few-Shot Learners.* https://arxiv.org/abs/2005.14165
2. Min et al., 2022. *Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?* https://arxiv.org/abs/2202.12837
3. Olsson et al., 2022. *In-context Learning and Induction Heads.* https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html
4. Agarwal et al., 2024. *Many-Shot In-Context Learning.* https://arxiv.org/abs/2404.11018
5. Zhao et al., 2021. *Calibrate Before Use: Improving Few-Shot Performance of Language Models.* https://arxiv.org/abs/2102.09690

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
