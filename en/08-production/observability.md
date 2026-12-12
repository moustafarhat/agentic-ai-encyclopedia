---
title: Observability & Tracing
title_ar: المراقبة والتتبّع
order: 3
level: intermediate
summary: Recording every model call, tool call and decision an agent makes, so you can debug failures, measure quality and control cost.
---

# Observability & Tracing

🌐 **English** · [العربية](../../ar/08-production/observability.md)

> **TL;DR** — You can't fix what you can't see. Agent observability means capturing a **trace** of each run — every prompt, response, tool call, result, token count, latency and error — in a structured, searchable form. Traces are the raw material for debugging, [evals](../06-evaluation/agent-evaluation.md) and cost control.

## The idea

Traditional monitoring asks "is the service up and fast?". For agents, the harder question is "**did it do the right thing, and why not?**". A failed task might be caused by a bad retrieval at step 3, a confusing tool error at step 7, or a misread instruction at step 1. Only a step-by-step trace reveals which.

## How it works

A trace is a tree of **spans** (borrowing from distributed tracing):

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

What to capture:

- **Inputs and outputs** of every LLM and tool call (with sensitive data redacted).
- **Metadata** — model, parameters, prompt version, user/session IDs.
- **Metrics** — tokens, cost, latency (including time-to-first-token), errors, retries, steps.
- **Feedback** — user ratings, downstream success signals, eval scores attached to traces.

Standards and tools: **OpenTelemetry** with its GenAI semantic conventions provides vendor-neutral span attributes; LLM-specific platforms (e.g. Langfuse, LangSmith, Arize Phoenix, Braintrust, Weights & Biases Weave, Helicone) add trace viewers, datasets and eval runs on top.

How teams use traces:

1. **Debug** individual failures.
2. **Error analysis** — sample traces, label failure reasons, prioritize fixes.
3. **Build eval sets** from real failures.
4. **Monitor** dashboards for cost, latency, error rates and quality drift after deployments.

## Pitfalls

- **Privacy** — traces contain user data; redact, restrict access, and set retention limits.
- **Logging without looking** — traces are only useful if someone reviews them regularly.
- **Missing context** — log the exact prompt sent (after templating), not just the template.
- **Multi-agent gaps** — propagate trace IDs into sub-agents and remote calls so a run stays one tree.

## Related

- [Agent evaluation](../06-evaluation/agent-evaluation.md) · [Cost & latency optimization](cost-and-latency-optimization.md) · [The agent loop](../03-agents/agent-loop.md)

## References

1. OpenTelemetry. *Semantic conventions for generative AI systems.* https://opentelemetry.io/docs/specs/semconv/gen-ai/
2. Langfuse documentation. *LLM observability and tracing.* https://langfuse.com/docs
3. Arize Phoenix (open-source tracing and evaluation). https://github.com/Arize-ai/phoenix
4. Hamel Husain, 2024. *Your AI Product Needs Evals* (on looking at traces and error analysis). https://hamel.dev/blog/posts/evals/
5. Sigelman et al., 2010. *Dapper, a Large-Scale Distributed Systems Tracing Infrastructure* (Google). https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
