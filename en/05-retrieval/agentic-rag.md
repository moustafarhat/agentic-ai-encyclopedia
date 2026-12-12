---
title: Agentic RAG
title_ar: الاسترجاع الوكيلي
order: 6
level: intermediate
summary: Retrieval driven by an agent that decides when to search, what to search for, whether results are good enough, and when to stop.
---

# Agentic RAG

🌐 **English** · [العربية](../../ar/05-retrieval/agentic-rag.md)

> **TL;DR** — Classic [RAG](retrieval-augmented-generation.md) retrieves once, then answers. Agentic RAG puts retrieval inside an [agent loop](../03-agents/agent-loop.md): search is a **tool**, and the model decides whether to search, reformulates queries, judges the results, searches again, and only then answers. This is how "deep research" systems work.

## The idea

One-shot retrieval fails when the first query is poor, the answer needs several hops ("Who is the CEO of the company that acquired X?"), or the knowledge isn't in the index at all. A human researcher would iterate; agentic RAG lets the model do the same.

## How it works

```mermaid
flowchart LR
    Q[Question] --> D{Need to search?}
    D -- no --> A[Answer]
    D -- yes --> S[Search tool: query]
    S --> J{Results relevant and sufficient?}
    J -- no: refine / other source --> S
    J -- yes --> A
```

Notable approaches:

| Method | Idea |
|---|---|
| **Self-RAG** | The model is trained to emit special tokens deciding *whether* to retrieve and to critique whether passages are relevant and whether its answer is supported. |
| **Corrective RAG (CRAG)** | A lightweight evaluator grades retrieved documents; if they're poor, the system falls back to web search or rewrites the query. |
| **Adaptive RAG** | Route by question complexity: no retrieval, single-step, or multi-step. |
| **IRCoT / iterative retrieval** | Interleave [chain-of-thought](../02-reasoning/chain-of-thought.md) steps with retrieval, using each reasoning step to guide the next search. |
| **Deep research agents** | An [orchestrator](../04-multi-agent/orchestrator-subagents.md) plans, runs many searches (often in parallel sub-agents) across web and internal sources, and writes a cited report. |

Tools an agentic RAG system may have: vector search, keyword search, web search, SQL over structured data, and "read full document".

## Pitfalls

- **Latency and cost** — many search and LLM calls per question.
- **Search loops** — the agent keeps searching without converging; set budgets and stopping criteria.
- **Source quality** — the agent must weigh authoritative over low-quality sources; give guidance.
- **Citations must be verified** — make sure every claim maps to retrieved text.

## Related

- [RAG](retrieval-augmented-generation.md) · [ReAct](../03-agents/react.md) · [Query transformation](query-transformation.md) · [Orchestrator & sub-agents](../04-multi-agent/orchestrator-subagents.md)

## References

1. Asai et al., 2023. *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection.* https://arxiv.org/abs/2310.11511
2. Yan et al., 2024. *Corrective Retrieval Augmented Generation.* https://arxiv.org/abs/2401.15884
3. Jeong et al., 2024. *Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity.* https://arxiv.org/abs/2403.14403
4. Trivedi et al., 2022. *Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions* (IRCoT). https://arxiv.org/abs/2212.10509
5. Singh et al., 2025. *Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG.* https://arxiv.org/abs/2501.09136

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
