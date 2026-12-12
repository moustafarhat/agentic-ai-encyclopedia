---
title: Agent-to-Agent Protocol (A2A)
title_ar: بروتوكول التواصل بين الوكلاء
order: 5
level: intermediate
summary: An open protocol that lets independent agents — built by different vendors on different frameworks — discover each other and collaborate on tasks.
---

# Agent-to-Agent Protocol (A2A)

🌐 **English** · [العربية](../../ar/04-multi-agent/agent-to-agent-protocol.md)

> **TL;DR** — A2A, announced by Google in April 2025 and later donated to the Linux Foundation, standardizes how one agent **discovers** another (via an "Agent Card"), sends it a **task**, and receives progress updates and results. Where [MCP](model-context-protocol.md) connects an agent to its *tools*, A2A connects an agent to *other agents*.

## The idea

Inside a company, the travel agent built on one framework may need to ask the expense agent built by another vendor to file a receipt. Neither should need to know how the other works internally. A2A treats agents as **opaque peers**: you see what they can do, not their prompts, memory or tools.

| | MCP | A2A |
|---|---|---|
| Connects | Agent ↔ tools / data | Agent ↔ agent |
| Counterpart is | A deterministic capability | An autonomous system that reasons |
| Typical interaction | Call a function, get a result | Delegate a task that may take minutes or days, with back-and-forth |

The two are complementary: an agent can use MCP for its tools and A2A to collaborate.

## How it works

```mermaid
sequenceDiagram
    participant C as Client agent
    participant R as Remote agent
    C->>R: GET /.well-known/agent-card.json (Agent Card: skills, endpoint, auth)
    C->>R: send message → creates Task
    R-->>C: status updates (working / input-required) via streaming or push
    R-->>C: Artifacts (results) + status: completed
```

- **Agent Card** — a JSON document describing the agent's name, skills, endpoint, supported modalities and authentication requirements.
- **Task** — the unit of work, with a lifecycle (submitted → working → input-required → completed / failed / canceled).
- **Messages and Parts** — conversation turns made of text, files or structured data.
- **Artifacts** — the outputs a task produces.
- Built on familiar web standards: HTTP, JSON-RPC 2.0, Server-Sent Events for streaming, and standard enterprise authentication.

## Pitfalls

- **Young ecosystem** — the specification and tooling are still evolving; check the current version.
- **Trust between agents** — a remote agent's output is untrusted input; authenticate peers and limit what they can trigger.
- **Not every problem needs it** — agents inside one codebase can usually call each other directly.

## Related

- [Model Context Protocol](model-context-protocol.md) · [Multi-agent systems](multi-agent-systems.md) · [Tool use](../03-agents/tool-use.md)

## References

1. Google Developers Blog, 2025. *Announcing the Agent2Agent Protocol (A2A).* https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
2. A2A Protocol — specification and documentation. https://a2a-protocol.org
3. A2A GitHub repository. https://github.com/a2aproject/A2A
4. Linux Foundation, 2025. *Linux Foundation Launches the Agent2Agent Protocol Project.* https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
