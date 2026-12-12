---
title: Tree of Thoughts (ToT)
title_ar: شجرة الأفكار
order: 6
level: advanced
summary: Explore many partial solutions as a search tree, evaluate them, and backtrack from dead ends — deliberate problem solving with an LLM.
---

# Tree of Thoughts (ToT)

🌐 **English** · [العربية](../../ar/02-reasoning/tree-of-thoughts.md)

> **TL;DR** — [Chain-of-thought](chain-of-thought.md) follows one line of reasoning. Tree of Thoughts branches: it proposes several next steps, has the model judge which look promising, and searches (breadth-first or depth-first) with the ability to **backtrack**.

## The idea

Humans solve puzzles by trying an approach, noticing it won't work, and going back. Plain left-to-right generation can't do that — one early mistake dooms the whole answer. ToT wraps the LLM in a classic search algorithm so it can explore alternatives.

On the "Game of 24" puzzle, the original paper reported GPT-4 solving 4% of problems with CoT versus 74% with ToT.

## How it works

```mermaid
flowchart TB
    R[Problem] --> A[Thought A · score 0.8]
    R --> B[Thought B · score 0.3]
    R --> C[Thought C · score 0.6]
    A --> A1[A1 · 0.9]
    A --> A2[A2 · 0.2 ✗ prune]
    C --> C1[C1 · 0.5]
    A1 --> S[✓ Solution]
```

Four design choices:

1. **Thought decomposition** — what one step is (an equation, a paragraph plan, a move).
2. **Thought generator** — sample or propose *k* candidate next steps.
3. **State evaluator** — the LLM rates each partial state ("sure / maybe / impossible") or votes between them.
4. **Search algorithm** — BFS keeps the best *b* states per level; DFS goes deep and backtracks on low scores.

Related approaches: **Graph of Thoughts** (merge and refine thoughts, not just branch), and **LATS** (Language Agent Tree Search), which applies Monte-Carlo tree search to [agents](../03-agents/ai-agent.md) acting in an environment.

## Pitfalls

- **Expensive** — many LLM calls per problem. Use for hard, verifiable problems, not everyday chat.
- **Evaluator quality is the bottleneck** — if the model can't judge partial progress, search doesn't help.
- **Largely absorbed by reasoning models** — models trained with RL now explore and backtrack *inside* a single long chain of thought; explicit ToT is still useful when you need control or an external verifier.

## Related

- [Chain-of-thought](chain-of-thought.md) · [Self-consistency](self-consistency.md) · [Planning](../03-agents/planning.md) · [Reasoning models](reasoning-models-and-test-time-compute.md)

## References

1. Yao et al., 2023. *Tree of Thoughts: Deliberate Problem Solving with Large Language Models.* https://arxiv.org/abs/2305.10601
2. Besta et al., 2023. *Graph of Thoughts: Solving Elaborate Problems with Large Language Models.* https://arxiv.org/abs/2308.09687
3. Zhou et al., 2023. *Language Agent Tree Search Unifies Reasoning, Acting, and Planning in Language Models* (LATS). https://arxiv.org/abs/2310.04406
4. Long, 2023. *Large Language Model Guided Tree-of-Thought.* https://arxiv.org/abs/2305.08291

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
