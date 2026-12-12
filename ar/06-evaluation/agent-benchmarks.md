---
title: Agent Benchmarks
title_ar: معايير تقييم الوكلاء
order: 2
level: intermediate
summary: معايير يجب فيها على النموذج أن يتصرّف عبر خطوات كثيرة في بيئات حقيقية — إصلاح المستودعات، والتصفح، واستخدام الحاسوب، وخدمة العملاء.
---

# معايير تقييم الوكلاء (Agent Benchmarks)

🌐 [English](../../en/06-evaluation/agent-benchmarks.md) · **العربية**

> **باختصار** — معايير الوكلاء تختبر قدرة النموذج على **إنجاز المهام** — لا مجرد الإجابة عن الأسئلة — باتخاذ إجراءات كثيرة في بيئة: مستودع شيفرة، أو موقع ويب، أو سطح مكتب، أو عميل محاكى. ويُتحقق من النجاح بالحالة النهائية (الاختبارات تنجح، الطلب سُجِّل صحيحًا)، لا بمطابقة النص.

## الفكرة

قد يتفوق النموذج في امتحانات الاختيار من متعدد ويفشل مع ذلك في حجز رحلة، لأن الوكلاء يجب أن يخططوا، ويستخدموا الأدوات صحيحًا، ويتعافوا من الأخطاء، ويبقوا على المسار عبر عشرات الخطوات. معايير الوكلاء تقيس هذه الحلقة كاملة.

## كيف يعمل

| المعيار | البيئة | المهمة | التحقق من النجاح |
|---|---|---|---|
| **SWE-bench** (+ Verified وMultimodal…) | مستودعات Python حقيقية على GitHub | حلّ مشكلة حقيقية | اختبارات وحدة مخفية تنجح |
| **Terminal-Bench** | طرفية Linux في حاوية | مهام إدارة أنظمة وبرمجة وبيانات | فحوص مبرمجة |
| **WebArena** | مواقع واقعية مستضافة ذاتيًا (متجر، منتدى، GitLab، خرائط) | مهام ويب متعددة الخطوات | فحوص وظيفية للحالة |
| **OSWorld** | أسطح مكتب Ubuntu/Windows/macOS كاملة | مهام حاسوب حقيقية عبر التطبيقات | سكربتات قائمة على التنفيذ |
| **GAIA** | الويب + أدوات | أسئلة تتطلب تصفحًا وملفات واستدلالًا | إجابة نهائية مطابقة |
| **τ-bench** (tau-bench) | مستخدم محاكى + واجهات مجال (طيران، تجزئة) + سياسات | محادثات خدمة عملاء | حالة قاعدة البيانات النهائية؛ و`pass^k` يقيس الاتساق عبر k تشغيلات |
| **AgentBench** | 8 بيئات (نظام تشغيل، قواعد بيانات، ألعاب، ويب…) | مختلطة | لكل بيئة |
| **آفاق METR الزمنية** | مهام برمجيات وبحث | مهام بأطوال زمنية بشرية متفاوتة | طول المهام التي ينجزها الوكلاء بنسبة 50% |

ما تعلّمناه منها:

- **SWE-bench Verified** مجموعة فرعية تحقّق منها بشر (500 مهمة) أُنشئت لإزالة المشكلات الملتبسة أو غير القابلة للحل.
- **مقياس `pass^k` في τ-bench** يلتقط الموثوقية: وكيل ينجح 60% من المرات قد ينجح في *كل* المحاولات الثماني بنسبة أقل بكثير.
- **METR** وجدت أن طول المهام التي تستطيع الوكلاء الرائدة إنجازها يتضاعف تقريبًا كل 7 أشهر — مقياس اتجاه لافت.

## مزالق

- **الهيكل المحيط يهمّ بقدر النموذج** — النموذج نفسه يسجّل نتائج مختلفة جدًا بأدوات وموجّهات مختلفة. قارن الأنظمة لا النماذج فقط.
- **تلوّث** المستودعات والمشكلات العامة.
- **الكلفة والوقت نادرًا ما يُذكران** — مكسب 2% بكلفة 10 أضعاف قد لا يستحق.
- **المعيار ≠ سير عملك** — ابنِ تقييمات خاصة بمهامك من سجلاتك ([تقييم الوكلاء عمليًا](agent-evaluation.md)).

## مفاهيم مرتبطة

- [المعايير القياسية](benchmarks.md) · [تقييم الوكلاء عمليًا](agent-evaluation.md) · [وكلاء البرمجة](../03-agents/code-agents.md) · [استخدام الحاسوب والمتصفّح](../03-agents/computer-use.md)

## المراجع

1. Jimenez et al., 2023. *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* https://arxiv.org/abs/2310.06770
2. OpenAI, 2024. *Introducing SWE-bench Verified.* https://openai.com/index/introducing-swe-bench-verified/
3. Zhou et al., 2023. *WebArena: A Realistic Web Environment for Building Autonomous Agents.* https://arxiv.org/abs/2307.13854
4. Xie et al., 2024. *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments.* https://arxiv.org/abs/2404.07972
5. Mialon et al., 2023. *GAIA: a benchmark for General AI Assistants.* https://arxiv.org/abs/2311.12983
6. Yao et al., 2024. *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains.* https://arxiv.org/abs/2406.12045
7. Liu et al., 2023. *AgentBench: Evaluating LLMs as Agents.* https://arxiv.org/abs/2308.03688
8. Kwa et al. (METR), 2025. *Measuring AI Ability to Complete Long Tasks.* https://arxiv.org/abs/2503.14499

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
