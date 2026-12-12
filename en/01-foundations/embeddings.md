---
title: Embeddings
title_ar: التضمينات (المتجهات الدلالية)
order: 3
level: beginner
summary: Lists of numbers that place words, sentences or images in a space where similar meanings sit close together.
---

# Embeddings

🌐 **English** · [العربية](../../ar/01-foundations/embeddings.md)

> **TL;DR** — An embedding is a vector (a list of numbers, e.g. 1,024 floats) that represents meaning. Things with similar meaning get vectors that point in similar directions. Embeddings power semantic search, [RAG](../05-retrieval/retrieval-augmented-generation.md), clustering and recommendation.

## The idea

Computers can't compare meanings directly, but they can compare vectors. If we learn a mapping where *"cat"* lands near *"kitten"* and far from *"invoice"*, then "find related things" becomes "find nearby points". The classic demonstration from word2vec:

```text
vector("king") − vector("man") + vector("woman") ≈ vector("queen")
```

There are two kinds you will meet:

- **Token embeddings** — the first layer inside every LLM, turning token IDs into vectors.
- **Text (sentence) embeddings** — produced by a separate *embedding model* that turns a whole passage into one vector, used for search.

## How it works

1. An embedding model is trained so that related pairs (a question and its answer, a caption and its image, two paraphrases) get similar vectors and unrelated pairs get different ones — typically with a **contrastive** loss.
2. To search, you embed all your documents once and store the vectors in a [vector database](../05-retrieval/vector-databases.md).
3. At query time you embed the query and return the documents with the highest **cosine similarity**:

```text
cos(a, b) = (a · b) / (‖a‖ ‖b‖)      # 1 = same direction, 0 = unrelated
```

## Pitfalls

- **Similar ≠ relevant.** "How do I cancel my order?" and "How do I place an order?" can embed close together.
- **Exact terms get lost.** Product codes, names and rare words are often better found with keyword search — see [Hybrid search](../05-retrieval/hybrid-search-and-reranking.md).
- **Vectors from different models are not comparable.** Changing the embedding model means re-embedding everything.
- **Domain shift.** A general-purpose model may cluster legal or medical text poorly; evaluate on your own data.

## Related

- [Tokenization](tokenization.md) · [Vector databases](../05-retrieval/vector-databases.md) · [Chunking](../05-retrieval/chunking.md)
- [Multimodal models](multimodal-models.md) — shared embedding spaces for images and text (CLIP)

## References

1. Mikolov et al., 2013. *Efficient Estimation of Word Representations in Vector Space* (word2vec). https://arxiv.org/abs/1301.3781
2. Reimers & Gurevych, 2019. *Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks.* https://arxiv.org/abs/1908.10084
3. Muennighoff et al., 2022. *MTEB: Massive Text Embedding Benchmark.* https://arxiv.org/abs/2210.07316
4. Jay Alammar. *The Illustrated Word2vec.* https://jalammar.github.io/illustrated-word2vec/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
