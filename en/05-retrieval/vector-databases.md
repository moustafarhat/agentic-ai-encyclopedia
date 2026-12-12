---
title: Vector Databases & ANN Search
title_ar: قواعد البيانات المتجهية والبحث التقريبي عن أقرب جار
order: 3
level: intermediate
summary: Stores built to find the nearest embeddings among millions in milliseconds, using approximate nearest-neighbour indexes like HNSW.
---

# Vector Databases & ANN Search

🌐 **English** · [العربية](../../ar/05-retrieval/vector-databases.md)

> **TL;DR** — A vector database stores [embeddings](../01-foundations/embeddings.md) and answers "which stored vectors are closest to this one?" quickly. Exact search over millions of vectors is too slow, so they use **approximate nearest neighbour (ANN)** indexes — most commonly **HNSW** — that trade a tiny bit of accuracy for huge speedups.

## The idea

Comparing a query against every stored vector (brute force) is O(N) and becomes slow at millions of items. ANN indexes organize vectors so that a search only visits a small fraction of them, while still finding most of the true nearest neighbours (high **recall**).

## How it works

Main index families:

| Index | Idea | Trade-off |
|---|---|---|
| **Flat (brute force)** | Compare against everything | Exact; fine up to ~100k vectors |
| **HNSW** | A multi-layer graph: sparse "highway" layers on top, dense local links below; search greedily hops toward the query | Fast, high recall; memory-hungry |
| **IVF** | Cluster vectors (k-means); search only the nearest clusters | Smaller, tunable; recall depends on how many clusters you probe |
| **Product quantization (PQ)** | Compress vectors into short codes | Much less memory; some accuracy loss |
| **DiskANN** | Graph index designed to live on SSD | Billion-scale on a single machine |

```mermaid
flowchart TB
    subgraph L2[Layer 2 · few nodes]
        a((A)) --- d((D))
    end
    subgraph L1[Layer 1]
        a1((A)) --- b1((B)) --- d1((D)) --- f1((F))
    end
    subgraph L0[Layer 0 · all nodes]
        a0((A)) --- b0((B)) --- c0((C)) --- d0((D)) --- e0((E)) --- f0((F))
    end
    a -.-> a1 -.-> a0
```

Beyond the index, a vector database provides metadata filtering ("only documents from 2024 that this user can see"), hybrid keyword + vector search, updates/deletes, replication and scaling.

**Options:** libraries (FAISS, hnswlib), extensions to existing databases (pgvector for PostgreSQL, OpenSearch/Elasticsearch), and dedicated systems (Qdrant, Weaviate, Milvus, Pinecone, Chroma, LanceDB).

## Pitfalls

- **You may not need a new database** — pgvector or your search engine often suffices.
- **Filtering + ANN** can hurt recall when filters are very selective; check how your engine handles it.
- **Distance metric must match the embedding model** (cosine vs. dot product vs. L2).
- **Re-indexing cost** when you change embedding models.

## Related

- [Embeddings](../01-foundations/embeddings.md) · [RAG](retrieval-augmented-generation.md) · [Hybrid search & reranking](hybrid-search-and-reranking.md)

## References

1. Malkov & Yashunin, 2016. *Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs.* https://arxiv.org/abs/1603.09320
2. Johnson, Douze & Jégou, 2017. *Billion-scale similarity search with GPUs* (FAISS). https://arxiv.org/abs/1702.08734
3. Jégou, Douze & Schmid, 2011. *Product Quantization for Nearest Neighbor Search.* https://ieeexplore.ieee.org/document/5432202
4. Subramanya et al., 2019. *DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node* (NeurIPS). https://github.com/microsoft/DiskANN
5. ANN-Benchmarks. https://ann-benchmarks.com

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
