# Judgement — StreamAccumulatorContext.cs

Extractor `swift-qwen3.8-27b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **PASS** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
  - The doc summary explicitly states the type identifies Redis stream keys and message context for a single inference accumulation, matching the fact's purpose claim.
- **PASS** StreamAccumulatorContext is sealed, so nothing can inherit from it.
  - The declaration uses `sealed`, which in C# prevents inheritance; the fact correctly asserts this Rule based on the evidence.

