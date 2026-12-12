---
title: Cost & Latency Optimization
title_ar: تحسين الكلفة وزمن الاستجابة
order: 2
level: intermediate
summary: Practical levers for making LLM apps cheaper and faster — prompt caching, model routing, batching, streaming and shorter contexts.
---

# Cost & Latency Optimization

🌐 **English** · [العربية](../../ar/08-production/cost-and-latency-optimization.md)

> **TL;DR** — LLM cost ≈ tokens × price per token × number of calls; latency ≈ time-to-first-token + output tokens ÷ speed. The biggest wins usually come from **caching repeated prompt prefixes**, **routing easy requests to smaller models**, **sending fewer tokens**, and **streaming** output so users see progress immediately.

## The idea

Agents multiply costs: a single task can involve dozens of calls, each re-sending a growing context. A system that's affordable in a demo can be ruinous at scale. Measure first — per request, per task, per user — then optimize the biggest line items.

## How it works

| Lever | How | Typical effect |
|---|---|---|
| **Prompt caching** | Keep static content (system prompt, tool definitions, documents) at the *start* of the prompt; the provider reuses its computed state on later calls | Large discounts on cached input tokens and faster time-to-first-token |
| **Model routing / cascades** | Classify requests; send simple ones to a small, cheap model and hard ones to a frontier model; or try small first and escalate on low confidence | Often most traffic can go to cheaper models |
| **Fewer input tokens** | Retrieve less but better ([Reranking](../05-retrieval/hybrid-search-and-reranking.md)), trim tool outputs, summarize history ([Context engineering](../02-reasoning/context-engineering.md)) | Linear savings |
| **Fewer output tokens** | Ask for concise formats; cap max tokens; use lower reasoning effort when the task is easy | Output tokens are usually priced higher |
| **Batch APIs** | Submit non-urgent jobs asynchronously | Big discounts in exchange for delayed results |
| **Parallelism** | Run independent calls concurrently ([Workflow patterns](../03-agents/workflow-patterns.md)) | Lower wall-clock latency |
| **Streaming** | Send tokens to the UI as they're generated | Better *perceived* latency |
| **Semantic caching** | Reuse answers for near-identical questions | Useful for FAQs; risky for personalized queries |
| **Smaller / distilled models** | Fine-tune a small model for a narrow, high-volume task ([Quantization & distillation](../01-foundations/quantization-and-distillation.md)) | Order-of-magnitude savings at volume |

## Pitfalls

- **Breaking the cache** — a timestamp or user name at the top of the system prompt invalidates the cached prefix on every call. Put dynamic content last.
- **Optimizing without evals** — a cheaper model that silently fails 10% more tasks isn't cheaper. Run your [eval set](../06-evaluation/agent-evaluation.md) on every change.
- **Ignoring retries and loops** — failed agent runs cost money too; track cost per *successful* task.
- **Semantic cache leaks** — never serve one user's cached answer containing their data to another.

## Related

- [Inference optimization](../01-foundations/inference-optimization.md) · [Context engineering](../02-reasoning/context-engineering.md) · [Observability](observability.md)

## References

1. Anthropic. *Prompt caching.* https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
2. OpenAI. *Prompt caching.* https://platform.openai.com/docs/guides/prompt-caching
3. Chen, Zaharia & Zou, 2023. *FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance.* https://arxiv.org/abs/2305.05176
4. Ong et al., 2024. *RouteLLM: Learning to Route LLMs with Preference Data.* https://arxiv.org/abs/2406.18665
5. Anthropic. *Message Batches API.* https://docs.anthropic.com/en/docs/build-with-claude/batch-processing

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
