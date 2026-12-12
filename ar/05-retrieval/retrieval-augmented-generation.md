---
title: Retrieval-Augmented Generation (RAG)
title_ar: التوليد المعزَّز بالاسترجاع
order: 1
level: beginner
summary: اجلب المستندات ذات الصلة أولًا، ثم دع النموذج يجيب منها — إجابات أحدث وأكثر رسوخًا وقابلة للاستشهاد.
---

# التوليد المعزَّز بالاسترجاع (Retrieval-Augmented Generation — RAG)

🌐 [English](../../en/05-retrieval/retrieval-augmented-generation.md) · **العربية**

> **باختصار** — RAG = **ابحث، ثم ولّد**. قبل الإجابة، يسترجع النظام مقاطع ذات صلة بالسؤال من بياناتك ويضعها في الموجّه. فيجيب النموذج من هذا الدليل لا من ذاكرته وحدها — فتقلّ [الهلوسة](../01-foundations/hallucination.md)، وتُضاف معرفة حديثة وخاصة، وتصبح الاستشهادات ممكنة.

## الفكرة

معرفة النموذج المدمجة مجمّدة عند لحظة التدريب، وفيها فجوات، ولا تعرف شيئًا عن مستندات شركتك. وإعادة التدريب لإضافة المعرفة مكلفة وغير موثوقة. الاسترجاع يمنح النموذج «امتحانًا بكتاب مفتوح»: تبقى المعرفة في مخزن قابل للبحث يمكن تحديثه في أي وقت.

## كيف يعمل

```mermaid
flowchart LR
    subgraph Indexing [الفهرسة — مسبقًا]
        D[المستندات] --> C[التقطيع] --> E[التضمين] --> V[(فهرس متجهي)]
    end
    subgraph Query [الإجابة — وقت الطلب]
        Q[السؤال] --> QE[تضمين السؤال] --> S[بحث عن أفضل k] --> P[الموجّه = السؤال + المقاطع] --> L[النموذج] --> A[إجابة مع استشهادات]
    end
    V --> S
```

1. **الاستيعاب** — تحميل المستندات (PDF، صفحات ويب، تذاكر) وتنظيفها.
2. **[التقطيع](chunking.md)** — تقسيمها إلى مقاطع ببضع مئات من الوحدات.
3. **التضمين والفهرسة** — تحويل المقاطع إلى [تضمينات](../01-foundations/embeddings.md) وتخزينها في [قاعدة بيانات متجهية](vector-databases.md) (غالبًا مع فهرس كلمات مفتاحية).
4. **الاسترجاع** — عند السؤال، إيجاد المقاطع الأكثر صلة ([البحث الهجين وإعادة الترتيب](hybrid-search-and-reranking.md)).
5. **التوليد** — تلقين النموذج بالسؤال والمقاطع، مع تعليمه أن يجيب منها فقط ويستشهد بالمصادر.

تطوّر المجال من **RAG الساذج** (الخط أعلاه) إلى **RAG المتقدم** (إعادة صياغة الاستعلام، إعادة الترتيب، تقطيع أفضل) ثم إلى **RAG المعياري و[الوكيلي](agentic-rag.md)**، حيث يقرّر وكيلٌ متى وكيف يبحث.

## مزالق

- **الاسترجاع هو الحلقة الأضعف عادة.** إن لم يُسترجع المقطع الصحيح، فلن يستطيع النموذج استخدامه. قِس جودة الاسترجاع (recall@k) بمعزل عن جودة الإجابة.
- **التقطيع السيئ** يوزّع الإجابات على مقاطع متعددة أو يجرّدها من سياقها.
- **قد يتجاهل النموذج السياق أو يسيء فهمه** — علّمه أن يقول «غير موجود» حين لا تحتوي المقاطع على الإجابة.
- **الصلاحيات** — يجب ألا يسترجع المستخدم إلا ما يحق له رؤيته.
- **الحقن عبر المستندات** — قد يحتوي النص المسترجَع تعليمات خبيثة ([حقن الأوامر](../07-safety/prompt-injection.md)).
- **العربية** — اختبر نموذج التضمين والبحث بالكلمات المفتاحية على نصوص عربية فعلية (الصرف، اللهجات، التشكيل).

## مفاهيم مرتبطة

- [التقطيع](chunking.md) · [قواعد البيانات المتجهية](vector-databases.md) · [البحث الهجين وإعادة الترتيب](hybrid-search-and-reranking.md) · [الاسترجاع الوكيلي](agentic-rag.md) · [GraphRAG](graph-rag.md)

## المراجع

1. Lewis et al., 2020. *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.* https://arxiv.org/abs/2005.11401
2. Karpukhin et al., 2020. *Dense Passage Retrieval for Open-Domain Question Answering.* https://arxiv.org/abs/2004.04906
3. Gao et al., 2023. *Retrieval-Augmented Generation for Large Language Models: A Survey.* https://arxiv.org/abs/2312.10997
4. Anthropic, 2024. *Introducing Contextual Retrieval.* https://www.anthropic.com/news/contextual-retrieval
5. Es et al., 2023. *RAGAS: Automated Evaluation of Retrieval Augmented Generation.* https://arxiv.org/abs/2309.15217

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
