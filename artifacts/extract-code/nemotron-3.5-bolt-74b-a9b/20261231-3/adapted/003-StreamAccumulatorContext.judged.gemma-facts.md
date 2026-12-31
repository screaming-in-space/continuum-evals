# Judgement — StreamAccumulatorContext.cs

Extractor `nvidia-nemotron-3.5-bolt-74b-a9b` (extract-code-facts/3+code-notes/csharp/1), judge `gemma-4-26b-a4b-it`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **PASS** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
  - The doc comment summary explicitly describes the purpose of the type.
- **FAIL** StreamAccumulatorContext is sealed, so nothing can inherit from it. — wrong kind (should be Rule)
  - The fact's phrasing matches the exact example provided in the instructions for the 'Rule' kind.
- **PASS** StreamAccumulatorContext is public.
  - The 'public' modifier is present in the declaration.
- **PASS** StreamAccumulatorContext carries Guid values for ThreadId and MessageId, and string values for OutputKey and CollatingKey.
  - The primary constructor defines the specific types for the four members.

**Missed**
- StreamAccumulatorContext is a record.

