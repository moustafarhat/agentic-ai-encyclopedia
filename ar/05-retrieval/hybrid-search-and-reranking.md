---
title: Hybrid Search & Reranking
title_ar: البحث الهجين وإعادة الترتيب
order: 4
level: intermediate
summary: الجمع بين البحث بالكلمات المفتاحية (BM25) والبحث الدلالي بالمتجهات، ثم ترك نموذج أقوى يعيد تقييم أفضل النتائج.
---

# البحث الهجين وإعادة الترتيب (Hybrid Search & Reranking)

🌐 [English](../../en/05-retrieval/hybrid-search-and-reranking.md) · **العربية**

> **باختصار** — البحث بالكلمات المفتاحية يجد المصطلحات الدقيقة؛ والبحث المتجهي يجد المعنى. **البحث الهجين** يشغّل الاثنين ويدمج النتائج. ثم يعيد **مُعيد الترتيب (Reranker)** تقييم أفضل المرشحين بنموذج أبطأ لكنه أدق. ومعًا يمثّلان أعلى ترقية أثرًا لنظام [RAG](retrieval-augmented-generation.md) بسيط.

## الفكرة

| الاستعلام | الكلمات المفتاحية (BM25) | المتجهات |
|---|---|---|
| «الخطأ E1047» | ✅ تطابق حرفي | ❌ قد يُعيد مستندات أخطاء عامة |
| «حاسوبي المحمول لا يعمل» | ❌ يفوّت «الجهاز يفشل في الإقلاع» | ✅ يطابق المعنى |

لا أحد منهما يفوز في كل مكان، فاستخدم الاثنين.

## كيف يعمل

```mermaid
flowchart LR
    Q[الاستعلام] --> K[بحث BM25 بالكلمات]
    Q --> V[بحث متجهي]
    K --> F[دمج: RRF]
    V --> F
    F -->|أفضل 50–100| R[مُعيد الترتيب: مُرمِّز متقاطع]
    R -->|أفضل 5–10| L[النموذج]
```

**BM25** — دالة الترتيب الكلاسيكية بالكلمات: تقيّم المستندات بتكرار المصطلح، ومدى ندرته في المجموعة (IDF)، وطول المستند.

**الدمج** — **دمج الرتب التبادلي (RRF)** هو الطريقة المعيارية لدمج قوائم مرتبة دون ضبط مقاييس الدرجات:

```text
RRF_score(d) = Σ عبر القوائم  1 / (k + rank_in_list(d))      # k ≈ 60
```

**إعادة الترتيب** — نماذج التضمين (**المُرمِّزات الثنائية Bi-encoders**) تُضمِّن الاستعلام والمستند كلًّا على حدة، وهذا سريع لكنه تقريبي. أما **المُرمِّز المتقاطع (Cross-encoder)** فيقرأ الاستعلام والمستند *معًا* ويُخرج درجة صلة — أدق بكثير، لكنه أبطأ من أن يُشغَّل على المجموعة كلها، فيُطبَّق على أفضل المرشحين فقط. ويمكن للنماذج اللغوية أيضًا أن تعمل كمُعيدي ترتيب. ونماذج **التفاعل المتأخر** مثل ColBERT تقع في الوسط: تحتفظ بمتجه لكل وحدة وتطابق على مستوى الوحدات.

## مزالق

- **مُعيدو الترتيب يضيفون زمن استجابة** (عشرات إلى مئات الأجزاء من الثانية)؛ اضبط عدد المرشحين.
- **دعم اللغات** — تأكد أن ترميز BM25 ومُعيد الترتيب يتعاملان مع لغاتك (الصرف العربي صعب على البحث الساذج بالكلمات؛ استخدم مُجذِّعًا أو محلّلًا عربيًا).
- **قيّم باستعلاماتك** — ترتيب المعايير العامة لا ينتقل دائمًا إلى بياناتك.

## مفاهيم مرتبطة

- [التوليد المعزَّز بالاسترجاع](retrieval-augmented-generation.md) · [قواعد البيانات المتجهية](vector-databases.md) · [تحويل الاستعلام](query-transformation.md)

## المراجع

1. Robertson & Zaragoza, 2009. *The Probabilistic Relevance Framework: BM25 and Beyond.* https://doi.org/10.1561/1500000019
2. Cormack, Clarke & Büttcher, 2009. *Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods* (SIGIR). https://doi.org/10.1145/1571941.1572114
3. Nogueira & Cho, 2019. *Passage Re-ranking with BERT.* https://arxiv.org/abs/1901.04085
4. Khattab & Zaharia, 2020. *ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT.* https://arxiv.org/abs/2004.12832
5. Thakur et al., 2021. *BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models.* https://arxiv.org/abs/2104.08663

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
