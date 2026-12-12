---
title: Large Language Model (LLM)
title_ar: النموذج اللغوي الكبير
order: 1
level: beginner
summary: A neural network trained to predict the next token, which turns out to be enough to write, translate, code and reason.
---

# Large Language Model (LLM)

🌐 **English** · [العربية](../../ar/01-foundations/large-language-model.md)

> **TL;DR** — An LLM is a very large neural network (usually a [Transformer](transformer-and-attention.md)) trained on huge amounts of text to predict the next [token](tokenization.md). Everything else — chat, coding, agents — is built on top of that one skill.

## The idea

Give a model the text `The capital of France is` and ask it what comes next. To do that well across trillions of examples, the model has to absorb grammar, facts, styles of argument, programming languages and a good deal of world knowledge. That is the whole training objective: **next-token prediction**. "Large" refers to the number of learned parameters (billions to trillions) and the amount of training data.

A raw *base model* only continues text. The assistant you chat with is a base model that was further trained to follow instructions and be helpful and harmless (see [Fine-tuning](fine-tuning-and-lora.md) and [RLHF](rlhf-and-preference-optimization.md)).

## How it works

```mermaid
flowchart LR
    A[Text] --> B[Tokenizer]
    B --> C[Token IDs]
    C --> D[Embeddings]
    D --> E[Transformer layers ×N]
    E --> F[Probability of every possible next token]
    F --> G[Sample one token]
    G -->|append and repeat| C
```

1. **Tokenize** the input into integer IDs.
2. **Embed** each ID as a vector.
3. Pass the vectors through many **Transformer layers**, where [attention](transformer-and-attention.md) lets each position read from earlier positions.
4. Produce a **probability distribution** over the vocabulary for the next token.
5. **[Sample](sampling-and-temperature.md)** one token, append it, and repeat. This loop is called *autoregressive generation*.

The life cycle of a modern assistant model usually has three stages:

| Stage | Data | What it adds |
|---|---|---|
| Pre-training | Trillions of tokens of web, books, code | Knowledge and language ability |
| Supervised fine-tuning (SFT) | Curated instruction → response pairs | Following instructions, chat format |
| Preference training (RLHF, DPO, RL on verifiable tasks) | Human/AI preferences, graded tasks | Helpfulness, safety, reasoning |

## Pitfalls

- **It predicts plausible text, not truth.** Fluent output can still be wrong — see [Hallucination](hallucination.md).
- **Knowledge has a cutoff.** The model knows nothing after its training data ends unless you give it tools or [retrieval](../05-retrieval/retrieval-augmented-generation.md).
- **It has no memory between calls.** Each request sees only what is in its [context window](context-window.md).
- **Bigger is not automatically better** for a given task; a small fine-tuned model can beat a large general one on a narrow job.

## Related

- [Tokenization](tokenization.md) · [Transformer & attention](transformer-and-attention.md) · [Pre-training & scaling laws](pretraining-and-scaling-laws.md)
- [AI agent](../03-agents/ai-agent.md) — what you get when an LLM is put in a loop with tools

## References

1. Vaswani et al., 2017. *Attention Is All You Need.* https://arxiv.org/abs/1706.03762
2. Radford et al., 2019. *Language Models are Unsupervised Multitask Learners* (GPT-2). https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
3. Brown et al., 2020. *Language Models are Few-Shot Learners* (GPT-3). https://arxiv.org/abs/2005.14165
4. Zhao et al., 2023. *A Survey of Large Language Models.* https://arxiv.org/abs/2303.18223
5. Andrej Karpathy, 2023. *Intro to Large Language Models* (talk). https://www.youtube.com/watch?v=zjkBMFhNj_g

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
