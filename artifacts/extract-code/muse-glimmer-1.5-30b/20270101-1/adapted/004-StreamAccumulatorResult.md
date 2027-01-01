# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20270101-1-adapted` at 2027-01-01 11:10:08Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

4 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs

_No facts._

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

1. **[Purpose]** StreamAccumulatorResult is the accumulated output from a streamed inference response, containing the full content, reasoning, metadata, and usage.
   > /// Accumulated output from a streamed inference response. /// Contains the full content, reasoning, metadata, and usage.
2. **[Design]** StreamAccumulatorResult holds Role, FinishReason, Reasoning, Content, Model, and Usage as positional constructor parameters.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)
3. **[Design]** Every field of StreamAccumulatorResult is nullable: Role, FinishReason, Reasoning, Content, and Model are string?, and Usage is UsageDetails?.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)
4. **[Rule]** StreamAccumulatorResult is sealed, so nothing can inherit from it.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20270101-1-adapted",
  "startedAt": "2027-01-01T11:10:08.3666483Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs",
  "extractor": {
    "modelKey": "muse-glimmer-1.5-30b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2d0f1-5bf0-7bef-abf5-a4548a969e07",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.AI;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2d0f1-5bf0-7f53-96f1-9cc1c0d17604",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs \u003E public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "StreamAccumulatorResult is the accumulated output from a streamed inference response, containing the full content, reasoning, metadata, and usage.",
          "evidence": "/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorResult holds Role, FinishReason, Reasoning, Content, Model, and Usage as positional constructor parameters.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every field of StreamAccumulatorResult is nullable: Role, FinishReason, Reasoning, Content, and Model are string?, and Usage is UsageDetails?.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "StreamAccumulatorResult is sealed, so nothing can inherit from it.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        }
      ],
      "rejected": []
    }
  ]
}
```
