---
title: Agent Frameworks
title_ar: أُطر بناء الوكلاء
order: 1
level: beginner
summary: خريطة لمكتبات بناء الوكلاء — ماذا تجرّد، وكيف تختلف، ومتى لا تحتاج أيًّا منها.
---

# أُطر بناء الوكلاء (Agent Frameworks)

🌐 [English](../../en/08-production/agent-frameworks.md) · **العربية**

> **باختصار** — أُطر الوكلاء تحزم [حلقة الوكيل](../03-agents/agent-loop.md) واستدعاء الأدوات والذاكرة وتنسيق الوكلاء المتعددين والتتبّع حتى لا تعيد بناءها. وتختلف أساسًا في **مقدار مسار التنفيذ الذي تحدده أنت** (رسوم بيانية وسير عمل مقابل حلقات مستقلة) وفي **مدى تشدّد آرائها**. ابدأ بسيطًا؛ واعتمد إطارًا حين تفهم ما يقدّمه لك.

## الفكرة

بناء وكيل من استدعاءات الواجهة الخام ممكن جدًا — الحلقة بضع عشرات من الأسطر. والأُطر تستحق مكانها حين تحتاج حالة متينة، أو توقفات لموافقة بشرية، أو تنسيقًا بين وكلاء متعددين، أو واجهات بث، أو تكاملات مع أدوات ونماذج كثيرة.

## كيف يعمل

المشهد (هذا المجال سريع التغير — راجع التوثيق الحالي لكل مشروع):

| الإطار | الأسلوب | يتميّز بـ |
|---|---|---|
| **LangGraph** (LangChain) | رسوم صريحة من عُقد وحواف بحالة مشتركة | تحكم دقيق، نقاط حفظ، الإنسان ضمن الحلقة، تنفيذ متين |
| **OpenAI Agents SDK** | وكلاء خفيفون بأدوات وتسليمات وحواجز | لبنات بسيطة، تتبّع مدمج |
| **Claude Agent SDK** (Anthropic) | الهيكل الذي يقف خلف Claude Code، متاحًا كمكتبة | نظام الملفات والطرفية واستخدام الأدوات، إدارة السياق، وكلاء فرعيون، MCP |
| **Google Agent Development Kit (ADK)** | وكلاء بالشيفرة أولًا وهرميات وكلاء متعددين | يعمل مع Gemini ونماذج أخرى؛ دعم A2A |
| **Microsoft AutoGen / Agent Framework** | أنظمة وكلاء متعددين قائمة على المحادثة | أصول بحثية في المحادثة بين الوكلاء |
| **CrewAI** | «طواقم» من وكلاء بأدوار ومهام | نماذج أولية سريعة لوكلاء متعددين |
| **LlamaIndex** | وكلاء وسير عمل محورها البيانات | أدوات قوية لـ[RAG](../05-retrieval/retrieval-augmented-generation.md) والمستندات |
| **smolagents** (Hugging Face) | مكتبة مصغّرة؛ وكلاء يتصرّفون بكتابة الشيفرة | البساطة، أفعال على نمط [CodeAct](../03-agents/code-agents.md) |
| **Pydantic AI** | وكلاء Python آمنون نوعيًا | التحقق والمخرجات المهيكلة |
| **Vercel AI SDK** | مجموعة أدوات TypeScript | واجهات البث وتطبيقات الويب |

معظم الأُطر تدعم [MCP](../04-multi-agent/model-context-protocol.md) للأدوات، ومزوّدي نماذج متعددين، و[تتبّعًا](observability.md) على نمط OpenTelemetry.

**كيف تختار:**

1. هل تكفي بضعة استدعاءات مباشرة؟ ← بلا إطار.
2. خطوات ثابتة مع تفرّعات؟ ← إطار سير عمل / رسوم.
3. عمل مستقل مفتوح كثيف الأدوات؟ ← هيكل وكيل (مثل SDK مبني للوكلاء طويلي التشغيل).
4. تحتاج متانة وتوقفات للموافقة ومهام طويلة؟ ← اختر إطارًا بنقاط حفظ/ثبات.

## مزالق

- **التجريد يخفي الموجّهات** — اعرف بالضبط ما يُرسل إلى النموذج؛ اقرأ مصدر الإطار أو تتبّعاته.
- **الارتهان والتقلّب** — الواجهات تتغير كثيرًا؛ افصل منطق العمل عن غراء الإطار.
- **وكلاء متعددون افتراضيًا** — أُطر كثيرة تسهّل الوكلاء المتعددين؛ وغالبًا لا حاجة إليهم ([الأنظمة متعددة الوكلاء](../04-multi-agent/multi-agent-systems.md)).

## مفاهيم مرتبطة

- [أنماط سير العمل](../03-agents/workflow-patterns.md) · [حلقة الوكيل](../03-agents/agent-loop.md) · [المراقبة والتتبّع](observability.md) · [بروتوكول سياق النموذج](../04-multi-agent/model-context-protocol.md)

## المراجع

1. LangGraph. https://github.com/langchain-ai/langgraph
2. OpenAI Agents SDK. https://github.com/openai/openai-agents-python
3. Anthropic. *Claude Agent SDK overview.* https://docs.anthropic.com/en/docs/claude-code/sdk/sdk-overview
4. Google Agent Development Kit. https://github.com/google/adk-python
5. Microsoft AutoGen. https://github.com/microsoft/autogen
6. CrewAI. https://github.com/crewAIInc/crewAI
7. Hugging Face smolagents. https://github.com/huggingface/smolagents
8. LlamaIndex. https://github.com/run-llama/llama_index

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
