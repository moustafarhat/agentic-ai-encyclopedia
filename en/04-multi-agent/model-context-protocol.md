---
title: Model Context Protocol (MCP)
title_ar: بروتوكول سياق النموذج
order: 4
level: beginner
summary: An open standard for connecting AI applications to tools and data — "USB-C for AI integrations".
---

# Model Context Protocol (MCP)

🌐 **English** · [العربية](../../ar/04-multi-agent/model-context-protocol.md)

> **TL;DR** — MCP is an open protocol, introduced by Anthropic in November 2024 and since adopted widely across the industry, that standardizes how AI applications discover and use external **tools**, **resources** (data) and **prompts**. Write an MCP server once and any MCP-compatible client — Claude, ChatGPT, IDEs, agent frameworks — can use it.

## The idea

Before MCP, every AI app needed a custom integration for every data source: M apps × N tools = M×N connectors. MCP turns that into M + N: apps implement the client side once, services implement a server once.

## How it works

```mermaid
flowchart LR
    subgraph Host[Host application, e.g. IDE or chat app]
        C1[MCP client] --- LLM[LLM]
        C2[MCP client] --- LLM
    end
    C1 <-->|JSON-RPC| S1[MCP server: GitHub]
    C2 <-->|JSON-RPC| S2[MCP server: Postgres]
```

- **Host** — the AI application the user interacts with.
- **Client** — a connector inside the host, one per server.
- **Server** — exposes capabilities from a service.

What a server can expose:

| Primitive | Controlled by | Example |
|---|---|---|
| **Tools** | The model (it decides to call them) | `create_issue`, `run_query` |
| **Resources** | The application (attached as context) | Files, database schemas, documents |
| **Prompts** | The user (chosen templates) | "/summarize-pr" |

Clients can also offer capabilities to servers, such as **sampling** (the server asks the host's LLM for a completion) and **elicitation** (ask the user for input).

Transport: messages are **JSON-RPC 2.0** over **stdio** (local servers launched as subprocesses) or **Streamable HTTP** (remote servers, with OAuth-based authorization).

## Pitfalls

- **Security is your job.** An MCP server is code with your permissions. Only install trusted servers; a malicious or compromised one can exfiltrate data.
- **Tool poisoning** — tool descriptions are read by the model and can contain hidden instructions. Review them.
- **Too many servers** flood the context with tool definitions; enable only what a task needs.
- **Confused-deputy and token-passthrough risks** in remote servers — follow the spec's security best practices.

## Related

- [Tool use & function calling](../03-agents/tool-use.md) · [Agent-to-Agent protocol](agent-to-agent-protocol.md) · [Prompt injection](../07-safety/prompt-injection.md)

## References

1. Anthropic, 2024. *Introducing the Model Context Protocol.* https://www.anthropic.com/news/model-context-protocol
2. Model Context Protocol — official site and specification. https://modelcontextprotocol.io
3. MCP GitHub organization (SDKs, reference servers). https://github.com/modelcontextprotocol
4. Hou et al., 2025. *Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions.* https://arxiv.org/abs/2503.23278

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
