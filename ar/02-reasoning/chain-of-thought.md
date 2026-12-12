---
title: Chain-of-Thought (CoT)
title_ar: سلسلة الأفكار (التفكير خطوة بخطوة)
order: 3
level: beginner
summary: مطالبة النموذج بالاستدلال خطوة بخطوة قبل الإجابة، مما يحسّن الرياضيات والمنطق والمسائل متعددة الخطوات بوضوح.
---

# سلسلة الأفكار (Chain-of-Thought)

🌐 [English](../../en/02-reasoning/chain-of-thought.md) · **العربية**

> **باختصار** — بدل القفز إلى الإجابة مباشرة، يكتب النموذج خطوات استدلال وسيطة. ولأن كل وحدة مولَّدة تضيف حوسبة، فإن «التفكير بصوت عالٍ» يتيح له حلّ مسائل كان سيخطئ فيها.

## الفكرة

ينتج النموذج كل وحدة بمقدار ثابت من الحوسبة. والمسألة الصعبة متعددة الخطوات قد تحتاج حوسبة أكثر مما تسمح به وحدة واحدة. كتابة الخطوات الوسيطة تمنح النموذج **مسودة (Scratchpad)**: كل خطوة تصير سياقًا للخطوة التالية.

## كيف يعمل

**سلسلة أفكار بأمثلة قليلة** — أرِه أمثلة تتضمن إجاباتها الاستدلال:

```text
س: لدى رامي 5 كرات تنس. اشترى علبتين في كل منهما 3 كرات. كم كرة لديه؟
ج: بدأ بـ5. علبتان × 3 كرات = 6. 5 + 6 = 11. الإجابة 11.

س: كان في المقصف 23 تفاحة، استُخدمت 20، ثم اشتُريت 6. كم الآن؟
ج:
```

**سلسلة أفكار دون أمثلة** — أضف ببساطة *«لنفكّر خطوة بخطوة»*. هذه الجملة وحدها رفعت الدقة كثيرًا في مسائل الحساب والمنطق في الدراسة الأصلية.

**سلسلة أفكار مهيكلة** — اطلب من النموذج أن يستدل داخل وسم `<thinking>` ويضع الإجابة النهائية داخل `<answer>`، ليستخرج برنامجك الإجابة وحدها.

سلسلة الأفكار أساس لأساليب لاحقة كثيرة: [الاتساق الذاتي](self-consistency.md)، و[شجرة الأفكار](tree-of-thoughts.md)، و[ReAct](../03-agents/react.md)، و[نماذج الاستدلال](reasoning-models-and-test-time-compute.md) الحديثة المدرَّبة على إنتاج سلاسل أفكار طويلة.

## مزالق

- **الاستدلال غير الأمين** — الشرح المكتوب ليس بالضرورة السبب الحقيقي للإجابة. قد يصل النموذج إلى إجابة لسبب ويروي سببًا آخر.
- **يكلّف وحدات ووقتًا** — تخطَّه في الاستعلامات البسيطة والتصنيف.
- **النماذج الصغيرة تستفيد أقل** — كانت المكاسب أقوى في النماذج الكبيرة.
- **نماذج الاستدلال تفكّر أصلًا** — إضافة «فكّر خطوة بخطوة» لها غالبًا زائدة؛ أعطها الأهداف والقيود بدلًا من ذلك.

## مفاهيم مرتبطة

- [الاتساق الذاتي](self-consistency.md) · [شجرة الأفكار](tree-of-thoughts.md) · [نماذج الاستدلال](reasoning-models-and-test-time-compute.md) · [ReAct](../03-agents/react.md)

## المراجع

1. Wei et al., 2022. *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models.* https://arxiv.org/abs/2201.11903
2. Kojima et al., 2022. *Large Language Models are Zero-Shot Reasoners.* https://arxiv.org/abs/2205.11916
3. Nye et al., 2021. *Show Your Work: Scratchpads for Intermediate Computation with Language Models.* https://arxiv.org/abs/2112.00114
4. Turpin et al., 2023. *Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting.* https://arxiv.org/abs/2305.04388
5. Zhou et al., 2022. *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models.* https://arxiv.org/abs/2205.10625

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
