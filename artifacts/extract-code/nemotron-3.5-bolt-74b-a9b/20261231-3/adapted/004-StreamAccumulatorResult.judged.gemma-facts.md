# Judgement — StreamAccumulatorResult.cs

Extractor `nvidia-nemotron-3.5-bolt-74b-a9b` (extract-code-facts/3+code-notes/csharp/1), judge `gemma-4-26b-a4b-it`, rubric judge-code-claims/4.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

- **PASS** StreamAccumulatorResult is accumulated output from a streamed inference response, containing the full content, reasoning, metadata, and usage.
  - The doc comment explicitly defines the purpose and contents of the record, which the fact accurately summarizes.
- **PASS** StreamAccumulatorResult is a public sealed record holding six values: nullable string Role, FinishReason, Reasoning, Content, and Model, and nullable UsageDetails Usage.
  - The record declaration is used to describe the type's visibility, sealing, and its constituent properties and their types.

