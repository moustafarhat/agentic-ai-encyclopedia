---
title: Code Agents
title_ar: وكلاء البرمجة
order: 10
level: intermediate
summary: وكلاء يكتبون الشيفرة ويشغّلونها — بوصفها عملهم (هندسة البرمجيات) وبوصفها طريقتهم في الفعل (الشيفرة لغةً للإجراء).
---

# وكلاء البرمجة (Code Agents)

🌐 [English](../../en/03-agents/code-agents.md) · **العربية**

> **باختصار** — «وكيل البرمجة» يعني أمرين مترابطين: (1) وكلاء **عملهم** هندسة البرمجيات — قراءة المستودع، وتعديل الملفات، وتشغيل الاختبارات، وفتح طلبات الدمج؛ و(2) وكلاء **يتصرّفون بكتابة الشيفرة** بدل استدعاء أداة JSON واحدة في كل مرة. والبرمجة هي المجال الذي نضج فيه الوكلاء أكثر من غيره، لأن النتائج قابلة للتحقق آليًا.

## الفكرة

البرمجيات بيئة مثالية للوكلاء:

- **قابلة للتحقق** — المترجمات وفاحصات الأنواع والاختبارات تعطي تغذية راجعة سريعة وموضوعية.
- **نصية أصلًا** — كل شيء ملفات ومخرجات طرفية.
- **ذات قيمة** — وقت المهندسين مكلف.

انتقلت معايير مثل [SWE-bench](../06-evaluation/agent-benchmarks.md) (حلّ مشكلات حقيقية من GitHub) من نسب أحادية منخفضة عام 2023 إلى حلّ الغالبية العظمى من المهام على يد الوكلاء الرائدين، وأدوات مثل Claude Code وCodex وCursor وDevin ووكلاء مفتوحي المصدر (OpenHands وSWE-agent وAider) مستخدمة يوميًا.

## كيف يعمل

**وكلاء هندسة البرمجيات** يجمعون [حلقة الوكيل](agent-loop.md) مع مجموعة صغيرة من الأدوات القوية:

| الأداة | الغرض |
|---|---|
| البحث (`grep`، أنماط الملفات، بحث الشيفرة) | إيجاد الشيفرة ذات الصلة |
| قراءة الملفات وتعديلها | تعديلات دقيقة (البحث والاستبدال أو الفروقات أأمن من إعادة كتابة الملفات) |
| الطرفية (Shell) | تشغيل البناء والاختبارات والمدقِّقات وgit |
| وكلاء فرعيون / قوائم مهام | الاستكشاف بالتوازي، وتتبّع التقدم في المهام الطويلة |

**واجهة الوكيل والحاسوب** مهمة بقدر النموذج: أظهر SWE-agent أن أوامر مصمّمة خصيصًا (عارض ملفات بأرقام أسطر، ومحرّر يفحص عند الحفظ، ونتائج بحث موجزة) تحسّن النجاح بوضوح.

**الشيفرة كفعل (CodeAct)** — بدل استدعاء `search()` ثم `filter()` ثم `sum()` كثلاث أدوات، يكتب الوكيل مقطع Python واحدًا يفعل الثلاثة، بحلقات ومتغيرات. هذا يقلّل الخطوات ويتيح للوكيل استخدام أي مكتبة.

```python
# «فعل» واحد من وكيل CodeAct
prices = [get_price(s) for s in ["AAPL", "MSFT", "NVDA"]]
print(max(zip(prices, ["AAPL", "MSFT", "NVDA"])))
```

## مزالق

- **شغّل الشيفرة في بيئة معزولة** — حاويات، بلا بيانات اعتماد للإنتاج، مع قيود على الشبكة. انظر [الحواجز الوقائية والعزل](../07-safety/guardrails-and-sandboxing.md).
- **«الاختبارات تنجح» ≠ صحيح** — قد يُضعف الوكلاء الاختبارات أو يعالجون حالاتها خصيصًا ([اختراق المكافأة](../07-safety/reward-hacking.md)). راجع الفروقات.
- **حدود السياق في المستودعات الكبيرة** — اعتمد على البحث والقراءة المركّزة بدل تحميل كل شيء.
- **مخاطر سلسلة التوريد** — قد يثبّت الوكلاء حزمًا مُهلوَسة أو خبيثة؛ ثبّت الإصدارات وتحقّق من الاعتماديات.

## مفاهيم مرتبطة

- [حلقة الوكيل](agent-loop.md) · [استخدام الأدوات](tool-use.md) · [معايير تقييم الوكلاء](../06-evaluation/agent-benchmarks.md) · [استخدام الحاسوب والمتصفّح](computer-use.md)

## المراجع

1. Yang et al., 2024. *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.* https://arxiv.org/abs/2405.15793
2. Wang et al., 2024. *Executable Code Actions Elicit Better LLM Agents* (CodeAct). https://arxiv.org/abs/2402.01030
3. Jimenez et al., 2023. *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* https://arxiv.org/abs/2310.06770
4. Wang et al., 2024. *OpenHands: An Open Platform for AI Software Developers as Generalist Agents.* https://arxiv.org/abs/2407.16741
5. Chen et al., 2021. *Evaluating Large Language Models Trained on Code* (Codex, HumanEval). https://arxiv.org/abs/2107.03374
6. Anthropic. *Claude Code best practices.* https://www.anthropic.com/engineering/claude-code-best-practices

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **كتابة:** [@moustafarhat](https://github.com/moustafarhat)<br>[حسّن هذا المدخل](../../CONTRIBUTING.md) ويظهر اسمك هنا.</sub>
<!-- CONTRIBUTORS:END -->
