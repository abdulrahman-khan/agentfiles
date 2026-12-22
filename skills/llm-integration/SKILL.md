---
name: llm-integration
description: Rules for code that calls an LLM and consumes its output - prompts, structured output parsing, schemas, retries, AI features. Use when writing or reviewing any code path that sends a prompt to a model or parses a model response.
---

# LLM integration

- No coercion code for model output: no synonym maps, null-to-default coercions or `field_validator` shims that normalize malformed responses. Bad output means the prompt or schema is broken - fix those, not the parser.
- Parse strictly and fail loud. Prefer server-side structured output (JSON schema / tool calls) over parsing free text.
- A retry is fine (same request again); rewriting the response into shape is not.
- If coercion seems genuinely necessary, ask the user first.
- Look up model ids, pricing and SDK usage in the provider's current docs. Never answer them from memory.
