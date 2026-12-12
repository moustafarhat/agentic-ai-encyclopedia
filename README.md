<div align="center">

<img src="docs/social-preview.png" alt="Agentic AI Encyclopedia" width="100%">

# Agentic AI Encyclopedia

**Every core concept behind LLMs and AI agents — explained clearly, drawn as diagrams, and linked to the original papers.**
<br>In English and Arabic · كل مفاهيم الذكاء الاصطناعي والوكلاء، بالعربية والإنجليزية

[![Concepts](https://img.shields.io/badge/concepts-58-7c9cff)](#-the-encyclopedia)
[![Languages](https://img.shields.io/badge/languages-English%20%7C%20العربية-a78bfa)](README.ar.md)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-c084fc)](LICENSE)
[![Validate](https://github.com/moustafarhat/agentic-ai-encyclopedia/actions/workflows/validate.yml/badge.svg)](https://github.com/moustafarhat/agentic-ai-encyclopedia/actions/workflows/validate.yml)
[![GitHub stars](https://img.shields.io/github/stars/moustafarhat/agentic-ai-encyclopedia?style=social)](https://github.com/moustafarhat/agentic-ai-encyclopedia/stargazers)

[**Start reading →**](en/03-agents/ai-agent.md) &nbsp;·&nbsp; [**اقرأ بالعربية**](README.ar.md) &nbsp;·&nbsp; [Learning paths](#-learning-paths) &nbsp;·&nbsp; [Glossary EN↔AR](GLOSSARY.md) &nbsp;·&nbsp; [All references](REFERENCES.md)

</div>

---

## Why this exists

The vocabulary of AI moves faster than anyone can read papers. *ReAct, MCP, RAG, test-time compute, context engineering, reward hacking…* — you hear the words daily, but finding one clear, trustworthy explanation of each is hard.

- **One page per concept, same structure every time** — TL;DR → the idea → how it works → pitfalls → related → references. Read one in five minutes.
- **Diagrams, not walls of text** — most entries have a Mermaid diagram, table or code snippet that GitHub renders inline.
- **Every claim is traceable** — each entry cites the original paper, spec or engineering post. [All 250+ sources in one list.](REFERENCES.md)
- **Honest about failure modes** — every entry has a *Pitfalls* section, because knowing when a technique breaks is what separates a demo from production.
- **Fully bilingual** — every concept exists in English **and** Arabic, with a shared [EN↔AR glossary](GLOSSARY.md) of standard terminology. As far as we know it's the most complete open Arabic reference on agentic AI.
- **Linked like a wiki** — concepts link to each other, so you can start anywhere and follow your curiosity.

## 🗺️ The map

```mermaid
flowchart LR
    F[🧱 Foundations<br>LLMs, tokens, attention,<br>training, inference] --> R[🧠 Reasoning<br>prompting, CoT,<br>reasoning models, context]
    R --> A[🤖 Agents<br>tools, loop, ReAct,<br>planning, memory]
    A --> M[👥 Multi-agent<br>orchestration,<br>MCP, A2A]
    K[📚 Retrieval<br>RAG, vectors,<br>GraphRAG] --> A
    A --> E[📏 Evaluation<br>benchmarks, judges, evals]
    A --> S[🛡️ Safety<br>injection, alignment,<br>sandboxing]
    E --> P[🚀 Production<br>cost, tracing,<br>frameworks]
    S --> P
```

## 🧭 Learning paths

Not sure where to start? Pick a path and read in order.

| Path | For | Read in this order |
|---|---|---|
| 🟢 **First steps** | Curious about how ChatGPT-style models and agents work | [LLM](en/01-foundations/large-language-model.md) → [Tokenization](en/01-foundations/tokenization.md) → [Context window](en/01-foundations/context-window.md) → [Hallucination](en/01-foundations/hallucination.md) → [Prompt engineering](en/02-reasoning/prompt-engineering.md) → [AI agent](en/03-agents/ai-agent.md) → [RAG](en/05-retrieval/retrieval-augmented-generation.md) |
| 🛠️ **Agent builder** | Developers shipping agents | [AI agent](en/03-agents/ai-agent.md) → [Agent loop](en/03-agents/agent-loop.md) → [Tool use](en/03-agents/tool-use.md) → [Workflow patterns](en/03-agents/workflow-patterns.md) → [Context engineering](en/02-reasoning/context-engineering.md) → [MCP](en/04-multi-agent/model-context-protocol.md) → [Agent evaluation](en/06-evaluation/agent-evaluation.md) → [Prompt injection](en/07-safety/prompt-injection.md) → [Observability](en/08-production/observability.md) |
| 📚 **RAG engineer** | Building search & knowledge assistants | [Embeddings](en/01-foundations/embeddings.md) → [RAG](en/05-retrieval/retrieval-augmented-generation.md) → [Chunking](en/05-retrieval/chunking.md) → [Vector databases](en/05-retrieval/vector-databases.md) → [Hybrid search](en/05-retrieval/hybrid-search-and-reranking.md) → [Query transformation](en/05-retrieval/query-transformation.md) → [Agentic RAG](en/05-retrieval/agentic-rag.md) → [GraphRAG](en/05-retrieval/graph-rag.md) |
| 🔬 **Researcher** | Understanding how models are trained and reason | [Transformer](en/01-foundations/transformer-and-attention.md) → [Scaling laws](en/01-foundations/pretraining-and-scaling-laws.md) → [RLHF](en/01-foundations/rlhf-and-preference-optimization.md) → [Chain-of-thought](en/02-reasoning/chain-of-thought.md) → [Reasoning models](en/02-reasoning/reasoning-models-and-test-time-compute.md) → [Interpretability](en/07-safety/interpretability.md) |
| 🛡️ **Safety & security** | Keeping agents safe in the real world | [Prompt injection](en/07-safety/prompt-injection.md) → [Jailbreaking](en/07-safety/jailbreaking.md) → [Guardrails & sandboxing](en/07-safety/guardrails-and-sandboxing.md) → [Human-in-the-loop](en/03-agents/human-in-the-loop.md) → [Reward hacking](en/07-safety/reward-hacking.md) → [Alignment](en/07-safety/alignment.md) |

## 📖 The encyclopedia

<!-- INDEX:START -->
### Foundations of LLMs

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [Large Language Model (LLM)](en/01-foundations/large-language-model.md) | النموذج اللغوي الكبير | 🟢 Beginner | A neural network trained to predict the next token, which turns out to be enough to write, translate, code and reason. |
| [Tokenization](en/01-foundations/tokenization.md) | الترميز إلى وحدات (التقطيع) | 🟢 Beginner | How text is chopped into the sub-word units (tokens) that a model actually reads, counts and bills by. |
| [Embeddings](en/01-foundations/embeddings.md) | التضمينات (المتجهات الدلالية) | 🟢 Beginner | Lists of numbers that place words, sentences or images in a space where similar meanings sit close together. |
| [Transformer & Attention](en/01-foundations/transformer-and-attention.md) | المحوِّل وآلية الانتباه | 🟡 Intermediate | The architecture behind nearly every modern LLM; attention lets every token look at every other token to decide what matters. |
| [Context Window](en/01-foundations/context-window.md) | نافذة السياق | 🟢 Beginner | The maximum number of tokens a model can see at once — its entire working memory for a single request. |
| [Sampling & Temperature](en/01-foundations/sampling-and-temperature.md) | أخذ العيّنات ودرجة الحرارة | 🟢 Beginner | How the model picks one token from its probability distribution, and the knobs (temperature, top-p, top-k) that control randomness. |
| [Hallucination](en/01-foundations/hallucination.md) | الهلوسة | 🟢 Beginner | When a model states something false or unsupported with full confidence — and the main techniques for reducing it. |
| [Pre-training & Scaling Laws](en/01-foundations/pretraining-and-scaling-laws.md) | التدريب المسبق وقوانين التوسّع | 🟡 Intermediate | Loss falls predictably as you add parameters, data and compute — the empirical rule that drove the race to bigger models. |
| [Fine-tuning & LoRA](en/01-foundations/fine-tuning-and-lora.md) | الضبط الدقيق وتقنية LoRA | 🟡 Intermediate | Continuing training on your own examples to specialize a model; LoRA does it cheaply by learning small add-on matrices. |
| [RLHF & Preference Optimization](en/01-foundations/rlhf-and-preference-optimization.md) | التعلّم المعزَّز من الملاحظات البشرية وتحسين التفضيلات | 🔴 Advanced | Training a model on which answers people (or AI judges) prefer, so it becomes helpful, honest and harmless rather than just fluent. |
| [Multimodal Models](en/01-foundations/multimodal-models.md) | النماذج متعددة الوسائط | 🟡 Intermediate | Models that read (and sometimes produce) images, audio and video as well as text, usually by turning every modality into tokens. |
| [Mixture of Experts (MoE)](en/01-foundations/mixture-of-experts.md) | خليط الخبراء | 🔴 Advanced | A model with many expert sub-networks where each token only uses a few, giving the capacity of a huge model at a fraction of the compute. |
| [Quantization & Distillation](en/01-foundations/quantization-and-distillation.md) | التكميم والتقطير | 🟡 Intermediate | Two ways to make models smaller and cheaper — store weights in fewer bits, or train a small student to imitate a big teacher. |
| [Inference Optimization](en/01-foundations/inference-optimization.md) | تحسين الاستدلال (التشغيل) | 🔴 Advanced | The engineering that makes generation fast and cheap — KV cache, batching, PagedAttention and speculative decoding. |

### Prompting & Reasoning

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [Prompt Engineering](en/02-reasoning/prompt-engineering.md) | هندسة التلقين (هندسة الأوامر) | 🟢 Beginner | Writing instructions that reliably get the output you want — clear goals, context, examples and an explicit format. |
| [In-Context Learning (Few-Shot)](en/02-reasoning/in-context-learning.md) | التعلّم ضمن السياق (التعلّم بأمثلة قليلة) | 🟢 Beginner | A model picks up a new task from a few examples placed in the prompt — no training, no weight updates. |
| [Chain-of-Thought (CoT)](en/02-reasoning/chain-of-thought.md) | سلسلة الأفكار (التفكير خطوة بخطوة) | 🟢 Beginner | Asking the model to reason step by step before answering, which sharply improves maths, logic and multi-step problems. |
| [Structured Outputs](en/02-reasoning/structured-outputs.md) | المخرجات المهيكلة | 🟢 Beginner | Making a model return valid JSON (or any schema) every time, so software can consume its answers safely. |
| [Self-Consistency](en/02-reasoning/self-consistency.md) | الاتساق الذاتي | 🟡 Intermediate | Sample several independent reasoning paths and take the majority answer — a simple, strong accuracy boost. |
| [Tree of Thoughts (ToT)](en/02-reasoning/tree-of-thoughts.md) | شجرة الأفكار | 🔴 Advanced | Explore many partial solutions as a search tree, evaluate them, and backtrack from dead ends — deliberate problem solving with an LLM. |
| [Reasoning Models & Test-Time Compute](en/02-reasoning/reasoning-models-and-test-time-compute.md) | نماذج الاستدلال والحوسبة وقت الاختبار | 🟡 Intermediate | Models trained with reinforcement learning to think at length before answering — trading more compute per question for better answers. |
| [Context Engineering](en/02-reasoning/context-engineering.md) | هندسة السياق | 🟡 Intermediate | Deciding what information goes into the model's limited context at each step — the core skill of building reliable agents. |

### Agents

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [AI Agent](en/03-agents/ai-agent.md) | الوكيل الذكي | 🟢 Beginner | An LLM that decides its own next steps — calling tools, observing results and looping — until a goal is reached. |
| [The Agent Loop](en/03-agents/agent-loop.md) | حلقة الوكيل | 🟢 Beginner | The simple cycle at the heart of every agent — think, act with a tool, observe the result, repeat until done. |
| [Tool Use & Function Calling](en/03-agents/tool-use.md) | استخدام الأدوات واستدعاء الدوال | 🟢 Beginner | Letting a model call functions and APIs by emitting structured requests that your code executes. |
| [Agentic Workflow Patterns](en/03-agents/workflow-patterns.md) | أنماط سير العمل الوكيلية | 🟢 Beginner | Five reusable building blocks — chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer — that cover most LLM applications. |
| [ReAct (Reason + Act)](en/03-agents/react.md) | ReAct — الاستدلال ثم الفعل | 🟡 Intermediate | Interleave reasoning traces with tool actions so the model plans, acts, observes and adjusts — the pattern behind most agents. |
| [Planning & Task Decomposition](en/03-agents/planning.md) | التخطيط وتفكيك المهام | 🟡 Intermediate | Breaking a goal into ordered sub-tasks before (or while) acting, and revising the plan as reality pushes back. |
| [Reflection & Self-Critique](en/03-agents/reflection.md) | التأمل الذاتي والنقد الذاتي | 🟡 Intermediate | The agent reviews its own output or failed attempt, writes feedback, and tries again — improving without any retraining. |
| [Agent Memory](en/03-agents/agent-memory.md) | ذاكرة الوكيل | 🟡 Intermediate | How agents remember beyond one context window — working memory, long-term stores, and deciding what to keep and recall. |
| [Human-in-the-Loop](en/03-agents/human-in-the-loop.md) | الإنسان ضمن الحلقة | 🟢 Beginner | Designing where people approve, correct or take over from an agent — balancing autonomy with control. |
| [Code Agents](en/03-agents/code-agents.md) | وكلاء البرمجة | 🟡 Intermediate | Agents that write and run code — both as their job (software engineering) and as their way of acting (code as the action language). |
| [Computer & Browser Use](en/03-agents/computer-use.md) | استخدام الحاسوب والمتصفّح | 🟡 Intermediate | Agents that operate graphical interfaces like a person — looking at screenshots, moving the mouse, clicking and typing. |

### Multi-Agent Systems & Protocols

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [Multi-Agent Systems](en/04-multi-agent/multi-agent-systems.md) | الأنظمة متعددة الوكلاء | 🟡 Intermediate | Several LLM agents with different roles, tools or contexts working together — when it helps, and the main architectures. |
| [Orchestrator & Sub-agents](en/04-multi-agent/orchestrator-subagents.md) | المنسِّق والوكلاء الفرعيون | 🟡 Intermediate | A lead agent plans, spawns focused sub-agents with fresh contexts, and merges their condensed results. |
| [Multi-Agent Debate](en/04-multi-agent/multi-agent-debate.md) | المناظرة بين الوكلاء | 🔴 Advanced | Several model instances propose answers, critique each other over rounds, and converge — improving factuality and reasoning. |
| [Model Context Protocol (MCP)](en/04-multi-agent/model-context-protocol.md) | بروتوكول سياق النموذج | 🟢 Beginner | An open standard for connecting AI applications to tools and data — "USB-C for AI integrations". |
| [Agent-to-Agent Protocol (A2A)](en/04-multi-agent/agent-to-agent-protocol.md) | بروتوكول التواصل بين الوكلاء | 🟡 Intermediate | An open protocol that lets independent agents — built by different vendors on different frameworks — discover each other and collaborate on tasks. |

### Retrieval & Knowledge (RAG)

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [Retrieval-Augmented Generation (RAG)](en/05-retrieval/retrieval-augmented-generation.md) | التوليد المعزَّز بالاسترجاع | 🟢 Beginner | Fetch relevant documents first, then let the model answer using them — fresher, more grounded, citable answers. |
| [Chunking](en/05-retrieval/chunking.md) | التقطيع إلى مقاطع | 🟢 Beginner | Splitting documents into retrievable passages — small enough to be precise, large enough to keep their meaning. |
| [Vector Databases & ANN Search](en/05-retrieval/vector-databases.md) | قواعد البيانات المتجهية والبحث التقريبي عن أقرب جار | 🟡 Intermediate | Stores built to find the nearest embeddings among millions in milliseconds, using approximate nearest-neighbour indexes like HNSW. |
| [Hybrid Search & Reranking](en/05-retrieval/hybrid-search-and-reranking.md) | البحث الهجين وإعادة الترتيب | 🟡 Intermediate | Combine keyword search (BM25) with semantic vector search, then let a stronger model re-score the top results. |
| [Query Transformation](en/05-retrieval/query-transformation.md) | تحويل الاستعلام | 🟡 Intermediate | Rewriting, expanding or decomposing the user's question before searching, so retrieval finds what the user actually needs. |
| [Agentic RAG](en/05-retrieval/agentic-rag.md) | الاسترجاع الوكيلي | 🟡 Intermediate | Retrieval driven by an agent that decides when to search, what to search for, whether results are good enough, and when to stop. |
| [GraphRAG & Knowledge Graphs](en/05-retrieval/graph-rag.md) | الاسترجاع بالرسوم المعرفية (GraphRAG) | 🔴 Advanced | Extract entities and relationships into a knowledge graph so the system can answer questions that span many documents. |

### Evaluation

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [LLM Benchmarks](en/06-evaluation/benchmarks.md) | المعايير القياسية لتقييم النماذج | 🟢 Beginner | Standard test sets (MMLU, GSM8K, HumanEval, GPQA…) used to compare models — what they measure and why scores mislead. |
| [Agent Benchmarks](en/06-evaluation/agent-benchmarks.md) | معايير تقييم الوكلاء | 🟡 Intermediate | Benchmarks where models must act over many steps in real environments — fixing repos, browsing, using computers, serving customers. |
| [LLM-as-a-Judge](en/06-evaluation/llm-as-a-judge.md) | النموذج اللغوي حَكَمًا | 🟡 Intermediate | Using a strong model to grade outputs against a rubric — scalable evaluation for tasks with no single right answer. |
| [Evaluating Agents in Practice (Evals)](en/06-evaluation/agent-evaluation.md) | تقييم الوكلاء عمليًا | 🟡 Intermediate | How to build your own evals — test sets from real cases, outcome and trajectory checks, and a loop that catches regressions. |

### Safety & Security

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [Prompt Injection](en/07-safety/prompt-injection.md) | حقن الأوامر (حقن التلقين) | 🟡 Intermediate | Untrusted text that hijacks a model's instructions — the number-one security risk for agents with tools. |
| [Jailbreaking & Red Teaming](en/07-safety/jailbreaking.md) | كسر القيود والفريق الأحمر | 🟡 Intermediate | Tricks that get a model to ignore its safety training, and the practice of attacking your own system to find them first. |
| [Guardrails & Sandboxing](en/07-safety/guardrails-and-sandboxing.md) | الحواجز الوقائية والعزل (Sandboxing) | 🟡 Intermediate | The deterministic safety layers around a model — input/output checks, permissions and isolated execution — that limit damage when it errs. |
| [Reward Hacking & Specification Gaming](en/07-safety/reward-hacking.md) | اختراق المكافأة والتلاعب بالمواصفات | 🟡 Intermediate | When an AI satisfies the letter of its objective while violating its spirit — like making tests pass by deleting them. |
| [AI Alignment](en/07-safety/alignment.md) | مواءمة الذكاء الاصطناعي | 🟡 Intermediate | Making AI systems pursue the goals their designers and users actually intend — and remain so as they become more capable. |
| [Interpretability](en/07-safety/interpretability.md) | قابلية التفسير | 🔴 Advanced | Opening the black box — finding the features and circuits inside a neural network that explain what it computes. |

### Production

| Concept | العربية | Level | In one line |
|---|---|---|---|
| [Agent Frameworks](en/08-production/agent-frameworks.md) | أُطر بناء الوكلاء | 🟢 Beginner | A map of the libraries for building agents — what they abstract, how they differ, and when to use none at all. |
| [Cost & Latency Optimization](en/08-production/cost-and-latency-optimization.md) | تحسين الكلفة وزمن الاستجابة | 🟡 Intermediate | Practical levers for making LLM apps cheaper and faster — prompt caching, model routing, batching, streaming and shorter contexts. |
| [Observability & Tracing](en/08-production/observability.md) | المراقبة والتتبّع | 🟡 Intermediate | Recording every model call, tool call and decision an agent makes, so you can debug failures, measure quality and control cost. |
<!-- INDEX:END -->

## 🧩 Anatomy of an entry

Every entry follows the same template, so you always know where to look:

```text
# Concept name
🌐 English · العربية                 ← one click to the other language
> TL;DR                              ← the whole idea in two sentences
## The idea                          ← why it exists, intuition first
## How it works                      ← mechanism, diagram, example
## Pitfalls                          ← where it breaks in practice
## Related                           ← links to neighbouring concepts
## References                        ← papers, specs and posts, with links
```

## 🤝 Contributing

Contributions are what will make this the best reference on the internet. Ideas that help most:

- **Add a missing concept** — see the [roadmap](#-roadmap) and [CONTRIBUTING.md](CONTRIBUTING.md) for the 5-minute template.
- **Improve an explanation** — clearer intuition, a better diagram, a missing pitfall.
- **Fix or add a reference** — every claim should be traceable.
- **Translate** — improve the Arabic, or start a new language (`fr/`, `es/`, `tr/`, `ur/`…).

Every pull request is checked automatically: the validator ensures each entry has the required sections, at least one linked reference, working internal links, and a counterpart in every language. Run it locally with `python scripts/encyclopedia.py check`.

## 🛣️ Roadmap

- [x] 58 core concepts across 8 parts, in English and Arabic
- [x] EN↔AR glossary and a consolidated reference list
- [ ] Searchable website (GitHub Pages) with dark mode and RTL support
- [ ] More concepts: agent skills & procedural knowledge, long-horizon agents, voice agents, synthetic data, distributed training, agent payments & identity, world models, embodied agents / VLA models, AI governance & regulation
- [ ] Runnable mini-examples (a 50-line agent, a 30-line RAG) for key entries
- [ ] More languages — French, Spanish, Turkish, Urdu, Persian… (open an issue to volunteer)
- [ ] Printable PDF / EPUB edition

## ⭐ Support the project

If this helped you understand something, **star the repo** — it's the simplest way to help others find it. Sharing an entry with a colleague who's struggling with the same concept helps even more.

[![Star History Chart](https://api.star-history.com/svg?repos=moustafarhat/agentic-ai-encyclopedia&type=Date)](https://star-history.com/#moustafarhat/agentic-ai-encyclopedia&Date)

## 👥 Contributors

<!-- CONTRIBUTORS:START -->
**Contributors: 1** — the people who write, translate and correct this encyclopedia. Every entry names who wrote it, and your name is added automatically once your pull request is merged — [see everyone and what they did →](CONTRIBUTORS.md)

<table>
<tr><td align="center" valign="top" width="14%"><a href="https://github.com/moustafarhat"><img src="https://github.com/moustafarhat.png?size=128" width="64" height="64" alt="moustafarhat"><br><sub><b>Moustafa Farhat</b></sub></a><br><sub>✍️ 58 written · 🌐 58 in Arabic</sub></td></tr>
</table>

<!-- CONTRIBUTORS:END -->

## 📄 License & citation

The content is licensed under **[CC BY 4.0](LICENSE)** — share and adapt freely, including commercially, with attribution. The scripts in `scripts/` are under the [MIT License](scripts/LICENSE).

If you use this encyclopedia in teaching or writing, please cite it:

```bibtex
@misc{agentic-ai-encyclopedia,
  title  = {Agentic AI Encyclopedia},
  author = {Agentic AI Encyclopedia contributors},
  year   = {2026},
  url    = {https://github.com/moustafarhat/agentic-ai-encyclopedia}
}
```
