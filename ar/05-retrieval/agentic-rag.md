---
title: Agentic RAG
title_ar: الاسترجاع الوكيلي
order: 6
level: intermediate
summary: استرجاع يقوده وكيل يقرّر متى يبحث، وعمّ يبحث، وهل النتائج كافية، ومتى يتوقف.
---

# الاسترجاع الوكيلي (Agentic RAG)

🌐 [English](../../en/05-retrieval/agentic-rag.md) · **العربية**

> **باختصار** — [RAG](retrieval-augmented-generation.md) الكلاسيكي يسترجع مرة ثم يجيب. أما الاسترجاع الوكيلي فيضع البحث داخل [حلقة وكيل](../03-agents/agent-loop.md): البحث **أداة**، والنموذج يقرّر هل يبحث، ويعيد صياغة الاستعلامات، ويحكم على النتائج، ويبحث ثانية، ثم يجيب. وهكذا تعمل أنظمة «البحث المعمّق».

## الفكرة

الاسترجاع بطلقة واحدة يفشل حين يكون الاستعلام الأول ضعيفًا، أو تحتاج الإجابة عدة قفزات («من الرئيس التنفيذي للشركة التي استحوذت على X؟»)، أو لا تكون المعرفة في الفهرس أصلًا. الباحث البشري يكرّر المحاولة؛ والاسترجاع الوكيلي يتيح للنموذج فعل الشيء نفسه.

## كيف يعمل

```mermaid
flowchart LR
    Q[السؤال] --> D{هل أحتاج البحث؟}
    D -- لا --> A[الإجابة]
    D -- نعم --> S[أداة البحث: استعلام]
    S --> J{النتائج ذات صلة وكافية؟}
    J -- لا: حسّن / مصدر آخر --> S
    J -- نعم --> A
```

مناهج بارزة:

| الطريقة | الفكرة |
|---|---|
| **Self-RAG** | يُدرَّب النموذج على إصدار وحدات خاصة تقرّر *هل* يسترجع، وتنتقد هل المقاطع ذات صلة وهل إجابته مدعومة. |
| **RAG التصحيحي (CRAG)** | مقيّم خفيف يحكم على المستندات المسترجعة؛ فإن كانت ضعيفة يلجأ النظام إلى البحث في الويب أو يعيد صياغة الاستعلام. |
| **RAG التكيّفي** | التوجيه بحسب تعقيد السؤال: بلا استرجاع، أو خطوة واحدة، أو خطوات متعددة. |
| **IRCoT / الاسترجاع التكراري** | التناوب بين خطوات [سلسلة الأفكار](../02-reasoning/chain-of-thought.md) والاسترجاع، بحيث توجّه كل خطوة استدلال البحث التالي. |
| **وكلاء البحث المعمّق** | [منسِّق](../04-multi-agent/orchestrator-subagents.md) يخطط، ويجري بحوثًا كثيرة (غالبًا عبر وكلاء فرعيين متوازين) في الويب والمصادر الداخلية، ويكتب تقريرًا موثّقًا. |

أدوات قد يملكها نظام استرجاع وكيلي: بحث متجهي، بحث بالكلمات، بحث في الويب، SQL على بيانات مهيكلة، و«اقرأ المستند كاملًا».

## مزالق

- **زمن الاستجابة والكلفة** — بحوث واستدعاءات نموذج كثيرة لكل سؤال.
- **حلقات البحث** — يواصل الوكيل البحث دون أن يتقارب؛ ضع ميزانيات ومعايير توقف.
- **جودة المصادر** — يجب أن يرجّح الوكيل المصادر الموثوقة على الرديئة؛ أعطه توجيهًا.
- **الاستشهادات يجب التحقق منها** — تأكد أن كل ادعاء يقابله نص مسترجَع.

## مفاهيم مرتبطة

- [التوليد المعزَّز بالاسترجاع](retrieval-augmented-generation.md) · [ReAct](../03-agents/react.md) · [تحويل الاستعلام](query-transformation.md) · [المنسِّق والوكلاء الفرعيون](../04-multi-agent/orchestrator-subagents.md)

## المراجع

1. Asai et al., 2023. *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection.* https://arxiv.org/abs/2310.11511
2. Yan et al., 2024. *Corrective Retrieval Augmented Generation.* https://arxiv.org/abs/2401.15884
3. Jeong et al., 2024. *Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity.* https://arxiv.org/abs/2403.14403
4. Trivedi et al., 2022. *Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions* (IRCoT). https://arxiv.org/abs/2212.10509
5. Singh et al., 2025. *Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG.* https://arxiv.org/abs/2501.09136

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
