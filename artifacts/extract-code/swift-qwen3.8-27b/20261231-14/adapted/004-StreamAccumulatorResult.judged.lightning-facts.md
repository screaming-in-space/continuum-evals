# Judgement — StreamAccumulatorResult.cs

Extractor `swift-qwen3.8-27b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

- **PASS** StreamAccumulatorResult represents the accumulated output from a streamed inference response.
  - The doc comment summary states 'Accumulated output from a streamed inference response,' and the fact asserts the same, directly matching the evidence.
- **PASS** StreamAccumulatorResult contains the full content, reasoning, metadata, and usage of the streamed inference response.
  - The doc comment states 'Contains the full content, reasoning, metadata, and usage,' and the fact asserts this, directly supported by the evidence.
- **PASS** StreamAccumulatorResult declares Role, FinishReason, Reasoning, Content, Model, and Usage as nullable, so any of them may be null.
  - The record declaration shows all six fields as nullable (string? or UsageDetails?), and the fact asserts that any of them may be null, exactly reflecting the code.
- **PASS** StreamAccumulatorResult is sealed, so nothing can inherit from it.
  - The record is declared with the 'sealed' keyword, preventing inheritance, and the fact asserts this restriction, directly matching the evidence.

