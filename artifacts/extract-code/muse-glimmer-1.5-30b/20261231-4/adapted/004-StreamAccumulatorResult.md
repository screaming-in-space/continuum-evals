# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20261231-4-adapted` at 2026-12-31 03:18:56Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

3 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs

_No facts._

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

1. **[Purpose]** StreamAccumulatorResult is the accumulated output from a streamed inference response, containing the full content, reasoning, metadata, and usage.
   > /// <summary> /// Accumulated output from a streamed inference response. /// Contains the full content, reasoning, metadata, and usage. /// </summary>
2. **[Rule]** StreamAccumulatorResult is sealed, so no type can inherit from StreamAccumulatorResult.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)
3. **[Design]** StreamAccumulatorResult holds Role, FinishReason, Reasoning, Content, and Model as nullable strings and Usage as a nullable UsageDetails.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20261231-4-adapted",
  "startedAt": "2026-12-31T03:18:56.2200396Z",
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
      "entryId": "01a2ca1b-99dd-7715-a875-22e89d5f61ed",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.AI;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2ca1b-99dd-73d1-b2dc-b8e2ac2b5903",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs \u003E public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "StreamAccumulatorResult is the accumulated output from a streamed inference response, containing the full content, reasoning, metadata, and usage.",
          "evidence": "/// \u003Csummary\u003E\n/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage.\n/// \u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "StreamAccumulatorResult is sealed, so no type can inherit from StreamAccumulatorResult.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorResult holds Role, FinishReason, Reasoning, Content, and Model as nullable strings and Usage as a nullable UsageDetails.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        }
      ],
      "rejected": []
    }
  ]
}
```
