---
title: Reflection & Self-Critique
title_ar: التأمل الذاتي والنقد الذاتي
order: 7
level: intermediate
summary: The agent reviews its own output or failed attempt, writes feedback, and tries again — improving without any retraining.
---

# Reflection & Self-Critique

🌐 **English** · [العربية](../../ar/03-agents/reflection.md)

> **TL;DR** — Generate → critique → revise. A model (the same one or another) reviews a draft or a failed attempt, writes specific feedback, and that feedback is used on the next try. Works best when there is an **external signal** — failing tests, error messages, a checker — to reflect on.

## The idea

People rarely get things right on the first draft; they review and fix. LLMs can do the same, and because feedback is just text placed in the context, improvement happens **without updating weights** — sometimes called "verbal reinforcement learning".

## How it works

**Self-Refine** (single task, iterative):

```mermaid
flowchart LR
    G[Generate draft] --> C[Critique: what's wrong?]
    C --> R[Refine using critique]
    R --> C
    C -->|good enough| D[Done]
```

**Reflexion** (across attempts, with memory):

1. The agent attempts a task (e.g. writes code).
2. An evaluator gives a signal (tests fail: `AssertionError on input []`).
3. The agent writes a **reflection**: "I didn't handle empty lists; next time check length first."
4. Reflections are stored in memory and included in the next attempt.

In the paper, this raised HumanEval coding pass@1 from 80% (GPT-4 baseline) to 91%.

**Evaluator–optimizer workflow** — the same idea as an architecture: one LLM produces, another evaluates against criteria, loop until approved. See [Workflow patterns](workflow-patterns.md).

## Pitfalls

- **Self-critique without ground truth is weak.** Studies found models often can't find their own reasoning errors and may "fix" correct answers into wrong ones. Prefer external signals (tests, compilers, retrieval, a different model).
- **Endless polishing** — cap iterations; stop when the critic has no substantive issues.
- **Generic critiques** ("could be clearer") don't help; ask for specific, actionable problems.

## Related

- [Planning](planning.md) · [Workflow patterns](workflow-patterns.md) · [LLM-as-a-judge](../06-evaluation/llm-as-a-judge.md) · [Agent memory](agent-memory.md)

## References

1. Shinn et al., 2023. *Reflexion: Language Agents with Verbal Reinforcement Learning.* https://arxiv.org/abs/2303.11366
2. Madaan et al., 2023. *Self-Refine: Iterative Refinement with Self-Feedback.* https://arxiv.org/abs/2303.17651
3. Huang et al., 2023. *Large Language Models Cannot Self-Correct Reasoning Yet.* https://arxiv.org/abs/2310.01798
4. Gou et al., 2023. *CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing.* https://arxiv.org/abs/2305.11738
5. Chen et al., 2023. *Teaching Large Language Models to Self-Debug.* https://arxiv.org/abs/2304.05128

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
