# Judgement — StreamAccumulatorResult.cs

Extractor `muse-glimmer-1.5-30b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

- **PASS** StreamAccumulatorResult is the accumulated output from a streamed inference response, containing the full content, reasoning, metadata, and usage.
  - The doc summary explicitly states it is 'Accumulated output from a streamed inference response' containing full content, reasoning, metadata, and usage, which matches the fact's assertion.
- **PASS** StreamAccumulatorResult is sealed, so no type can inherit from StreamAccumulatorResult.
  - The `sealed` modifier in the record declaration explicitly prevents inheritance, which the fact correctly states.
- **PASS** StreamAccumulatorResult holds Role, FinishReason, Reasoning, Content, and Model as nullable strings and Usage as a nullable UsageDetails.
  - The record declaration lists six fields—Role, FinishReason, Reasoning, Content, Model as nullable strings and Usage as nullable UsageDetails—which the fact accurately describes.

