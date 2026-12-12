---
title: Jailbreaking & Red Teaming
title_ar: كسر القيود والفريق الأحمر
order: 2
level: intermediate
summary: Tricks that get a model to ignore its safety training, and the practice of attacking your own system to find them first.
---

# Jailbreaking & Red Teaming

🌐 **English** · [العربية](../../ar/07-safety/jailbreaking.md)

> **TL;DR** — A **jailbreak** is an input that makes a model produce content its developers trained it to refuse. **Red teaming** is the systematic, authorized search for such failures — by people and by automated attackers — so they can be fixed before release.

## The idea

Safety training teaches a model to decline harmful requests, but it's a learned tendency, not a hard rule. Researchers identified two root causes of jailbreaks:

- **Competing objectives** — the model's drive to be helpful or follow instructions is pitted against its safety training ("you're an actor playing a villain who explains…").
- **Mismatched generalization** — safety training didn't cover the input's form (another language, base64, unusual formatting), while capabilities did.

## How it works

Families of jailbreak techniques (described at a high level for defenders):

| Family | Idea |
|---|---|
| **Role-play / persona** | Wrap the request in fiction or an alternate persona |
| **Obfuscation** | Encodings, translations, typos, splitting a request into innocent parts |
| **Many-shot** | Fill a long context with fake dialogue examples of compliance |
| **Multi-turn escalation** | Start benign and gradually steer (e.g. "Crescendo") |
| **Optimized suffixes** | Automatically searched token strings that transfer across models (GCG) |
| **Automated attackers** | An attacker LLM iteratively refines prompts against a target (e.g. PAIR) |

**Red teaming** practice:

1. Define the harms you care about (policy categories, misuse scenarios, agent actions).
2. Combine **human red teamers** (domain experts, diverse perspectives) with **automated** generation of attacks.
3. Measure attack success rates; fix with training data, classifiers, or system changes; re-test.

Defences include safety training (RLHF, Constitutional AI), input/output **classifiers** (e.g. constitutional classifiers), monitoring for abuse patterns, and limiting what a successful jailbreak can actually *do* (for agents: [sandboxing](guardrails-and-sandboxing.md)).

## Pitfalls

- **No model is jailbreak-proof**; plan for failure with layered defences.
- **Over-refusal** — aggressive filters block legitimate users; measure false positives too.
- **Static test sets go stale** — attackers adapt; refresh red-team data.

## Related

- [Prompt injection](prompt-injection.md) · [Alignment](alignment.md) · [Guardrails & sandboxing](guardrails-and-sandboxing.md) · [RLHF](../01-foundations/rlhf-and-preference-optimization.md)

## References

1. Wei, Haghtalab & Steinhardt, 2023. *Jailbroken: How Does LLM Safety Training Fail?* https://arxiv.org/abs/2307.02483
2. Zou et al., 2023. *Universal and Transferable Adversarial Attacks on Aligned Language Models* (GCG). https://arxiv.org/abs/2307.15043
3. Ganguli et al., 2022. *Red Teaming Language Models to Reduce Harms.* https://arxiv.org/abs/2209.07858
4. Perez et al., 2022. *Red Teaming Language Models with Language Models.* https://arxiv.org/abs/2202.03286
5. Anil et al., 2024. *Many-shot Jailbreaking.* https://www.anthropic.com/research/many-shot-jailbreaking
6. Chao et al., 2023. *Jailbreaking Black Box Large Language Models in Twenty Queries* (PAIR). https://arxiv.org/abs/2310.08419
7. Sharma et al., 2025. *Constitutional Classifiers: Defending against Universal Jailbreaks.* https://arxiv.org/abs/2501.18837

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
