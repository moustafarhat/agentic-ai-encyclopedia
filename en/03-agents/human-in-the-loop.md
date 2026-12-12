---
title: Human-in-the-Loop
title_ar: الإنسان ضمن الحلقة
order: 9
level: beginner
summary: Designing where people approve, correct or take over from an agent — balancing autonomy with control.
---

# Human-in-the-Loop

🌐 **English** · [العربية](../../ar/03-agents/human-in-the-loop.md)

> **TL;DR** — Human-in-the-loop (HITL) means building explicit checkpoints where a person reviews, approves, edits or rejects what an agent is about to do or has done. It's the main safety valve for actions that are costly, irreversible or ambiguous.

## The idea

Full autonomy is rarely the goal. The right question is: **which actions can the agent take alone, and which need a human?** That depends on the risk (can it be undone?), the agent's track record, and the cost of interrupting a person.

A useful scale of autonomy:

| Level | Agent does | Human does |
|---|---|---|
| 1 · Suggest | Proposes actions | Executes them |
| 2 · Approve | Prepares actions | Approves each one |
| 3 · Approve risky | Acts freely on safe actions | Approves risky ones |
| 4 · Monitor | Acts autonomously | Watches, can interrupt |
| 5 · Autonomous | Acts and reports | Reviews outcomes |

## How it works

Common mechanisms:

- **Permission gates** — tools are classified (read-only, write, destructive, external); some require approval before running. Coding agents typically ask before running shell commands or editing outside the project.
- **Interrupt and resume** — the agent pauses, saves its state, waits for input, then continues (e.g. LangGraph `interrupt`, durable workflow engines).
- **Clarifying questions** — the agent asks when the goal is ambiguous instead of guessing.
- **Review before effect** — drafts, diffs and pull requests let humans check work before it lands.
- **Escalation** — hand over to a human agent in customer service when confidence is low or the user asks.

```mermaid
flowchart LR
    A[Agent plans action] --> C{Risky?}
    C -- no --> X[Execute]
    C -- yes --> H[Ask human] --> D{Approve?}
    D -- yes --> X
    D -- edit --> A
    D -- no --> S[Stop / re-plan]
```

## Pitfalls

- **Approval fatigue** — too many prompts and people click "yes" without reading. Gate only what matters; allow-list safe actions.
- **Unclear requests** — show exactly what will happen (the command, the diff, the recipient), not "May I proceed?".
- **Humans as a crutch** — HITL doesn't replace sandboxing and least privilege; see [Guardrails & sandboxing](../07-safety/guardrails-and-sandboxing.md).

## Related

- [AI agent](ai-agent.md) · [Guardrails & sandboxing](../07-safety/guardrails-and-sandboxing.md) · [Computer & browser use](computer-use.md)

## References

1. Anthropic, 2025. *Our framework for developing safe and trustworthy agents.* https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents
2. Shavit et al. (OpenAI), 2023. *Practices for Governing Agentic AI Systems.* https://openai.com/index/practices-for-governing-agentic-ai-systems/
3. LangGraph documentation. *Human-in-the-loop.* https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/
4. Amershi et al., 2019. *Guidelines for Human-AI Interaction* (CHI). https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
