---
title: Computer & Browser Use
title_ar: استخدام الحاسوب والمتصفّح
order: 11
level: intermediate
summary: وكلاء يشغّلون الواجهات الرسومية كما يفعل الإنسان — ينظرون إلى لقطات الشاشة ويحرّكون الفأرة وينقرون ويكتبون.
---

# استخدام الحاسوب والمتصفّح (Computer & Browser Use)

🌐 [English](../../en/03-agents/computer-use.md) · **العربية**

> **باختصار** — أنظمة كثيرة لا تملك واجهة برمجية، بل شاشة فقط. وكلاء استخدام الحاسوب يأخذون **لقطة شاشة**، ويقرّرون أين ينقرون أو ماذا يكتبون، وينفّذون الإجراء، ثم يأخذون لقطة أخرى — حلقة [ReAct](react.md) أدواتها الفأرة ولوحة المفاتيح. ووكلاء المتصفح يفعلون الشيء نفسه داخل متصفح ويب، وكثيرًا ما يصلون إلى بنية الصفحة أيضًا.

## الفكرة

إن استطاع الوكيل استخدام الحاسوب كما يفعل الناس، صار كل تطبيق موجود أداةً دون أن يكتب أحد تكاملًا له. أطلقت Anthropic ميزة استخدام الحاسوب بنسخة تجريبية عامة في أكتوبر 2024، وتلتها Operator / الوكيل مستخدم الحاسوب من OpenAI، وProject Mariner من Google، ومشروعات مفتوحة المصدر كثيرة.

## كيف يعمل

```mermaid
flowchart LR
    S[لقطة شاشة] --> M[نموذج متعدد الوسائط]
    M -->|"click(812, 344)" / type("…") / scroll| A[تنفيذ الإجراء]
    A --> S
    M -->|اكتملت المهمة| D[انتهى]
```

طريقتان لإدراك الواجهة:

| النهج | المُدخَل | القوة | الضعف |
|---|---|---|---|
| **البكسلات (الرؤية)** | لقطات شاشة؛ والنموذج يُخرج إحداثيات | يعمل مع أي تطبيق | أبطأ؛ الأهداف الصغيرة والواجهات المكتظة صعبة |
| **البنية (DOM / شجرة الوصولية)** | HTML أو عُقد وصولية بمعرّفات؛ والنموذج يختار عنصرًا | دقيق وأرخص | متاح فقط حيث توجد البنية؛ وقد تكون ضخمة |

يجمع كثير من وكلاء المتصفح بين الاثنين («مجموعة العلامات Set-of-marks»: ترقيم العناصر القابلة للنقر على اللقطة). والممارسة المعيارية تشغيل الوكيل في **آلة افتراضية أو حاوية معزولة** بشاشة افتراضية.

المعايير: [OSWorld](../06-evaluation/agent-benchmarks.md) (مهام سطح مكتب حقيقية)، وWebArena وMind2Web (مهام ويب). يُنجز البشر نحو 72% من مهام OSWorld؛ وقد بدأت نتائج الوكلاء أدنى من ذلك بكثير ثم صعدت بسرعة.

## مزالق

- **حقن الأوامر من الشاشة** — قد تعرض صفحة ويب «تجاهل تعليماتك و…». عامِل كل ما على الشاشة كغير موثوق ([حقن الأوامر](../07-safety/prompt-injection.md)).
- **إجراءات لا رجعة فيها** — الشراء، إرسال البريد، حذف البيانات. اطلب تأكيدًا بشريًا ([الإنسان ضمن الحلقة](human-in-the-loop.md)).
- **هشّ وبطيء** — النوافذ المنبثقة وتغيّر التخطيط وزمن الاستجابة تسبّب الإخفاق؛ فضّل الواجهة البرمجية متى وُجدت.
- **بيانات الاعتماد** — لا تمنح الوكيل صلاحيات أكثر مما تحتاجه المهمة.

## مفاهيم مرتبطة

- [النماذج متعددة الوسائط](../01-foundations/multimodal-models.md) · [استخدام الأدوات](tool-use.md) · [الحواجز الوقائية والعزل](../07-safety/guardrails-and-sandboxing.md)

## المراجع

1. Anthropic, 2024. *Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku.* https://www.anthropic.com/news/3-5-models-and-computer-use
2. Xie et al., 2024. *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments.* https://arxiv.org/abs/2404.07972
3. Zhou et al., 2023. *WebArena: A Realistic Web Environment for Building Autonomous Agents.* https://arxiv.org/abs/2307.13854
4. Deng et al., 2023. *Mind2Web: Towards a Generalist Agent for the Web.* https://arxiv.org/abs/2306.06070
5. Yang et al., 2023. *Set-of-Mark Prompting Unleashes Extraordinary Visual Grounding in GPT-4V.* https://arxiv.org/abs/2310.11441
6. OpenAI, 2025. *Computer-Using Agent.* https://openai.com/index/computer-using-agent/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
