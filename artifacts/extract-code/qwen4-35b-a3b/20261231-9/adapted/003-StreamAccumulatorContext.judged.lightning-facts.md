# Judgement — StreamAccumulatorContext.cs

Extractor `qwen4-35b-a3b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **PASS** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
  - The doc comment's summary explicitly states that StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation, which directly matches the fact's statement.
- **PASS** StreamAccumulatorContext is declared sealed, so no type can derive from it.
  - The declaration `public sealed record` explicitly prevents any type from deriving from StreamAccumulatorContext, which is exactly what the fact asserts.

