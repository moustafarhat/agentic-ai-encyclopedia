---
title: GraphRAG & Knowledge Graphs
title_ar: الاسترجاع بالرسوم المعرفية (GraphRAG)
order: 7
level: advanced
summary: استخراج الكيانات والعلاقات إلى رسم معرفي ليستطيع النظام الإجابة عن أسئلة تمتد عبر مستندات كثيرة.
---

# الاسترجاع بالرسوم المعرفية (GraphRAG & Knowledge Graphs)

🌐 [English](../../en/05-retrieval/graph-rag.md) · **العربية**

> **باختصار** — [RAG](retrieval-augmented-generation.md) المعياري يجد مقاطع تشبه السؤال، ويفشل في أسئلة مثل *«ما المواضيع الرئيسة عبر هذه التقارير الخمسة آلاف؟»* أو *«ما صلة المورّد X بالحادثة Y؟»*. يستخدم GraphRAG نموذجًا لغويًا لبناء **رسم معرفي** من الكيانات والعلاقات، ثم يسترجع عبر هذه البنية.

## الفكرة

بعض الإجابات ليست في أي مقطع منفرد، بل في **الروابط**: شخص ← يعمل في ← شركة ← استحوذت على ← شركة ناشئة. الرسم يجعل هذه الروابط صريحة وقابلة للتتبّع. كما يتيح الأسئلة **الشاملة** عبر تلخيص عناقيد كاملة (مجتمعات) من الرسم.

## كيف يعمل

خط معالجة GraphRAG من Microsoft:

```mermaid
flowchart LR
    D[المستندات] --> X[النموذج يستخرج الكيانات والعلاقات]
    X --> G[(رسم معرفي)]
    G --> C[اكتشاف المجتمعات، مثل Leiden]
    C --> S[النموذج يكتب ملخصات المجتمعات]
    Q[السؤال] --> L{محلي أم شامل؟}
    L -->|محلي| N[جوار الكيان + المقاطع المرتبطة]
    L -->|شامل| M[تجميع وتلخيص فوق ملخصات المجتمعات]
    N --> A[الإجابة]
    M --> A
```

- **البحث المحلي** — إيجاد الكيانات المذكورة في السؤال، والتجول في جوارها داخل الرسم، وجمع الحقائق المتصلة والنص المصدر.
- **البحث الشامل** — الإجابة عن أسئلة «استخلاص المعنى» بدمج ملخصات مكتوبة مسبقًا لمجتمعات الرسم.

أفكار قريبة: **RAPTOR** يبني شجرة من الملخصات التكرارية بدل رسم؛ و**LightRAG** ومشروعات مشابهة تسعى إلى بناء رسوم أرخص؛ و**الإجابة عن الأسئلة عبر الرسوم المعرفية** الكلاسيكية تستعلم رسومًا منسّقة (Wikidata، أنطولوجيات المؤسسات) بـSPARQL أو Cypher يولّدها النموذج.

## مزالق

- **فهرسة مكلفة** — نموذج يقرأ كل مقطع لاستخراج الكيانات؛ والكلفة تتناسب مع حجم المجموعة.
- **أخطاء الاستخراج** — كيانات مكررة («IBM» و«International Business Machines»)، وعلاقات مفقودة أو مختلَقة.
- **مبالغة في الاستعلامات البسيطة** — RAG الهجين العادي أفضل لـ«ماذا يقول البند 4.2؟». استخدم GraphRAG للأسئلة متعددة القفزات والشاملة.
- **إبقاء الرسم محدّثًا** مع تغيّر المستندات.

## مفاهيم مرتبطة

- [التوليد المعزَّز بالاسترجاع](retrieval-augmented-generation.md) · [الاسترجاع الوكيلي](agentic-rag.md) · [التقطيع](chunking.md)

## المراجع

1. Edge et al., 2024. *From Local to Global: A Graph RAG Approach to Query-Focused Summarization.* https://arxiv.org/abs/2404.16130
2. Microsoft GraphRAG project. https://github.com/microsoft/graphrag
3. Pan et al., 2023. *Unifying Large Language Models and Knowledge Graphs: A Roadmap.* https://arxiv.org/abs/2306.08302
4. Sarthi et al., 2024. *RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval.* https://arxiv.org/abs/2401.18059
5. Guo et al., 2024. *LightRAG: Simple and Fast Retrieval-Augmented Generation.* https://arxiv.org/abs/2410.05779

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
