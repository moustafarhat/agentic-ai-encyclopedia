---
title: Evaluating Agents in Practice (Evals)
title_ar: تقييم الوكلاء عمليًا
order: 4
level: intermediate
summary: How to build your own evals — test sets from real cases, outcome and trajectory checks, and a loop that catches regressions.
---

# Evaluating Agents in Practice (Evals)

🌐 **English** · [العربية](../../ar/06-evaluation/agent-evaluation.md)

> **TL;DR** — "Evals" are automated tests for AI behaviour. Start with 20–50 real examples, define what success looks like, check both the **outcome** and (where it matters) the **trajectory**, and run them on every prompt, model or tool change. Teams that ship reliable agents almost always have good evals.

## The idea

LLM systems are non-deterministic and change whenever you touch a prompt or swap a model. Without evals you're tuning by vibes: fixing one example while silently breaking others. Evals turn "it seems better" into "pass rate went from 72% to 85%, and these 3 cases regressed".

## How it works

**1. Collect cases.** Start from real usage: production logs, support tickets, failures you've seen. Include easy, typical, hard and adversarial cases. Small and real beats big and synthetic at the start.

**2. Define graders**, cheapest first:

| Grader | Example |
|---|---|
| **Code-based** | Output parses as JSON; tests pass; the right tool was called; final database state is correct |
| **[LLM-as-a-judge](llm-as-a-judge.md)** | "Does the reply follow the refund policy?" with a rubric |
| **Human review** | Spot checks, and labelling data to calibrate the LLM judge |

**3. Check what matters for agents:**

- **Outcome** — was the task completed? (The most important signal.)
- **Trajectory** — were the steps sensible? Right tools, no unnecessary or dangerous actions, reasonable number of steps.
- **Efficiency** — tokens, cost, latency, steps.
- **Consistency** — run each case several times; agents are stochastic (`pass@k` vs `pass^k`).
- **Safety** — refusal of harmful requests; resistance to [prompt injection](../07-safety/prompt-injection.md).

**4. Close the loop.**

```mermaid
flowchart LR
    P[Production traces] --> F[Find failures] --> E[Add to eval set]
    E --> C[Change prompt / tools / model] --> R[Run evals]
    R -->|no regressions| S[Ship]
    S --> P
```

**Error analysis first**: read 50–100 traces, write down *why* each failure happened, group them, and fix the biggest group. This finds problems no generic metric will.

## Pitfalls

- **Generic metrics** (BLEU, "helpfulness score") that don't reflect your users' success.
- **Grading the transcript instead of the result** — an agent that *says* it booked the flight may not have.
- **Overfitting the eval set** — keep a held-out set; refresh with new production data.
- **Testing only the happy path** — add edge cases and adversarial inputs.

## Related

- [LLM-as-a-judge](llm-as-a-judge.md) · [Agent benchmarks](agent-benchmarks.md) · [Observability & tracing](../08-production/observability.md)

## References

1. Anthropic. *Create strong empirical evaluations.* https://docs.anthropic.com/en/docs/test-and-evaluate/develop-tests
2. OpenAI. *Evaluation best practices.* https://platform.openai.com/docs/guides/evaluation-best-practices
3. Hamel Husain, 2024. *Your AI Product Needs Evals.* https://hamel.dev/blog/posts/evals/
4. Shankar et al., 2024. *Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences.* https://arxiv.org/abs/2404.12272
5. Yao et al., 2024. *τ-bench* (pass^k reliability metric). https://arxiv.org/abs/2406.12045

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
