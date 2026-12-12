---
title: Multi-Agent Systems
title_ar: الأنظمة متعددة الوكلاء
order: 1
level: intermediate
summary: عدة وكلاء بأدوار أو أدوات أو سياقات مختلفة يعملون معًا — متى يفيد ذلك، وما البنى الرئيسة.
---

# الأنظمة متعددة الوكلاء (Multi-Agent Systems)

🌐 [English](../../en/04-multi-agent/multi-agent-systems.md) · **العربية**

> **باختصار** — النظام متعدد الوكلاء يوزّع العمل على عدة وكلاء، لكل منهم تعليماته وأدواته ونافذة سياقه. يفيد حين تكون المهمة **واسعة وقابلة للتوازي** أو تستفيد من **فصل المسؤوليات** — ويضرّ حين يحتاج الوكلاء إلى تقاسم قدر كبير من سياق مترابط بإحكام.

## الفكرة

لوكيل واحد بسياق واحد حدود: النافذة تمتلئ، والأدوات الكثيرة تربكه، ولا يفعل إلا شيئًا واحدًا في كل مرة. تقسيم العمل يمنح:

- **التوازي** — استكشاف اتجاهات كثيرة في آن.
- **سياقات نظيفة** — كل وكيل يرى ما يحتاجه فقط ([هندسة السياق](../02-reasoning/context-engineering.md)).
- **التخصص** — موجّهات ومجموعات أدوات مركّزة لكل دور.
- **التنوّع** — وكلاء (أو نماذج) مختلفون يلتقطون أخطاء بعضهم.

والثمن: وحدات أكثر بكثير (أفادت Anthropic بأن نظام البحث متعدد الوكلاء لديها استهلك نحو 15 ضعف وحدات المحادثة العادية)، وعبء تنسيق، وأنماط فشل جديدة.

## كيف يعمل

بنى شائعة:

| البنية | الشكل | مثال |
|---|---|---|
| **منسِّق / مشرف** | رئيس واحد يفوّض إلى عمّال ويجمع النتائج | أنظمة البحث المعمّق — انظر [المنسِّق والوكلاء الفرعيون](orchestrator-subagents.md) |
| **هرمي** | مدراء فوق مدراء | مشروعات برمجية أو محاكاة كبيرة |
| **فريق أدوار / خط إنتاج** | أدوار ثابتة تتسلّم العمل (مدير منتج ← معماري ← مهندس ← ضمان جودة) | MetaGPT وChatDev |
| **محادثة بين أقران** | وكلاء يتحاورون في مجموعة حتى الانتهاء | محادثة المجموعة في AutoGen، وCAMEL |
| **مناظرة / تجميع** | وكلاء يتجادلون أو يصوّتون على إجابة | [المناظرة بين الوكلاء](multi-agent-debate.md) |
| **التسليم / السِّرب (Handoffs)** | ينتقل التحكم من متخصص إلى آخر | فرز خدمة العملاء ← وكيل الفوترة |

يتم التواصل عبر سجل رسائل مشترك، أو مساحة عمل مشتركة (ملفات، «سبّورة»)، أو بروتوكولات مهيكلة مثل [A2A](agent-to-agent-protocol.md).

## مزالق

- **إخفاقات التنسيق** — عمل مكرّر، وكلاء يتجاهلون بعضهم، مخرجات متضاربة. عزت دراسة عن أُطر الأنظمة متعددة الوكلاء معظم الإخفاقات إلى مشكلات المواصفات وسوء التوافق بين الوكلاء، لا إلى قدرة النموذج.
- **ضياع السياق في التسليم** — الوكلاء الفرعيون لا يعرفون ما يعرفه الرئيس؛ أعطهم إحاطة صريحة.
- **المهام المترابطة بإحكام** (كمعظم البرمجة) تعمل غالبًا أفضل بوكيل واحد؛ قسّم فقط ما هو قابل للفصل حقًا.
- **انفجار الكلفة** — قِس هل مكسب الجودة يستحق الوحدات.

## مفاهيم مرتبطة

- [المنسِّق والوكلاء الفرعيون](orchestrator-subagents.md) · [المناظرة بين الوكلاء](multi-agent-debate.md) · [بروتوكول التواصل بين الوكلاء](agent-to-agent-protocol.md) · [أنماط سير العمل](../03-agents/workflow-patterns.md)

## المراجع

1. Anthropic, 2025. *How we built our multi-agent research system.* https://www.anthropic.com/engineering/multi-agent-research-system
2. Wu et al., 2023. *AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation.* https://arxiv.org/abs/2308.08155
3. Hong et al., 2023. *MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework.* https://arxiv.org/abs/2308.00352
4. Li et al., 2023. *CAMEL: Communicative Agents for "Mind" Exploration of Large Language Model Society.* https://arxiv.org/abs/2303.17760
5. Qian et al., 2023. *ChatDev: Communicative Agents for Software Development.* https://arxiv.org/abs/2307.07924
6. Cemri et al., 2025. *Why Do Multi-Agent LLM Systems Fail?* https://arxiv.org/abs/2503.13657
7. Cognition, 2025. *Don't Build Multi-Agents.* https://cognition.ai/blog/dont-build-multi-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
