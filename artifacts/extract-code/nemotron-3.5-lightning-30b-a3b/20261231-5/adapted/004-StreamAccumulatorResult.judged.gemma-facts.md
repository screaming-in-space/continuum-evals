# Judgement — StreamAccumulatorResult.cs

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-code-facts/3+code-notes/csharp/1), judge `gemma-4-26b-a4b-it`, rubric judge-code-claims/4.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

- **PASS** StreamAccumulatorResult accumulates output from a streamed inference response, containing full content, reasoning, metadata, and usage.
  - The doc comment explicitly states the purpose of the type, which the fact accurately summarizes.
- **PASS** StreamAccumulatorResult is sealed, so nothing can inherit from it.
  - The 'sealed' modifier is present and the fact correctly describes its effect according to the provided examples.

**Missed**
- Design: The `StreamAccumulatorResult` record contains the properties `Role`, `FinishReason`, `Reasoning`, `Content`, `Model`, and `Usage`.
- Design: The properties `Role`, `FinishReason`, `Reasoning`, `Content`, and `Model` are nullable strings, and `Usage` is a nullable `UsageDetails`.

