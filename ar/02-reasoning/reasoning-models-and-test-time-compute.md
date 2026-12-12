---
title: Reasoning Models & Test-Time Compute
title_ar: نماذج الاستدلال والحوسبة وقت الاختبار
order: 7
level: intermediate
summary: نماذج مدرَّبة بالتعلّم المعزَّز على التفكير مطوّلًا قبل الإجابة — مقايضة حوسبة أكثر لكل سؤال بإجابات أفضل.
---

# نماذج الاستدلال والحوسبة وقت الاختبار (Reasoning Models & Test-Time Compute)

🌐 [English](../../en/02-reasoning/reasoning-models-and-test-time-compute.md) · **العربية**

> **باختصار** — نماذج الاستدلال (سلسلة o من OpenAI، وDeepSeek-R1، وClaude وGemini مع التفكير الممتد، وغيرها) تولّد سلسلة أفكار داخلية طويلة قبل الإجابة النهائية. تُدرَّب بـ**التعلّم المعزَّز على مهام قابلة للتحقق**، وتستمر دقتها في الارتفاع كلما سُمح لها بـ«وحدات تفكير» أكثر — محور توسّع جديد يُسمّى **الحوسبة وقت الاختبار**.

## الفكرة

لسنوات، كان الطريق إلى نموذج أذكى هو تدريب مسبق أكبر. أضافت نماذج الاستدلال رافعة ثانية: **دع النموذج يفكّر أطول وقت الاستخدام**. وفي رياضيات المسابقات والبرمجة والأسئلة العلمية أحدث ذلك قفزات كبيرة في الدقة.

الفكرة اللافتة في DeepSeek-R1 أن سلوكيات مثل التحقق الذاتي وتجربة مناهج بديلة و«مهلًا، لأراجع» **تنشأ وحدها** حين يُكافأ النموذج فقط على إصابة إجابات قابلة للتحقق.

## كيف يعمل

**التدريب**

1. ابدأ من نموذج أساسي قوي أو مضبوط على التعليمات.
2. أعطه مسائل إجاباتها قابلة للفحص آليًا (رياضيات بنتائج معروفة، شيفرة باختبارات وحدة).
3. كافئ الإجابات النهائية الصحيحة (وأحيانًا الصيغة الصحيحة)؛ وحسّن بالتعلّم المعزَّز (مثل PPO أو GRPO).
4. مع التدريب، تطول سلاسل الأفكار وتزداد تصحيحًا لذاتها.

أفكار سابقة مهّدت لذلك: **STaR** (التدريب على مبرّرات النموذج الناجحة نفسها) و**نماذج مكافأة العمليات** التي تقيّم كل خطوة لا الإجابة النهائية فقط.

**استخدام الحوسبة وقت الاختبار**

| الاستراتيجية | الطريقة |
|---|---|
| **تفكير أطول** | رفع ميزانية التفكير / إعداد جهد الاستدلال. |
| **أخذ عيّنات متوازية** | توليد إجابات كثيرة ثم التصويت ([الاتساق الذاتي](self-consistency.md)) أو الاختيار بمُتحقِّق (الأفضل من N). |
| **البحث** | استكشاف على طريقة [شجرة الأفكار](tree-of-thoughts.md) بتوجيه نموذج مكافأة. |

## مزالق

- **أبطأ وأغلى** — وحدات التفكير تُحتسب وتزيد زمن الاستجابة. استخدم أقل جهد يحلّ المهمة.
- **الإفراط في التفكير** — الأسئلة البسيطة قد تسوء أو تهدر وحدات.
- **استدلال مخفي أو ملخّص** — بعض المزوّدين لا يعرضون سلسلة الأفكار الخام، والاستدلال الظاهر قد لا يعكس بأمانة كيف وصل النموذج إلى الإجابة.
- **المكاسب متفاوتة** — أكبرها في المجالات القابلة للتحقق (رياضيات، برمجة) وأصغرها في الكتابة المفتوحة.

## مفاهيم مرتبطة

- [سلسلة الأفكار](chain-of-thought.md) · [RLHF وتحسين التفضيلات](../01-foundations/rlhf-and-preference-optimization.md) · [التدريب المسبق وقوانين التوسّع](../01-foundations/pretraining-and-scaling-laws.md)

## المراجع

1. OpenAI, 2024. *Learning to Reason with LLMs.* https://openai.com/index/learning-to-reason-with-llms/
2. DeepSeek-AI, 2025. *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning.* https://arxiv.org/abs/2501.12948
3. Snell et al., 2024. *Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters.* https://arxiv.org/abs/2408.03314
4. Lightman et al., 2023. *Let's Verify Step by Step* (process reward models). https://arxiv.org/abs/2305.20050
5. Zelikman et al., 2022. *STaR: Bootstrapping Reasoning With Reasoning.* https://arxiv.org/abs/2203.14465
6. Shao et al., 2024. *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models* (GRPO). https://arxiv.org/abs/2402.03300

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
