---
title: Observability & Tracing
title_ar: المراقبة والتتبّع
order: 3
level: intermediate
summary: تسجيل كل استدعاء نموذج واستدعاء أداة وقرار يتخذه الوكيل، لتصحيح الإخفاقات وقياس الجودة وضبط الكلفة.
---

# المراقبة والتتبّع (Observability & Tracing)

🌐 [English](../../en/08-production/observability.md) · **العربية**

> **باختصار** — لا تستطيع إصلاح ما لا تراه. مراقبة الوكلاء تعني التقاط **تتبّع (Trace)** لكل تشغيل — كل موجّه، ورد، واستدعاء أداة، ونتيجة، وعدد وحدات، وزمن، وخطأ — بصيغة مهيكلة قابلة للبحث. والتتبّعات هي المادة الخام لتصحيح الأخطاء و[التقييمات](../06-evaluation/agent-evaluation.md) وضبط الكلفة.

## الفكرة

المراقبة التقليدية تسأل «هل الخدمة تعمل وسريعة؟». أما في الوكلاء فالسؤال الأصعب: «**هل فعل الصواب، ولماذا لا؟**». قد يكون سبب إخفاق مهمة استرجاعًا سيئًا في الخطوة 3، أو خطأ أداة مربكًا في الخطوة 7، أو تعليمة أُسيء فهمها في الخطوة 1. وحده التتبّع خطوةً بخطوة يكشف أيها.

## كيف يعمل

التتبّع شجرة من **الامتدادات (Spans)** (مستعارة من التتبّع الموزّع):

```text
Trace: "Refund order #1042"                         12.4s  $0.031
├─ span: llm.call (plan)                    1.2s   2,310 in / 180 out tokens
├─ span: tool.get_order(id=1042)            0.3s   ✓
├─ span: llm.call (decide)                  1.8s
├─ span: tool.issue_refund(amount=49.00)    0.6s   ✗ error: "amount exceeds paid"
├─ span: llm.call (recover)                 1.5s
├─ span: tool.issue_refund(amount=39.00)    0.5s   ✓
└─ span: llm.call (final answer)            0.9s
```

ماذا تلتقط:

- **مُدخَلات ومخرجات** كل استدعاء نموذج وأداة (مع حجب البيانات الحساسة).
- **بيانات وصفية** — النموذج، المعاملات، إصدار الموجّه، معرّفات المستخدم/الجلسة.
- **مقاييس** — الوحدات، الكلفة، زمن الاستجابة (بما فيه زمن أول وحدة)، الأخطاء، إعادة المحاولات، الخطوات.
- **ملاحظات** — تقييمات المستخدمين، إشارات النجاح اللاحقة، درجات التقييم المرفقة بالتتبّعات.

المعايير والأدوات: **OpenTelemetry** بمصطلحاته الدلالية للذكاء الاصطناعي التوليدي يوفّر سمات امتداد محايدة تجاه المزوّدين؛ ومنصات خاصة بالنماذج اللغوية (مثل Langfuse وLangSmith وArize Phoenix وBraintrust وWeights & Biases Weave وHelicone) تضيف فوقها عارضات تتبّع ومجموعات بيانات وتشغيلات تقييم.

كيف تستخدم الفرق التتبّعات:

1. **تصحيح** الإخفاقات المنفردة.
2. **تحليل الأخطاء** — أخذ عيّنة من التتبّعات، ووسم أسباب الإخفاق، وترتيب الإصلاحات بالأولوية.
3. **بناء مجموعات التقييم** من إخفاقات حقيقية.
4. **الرصد** بلوحات للكلفة وزمن الاستجابة ومعدلات الخطأ وانجراف الجودة بعد كل نشر.

## مزالق

- **الخصوصية** — التتبّعات تحتوي بيانات المستخدمين؛ احجبها وقيّد الوصول وضع حدودًا للاحتفاظ.
- **التسجيل دون نظر** — التتبّعات مفيدة فقط إن راجعها أحد بانتظام.
- **سياق ناقص** — سجّل الموجّه الفعلي المُرسَل (بعد ملء القالب)، لا القالب وحده.
- **فجوات الأنظمة متعددة الوكلاء** — مرّر معرّفات التتبّع إلى الوكلاء الفرعيين والاستدعاءات البعيدة ليبقى التشغيل شجرة واحدة.

## مفاهيم مرتبطة

- [تقييم الوكلاء عمليًا](../06-evaluation/agent-evaluation.md) · [تحسين الكلفة وزمن الاستجابة](cost-and-latency-optimization.md) · [حلقة الوكيل](../03-agents/agent-loop.md)

## المراجع

1. OpenTelemetry. *Semantic conventions for generative AI systems.* https://opentelemetry.io/docs/specs/semconv/gen-ai/
2. Langfuse documentation. *LLM observability and tracing.* https://langfuse.com/docs
3. Arize Phoenix (تتبّع وتقييم مفتوح المصدر). https://github.com/Arize-ai/phoenix
4. Hamel Husain, 2024. *Your AI Product Needs Evals.* https://hamel.dev/blog/posts/evals/
5. Sigelman et al., 2010. *Dapper, a Large-Scale Distributed Systems Tracing Infrastructure* (Google). https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
