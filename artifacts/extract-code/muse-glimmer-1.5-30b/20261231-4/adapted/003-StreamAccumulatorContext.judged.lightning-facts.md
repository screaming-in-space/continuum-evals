# Judgement — StreamAccumulatorContext.cs

Extractor `muse-glimmer-1.5-30b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **PASS** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
  - The doc comment summary states that StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation, and the fact asserts exactly that.
- **PASS** StreamAccumulatorContext is a public sealed record, so nothing can inherit from it.
  - The evidence shows `public sealed record`, which means the type cannot be inherited from; the fact correctly states this rule about the sealed modifier.
- **PASS** StreamAccumulatorContext holds a Guid ThreadId, a Guid MessageId, a string OutputKey, and a string CollatingKey.
  - The evidence lists the four fields Guid ThreadId, Guid MessageId, string OutputKey, and string CollatingKey in the record declaration, and the fact asserts exactly those fields as the symbol's structure.

