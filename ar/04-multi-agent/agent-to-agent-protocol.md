---
title: Agent-to-Agent Protocol (A2A)
title_ar: بروتوكول التواصل بين الوكلاء
order: 5
level: intermediate
summary: بروتوكول مفتوح يتيح لوكلاء مستقلين — بناهم مزوّدون مختلفون على أُطر مختلفة — أن يكتشفوا بعضهم ويتعاونوا على المهام.
---

# بروتوكول التواصل بين الوكلاء (Agent-to-Agent Protocol — A2A)

🌐 [English](../../en/04-multi-agent/agent-to-agent-protocol.md) · **العربية**

> **باختصار** — A2A، الذي أعلنته Google في أبريل 2025 ثم تبرّعت به لمؤسسة Linux في يونيو 2025، يوحّد طريقة **اكتشاف** وكيلٍ لآخر (عبر «بطاقة الوكيل»)، وإرسال **مهمة** إليه، وتلقّي تحديثات التقدم والنتائج. فإذا كان [MCP](model-context-protocol.md) يربط الوكيل بـ*أدواته*، فإن A2A يربطه بـ*وكلاء آخرين*.

## الفكرة

داخل شركة، قد يحتاج وكيل السفر المبني على إطار ما أن يطلب من وكيل المصروفات الذي بناه مزوّد آخر تسجيل إيصال. لا ينبغي لأيٍّ منهما معرفة كيف يعمل الآخر داخليًا. يعامل A2A الوكلاء **كأقران معتمين**: ترى ما يستطيعون فعله، لا موجّهاتهم ولا ذاكرتهم ولا أدواتهم.

| | MCP | A2A |
|---|---|---|
| يربط | الوكيل ↔ الأدوات / البيانات | الوكيل ↔ الوكيل |
| الطرف الآخر | قدرة حتمية | نظام مستقل يستدل |
| التفاعل المعتاد | استدعاء دالة وأخذ نتيجة | تفويض مهمة قد تستغرق دقائق أو أيامًا، مع أخذ وردّ |

البروتوكولان متكاملان: يمكن للوكيل استخدام MCP لأدواته وA2A للتعاون.

## كيف يعمل

```mermaid
sequenceDiagram
    participant C as الوكيل العميل
    participant R as الوكيل البعيد
    C->>R: GET /.well-known/agent-card.json (بطاقة الوكيل: المهارات، نقطة الاتصال، المصادقة)
    C->>R: إرسال رسالة ← إنشاء مهمة
    R-->>C: تحديثات الحالة (working / input-required) عبر البث أو الإشعارات
    R-->>C: المُنتَجات (النتائج) + الحالة: completed
```

- **بطاقة الوكيل (Agent Card)** — مستند JSON يصف اسم الوكيل ومهاراته ونقطة اتصاله والوسائط التي يدعمها ومتطلبات المصادقة.
- **المهمة (Task)** — وحدة العمل، بدورة حياة (مُرسَلة ← قيد العمل ← تحتاج مُدخَلًا ← مكتملة / فاشلة / ملغاة).
- **الرسائل والأجزاء (Messages & Parts)** — أدوار المحادثة، مكوّنة من نص أو ملفات أو بيانات مهيكلة.
- **المُنتَجات (Artifacts)** — المخرجات التي تنتجها المهمة.
- مبني على معايير ويب مألوفة: HTTP وJSON-RPC 2.0 وأحداث الخادم المُرسَلة (SSE) للبث، ومصادقة المؤسسات القياسية.

## مزالق

- **منظومة فتيّة** — المواصفة والأدوات ما زالت تتطور؛ راجع الإصدار الحالي.
- **الثقة بين الوكلاء** — مُخرَج الوكيل البعيد مُدخَل غير موثوق؛ صادِق على الأقران وقيّد ما يستطيعون تحريكه.
- **ليست كل مشكلة تحتاجه** — الوكلاء داخل قاعدة شيفرة واحدة يمكنهم عادة استدعاء بعضهم مباشرة.

## مفاهيم مرتبطة

- [بروتوكول سياق النموذج](model-context-protocol.md) · [الأنظمة متعددة الوكلاء](multi-agent-systems.md) · [استخدام الأدوات](../03-agents/tool-use.md)

## المراجع

1. Google Developers Blog, 2025. *Announcing the Agent2Agent Protocol (A2A).* https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
2. A2A Protocol — المواصفة والتوثيق. https://a2a-protocol.org
3. A2A GitHub repository. https://github.com/a2aproject/A2A
4. Linux Foundation, 2025. *Linux Foundation Launches the Agent2Agent Protocol Project.* https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
