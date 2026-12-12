---
title: Chunking
title_ar: التقطيع إلى مقاطع
order: 2
level: beginner
summary: Splitting documents into retrievable passages — small enough to be precise, large enough to keep their meaning.
---

# Chunking

🌐 **English** · [العربية](../../ar/05-retrieval/chunking.md)

> **TL;DR** — Before documents can be searched in [RAG](retrieval-augmented-generation.md), they're cut into **chunks**. Chunk size and boundaries quietly decide what can be found: too small and chunks lose context; too large and they're diluted and waste the [context window](../01-foundations/context-window.md).

## The idea

Embedding a whole 50-page manual as one vector would blur every topic together. Embedding single sentences loses the surrounding meaning ("It must be replaced every 6 months" — *what* must?). Chunking finds the middle ground.

## How it works

| Strategy | How | Notes |
|---|---|---|
| **Fixed-size** | Every N tokens (e.g. 300–800) with overlap (10–20%) | Simple baseline; can cut mid-sentence |
| **Recursive** | Split by paragraphs, then sentences, then words until under the limit | Respects natural boundaries; a common default |
| **Structure-aware** | Use document structure: Markdown headings, HTML sections, code functions, table rows | Best for well-structured docs |
| **Semantic** | Embed sentences; start a new chunk where meaning shifts | More compute, sometimes better coherence |
| **Late chunking** | Embed the whole document with a long-context model, then pool token embeddings per chunk | Chunks keep document-wide context |

Two ideas fix the "lost context" problem:

- **Contextual chunk headers / contextual retrieval** — prepend each chunk with a short description of where it comes from ("From ACME's 2024 annual report, section on revenue: …"). Anthropic reported this reduced retrieval failures by about half, and further when combined with BM25 and reranking.
- **Small-to-big (parent-document) retrieval** — search over small chunks for precision, but return their larger parent section to the model.

## Pitfalls

- **One size doesn't fit all** — legal contracts, chat logs and source code need different strategies.
- **Tables and figures** — naive text extraction scrambles them; use layout-aware parsers.
- **Metadata matters** — store title, section, date and permissions with each chunk for filtering and citations.
- **Tune with evaluation**, not intuition: measure retrieval recall at different sizes.

## Related

- [RAG](retrieval-augmented-generation.md) · [Embeddings](../01-foundations/embeddings.md) · [Vector databases](vector-databases.md)

## References

1. Anthropic, 2024. *Introducing Contextual Retrieval.* https://www.anthropic.com/news/contextual-retrieval
2. Günther et al., 2024. *Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models.* https://arxiv.org/abs/2409.04669
3. Sarthi et al., 2024. *RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval.* https://arxiv.org/abs/2401.18059
4. Pinecone. *Chunking Strategies for LLM Applications.* https://www.pinecone.io/learn/chunking-strategies/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
