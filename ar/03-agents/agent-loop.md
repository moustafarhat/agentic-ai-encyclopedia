---
title: The Agent Loop
title_ar: حلقة الوكيل
order: 2
level: beginner
summary: الدورة البسيطة في قلب كل وكيل — فكّر، نفّذ بأداة، راقب النتيجة، كرّر حتى تنتهي.
---

# حلقة الوكيل (The Agent Loop)

🌐 [English](../../en/03-agents/agent-loop.md) · **العربية**

> **باختصار** — كل أُطر الوكلاء تقريبًا تنويعات على حلقة واحدة: أرسل السياق إلى النموذج ← إن طلب أداةً فشغّلها وألحِق النتيجة ← كرّر. وتوقّف حين يُعطي النموذج إجابة نهائية أو يُبلَغ حدّ ما.

## الفكرة

«ذكاء» الوكيل يسكن في النموذج؛ والحلقة مجرد سباكة. وهذا خبر سار: يمكنك بناء وكيل يعمل في بضع عشرات من الأسطر، ومعظم تعقيد الإنتاج يأتي مما يحيط بالحلقة — الأدوات وإدارة السياق والحواجز الوقائية والتقييم.

## كيف يعمل

```python
messages = [system_prompt, user_goal]

for step in range(MAX_STEPS):
    reply = llm(messages, tools=TOOLS)          # فكّر
    messages.append(reply)

    if not reply.tool_calls:                    # النموذج انتهى
        return reply.text

    for call in reply.tool_calls:               # نفّذ
        result = run_tool(call.name, call.args)  # (معزول، بعد فحص الصلاحيات)
        messages.append(tool_result(call.id, result))  # راقب

raise StepLimitExceeded
```

```mermaid
flowchart LR
    C[السياق] --> M[النموذج]
    M -->|استدعاء أداة| T[تشغيل الأداة]
    T -->|إلحاق النتيجة| C
    M -->|إجابة نهائية| D[انتهى]
```

مكوّنات أساسية حول الحلقة:

- **شروط التوقف** — إجابة نهائية، حدّ أقصى للخطوات، حدّ للوحدات/الكلفة، مهلة زمنية، أو إيقاف بشري.
- **معالجة الأخطاء** — أعِد أخطاء الأدوات *إلى النموذج* كملاحظات ليتعافى منها، بدل الانهيار.
- **إدارة السياق** — قلّم التاريخ أو لخّصه مع نموّه؛ انظر [هندسة السياق](../02-reasoning/context-engineering.md).
- **الصلاحيات** — افحص الإجراءات الخطرة قبل تنفيذها؛ انظر [الإنسان ضمن الحلقة](human-in-the-loop.md).
- **التتبّع** — سجّل كل خطوة لتصحيح الأخطاء؛ انظر [المراقبة والتتبّع](../08-production/observability.md).

## مزالق

- **الحلقات اللانهائية** — يعيد النموذج المحاولة نفسها الفاشلة. اكتشف التكرار وضع حدًّا للخطوات.
- **الإخفاقات الصامتة** — أداة تُعيد نصًا فارغًا بدل خطأ تترك النموذج يخمّن.
- **«انتهيت» قبل الأوان** — يعلن النموذج النجاح دون تحقق. اطلب منه التحقق (شغّل الاختبارات، أعد قراءة الملف).
- **كلفة منفلتة** — افرض ميزانية دائمًا.

## مفاهيم مرتبطة

- [الوكيل الذكي](ai-agent.md) · [ReAct](react.md) · [استخدام الأدوات](tool-use.md) · [وكلاء البرمجة](code-agents.md)

## المراجع

1. Anthropic, 2024. *Building effective agents.* https://www.anthropic.com/engineering/building-effective-agents
2. Yao et al., 2022. *ReAct: Synergizing Reasoning and Acting in Language Models.* https://arxiv.org/abs/2210.03629
3. OpenAI. *A practical guide to building agents.* https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
4. Anthropic. *Claude Agent SDK overview.* https://docs.anthropic.com/en/docs/claude-code/sdk/sdk-overview

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
