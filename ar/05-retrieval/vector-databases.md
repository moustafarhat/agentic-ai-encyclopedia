---
title: Vector Databases & ANN Search
title_ar: قواعد البيانات المتجهية والبحث التقريبي عن أقرب جار
order: 3
level: intermediate
summary: مخازن مبنية لإيجاد أقرب التضمينات بين الملايين في أجزاء من الثانية، باستخدام فهارس تقريبية مثل HNSW.
---

# قواعد البيانات المتجهية والبحث التقريبي عن أقرب جار (Vector Databases & ANN)

🌐 [English](../../en/05-retrieval/vector-databases.md) · **العربية**

> **باختصار** — قاعدة البيانات المتجهية تخزّن [التضمينات](../01-foundations/embeddings.md) وتجيب بسرعة عن سؤال «أي المتجهات المخزّنة الأقرب إلى هذا؟». البحث الدقيق في ملايين المتجهات بطيء جدًا، لذا تستخدم فهارس **البحث التقريبي عن أقرب جار (ANN)** — وأشهرها **HNSW** — التي تقايض قدرًا ضئيلًا من الدقة بتسريع هائل.

## الفكرة

مقارنة الاستعلام بكل متجه مخزَّن (القوة الغاشمة) تكلّف O(N) وتصبح بطيئة عند الملايين. فهارس ANN تنظّم المتجهات بحيث لا يزور البحث إلا جزءًا صغيرًا منها، مع إيجاد معظم الجيران الأقرب الحقيقيين (**استدعاء Recall** مرتفع).

## كيف يعمل

العائلات الرئيسة للفهارس:

| الفهرس | الفكرة | المقايضة |
|---|---|---|
| **مسطّح (قوة غاشمة)** | المقارنة مع الكل | دقيق؛ مناسب حتى نحو 100 ألف متجه |
| **HNSW** | رسم بياني متعدد الطبقات: طبقات «طرق سريعة» متناثرة في الأعلى وروابط محلية كثيفة في الأسفل؛ والبحث يقفز بجشع نحو الاستعلام | سريع واستدعاء عالٍ؛ يستهلك ذاكرة كثيرة |
| **IVF** | تجميع المتجهات (k-means)؛ والبحث في أقرب العناقيد فقط | أصغر وقابل للضبط؛ الاستدعاء يعتمد على عدد العناقيد المفحوصة |
| **التكميم الجدائي (PQ)** | ضغط المتجهات إلى رموز قصيرة | ذاكرة أقل بكثير؛ بعض فقدان الدقة |
| **DiskANN** | فهرس رسومي مصمَّم ليعمل من قرص SSD | مليارات المتجهات على آلة واحدة |

```mermaid
flowchart TB
    subgraph L2[الطبقة 2 · عُقد قليلة]
        a((A)) --- d((D))
    end
    subgraph L1[الطبقة 1]
        a1((A)) --- b1((B)) --- d1((D)) --- f1((F))
    end
    subgraph L0[الطبقة 0 · كل العُقد]
        a0((A)) --- b0((B)) --- c0((C)) --- d0((D)) --- e0((E)) --- f0((F))
    end
    a -.-> a1 -.-> a0
```

وإلى جانب الفهرس، توفّر قاعدة البيانات المتجهية تصفيةً بالبيانات الوصفية («فقط مستندات 2024 التي يحق لهذا المستخدم رؤيتها»)، وبحثًا هجينًا بالكلمات المفتاحية والمتجهات، وتحديثات وحذفًا، ونسخًا متماثلًا وتوسّعًا.

**الخيارات:** مكتبات (FAISS وhnswlib)، وامتدادات لقواعد بيانات قائمة (pgvector لـPostgreSQL، وOpenSearch/Elasticsearch)، وأنظمة مخصصة (Qdrant وWeaviate وMilvus وPinecone وChroma وLanceDB).

## مزالق

- **قد لا تحتاج قاعدة بيانات جديدة** — pgvector أو محرّك البحث لديك يكفي غالبًا.
- **التصفية + ANN** قد تُضعف الاستدعاء حين تكون المرشّحات انتقائية جدًا؛ تحقّق من كيفية تعامل محرّكك معها.
- **مقياس المسافة يجب أن يطابق نموذج التضمين** (جيب التمام، الضرب النقطي، L2).
- **كلفة إعادة الفهرسة** عند تغيير نموذج التضمين.

## مفاهيم مرتبطة

- [التضمينات](../01-foundations/embeddings.md) · [التوليد المعزَّز بالاسترجاع](retrieval-augmented-generation.md) · [البحث الهجين وإعادة الترتيب](hybrid-search-and-reranking.md)

## المراجع

1. Malkov & Yashunin, 2016. *Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs.* https://arxiv.org/abs/1603.09320
2. Johnson, Douze & Jégou, 2017. *Billion-scale similarity search with GPUs* (FAISS). https://arxiv.org/abs/1702.08734
3. Jégou, Douze & Schmid, 2011. *Product Quantization for Nearest Neighbor Search.* https://ieeexplore.ieee.org/document/5432202
4. Subramanya et al., 2019. *DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node* (NeurIPS). https://github.com/microsoft/DiskANN
5. ANN-Benchmarks. https://ann-benchmarks.com

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
