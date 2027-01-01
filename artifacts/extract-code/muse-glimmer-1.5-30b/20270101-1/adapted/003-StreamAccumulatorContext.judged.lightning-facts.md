# Judgement — StreamAccumulatorContext.cs

Extractor `muse-glimmer-1.5-30b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **PASS** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
  - The doc comment's summary explicitly states that StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation, which is exactly what the fact asserts.
- **PASS** StreamAccumulatorContext has a ThreadId of type Guid.
  - The record declaration explicitly lists Guid ThreadId as the first constructor parameter, confirming its type.
- **PASS** StreamAccumulatorContext has a MessageId of type Guid.
  - The record declaration explicitly lists Guid MessageId as the second constructor parameter.
- **PASS** StreamAccumulatorContext has an OutputKey of type string.
  - The record declaration explicitly lists string OutputKey as the third constructor parameter.
- **PASS** StreamAccumulatorContext has a CollatingKey of type string.
  - The record declaration explicitly lists string CollatingKey as the fourth constructor parameter.
- **PASS** StreamAccumulatorContext is sealed, so no type can derive from StreamAccumulatorContext.
  - The sealed keyword on the record declaration explicitly prevents derivation, meaning no type can inherit from StreamAccumulatorContext.

