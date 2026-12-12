---
title: The Agent Loop
title_ar: حلقة الوكيل
order: 2
level: beginner
summary: The simple cycle at the heart of every agent — think, act with a tool, observe the result, repeat until done.
---

# The Agent Loop

🌐 **English** · [العربية](../../ar/03-agents/agent-loop.md)

> **TL;DR** — Almost every agent framework is a variation of one loop: send the context to the model → if it asks for a tool, run the tool and append the result → repeat. Stop when the model gives a final answer or a limit is hit.

## The idea

The "intelligence" of an agent lives in the model; the loop is just plumbing. That's good news: you can build a working agent in a few dozen lines, and most production complexity comes from what surrounds the loop — tools, context management, guardrails and evaluation.

## How it works

```python
messages = [system_prompt, user_goal]

for step in range(MAX_STEPS):
    reply = llm(messages, tools=TOOLS)          # think
    messages.append(reply)

    if not reply.tool_calls:                    # model is done
        return reply.text

    for call in reply.tool_calls:               # act
        result = run_tool(call.name, call.args)  # (sandboxed, permission-checked)
        messages.append(tool_result(call.id, result))  # observe

raise StepLimitExceeded
```

```mermaid
flowchart LR
    C[Context] --> M[Model]
    M -->|tool call| T[Run tool]
    T -->|result appended| C
    M -->|final answer| D[Done]
```

Essential ingredients around the loop:

- **Stopping conditions** — final answer, max steps, max tokens/cost, timeout, or a human stop.
- **Error handling** — return tool errors *to the model* as observations so it can recover, instead of crashing.
- **Context management** — trim or summarize history as it grows; see [Context engineering](../02-reasoning/context-engineering.md).
- **Permissions** — check risky actions before running them; see [Human-in-the-loop](human-in-the-loop.md).
- **Tracing** — log every step for debugging; see [Observability](../08-production/observability.md).

## Pitfalls

- **Infinite loops** — the model retries the same failing action. Detect repeats and cap steps.
- **Silent failures** — a tool that returns an empty string instead of an error leaves the model guessing.
- **Premature "done"** — the model declares success without checking. Ask it to verify (run the tests, re-read the file).
- **Runaway cost** — always enforce a budget.

## Related

- [AI agent](ai-agent.md) · [ReAct](react.md) · [Tool use](tool-use.md) · [Code agents](code-agents.md)

## References

1. Anthropic, 2024. *Building effective agents.* https://www.anthropic.com/engineering/building-effective-agents
2. Yao et al., 2022. *ReAct: Synergizing Reasoning and Acting in Language Models.* https://arxiv.org/abs/2210.03629
3. OpenAI. *A practical guide to building agents.* https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
4. Anthropic. *Claude Agent SDK overview.* https://docs.anthropic.com/en/docs/claude-code/sdk/sdk-overview

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
