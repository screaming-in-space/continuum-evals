# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs

- **Run** `extract-code-nemotron-3-nano-4b-20261231-2-adapted` at 2026-12-31 01:19:52Z
- **Extractor** `nvidia-nemotron-3-nano-4b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

2 facts from 2 sections, 1 rejected.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs

_No facts._

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

1. **[Definition]** StreamAccumulatorResult is a sealed record type representing optional strings Role, FinishReason, Reasoning, Content, Model, and UsageDetails.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)
2. **[Rule]** StreamAccumulatorResult is sealed, so nothing can inherit from it.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

**Rejected**
- _[Purpose]_ StreamAccumulatorResult is a sealed record that holds optional strings for role, finish reason, reasoning, content, model, and usage. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulated output from a streamed inference response. Contains the full content, reasoning, metadata, and usage.</summary>"

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3-nano-4b-20261231-2-adapted",
  "startedAt": "2026-12-31T01:19:52.9532784Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3-nano-4b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9ae-9a7a-704b-8e5b-f446a3cbffce",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.AI;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9ae-9a7a-77c6-a58f-5b951c46e17d",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs \u003E public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "StreamAccumulatorResult is a sealed record type representing optional strings Role, FinishReason, Reasoning, Content, Model, and UsageDetails.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "StreamAccumulatorResult is sealed, so nothing can inherit from it.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "StreamAccumulatorResult is a sealed record that holds optional strings for role, finish reason, reasoning, content, model, and usage.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulated output from a streamed inference response. Contains the full content, reasoning, metadata, and usage.\u003C/summary\u003E"
        }
      ]
    }
  ]
}
```
