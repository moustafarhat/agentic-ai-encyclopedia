---
title: Tokenization
title_ar: الترميز إلى وحدات (التقطيع)
order: 2
level: beginner
summary: How text is chopped into the sub-word units (tokens) that a model actually reads, counts and bills by.
---

# Tokenization

🌐 **English** · [العربية](../../ar/01-foundations/tokenization.md)

> **TL;DR** — Models don't read characters or words; they read **tokens** — frequent chunks of text such as `ing`, ` the`, or `def`. Tokens decide how much fits in the [context window](context-window.md), what you pay, and some surprising failure modes.

## The idea

A vocabulary of every word would be huge and would still miss new words, typos and code. A vocabulary of single characters makes sequences very long. **Sub-word tokenization** sits in between: common words become one token, rare words are split into pieces, and anything can still be spelled out byte by byte.

Rough rule of thumb for English: **1 token ≈ 4 characters ≈ ¾ of a word**. Other languages, including Arabic, often need noticeably more tokens for the same meaning, because tokenizers are trained mostly on English text — which makes them slower and more expensive to use.

## How it works

The most common algorithm is **Byte-Pair Encoding (BPE)**:

1. Start with a vocabulary of single bytes.
2. Count every adjacent pair of symbols in a large training corpus.
3. Merge the most frequent pair into a new symbol and add it to the vocabulary.
4. Repeat until the vocabulary reaches the target size (typically 32k–256k).

At inference time, the learned merges are applied to new text to produce token IDs. Variants include **WordPiece** (BERT) and **Unigram / SentencePiece**, which works directly on raw text including spaces.

```text
"Tokenization is unbelievable"
→ ["Token", "ization", " is", " un", "belie", "vable"]   (illustrative)
```

## Pitfalls

- **Counting and spelling are hard.** "How many r's in *strawberry*?" is difficult when the word is one or two tokens and the model never sees the letters.
- **Arithmetic suffers** when numbers are split inconsistently (`1234` vs `12` + `34`).
- **Leading spaces matter.** ` hello` and `hello` are different tokens.
- **Language tax.** The same text can cost several times more tokens in a low-resource language.
- **Token counts differ between models** — always use the model's own tokenizer to estimate cost and length.

## Related

- [Embeddings](embeddings.md) — what each token ID becomes inside the model
- [Context window](context-window.md) — measured in tokens
- [Cost & latency optimization](../08-production/cost-and-latency-optimization.md)

## References

1. Sennrich, Haddow & Birch, 2016. *Neural Machine Translation of Rare Words with Subword Units* (BPE). https://arxiv.org/abs/1508.07909
2. Kudo & Richardson, 2018. *SentencePiece: A simple and language independent subword tokenizer.* https://arxiv.org/abs/1808.06226
3. Petrov et al., 2023. *Language Model Tokenizers Introduce Unfairness Between Languages.* https://arxiv.org/abs/2305.15425
4. Andrej Karpathy, 2024. *Let's build the GPT Tokenizer* (video). https://www.youtube.com/watch?v=zduSFxRajkE

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
