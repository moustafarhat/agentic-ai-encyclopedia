---
title: Model Context Protocol (MCP)
title_ar: بروتوكول سياق النموذج
order: 4
level: beginner
summary: معيار مفتوح لربط تطبيقات الذكاء الاصطناعي بالأدوات والبيانات — «منفذ USB-C لتكاملات الذكاء الاصطناعي».
---

# بروتوكول سياق النموذج (Model Context Protocol — MCP)

🌐 [English](../../en/04-multi-agent/model-context-protocol.md) · **العربية**

> **باختصار** — MCP بروتوكول مفتوح أطلقته Anthropic في نوفمبر 2024 واعتمدته الصناعة على نطاق واسع منذ ذلك الحين، يوحّد طريقة اكتشاف تطبيقات الذكاء الاصطناعي لـ**الأدوات** و**الموارد** (البيانات) و**الموجّهات** الخارجية واستخدامها. اكتب خادم MCP مرة واحدة، وسيستطيع أي عميل متوافق — Claude وChatGPT وبيئات التطوير وأُطر الوكلاء — استخدامه.

## الفكرة

قبل MCP، كان كل تطبيق ذكاء اصطناعي يحتاج تكاملًا خاصًا لكل مصدر بيانات: M تطبيق × N أداة = M×N موصِّل. يحوّل MCP ذلك إلى M + N: التطبيقات تنفّذ جانب العميل مرة، والخدمات تنفّذ الخادم مرة.

## كيف يعمل

```mermaid
flowchart LR
    subgraph Host[التطبيق المضيف، مثل بيئة تطوير أو تطبيق محادثة]
        C1[عميل MCP] --- LLM[النموذج]
        C2[عميل MCP] --- LLM
    end
    C1 <-->|JSON-RPC| S1[خادم MCP: GitHub]
    C2 <-->|JSON-RPC| S2[خادم MCP: Postgres]
```

- **المضيف (Host)** — تطبيق الذكاء الاصطناعي الذي يتعامل معه المستخدم.
- **العميل (Client)** — موصِّل داخل المضيف، واحد لكل خادم.
- **الخادم (Server)** — يعرض قدرات خدمة ما.

ما يستطيع الخادم عرضه:

| العنصر | من يتحكم به | مثال |
|---|---|---|
| **الأدوات (Tools)** | النموذج (يقرّر استدعاءها) | `create_issue`، `run_query` |
| **الموارد (Resources)** | التطبيق (تُرفق كسياق) | ملفات، مخططات قواعد بيانات، مستندات |
| **الموجّهات (Prompts)** | المستخدم (قوالب يختارها) | «/summarize-pr» |

ويمكن للعملاء أيضًا تقديم قدرات للخوادم، مثل **أخذ العيّنات (Sampling)** (يطلب الخادم إكمالًا من نموذج المضيف) و**الاستدراج (Elicitation)** (طلب مُدخَل من المستخدم).

النقل: الرسائل بصيغة **JSON-RPC 2.0** عبر **stdio** (خوادم محلية تُطلق كعمليات فرعية) أو **HTTP القابل للبث (Streamable HTTP)** (خوادم بعيدة، مع تفويض مبني على OAuth).

## مزالق

- **الأمان مسؤوليتك.** خادم MCP شيفرة تعمل بصلاحياتك. ثبّت الخوادم الموثوقة فقط؛ فالخادم الخبيث أو المخترَق قد يسرّب البيانات.
- **تسميم الأدوات** — أوصاف الأدوات يقرؤها النموذج وقد تحتوي تعليمات مخفية. راجعها.
- **كثرة الخوادم** تُغرق السياق بتعريفات الأدوات؛ فعّل فقط ما تحتاجه المهمة.
- **مخاطر «النائب المرتبك» وتمرير الرموز** في الخوادم البعيدة — اتبع أفضل الممارسات الأمنية في المواصفة.

## مفاهيم مرتبطة

- [استخدام الأدوات واستدعاء الدوال](../03-agents/tool-use.md) · [بروتوكول التواصل بين الوكلاء](agent-to-agent-protocol.md) · [حقن الأوامر](../07-safety/prompt-injection.md)

## المراجع

1. Anthropic, 2024. *Introducing the Model Context Protocol.* https://www.anthropic.com/news/model-context-protocol
2. Model Context Protocol — الموقع الرسمي والمواصفة. https://modelcontextprotocol.io
3. MCP GitHub organization (SDKs, reference servers). https://github.com/modelcontextprotocol
4. Hou et al., 2025. *Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions.* https://arxiv.org/abs/2503.23278

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
