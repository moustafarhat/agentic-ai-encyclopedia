---
title: Query Transformation
title_ar: تحويل الاستعلام
order: 5
level: intermediate
summary: Rewriting, expanding or decomposing the user's question before searching, so retrieval finds what the user actually needs.
---

# Query Transformation

🌐 **English** · [العربية](../../ar/05-retrieval/query-transformation.md)

> **TL;DR** — Users ask short, vague or multi-part questions; documents are written differently. Query transformation uses an LLM to turn the raw question into better search queries — rewritten, expanded, split into sub-questions, or even a hypothetical answer — before [retrieval](retrieval-augmented-generation.md).

## The idea

"And what about for contractors?" means nothing to a search engine without the previous turn of the conversation. "Compare our 2023 and 2024 refund policies" needs two searches. Fixing the query is often cheaper than fixing the index.

## How it works

| Technique | What the LLM does | Example |
|---|---|---|
| **Rewrite / condense** | Turn a follow-up into a standalone question using chat history | "And for contractors?" → "What is the parental-leave policy for contractors?" |
| **Multi-query** | Generate several paraphrases; search each; merge results | Improves recall on ambiguous wording |
| **Decomposition** | Split a complex question into sub-questions | "2023 refund policy" + "2024 refund policy" |
| **Step-back** | Ask a more general question first to retrieve background | "What principles govern refund eligibility?" |
| **HyDE** | Write a *hypothetical answer*, embed it, and search with that | Answers look more like documents than questions do |
| **Metadata extraction** | Pull structured filters out of the question | "invoices from March over $500" → date and amount filters |

```mermaid
flowchart LR
    Q[User question] --> T[LLM transforms]
    T --> Q1[Query 1]
    T --> Q2[Query 2]
    T --> Q3[Hypothetical answer]
    Q1 & Q2 & Q3 --> S[Search] --> M[Merge + rerank] --> A[Answer]
```

## Pitfalls

- **Extra latency and cost** — one more LLM call before search. Skip for simple queries (route them).
- **Drift** — a rewrite can change the meaning; HyDE's hypothetical answer can embed a hallucination that steers retrieval wrong.
- **Too many sub-queries** flood the context with marginal results — rerank and cap.

## Related

- [RAG](retrieval-augmented-generation.md) · [Hybrid search & reranking](hybrid-search-and-reranking.md) · [Agentic RAG](agentic-rag.md)

## References

1. Gao et al., 2022. *Precise Zero-Shot Dense Retrieval without Relevance Labels* (HyDE). https://arxiv.org/abs/2212.10496
2. Zheng et al., 2023. *Take a Step Back: Evoking Reasoning via Abstraction in Large Language Models.* https://arxiv.org/abs/2310.06117
3. Ma et al., 2023. *Query Rewriting for Retrieval-Augmented Large Language Models.* https://arxiv.org/abs/2305.14283
4. Press et al., 2022. *Measuring and Narrowing the Compositionality Gap in Language Models* (Self-Ask decomposition). https://arxiv.org/abs/2210.03350

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
