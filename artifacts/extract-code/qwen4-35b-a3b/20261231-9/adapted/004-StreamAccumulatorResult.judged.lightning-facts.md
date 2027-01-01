# Judgement — StreamAccumulatorResult.cs

Extractor `qwen4-35b-a3b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

- **PASS** StreamAccumulatorResult represents the accumulated output from a streamed inference response, holding the full content, reasoning, metadata and usage.
  - The doc comment summary states StreamAccumulatorResult accumulates output from a streamed inference response, directly matching the fact's assertion.
- **PASS** StreamAccumulatorResult is declared sealed, so no other type can inherit from it.
  - The `sealed` modifier in the record declaration prevents inheritance, which the fact correctly identifies as a sealing rule.
- **PASS** StreamAccumulatorResult carries six components - Role, FinishReason, Reasoning, Content and Model as string?, and Usage as UsageDetails? - so any of them may be absent.
  - The record's six parameters are all nullable (`string?` or `UsageDetails?`), so the fact's claim that any may be absent is directly supported by the type signatures.

