---
title: Hallucination
title_ar: الهلوسة
order: 7
level: beginner
summary: When a model states something false or unsupported with full confidence — and the main techniques for reducing it.
---

# Hallucination

🌐 **English** · [العربية](../../ar/01-foundations/hallucination.md)

> **TL;DR** — A hallucination is fluent output that is wrong or not supported by the given sources: an invented citation, a non-existent API, a wrong date. It happens because models are trained to produce *plausible* text, and guessing is often rewarded more than saying "I don't know".

## The idea

Two kinds are usually distinguished:

- **Factuality errors** — the claim contradicts the real world ("The Eiffel Tower is in Rome").
- **Faithfulness errors** — the claim is not supported by, or contradicts, the context the model was given (a summary that adds a fact not in the document).

Why it happens:

- The training objective rewards likely-sounding continuations, not verified truth.
- Rare facts are weakly stored; the model fills gaps with patterns.
- Evaluations that grade only right/wrong reward confident guessing over abstaining.
- Long or noisy [contexts](context-window.md) dilute the relevant evidence.

## How it works

Mitigations, roughly in order of impact:

| Technique | Why it helps |
|---|---|
| **Grounding with [RAG](../05-retrieval/retrieval-augmented-generation.md) or tools** | The model answers from retrieved evidence instead of memory. |
| **Ask for citations / quotes** | Forces answers to point at specific source text, which can be checked. |
| **Allow "I don't know"** | Explicitly permit and reward abstention in the prompt and in training. |
| **Verification steps** | A second pass checks claims against sources (Chain-of-Verification, [LLM-as-a-judge](../06-evaluation/llm-as-a-judge.md)). |
| **[Self-consistency](../02-reasoning/self-consistency.md)** | Facts the model is unsure of vary across samples; disagreement is a warning sign. |
| **Lower temperature** | Reduces random drift on factual tasks. |

## Pitfalls

- **Citations can be hallucinated too.** Check that the quoted text really exists in the source.
- **RAG does not eliminate it** — the model can still misread or ignore the retrieved passage.
- **Agents compound it.** One hallucinated file path or API parameter can derail a long [agent loop](../03-agents/agent-loop.md); design tools that fail loudly.

## Related

- [RAG](../05-retrieval/retrieval-augmented-generation.md) · [Reflection](../03-agents/reflection.md) · [LLM-as-a-judge](../06-evaluation/llm-as-a-judge.md)

## References

1. Ji et al., 2023. *Survey of Hallucination in Natural Language Generation.* https://arxiv.org/abs/2202.03629
2. Huang et al., 2023. *A Survey on Hallucination in Large Language Models.* https://arxiv.org/abs/2311.05232
3. Dhuliawala et al., 2023. *Chain-of-Verification Reduces Hallucination in Large Language Models.* https://arxiv.org/abs/2309.11495
4. Kalai et al., 2025. *Why Language Models Hallucinate.* https://arxiv.org/abs/2509.04664
5. Manakul, Liusie & Gales, 2023. *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection.* https://arxiv.org/abs/2303.08896

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
