---
title: Tool Use & Function Calling
title_ar: استخدام الأدوات واستدعاء الدوال
order: 3
level: beginner
summary: Letting a model call functions and APIs by emitting structured requests that your code executes.
---

# Tool Use & Function Calling

🌐 **English** · [العربية](../../ar/03-agents/tool-use.md)

> **TL;DR** — You describe tools to the model (name, purpose, input schema). When useful, the model replies with a **structured tool call** instead of text; *your code* executes it and sends back the result. This is how LLMs search the web, query databases, run code and take actions.

## The idea

LLMs can't browse, calculate exactly, or touch your systems on their own. Tools give them hands. The model never runs anything itself — it only *asks*. That separation is what makes tool use controllable and auditable.

## How it works

```mermaid
sequenceDiagram
    participant App
    participant LLM
    participant Tool as get_weather()
    App->>LLM: user question + tool definitions
    LLM-->>App: tool_call: get_weather({"city": "Amman"})
    App->>Tool: run it
    Tool-->>App: {"temp_c": 21, "sky": "clear"}
    App->>LLM: tool_result
    LLM-->>App: "It's 21°C and clear in Amman."
```

A tool definition (JSON Schema):

```json
{
  "name": "get_weather",
  "description": "Get current weather for a city. Use when the user asks about weather now.",
  "input_schema": {
    "type": "object",
    "properties": { "city": { "type": "string", "description": "City name, e.g. 'Cairo'" } },
    "required": ["city"]
  }
}
```

Models are trained (or, earlier, prompted — as in Toolformer) to decide *when* a tool helps and to fill in arguments that match the schema. Many APIs also support **parallel tool calls** and forcing a specific tool. The [Model Context Protocol](../04-multi-agent/model-context-protocol.md) standardizes how tools are discovered and served.

**Designing good tools** (the "agent–computer interface"):

- **Write descriptions for a new colleague** — what it does, when to use it, what it returns, examples.
- **Few, high-level tools** beat many tiny ones (e.g. `schedule_meeting` instead of `list_users` + `find_slots` + `create_event`).
- **Clear names and namespaces** so tools don't overlap.
- **Helpful errors** — "date must be YYYY-MM-DD, got 03/04" lets the model fix itself.
- **Concise, meaningful outputs** — names over opaque UUIDs; paginate big results.

## Pitfalls

- **Hallucinated arguments** — validate every input; never trust the model's parameters for authorization.
- **Dangerous tools** — deleting, paying, emailing: require confirmation ([Human-in-the-loop](human-in-the-loop.md)).
- **Tool results are untrusted input** — a web page can contain instructions; see [Prompt injection](../07-safety/prompt-injection.md).
- **Too many tools** clutter the context and confuse selection; load them on demand.

## Related

- [The agent loop](agent-loop.md) · [Structured outputs](../02-reasoning/structured-outputs.md) · [Model Context Protocol](../04-multi-agent/model-context-protocol.md) · [Code agents](code-agents.md)

## References

1. Schick et al., 2023. *Toolformer: Language Models Can Teach Themselves to Use Tools.* https://arxiv.org/abs/2302.04761
2. Patil et al., 2023. *Gorilla: Large Language Model Connected with Massive APIs.* https://arxiv.org/abs/2305.15334
3. Qin et al., 2023. *ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs.* https://arxiv.org/abs/2307.16789
4. Anthropic. *Tool use with Claude.* https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview
5. OpenAI. *Function calling.* https://platform.openai.com/docs/guides/function-calling
6. Anthropic, 2025. *Writing effective tools for agents — with agents.* https://www.anthropic.com/engineering/writing-tools-for-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
