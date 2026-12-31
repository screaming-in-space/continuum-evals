# Judgement — StreamAccumulatorContext.cs

Extractor `gemma-4-26b-a4b-it` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **PASS** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
  - The doc comment summary states exactly that StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation, matching the fact's assertion directly from the quoted evidence.
- **PASS** StreamAccumulatorContext is a sealed record containing ThreadId, MessageId, OutputKey, and CollatingKey.
  - The declaration public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey) shows it is a sealed record with those four parameters, exactly as the fact states, matching the quoted code.

