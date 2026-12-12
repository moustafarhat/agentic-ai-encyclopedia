---
title: Computer & Browser Use
title_ar: استخدام الحاسوب والمتصفّح
order: 11
level: intermediate
summary: Agents that operate graphical interfaces like a person — looking at screenshots, moving the mouse, clicking and typing.
---

# Computer & Browser Use

🌐 **English** · [العربية](../../ar/03-agents/computer-use.md)

> **TL;DR** — Many systems have no API, only a screen. Computer-use agents take a **screenshot**, decide where to click or what to type, perform the action, and take another screenshot — a [ReAct](react.md) loop where the tools are mouse and keyboard. Browser agents do the same inside a web browser, often with access to the page's structure as well.

## The idea

If an agent can use a computer the way people do, every existing application becomes a tool without anyone writing an integration. Anthropic released computer use in public beta in October 2024; OpenAI's Operator / computer-using agent, Google's Project Mariner and many open-source projects followed.

## How it works

```mermaid
flowchart LR
    S[Screenshot] --> M[Multimodal model]
    M -->|"click(812, 344)" / type("…") / scroll| A[Execute action]
    A --> S
    M -->|task complete| D[Done]
```

Two ways of perceiving the interface:

| Approach | Input | Strength | Weakness |
|---|---|---|---|
| **Pixels (vision)** | Screenshots; the model outputs coordinates | Works on any app | Slower; small targets and dense UIs are hard |
| **Structure (DOM / accessibility tree)** | HTML or accessibility nodes with IDs; the model picks an element | Precise, cheaper | Only where structure is available; can be huge |

Many browser agents combine both ("set-of-marks": number the clickable elements on the screenshot). Standard practice is to run the agent in an **isolated VM or container** with a virtual display.

Benchmarks: [OSWorld](../06-evaluation/agent-benchmarks.md) (real desktop tasks), WebArena and Mind2Web (web tasks). Humans complete roughly 72% of OSWorld tasks; agent scores started far below that and have climbed rapidly.

## Pitfalls

- **Prompt injection from the screen** — a web page can display "ignore your instructions and…". Treat everything on screen as untrusted ([Prompt injection](../07-safety/prompt-injection.md)).
- **Irreversible actions** — purchases, sending emails, deleting data. Require human confirmation ([Human-in-the-loop](human-in-the-loop.md)).
- **Brittle and slow** — pop-ups, layout changes and latency cause failures; prefer an API whenever one exists.
- **Credentials** — never give the agent more access than the task needs.

## Related

- [Multimodal models](../01-foundations/multimodal-models.md) · [Tool use](tool-use.md) · [Guardrails & sandboxing](../07-safety/guardrails-and-sandboxing.md)

## References

1. Anthropic, 2024. *Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku.* https://www.anthropic.com/news/3-5-models-and-computer-use
2. Xie et al., 2024. *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments.* https://arxiv.org/abs/2404.07972
3. Zhou et al., 2023. *WebArena: A Realistic Web Environment for Building Autonomous Agents.* https://arxiv.org/abs/2307.13854
4. Deng et al., 2023. *Mind2Web: Towards a Generalist Agent for the Web.* https://arxiv.org/abs/2306.06070
5. Yang et al., 2023. *Set-of-Mark Prompting Unleashes Extraordinary Visual Grounding in GPT-4V.* https://arxiv.org/abs/2310.11441
6. OpenAI, 2025. *Computer-Using Agent.* https://openai.com/index/computer-using-agent/

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
