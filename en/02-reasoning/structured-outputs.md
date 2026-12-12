---
title: Structured Outputs
title_ar: المخرجات المهيكلة
order: 4
level: beginner
summary: Making a model return valid JSON (or any schema) every time, so software can consume its answers safely.
---

# Structured Outputs

🌐 **English** · [العربية](../../ar/02-reasoning/structured-outputs.md)

> **TL;DR** — Programs need data, not prose. Structured outputs make the model answer in a fixed shape — usually JSON that matches a schema. The most reliable way is **constrained decoding**, where tokens that would break the schema are never allowed.

## The idea

Agents and pipelines connect LLMs to code: a classifier's label goes into a database, an extracted invoice goes into accounting, a [tool call](../03-agents/tool-use.md) becomes a function invocation. One missing bracket or invented field breaks the chain. Structured output turns "usually parseable" into "always parseable".

## How it works

From weakest to strongest guarantee:

| Approach | How | Guarantee |
|---|---|---|
| **Prompting** | "Respond only with JSON like `{"label": ...}`" + examples | Best effort |
| **JSON mode** | API flag that forces syntactically valid JSON | Valid JSON, any shape |
| **Schema-constrained decoding** | Provide a JSON Schema; at each step the decoder masks out tokens that would violate it | Valid *and* schema-conforming |
| **Validate & retry** | Parse with Pydantic/Zod; on error, send the error back and ask again | Eventually valid |

Constrained decoding works by compiling the schema (or a grammar / regex) into a state machine. During [sampling](../01-foundations/sampling-and-temperature.md), only tokens that keep the output on a valid path are permitted.

```python
from pydantic import BaseModel

class Invoice(BaseModel):
    vendor: str
    total: float
    currency: str
    due_date: str  # ISO 8601

# Pass Invoice's JSON schema to the API's structured-output option,
# then Invoice.model_validate_json(response_text)
```

Tool / function calling is the same mechanism: the tool's input schema constrains the arguments.

## Pitfalls

- **Valid ≠ correct** — the JSON can be perfect and the values still hallucinated. Validate business rules too.
- **Forcing structure too early can hurt reasoning** — let the model think first (or include a `reasoning` field before the answer fields).
- **Keep schemas simple** — deep nesting, huge enums and many optional fields lower quality.
- **Field order matters** — models generate left to right, so put fields that depend on others later.

## Related

- [Tool use & function calling](../03-agents/tool-use.md) · [Prompt engineering](prompt-engineering.md) · [Guardrails & sandboxing](../07-safety/guardrails-and-sandboxing.md)

## References

1. Willard & Louf, 2023. *Efficient Guided Generation for Large Language Models* (Outlines). https://arxiv.org/abs/2307.09702
2. OpenAI, 2024. *Introducing Structured Outputs in the API.* https://openai.com/index/introducing-structured-outputs-in-the-api/
3. Tam et al., 2024. *Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models.* https://arxiv.org/abs/2408.02442
4. JSON Schema specification. https://json-schema.org

<!-- CONTRIBUTORS:START -->
---

<sub>✍️ **Written by** [@moustafarhat](https://github.com/moustafarhat)<br>[Improve this entry](../../CONTRIBUTING.md) and your name appears here.</sub>
<!-- CONTRIBUTORS:END -->
