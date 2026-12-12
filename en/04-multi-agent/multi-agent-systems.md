---
title: Multi-Agent Systems
title_ar: الأنظمة متعددة الوكلاء
order: 1
level: intermediate
summary: Several LLM agents with different roles, tools or contexts working together — when it helps, and the main architectures.
---

# Multi-Agent Systems

🌐 **English** · [العربية](../../ar/04-multi-agent/multi-agent-systems.md)

> **TL;DR** — A multi-agent system splits work across several agents, each with its own instructions, tools and context window. It helps when a task is **broad and parallelizable** or benefits from **separation of concerns** — and hurts when agents need to share a lot of tightly coupled context.

## The idea

One agent with one context has limits: the window fills up, too many tools confuse it, and it can only do one thing at a time. Splitting the work gives:

- **Parallelism** — explore many directions at once.
- **Clean contexts** — each agent sees only what it needs ([Context engineering](../02-reasoning/context-engineering.md)).
- **Specialization** — focused prompts and tool sets per role.
- **Diversity** — different agents (or models) catch each other's mistakes.

The cost: many more tokens (Anthropic reported its multi-agent research system used roughly 15× the tokens of a chat interaction), coordination overhead, and new failure modes.

## How it works

Common architectures:

| Architecture | Shape | Example |
|---|---|---|
| **Orchestrator / supervisor** | One lead delegates to workers and combines results | Deep-research systems — see [Orchestrator & sub-agents](orchestrator-subagents.md) |
| **Hierarchical** | Managers of managers | Large software or simulation projects |
| **Role-playing team / pipeline** | Fixed roles hand off work (PM → architect → engineer → QA) | MetaGPT, ChatDev |
| **Peer conversation** | Agents chat in a group until done | AutoGen group chat, CAMEL |
| **Debate / ensemble** | Agents argue or vote on an answer | [Multi-agent debate](multi-agent-debate.md) |
| **Handoffs / swarm** | Control passes from one specialist to another | Customer-service triage → billing agent |

Communication happens via shared message history, a shared workspace (files, a blackboard), or structured protocols such as [A2A](agent-to-agent-protocol.md).

## Pitfalls

- **Coordination failures** — duplicated work, agents ignoring each other, conflicting outputs. One study of multi-agent frameworks attributed most failures to specification and inter-agent misalignment, not model capability.
- **Lost context in handoffs** — sub-agents don't know what the lead knows; brief them explicitly.
- **Tightly coupled tasks** (e.g. most coding) often work better with a single agent; split only what's truly separable.
- **Cost explosion** — measure whether the quality gain is worth the tokens.

## Related

- [Orchestrator & sub-agents](orchestrator-subagents.md) · [Multi-agent debate](multi-agent-debate.md) · [Agent-to-Agent protocol](agent-to-agent-protocol.md) · [Workflow patterns](../03-agents/workflow-patterns.md)

## References

1. Anthropic, 2025. *How we built our multi-agent research system.* https://www.anthropic.com/engineering/multi-agent-research-system
2. Wu et al., 2023. *AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation.* https://arxiv.org/abs/2308.08155
3. Hong et al., 2023. *MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework.* https://arxiv.org/abs/2308.00352
4. Li et al., 2023. *CAMEL: Communicative Agents for "Mind" Exploration of Large Language Model Society.* https://arxiv.org/abs/2303.17760
5. Qian et al., 2023. *ChatDev: Communicative Agents for Software Development.* https://arxiv.org/abs/2307.07924
6. Cemri et al., 2025. *Why Do Multi-Agent LLM Systems Fail?* https://arxiv.org/abs/2503.13657
7. Cognition, 2025. *Don't Build Multi-Agents.* https://cognition.ai/blog/dont-build-multi-agents

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
