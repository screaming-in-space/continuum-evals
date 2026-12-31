# Judgement — StreamAccumulatorContext.cs

Extractor `nvidia-nemotron-3-nano-4b` (extract-code-facts/3+code-notes/csharp/1), judge `gemma-4-26b-a4b-it`, rubric judge-code-claims/4.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

- **FAIL** StreamAccumulatorContext returns a record with ThreadId, MessageId, OutputKey, and CollatingKey. — unfaithful, wrong kind (should be Design)
  - The fact misclassifies the type's structure as Behaviour and uses the incorrect verb 'returns', implying the type is a function.

**Missed**
- Purpose: StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
- Design: StreamAccumulatorContext is a sealed record.

