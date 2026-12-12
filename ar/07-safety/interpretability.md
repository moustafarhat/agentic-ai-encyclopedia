---
title: Interpretability
title_ar: قابلية التفسير
order: 6
level: advanced
summary: فتح الصندوق الأسود — إيجاد الخصائص والدوائر داخل الشبكة العصبية التي تفسّر ما تحسبه.
---

# قابلية التفسير (Interpretability)

🌐 [English](../../en/07-safety/interpretability.md) · **العربية**

> **باختصار** — أبحاث قابلية التفسير تحاول فهم *كيف* يُنتج النموذج مخرجاته بفحص بنيته الداخلية. و**قابلية التفسير الآلية (Mechanistic)** تعيد هندسة الشبكات إلى **خصائص (Features)** مفهومة للبشر (مفاهيم يمثّلها النموذج) و**دوائر (Circuits)** (كيف تتحد الخصائص لحساب الإجابة).

## الفكرة

نستطيع اختبار سلوك النموذج من الخارج، لكننا لا نستطيع اختبار كل مُدخَل. ولو استطعنا قراءة ما «يفكّر» فيه النموذج — هل يمثّل خداعًا، أو هوية مستخدم، أو خطة خطرة — لاستطعنا تدقيقه وتصحيحه وتوجيهه بموثوقية أكبر بكثير.

أسلوبان عامان:

- **سلوكي / لاحق** — أساليب الإسناد (أي وحدات المُدخَل كانت مهمة)، والسبر (تدريب مصنّف صغير لكشف مفهوم في التنشيطات)، والتفسيرات باللغة الطبيعية.
- **آلي** — إيجاد المتغيرات والخوارزميات الداخلية الفعلية.

## كيف يعمل

أفكار أساسية في قابلية التفسير الآلية:

| المفهوم | المعنى |
|---|---|
| **التراكب (Superposition)** | تمثّل النماذج مفاهيم أكثر من عدد عصبوناتها بحشرها في اتجاهات متداخلة، فيكون العصبون الواحد غالبًا «متعدد الدلالات» (يتنشّط لأشياء لا علاقة بينها). |
| **المُرمِّزات الذاتية المتناثرة (SAEs) / تعلّم القواميس** | تدريب طبقة عريضة متناثرة لتفكيك التنشيطات إلى **خصائص** كثيرة قابلة للتفسير — مثل خاصية لـ«جسر البوابة الذهبية»، أو «شيفرة فيها ثغرة أمنية»، أو «مديح متملّق». |
| **الدوائر** | مسارات من الخصائص والأوزان تنفّذ سلوكًا (مثل رؤوس الاستقراء التي تنسخ الأنماط؛ وكيف يستدل النموذج متعدد الخطوات). |
| **رسوم الإسناد / تتبّع الدوائر** | تتبّع أي الخصائص أثّرت في أيها لموجّه بعينه، وصولًا إلى المُخرَج. |
| **التوجيه (Steering)** | تضخيم خاصية أو اتجاه أو كبته لتغيير السلوك — دليل على أن الخاصية سببية لا مجرد مترابطة. |

استخرج عمل Anthropic عام 2024 ملايين الخصائص من نموذج إنتاجي (Claude 3 Sonnet)؛ وتثبيت خاصية «جسر البوابة الذهبية» جعل النموذج يربط كل شيء بالجسر بهوس — عرض حيّ لخصائص سببية.

## مزالق

- **خرائط الانتباه وخرائط البروز ليست تفسيرات** وحدها؛ قد تكون مضلِّلة.
- **تغطية ناقصة** — الأساليب الحالية تفسّر جزءًا فقط من حوسبة النموذج.
- **أوهام التفسير** — قد تبدو الخاصية نظيفة في أبرز أمثلتها وتتصرف بشكل مختلف في غيرها؛ تحقّق سببيًا.
- **سلسلة الأفكار ليست قابلية تفسير** — ما يكتبه النموذج قد لا يطابق حوسبته الداخلية.

## مفاهيم مرتبطة

- [مواءمة الذكاء الاصطناعي](alignment.md) · [المحوِّل والانتباه](../01-foundations/transformer-and-attention.md) · [التعلّم ضمن السياق](../02-reasoning/in-context-learning.md)

## المراجع

1. Elhage et al., 2022. *Toy Models of Superposition.* https://transformer-circuits.pub/2022/toy_model/index.html
2. Bricken et al., 2023. *Towards Monosemanticity: Decomposing Language Models With Dictionary Learning.* https://transformer-circuits.pub/2023/monosemantic-features
3. Templeton et al., 2024. *Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet.* https://transformer-circuits.pub/2024/scaling-monosemanticity/
4. Lindsey et al., 2025. *On the Biology of a Large Language Model.* https://transformer-circuits.pub/2025/attribution-graphs/biology.html
5. Olah et al., 2020. *Zoom In: An Introduction to Circuits.* https://distill.pub/2020/circuits/zoom-in/
6. Neel Nanda. *A Comprehensive Mechanistic Interpretability Explainer & Glossary.* https://www.neelnanda.io/mechanistic-interpretability/glossary

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
