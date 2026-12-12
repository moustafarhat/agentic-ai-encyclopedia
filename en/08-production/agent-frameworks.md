---
title: Agent Frameworks
title_ar: أُطر بناء الوكلاء
order: 1
level: beginner
summary: A map of the libraries for building agents — what they abstract, how they differ, and when to use none at all.
---

# Agent Frameworks

🌐 **English** · [العربية](../../ar/08-production/agent-frameworks.md)

> **TL;DR** — Agent frameworks package the [agent loop](../03-agents/agent-loop.md), tool calling, memory, multi-agent orchestration and tracing so you don't rebuild them. They differ mainly in **how much control flow you define** (graphs and workflows vs. autonomous loops) and **how opinionated** they are. Start simple; adopt a framework when you understand what it does for you.

## The idea

Building an agent from raw API calls is very doable — the loop is a few dozen lines. Frameworks earn their place when you need durable state, human-in-the-loop pauses, multi-agent coordination, streaming UIs, or integrations with many tools and models.

## How it works

The landscape (this field moves fast — check each project's current docs):

| Framework | Style | Notable for |
|---|---|---|
| **LangGraph** (LangChain) | Explicit graphs of nodes and edges with shared state | Fine-grained control, checkpoints, human-in-the-loop, durable execution |
| **OpenAI Agents SDK** | Lightweight agents with tools, handoffs and guardrails | Simple primitives, built-in tracing |
| **Claude Agent SDK** (Anthropic) | The agent harness behind Claude Code, exposed as a library | File system, shell and tool use, context management, sub-agents, MCP |
| **Google Agent Development Kit (ADK)** | Code-first agents and multi-agent hierarchies | Works with Gemini and other models; A2A support |
| **Microsoft AutoGen / Agent Framework** | Conversational multi-agent systems | Research origins in multi-agent conversation |
| **CrewAI** | Role-based "crews" of agents with tasks | Quick multi-agent prototypes |
| **LlamaIndex** | Data-centric agents and workflows | Strong [RAG](../05-retrieval/retrieval-augmented-generation.md) and document tooling |
| **smolagents** (Hugging Face) | Minimal library; agents that act by writing code | Simplicity, [CodeAct](../03-agents/code-agents.md)-style actions |
| **Pydantic AI** | Type-safe Python agents | Validation and structured outputs |
| **Vercel AI SDK** | TypeScript toolkit | Streaming UIs and web apps |

Most frameworks support [MCP](../04-multi-agent/model-context-protocol.md) for tools, multiple model providers, and OpenTelemetry-style [tracing](observability.md).

**Choosing:**

1. Can a few direct API calls do it? → No framework.
2. Fixed steps with branching? → A workflow/graph framework.
3. Open-ended, tool-heavy autonomous work? → An agent harness (e.g. an SDK built for long-running agents).
4. Need durability, pauses for approval, long-running jobs? → Pick one with checkpointing/persistence.

## Pitfalls

- **Abstraction hides prompts** — know exactly what is sent to the model; read the framework's source or traces.
- **Lock-in and churn** — APIs change frequently; keep business logic separate from framework glue.
- **Multi-agent by default** — many frameworks make multi-agent easy; it's often not needed ([Multi-agent systems](../04-multi-agent/multi-agent-systems.md)).

## Related

- [Workflow patterns](../03-agents/workflow-patterns.md) · [The agent loop](../03-agents/agent-loop.md) · [Observability](observability.md) · [Model Context Protocol](../04-multi-agent/model-context-protocol.md)

## References

1. LangGraph. https://github.com/langchain-ai/langgraph
2. OpenAI Agents SDK. https://github.com/openai/openai-agents-python
3. Anthropic. *Claude Agent SDK overview.* https://docs.anthropic.com/en/docs/claude-code/sdk/sdk-overview
4. Google Agent Development Kit. https://github.com/google/adk-python
5. Microsoft AutoGen. https://github.com/microsoft/autogen
6. CrewAI. https://github.com/crewAIInc/crewAI
7. Hugging Face smolagents. https://github.com/huggingface/smolagents
8. LlamaIndex. https://github.com/run-llama/llama_index

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
