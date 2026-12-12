---
title: Hybrid Search & Reranking
title_ar: البحث الهجين وإعادة الترتيب
order: 4
level: intermediate
summary: Combine keyword search (BM25) with semantic vector search, then let a stronger model re-score the top results.
---

# Hybrid Search & Reranking

🌐 **English** · [العربية](../../ar/05-retrieval/hybrid-search-and-reranking.md)

> **TL;DR** — Keyword search finds exact terms; vector search finds meaning. **Hybrid search** runs both and merges the results. A **reranker** then re-scores the top candidates with a slower but more accurate model. Together they are the highest-leverage upgrade to a basic [RAG](retrieval-augmented-generation.md) system.

## The idea

| Query | Keyword (BM25) | Vector |
|---|---|---|
| "error E1047" | ✅ exact match | ❌ might return generic error docs |
| "my laptop won't turn on" | ❌ misses "device fails to boot" | ✅ matches meaning |

Neither wins everywhere, so use both.

## How it works

```mermaid
flowchart LR
    Q[Query] --> K[BM25 keyword search]
    Q --> V[Vector search]
    K --> F[Fuse: RRF]
    V --> F
    F -->|top 50–100| R[Reranker: cross-encoder]
    R -->|top 5–10| L[LLM]
```

**BM25** — the classic keyword ranking function: scores documents by term frequency, how rare the term is across the collection (IDF), and document length.

**Fusion** — **Reciprocal Rank Fusion (RRF)** is the standard way to merge ranked lists without tuning score scales:

```text
RRF_score(d) = Σ over lists  1 / (k + rank_in_list(d))      # k ≈ 60
```

**Reranking** — embedding models (**bi-encoders**) embed query and document separately, which is fast but coarse. A **cross-encoder** reads the query and document *together* and outputs a relevance score — much more accurate, but too slow to run on the whole collection, so it's applied only to the top candidates. LLMs can also act as rerankers. **Late-interaction** models like ColBERT sit in between: they keep one vector per token and match at token level.

## Pitfalls

- **Rerankers add latency** (tens to hundreds of ms); tune the candidate count.
- **Language support** — check that BM25 tokenization and the reranker handle your languages (Arabic morphology is hard for naive keyword search).
- **Evaluate with your queries** — public benchmark rankings don't always transfer.

## Related

- [RAG](retrieval-augmented-generation.md) · [Vector databases](vector-databases.md) · [Query transformation](query-transformation.md)

## References

1. Robertson & Zaragoza, 2009. *The Probabilistic Relevance Framework: BM25 and Beyond.* https://doi.org/10.1561/1500000019
2. Cormack, Clarke & Büttcher, 2009. *Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods* (SIGIR). https://doi.org/10.1145/1571941.1572114
3. Nogueira & Cho, 2019. *Passage Re-ranking with BERT.* https://arxiv.org/abs/1901.04085
4. Khattab & Zaharia, 2020. *ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT.* https://arxiv.org/abs/2004.12832
5. Thakur et al., 2021. *BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models.* https://arxiv.org/abs/2104.08663

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
