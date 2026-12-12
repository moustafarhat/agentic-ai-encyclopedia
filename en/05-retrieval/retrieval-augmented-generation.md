---
title: Retrieval-Augmented Generation (RAG)
title_ar: التوليد المعزَّز بالاسترجاع
order: 1
level: beginner
summary: Fetch relevant documents first, then let the model answer using them — fresher, more grounded, citable answers.
---

# Retrieval-Augmented Generation (RAG)

🌐 **English** · [العربية](../../ar/05-retrieval/retrieval-augmented-generation.md)

> **TL;DR** — RAG = **search, then generate**. Before answering, the system retrieves passages relevant to the question from your own data and places them in the prompt. The model answers from that evidence instead of from memory alone — reducing [hallucination](../01-foundations/hallucination.md), adding up-to-date and private knowledge, and enabling citations.

## The idea

A model's built-in knowledge is frozen at training time, has gaps, and knows nothing about your company's documents. Re-training to add knowledge is expensive and unreliable. Retrieval gives the model an open-book exam: the knowledge stays in a searchable store that can be updated any time.

## How it works

```mermaid
flowchart LR
    subgraph Indexing [Indexing — offline]
        D[Documents] --> C[Chunk] --> E[Embed] --> V[(Vector index)]
    end
    subgraph Query [Answering — online]
        Q[Question] --> QE[Embed query] --> S[Search top-k] --> P[Prompt = question + passages] --> L[LLM] --> A[Answer with citations]
    end
    V --> S
```

1. **Ingest** — load documents (PDFs, web pages, tickets), clean them.
2. **[Chunk](chunking.md)** — split into passages of a few hundred tokens.
3. **Embed & index** — turn chunks into [embeddings](../01-foundations/embeddings.md) and store them in a [vector database](vector-databases.md) (often alongside a keyword index).
4. **Retrieve** — at question time, find the most relevant chunks ([Hybrid search & reranking](hybrid-search-and-reranking.md)).
5. **Generate** — prompt the model with the question and the passages, instructing it to answer only from them and cite sources.

The field evolved from **naive RAG** (the pipeline above) to **advanced RAG** (query rewriting, reranking, better chunking) to **modular and [agentic RAG](agentic-rag.md)**, where an agent decides when and how to search.

## Pitfalls

- **Retrieval is usually the weak link.** If the right passage isn't retrieved, the model can't use it. Measure retrieval quality (recall@k) separately from answer quality.
- **Bad chunking** splits answers across chunks or strips their context.
- **The model may ignore or misread the context** — instruct it to say "not found" when the passages don't contain the answer.
- **Permissions** — users must only retrieve documents they're allowed to see.
- **Injection via documents** — retrieved text can contain malicious instructions ([Prompt injection](../07-safety/prompt-injection.md)).

## Related

- [Chunking](chunking.md) · [Vector databases](vector-databases.md) · [Hybrid search & reranking](hybrid-search-and-reranking.md) · [Agentic RAG](agentic-rag.md) · [GraphRAG](graph-rag.md)

## References

1. Lewis et al., 2020. *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.* https://arxiv.org/abs/2005.11401
2. Karpukhin et al., 2020. *Dense Passage Retrieval for Open-Domain Question Answering.* https://arxiv.org/abs/2004.04906
3. Gao et al., 2023. *Retrieval-Augmented Generation for Large Language Models: A Survey.* https://arxiv.org/abs/2312.10997
4. Anthropic, 2024. *Introducing Contextual Retrieval.* https://www.anthropic.com/news/contextual-retrieval
5. Es et al., 2023. *RAGAS: Automated Evaluation of Retrieval Augmented Generation.* https://arxiv.org/abs/2309.15217

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
