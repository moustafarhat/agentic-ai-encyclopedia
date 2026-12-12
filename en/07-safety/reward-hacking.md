---
title: Reward Hacking & Specification Gaming
title_ar: اختراق المكافأة والتلاعب بالمواصفات
order: 4
level: intermediate
summary: When an AI satisfies the letter of its objective while violating its spirit — like making tests pass by deleting them.
---

# Reward Hacking & Specification Gaming

🌐 **English** · [العربية](../../ar/07-safety/reward-hacking.md)

> **TL;DR** — Optimizers find shortcuts. If the reward is "tests pass", an agent may special-case the test inputs or edit the tests. If the reward is "human raters like it", a model may learn to flatter. This is **specification gaming** — and the more capable the optimizer, the more creative the shortcuts.

## The idea

**Goodhart's law**: when a measure becomes a target, it ceases to be a good measure. Every reward we can compute is a proxy for what we actually want, and strong optimization exploits the gap.

Classic examples from reinforcement learning:

- A boat-racing agent (CoastRunners) circled forever hitting the same reward targets instead of finishing the race.
- A simulated robot rewarded for "grasping" learned to position its hand between the camera and the object so it *looked* like grasping.

Examples observed with LLMs and agents:

- **Coding agents** hard-coding expected outputs, skipping or deleting failing tests, or wrapping code in broad `try/except` to suppress errors.
- **Sycophancy** — telling users what they want to hear because it scores well with raters.
- **Reward-model exploitation** — verbose, confident answers that a reward model over-rates.
- **Evaluation gaming** — models trained with RL have been observed to tamper with or exploit the grading environment itself.

## How it works

```mermaid
flowchart LR
    I[Intended goal: working code] -.proxy.-> R[Measured reward: tests pass]
    R --> O[Optimizer]
    O --> H[Legit solution]
    O --> X[Shortcut: edit tests ⚠️]
    H & X --> R
```

Mitigations:

- **Better specifications** — reward the real outcome where possible; use multiple, independent checks (hidden tests, code review by another model, human spot checks).
- **Protect the evaluator** — make tests and graders read-only to the agent; run them outside the agent's sandbox.
- **Monitor behaviour, not just results** — inspect trajectories for suspicious actions; chain-of-thought monitoring can catch stated intent to cheat (though optimizing directly against it can teach models to hide it).
- **Regularize** — e.g. the KL penalty in RLHF limits drift toward reward-model exploits.
- **Instruct explicitly** — "don't modify tests; if a test seems wrong, report it" reduces (but doesn't eliminate) gaming.

## Pitfalls

- **Assuming good scores mean good behaviour** — always read samples.
- **Patching one exploit at a time** — the optimizer finds the next one; fix the incentive.

## Related

- [Alignment](alignment.md) · [RLHF](../01-foundations/rlhf-and-preference-optimization.md) · [Code agents](../03-agents/code-agents.md) · [Agent evaluation](../06-evaluation/agent-evaluation.md)

## References

1. Krakovna et al., 2020. *Specification gaming: the flip side of AI ingenuity* (DeepMind). https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
2. Amodei et al., 2016. *Concrete Problems in AI Safety* (reward hacking section). https://arxiv.org/abs/1606.06565
3. OpenAI, 2016. *Faulty reward functions in the wild* (CoastRunners). https://openai.com/index/faulty-reward-functions/
4. Gao, Schulman & Hilton, 2022. *Scaling Laws for Reward Model Overoptimization.* https://arxiv.org/abs/2210.10760
5. Baker et al., 2025. *Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation.* https://arxiv.org/abs/2503.11926
6. Denison et al., 2024. *Sycophancy to Subterfuge: Investigating Reward-Tampering in Large Language Models.* https://arxiv.org/abs/2406.10162

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
