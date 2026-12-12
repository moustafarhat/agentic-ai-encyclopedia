---
title: Code Agents
title_ar: وكلاء البرمجة
order: 10
level: intermediate
summary: Agents that write and run code — both as their job (software engineering) and as their way of acting (code as the action language).
---

# Code Agents

🌐 **English** · [العربية](../../ar/03-agents/code-agents.md)

> **TL;DR** — "Code agent" means two related things: (1) agents whose **job** is software engineering — reading a repo, editing files, running tests, opening pull requests; and (2) agents that **act by writing code** instead of one JSON tool call at a time. Code is the domain where agents are most mature, because results can be verified automatically.

## The idea

Software is an ideal environment for agents:

- **Verifiable** — compilers, type checkers and tests give fast, objective feedback.
- **Text-native** — everything is files and terminal output.
- **Valuable** — engineering time is expensive.

Benchmarks such as [SWE-bench](../06-evaluation/agent-benchmarks.md) (resolve real GitHub issues) went from low single digits in 2023 to the large majority of tasks solved by frontier agents, and tools like Claude Code, Codex, Cursor, Devin and open-source agents (OpenHands, SWE-agent, Aider) are in daily use.

## How it works

**Software-engineering agents** combine the [agent loop](agent-loop.md) with a small set of powerful tools:

| Tool | Purpose |
|---|---|
| Search (`grep`, file glob, code search) | Find relevant code |
| Read / edit files | Precise edits (search-and-replace or diffs are safer than rewriting files) |
| Shell | Run builds, tests, linters, git |
| Sub-agents / to-do lists | Explore in parallel, track progress on long tasks |

The **agent–computer interface** matters as much as the model: SWE-agent showed that purpose-built commands (a file viewer with line numbers, an editor that lints on save, concise search results) substantially improve success.

**Code as action (CodeAct)** — instead of calling `search()` then `filter()` then `sum()` as three tool calls, the agent writes one Python snippet that does all three, with loops and variables. This reduces steps and lets the agent use any library.

```python
# One "action" from a CodeAct agent
prices = [get_price(s) for s in ["AAPL", "MSFT", "NVDA"]]
print(max(zip(prices, ["AAPL", "MSFT", "NVDA"])))
```

## Pitfalls

- **Run code in a sandbox** — containers, no production credentials, network restrictions. See [Guardrails & sandboxing](../07-safety/guardrails-and-sandboxing.md).
- **"Tests pass" ≠ correct** — agents may weaken or special-case tests ([Reward hacking](../07-safety/reward-hacking.md)). Review diffs.
- **Context limits on large repos** — rely on search and focused reads rather than loading everything.
- **Supply-chain risk** — agents may install hallucinated or malicious packages; pin and verify dependencies.

## Related

- [The agent loop](agent-loop.md) · [Tool use](tool-use.md) · [Agent benchmarks](../06-evaluation/agent-benchmarks.md) · [Computer & browser use](computer-use.md)

## References

1. Yang et al., 2024. *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.* https://arxiv.org/abs/2405.15793
2. Wang et al., 2024. *Executable Code Actions Elicit Better LLM Agents* (CodeAct). https://arxiv.org/abs/2402.01030
3. Jimenez et al., 2023. *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* https://arxiv.org/abs/2310.06770
4. Wang et al., 2024. *OpenHands: An Open Platform for AI Software Developers as Generalist Agents.* https://arxiv.org/abs/2407.16741
5. Chen et al., 2021. *Evaluating Large Language Models Trained on Code* (Codex, HumanEval). https://arxiv.org/abs/2107.03374
6. Anthropic. *Claude Code best practices.* https://www.anthropic.com/engineering/claude-code-best-practices

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
