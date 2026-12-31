# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs

- **Run** `extract-code-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted` at 2026-12-31 06:40:17Z
- **Extractor** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

2 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs

_No facts._

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

1. **[Purpose]** StreamAccumulatorResult accumulates output from a streamed inference response, containing full content, reasoning, metadata, and usage.
   > /// Accumulated output from a streamed inference response.
2. **[Rule]** StreamAccumulatorResult is sealed, so nothing can inherit from it.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted",
  "startedAt": "2026-12-31T06:40:17.1516917Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cad3-f101-7d9e-b036-8cbb2c0810c3",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.AI;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cad3-f101-7254-badf-7290ec781e2f",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs \u003E public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "StreamAccumulatorResult accumulates output from a streamed inference response, containing full content, reasoning, metadata, and usage.",
          "evidence": "/// Accumulated output from a streamed inference response."
        },
        {
          "ordinal": 2,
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
