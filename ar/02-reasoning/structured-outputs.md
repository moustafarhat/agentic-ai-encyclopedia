---
title: Structured Outputs
title_ar: المخرجات المهيكلة
order: 4
level: beginner
summary: جعل النموذج يُعيد JSON صالحًا (أو أي مخطط) في كل مرة، لتستهلك البرامج إجاباته بأمان.
---

# المخرجات المهيكلة (Structured Outputs)

🌐 [English](../../en/02-reasoning/structured-outputs.md) · **العربية**

> **باختصار** — البرامج تحتاج بيانات لا نثرًا. المخرجات المهيكلة تجعل النموذج يجيب بشكل ثابت — عادة JSON مطابق لمخطط. وأوثق طريقة هي **فكّ الترميز المقيَّد**، حيث لا يُسمح أبدًا بالوحدات التي تكسر المخطط.

## الفكرة

الوكلاء وخطوط المعالجة تربط النماذج بالشيفرة: وسم المصنِّف يدخل قاعدة بيانات، والفاتورة المستخرجة تدخل المحاسبة، و[استدعاء الأداة](../03-agents/tool-use.md) يصير استدعاء دالة. قوس ناقص واحد أو حقل مختلَق يكسر السلسلة. المخرجات المهيكلة تحوّل «قابل للتحليل غالبًا» إلى «قابل للتحليل دائمًا».

## كيف يعمل

من الأضعف ضمانًا إلى الأقوى:

| النهج | الطريقة | الضمان |
|---|---|---|
| **التلقين** | «أجب بـJSON فقط مثل `{"label": ...}`» + أمثلة | أفضل جهد |
| **وضع JSON** | خيار في الواجهة يفرض JSON صحيح الصياغة | JSON صالح بأي شكل |
| **فكّ ترميز مقيَّد بمخطط** | تقديم JSON Schema؛ وفي كل خطوة يحجب المفكِّك الوحدات التي تخالفه | صالح *ومطابق* للمخطط |
| **التحقق وإعادة المحاولة** | التحليل بـPydantic أو Zod؛ وعند الخطأ يُعاد الخطأ للنموذج ويُطلب منه ثانية | صالح في النهاية |

يعمل فكّ الترميز المقيَّد بتحويل المخطط (أو قواعد نحوية / تعبير نمطي) إلى آلة حالات. وأثناء [أخذ العيّنات](../01-foundations/sampling-and-temperature.md) لا يُسمح إلا بالوحدات التي تُبقي المُخرَج على مسار صالح.

```python
from pydantic import BaseModel

class Invoice(BaseModel):
    vendor: str
    total: float
    currency: str
    due_date: str  # ISO 8601

# مرّر مخطط Invoice إلى خيار المخرجات المهيكلة في الواجهة،
# ثم Invoice.model_validate_json(response_text)
```

واستدعاء الأدوات/الدوال هو الآلية نفسها: مخطط مُدخَلات الأداة يقيّد المعاملات.

## مزالق

- **الصالح ≠ الصحيح** — قد يكون JSON مثاليًا والقيم مُهلوَسة. تحقّق من قواعد العمل أيضًا.
- **فرض البنية مبكرًا قد يضرّ بالاستدلال** — دع النموذج يفكّر أولًا (أو ضع حقل `reasoning` قبل حقول الإجابة).
- **أبقِ المخططات بسيطة** — التداخل العميق والقوائم المغلقة الضخمة والحقول الاختيارية الكثيرة تخفض الجودة.
- **ترتيب الحقول مهم** — النماذج تولّد بالتسلسل، فضع الحقول المعتمدة على غيرها لاحقًا.

## مفاهيم مرتبطة

- [استخدام الأدوات واستدعاء الدوال](../03-agents/tool-use.md) · [هندسة التلقين](prompt-engineering.md) · [الحواجز الوقائية والعزل](../07-safety/guardrails-and-sandboxing.md)

## المراجع

1. Willard & Louf, 2023. *Efficient Guided Generation for Large Language Models* (Outlines). https://arxiv.org/abs/2307.09702
2. OpenAI, 2024. *Introducing Structured Outputs in the API.* https://openai.com/index/introducing-structured-outputs-in-the-api/
3. Tam et al., 2024. *Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models.* https://arxiv.org/abs/2408.02442
4. JSON Schema specification. https://json-schema.org

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
