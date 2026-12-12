---
title: Tool Use & Function Calling
title_ar: استخدام الأدوات واستدعاء الدوال
order: 3
level: beginner
summary: تمكين النموذج من استدعاء الدوال والواجهات البرمجية بإصدار طلبات مهيكلة تنفّذها شيفرتك.
---

# استخدام الأدوات واستدعاء الدوال (Tool Use & Function Calling)

🌐 [English](../../en/03-agents/tool-use.md) · **العربية**

> **باختصار** — تصف الأدوات للنموذج (الاسم، الغرض، مخطط المُدخَلات). وعند الحاجة يردّ النموذج بـ**استدعاء أداة مهيكل** بدل النص؛ *وشيفرتك* هي التي تنفّذه وتُعيد النتيجة. هكذا تبحث النماذج في الويب، وتستعلم قواعد البيانات، وتشغّل الشيفرة، وتتخذ الإجراءات.

## الفكرة

لا يستطيع النموذج وحده التصفح أو الحساب الدقيق أو لمس أنظمتك. الأدوات تمنحه يدين. والنموذج لا ينفّذ شيئًا بنفسه أبدًا — هو *يطلب* فقط. وهذا الفصل هو ما يجعل استخدام الأدوات قابلًا للتحكم والتدقيق.

## كيف يعمل

```mermaid
sequenceDiagram
    participant App as التطبيق
    participant LLM as النموذج
    participant Tool as get_weather()
    App->>LLM: سؤال المستخدم + تعريفات الأدوات
    LLM-->>App: tool_call: get_weather({"city": "Amman"})
    App->>Tool: تشغيلها
    Tool-->>App: {"temp_c": 21, "sky": "clear"}
    App->>LLM: tool_result
    LLM-->>App: "الحرارة 21° والسماء صافية في عمّان."
```

تعريف أداة (JSON Schema):

```json
{
  "name": "get_weather",
  "description": "Get current weather for a city. Use when the user asks about weather now.",
  "input_schema": {
    "type": "object",
    "properties": { "city": { "type": "string", "description": "City name, e.g. 'Cairo'" } },
    "required": ["city"]
  }
}
```

النماذج مدرَّبة (أو كانت تُلقَّن سابقًا، كما في Toolformer) على تقرير *متى* تفيد الأداة وعلى ملء معاملات تطابق المخطط. وتدعم واجهات كثيرة **استدعاءات متوازية** وفرض أداة بعينها. ويوحّد [بروتوكول سياق النموذج](../04-multi-agent/model-context-protocol.md) طريقة اكتشاف الأدوات وتقديمها.

**تصميم أدوات جيدة** («واجهة الوكيل والحاسوب»):

- **اكتب الأوصاف لزميل جديد** — ماذا تفعل، متى تُستخدم، ماذا تُعيد، مع أمثلة.
- **أدوات قليلة عالية المستوى** أفضل من أدوات صغيرة كثيرة (مثلًا `schedule_meeting` بدل `list_users` + `find_slots` + `create_event`).
- **أسماء ومجالات واضحة** كي لا تتداخل الأدوات.
- **أخطاء مفيدة** — «يجب أن يكون التاريخ YYYY-MM-DD، وصلني 03/04» تتيح للنموذج إصلاح نفسه.
- **مخرجات موجزة ذات معنى** — أسماء بدل معرّفات UUID مبهمة؛ وتقسيم النتائج الكبيرة إلى صفحات.

## مزالق

- **معاملات مُهلوَسة** — تحقّق من كل مُدخَل؛ ولا تثق أبدًا بمعاملات النموذج لأغراض التفويض.
- **أدوات خطرة** — الحذف والدفع والإرسال بالبريد: اطلب تأكيدًا ([الإنسان ضمن الحلقة](human-in-the-loop.md)).
- **نتائج الأدوات مُدخَل غير موثوق** — قد تحتوي صفحة ويب على تعليمات؛ انظر [حقن الأوامر](../07-safety/prompt-injection.md).
- **كثرة الأدوات** تزحم السياق وتربك الاختيار؛ حمّلها عند الحاجة.

## مفاهيم مرتبطة

- [حلقة الوكيل](agent-loop.md) · [المخرجات المهيكلة](../02-reasoning/structured-outputs.md) · [بروتوكول سياق النموذج](../04-multi-agent/model-context-protocol.md) · [وكلاء البرمجة](code-agents.md)

## المراجع

1. Schick et al., 2023. *Toolformer: Language Models Can Teach Themselves to Use Tools.* https://arxiv.org/abs/2302.04761
2. Patil et al., 2023. *Gorilla: Large Language Model Connected with Massive APIs.* https://arxiv.org/abs/2305.15334
3. Qin et al., 2023. *ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs.* https://arxiv.org/abs/2307.16789
4. Anthropic. *Tool use with Claude.* https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview
5. OpenAI. *Function calling.* https://platform.openai.com/docs/guides/function-calling
6. Anthropic, 2025. *Writing effective tools for agents — with agents.* https://www.anthropic.com/engineering/writing-tools-for-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
