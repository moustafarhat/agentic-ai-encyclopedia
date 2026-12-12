---
title: Agent Benchmarks
title_ar: معايير تقييم الوكلاء
order: 2
level: intermediate
summary: Benchmarks where models must act over many steps in real environments — fixing repos, browsing, using computers, serving customers.
---

# Agent Benchmarks

🌐 **English** · [العربية](../../ar/06-evaluation/agent-benchmarks.md)

> **TL;DR** — Agent benchmarks test whether a model can **complete tasks** — not just answer questions — by taking many actions in an environment: a code repository, a website, a desktop, a simulated customer. Success is checked by the end state (tests pass, the order was placed correctly), not by matching text.

## The idea

A model can ace multiple-choice exams and still fail to book a flight, because agents must plan, use tools correctly, recover from errors and stay on track over dozens of steps. Agent benchmarks measure that whole loop.

## How it works

| Benchmark | Environment | Task | Success check |
|---|---|---|---|
| **SWE-bench** (+ Verified, Multimodal…) | Real Python GitHub repos | Resolve a real issue | Hidden unit tests pass |
| **Terminal-Bench** | Linux terminal in a container | Sysadmin, coding, data tasks | Scripted checks |
| **WebArena** | Self-hosted realistic websites (shop, forum, GitLab, maps) | Multi-step web tasks | Functional state checks |
| **OSWorld** | Full Ubuntu/Windows/macOS desktops | Real computer tasks across apps | Execution-based scripts |
| **GAIA** | Web + tools | Questions requiring browsing, files, reasoning | Exact final answer |
| **τ-bench** (tau-bench) | Simulated user + domain APIs (airline, retail) + policies | Customer-service conversations | Final database state; `pass^k` measures consistency across k runs |
| **AgentBench** | 8 environments (OS, DB, games, web…) | Mixed | Per-environment |
| **METR time horizons** | Software & research tasks | Tasks of varying human duration | Length of tasks agents complete 50% of the time |

Notes on what these teach us:

- **SWE-bench Verified** is a human-validated subset (500 tasks) created to remove ambiguous or unsolvable issues.
- **τ-bench's `pass^k`** captures reliability: an agent that succeeds 60% of the time may succeed on *all 8* attempts far less often.
- **METR** found the length of tasks that frontier agents can complete has been doubling roughly every 7 months — a striking trend measure.

## Pitfalls

- **Scaffold matters as much as model** — the same model scores very differently with different tools and prompts. Compare systems, not just models.
- **Contamination** of public repos and issues.
- **Cost and time are rarely reported** — a 2% gain at 10× cost may not be worth it.
- **Benchmark ≠ your workflow** — build task-specific evals from your own logs ([Agent evaluation](agent-evaluation.md)).

## Related

- [Benchmarks](benchmarks.md) · [Agent evaluation](agent-evaluation.md) · [Code agents](../03-agents/code-agents.md) · [Computer & browser use](../03-agents/computer-use.md)

## References

1. Jimenez et al., 2023. *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* https://arxiv.org/abs/2310.06770
2. OpenAI, 2024. *Introducing SWE-bench Verified.* https://openai.com/index/introducing-swe-bench-verified/
3. Zhou et al., 2023. *WebArena: A Realistic Web Environment for Building Autonomous Agents.* https://arxiv.org/abs/2307.13854
4. Xie et al., 2024. *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments.* https://arxiv.org/abs/2404.07972
5. Mialon et al., 2023. *GAIA: a benchmark for General AI Assistants.* https://arxiv.org/abs/2311.12983
6. Yao et al., 2024. *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains.* https://arxiv.org/abs/2406.12045
7. Liu et al., 2023. *AgentBench: Evaluating LLMs as Agents.* https://arxiv.org/abs/2308.03688
8. Kwa et al. (METR), 2025. *Measuring AI Ability to Complete Long Tasks.* https://arxiv.org/abs/2503.14499

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
