---
title: Guardrails & Sandboxing
title_ar: الحواجز الوقائية والعزل (Sandboxing)
order: 3
level: intermediate
summary: The deterministic safety layers around a model — input/output checks, permissions and isolated execution — that limit damage when it errs.
---

# Guardrails & Sandboxing

🌐 **English** · [العربية](../../ar/07-safety/guardrails-and-sandboxing.md)

> **TL;DR** — Models make mistakes and can be manipulated. **Guardrails** are checks on what goes into and comes out of the model; **sandboxing** isolates what an agent's actions can touch. Together they turn "the model must never fail" into "when the model fails, the damage is contained".

## The idea

Security engineering already knows how to handle untrusted actors: least privilege, isolation, validation, audit logs. An LLM agent should be treated as a **powerful but untrusted component**. Its safety shouldn't rest on the prompt alone.

## How it works

```mermaid
flowchart LR
    I[Input] --> G1[Input guardrails] --> M[Model] --> G2[Output guardrails] --> T{Tool call?}
    T -- yes --> P[Permission policy] --> S[Sandbox: container / VM] --> M
    T -- no --> O[Response]
```

**Guardrails**

| Type | Examples |
|---|---|
| Input | Topic filters, PII detection/redaction, [prompt-injection](prompt-injection.md) and [jailbreak](jailbreaking.md) classifiers |
| Output | Schema validation ([Structured outputs](../02-reasoning/structured-outputs.md)), toxicity/policy classifiers, PII and secret leak checks, grounding checks against sources |
| Action | Allow/deny lists for tools and arguments, rate and spending limits, confirmation for destructive actions |

Tools: Llama Guard and similar safety classifiers, NVIDIA NeMo Guardrails, Guardrails AI, provider moderation APIs, or simple custom code (often the most reliable).

**Sandboxing for agents**

- **Isolated execution** — run code in containers, microVMs (e.g. Firecracker, gVisor) or remote sandboxes, never on a host with production access.
- **Filesystem scoping** — the agent can only read/write its working directory.
- **Network egress control** — allow-list domains; block everything else to prevent data exfiltration.
- **Scoped credentials** — short-lived, minimal-permission tokens; no long-lived secrets in the environment.
- **Audit logs** — record every action for review ([Observability](../08-production/observability.md)).

## Pitfalls

- **Guardrails add latency and false positives** — measure both.
- **Classifier-only defence** is probabilistic; pair it with hard permission boundaries.
- **Sandbox escapes via tools** — a sandboxed agent with an unrestricted API token isn't sandboxed.
- **Too restrictive = useless** — design permissions around real tasks, then tighten.

## Related

- [Prompt injection](prompt-injection.md) · [Human-in-the-loop](../03-agents/human-in-the-loop.md) · [Code agents](../03-agents/code-agents.md) · [Alignment](alignment.md)

## References

1. Inan et al., 2023. *Llama Guard: LLM-based Input-Output Safeguard for Human-AI Conversations.* https://arxiv.org/abs/2312.06674
2. Rebedea et al., 2023. *NeMo Guardrails: A Toolkit for Controllable and Safe LLM Applications with Programmable Rails.* https://arxiv.org/abs/2310.10501
3. OWASP. *Top 10 for LLM Applications* (Excessive Agency, Sensitive Information Disclosure…). https://genai.owasp.org/llm-top-10/
4. NIST, 2024. *AI Risk Management Framework: Generative AI Profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1
5. Anthropic. *Claude Code sandboxing.* https://www.anthropic.com/engineering/claude-code-sandboxing

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
