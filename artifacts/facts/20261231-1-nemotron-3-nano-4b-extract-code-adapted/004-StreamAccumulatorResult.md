# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs

- **Run** `20261231-1-nemotron-3-nano-4b-extract-code-adapted` at 2026-12-31 00:22:24Z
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
  "runId": "20261231-1-nemotron-3-nano-4b-extract-code-adapted",
  "startedAt": "2026-12-31T00:22:24.7700792Z",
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
      "entryId": "01a2c979-fd03-70cd-8d30-78259d9070ea",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.AI;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c979-fd03-7605-b1b4-ef7136b38a7b",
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
