---
title: Planning & Task Decomposition
title_ar: التخطيط وتفكيك المهام
order: 6
level: intermediate
summary: Breaking a goal into ordered sub-tasks before (or while) acting, and revising the plan as reality pushes back.
---

# Planning & Task Decomposition

🌐 **English** · [العربية](../../ar/03-agents/planning.md)

> **TL;DR** — Long tasks go better when the agent first writes a plan — a list of sub-goals — then executes and updates it. Planning reduces wandering, makes progress visible, and lets cheaper models or parallel workers execute individual steps.

## The idea

[ReAct](react.md) decides one step at a time. That works for short tasks but drifts on long ones: the agent forgets the overall goal or repeats work. An explicit plan acts as a map and a checklist.

## How it works

Common patterns:

| Pattern | How it works | Good for |
|---|---|---|
| **Plan-and-Solve / Plan-and-Execute** | A planner writes all steps; an executor runs them; the planner revises after each step or on failure. | Multi-step tasks with clear structure |
| **Least-to-most** | Decompose into easier sub-problems, solve them in order, feed each answer into the next. | Compositional reasoning |
| **ReWOO** | Plan all tool calls up front with placeholders (`#E1`, `#E2`), run them, then solve. Fewer LLM calls. | Predictable tool chains |
| **LLMCompiler** | Plan a dependency graph (DAG) of tool calls and run independent ones in parallel. | Latency-sensitive pipelines |
| **Hierarchical / orchestrator** | A lead agent splits work and delegates to [sub-agents](../04-multi-agent/orchestrator-subagents.md). | Broad research, large codebases |
| **To-do list in context** | The agent keeps and updates a checklist file or tool as it works. | Long coding/agentic sessions |

```mermaid
flowchart TB
    G[Goal] --> P[Planner: step 1…n]
    P --> E1[Execute step 1] --> E2[Execute step 2] --> E3[…]
    E2 -->|unexpected result| RP[Re-plan]
    RP --> E3
```

Classical AI planning (STRIPS, PDDL) can also be combined with LLMs: the LLM translates a goal into a formal problem, and a symbolic planner solves it with guarantees.

## Pitfalls

- **Plans go stale** — the world rarely matches the plan; always allow re-planning.
- **Over-planning** — detailed plans for tasks that need exploration waste tokens and can lock in wrong assumptions.
- **LLMs are weak at long-horizon formal planning** on their own; verify plans or pair them with tools.

## Related

- [ReAct](react.md) · [Reflection](reflection.md) · [Tree of Thoughts](../02-reasoning/tree-of-thoughts.md) · [Orchestrator & sub-agents](../04-multi-agent/orchestrator-subagents.md)

## References

1. Wang et al., 2023. *Plan-and-Solve Prompting.* https://arxiv.org/abs/2305.04091
2. Xu et al., 2023. *ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models.* https://arxiv.org/abs/2305.18323
3. Kim et al., 2023. *An LLM Compiler for Parallel Function Calling.* https://arxiv.org/abs/2312.04511
4. Huang et al., 2024. *Understanding the planning of LLM agents: A survey.* https://arxiv.org/abs/2402.02716
5. Valmeekam et al., 2023. *On the Planning Abilities of Large Language Models — A Critical Investigation.* https://arxiv.org/abs/2305.15771
6. Liu et al., 2023. *LLM+P: Empowering Large Language Models with Optimal Planning Proficiency.* https://arxiv.org/abs/2304.11477

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
