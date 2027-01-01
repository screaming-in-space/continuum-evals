# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs

- **Run** `extract-code-qwen4-35b-a3b-20261231-9-adapted` at 2027-01-01 06:28:58Z
- **Extractor** `qwen4-35b-a3b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

3 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs

_No facts._

---

## StreamAccumulatorResult.cs > StreamAccumulatorResult.cs > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

1. **[Purpose]** StreamAccumulatorResult represents the accumulated output from a streamed inference response, holding the full content, reasoning, metadata and usage.
   > /// Accumulated output from a streamed inference response. /// Contains the full content, reasoning, metadata, and usage.
2. **[Rule]** StreamAccumulatorResult is declared sealed, so no other type can inherit from it.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)
3. **[Design]** StreamAccumulatorResult carries six components - Role, FinishReason, Reasoning, Content and Model as string?, and Usage as UsageDetails? - so any of them may be absent.
   > public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-qwen4-35b-a3b-20261231-9-adapted",
  "startedAt": "2027-01-01T06:28:58.9318064Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorResult.cs",
  "extractor": {
    "modelKey": "qwen4-35b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cfef-f3b5-7787-a750-8e90aea07d4c",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.AI;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-f3b5-7439-869c-20fa0518a58e",
      "sectionPath": "StreamAccumulatorResult.cs \u003E StreamAccumulatorResult.cs \u003E public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "StreamAccumulatorResult represents the accumulated output from a streamed inference response, holding the full content, reasoning, metadata and usage.",
          "evidence": "/// Accumulated output from a streamed inference response.\n/// Contains the full content, reasoning, metadata, and usage."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "StreamAccumulatorResult is declared sealed, so no other type can inherit from it.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorResult carries six components - Role, FinishReason, Reasoning, Content and Model as string?, and Usage as UsageDetails? - so any of them may be absent.",
          "evidence": "public sealed record StreamAccumulatorResult(string? Role, string? FinishReason, string? Reasoning, string? Content, string? Model, UsageDetails? Usage)"
        }
      ],
      "rejected": []
    }
  ]
}
```
