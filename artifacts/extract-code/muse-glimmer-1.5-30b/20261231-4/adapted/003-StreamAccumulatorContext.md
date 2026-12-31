# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20261231-4-adapted` at 2026-12-31 03:18:36Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

3 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs

_No facts._

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

1. **[Purpose]** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
   > /// Identifies the Redis stream keys and message context for a single inference accumulation.
2. **[Rule]** StreamAccumulatorContext is a public sealed record, so nothing can inherit from it.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
3. **[Design]** StreamAccumulatorContext holds a Guid ThreadId, a Guid MessageId, a string OutputKey, and a string CollatingKey.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20261231-4-adapted",
  "startedAt": "2026-12-31T03:18:36.0237962Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs",
  "extractor": {
    "modelKey": "muse-glimmer-1.5-30b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2ca1b-4afa-7400-8dc3-b4e1c182df60",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs",
      "content": "\u0060\u0060\u0060csharp\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2ca1b-4afa-70af-838d-7734d176c1fd",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs \u003E public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Identifies the Redis stream keys and message context for a single inference accumulation.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.",
          "evidence": "/// Identifies the Redis stream keys and message context for a single inference accumulation."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "StreamAccumulatorContext is a public sealed record, so nothing can inherit from it.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext holds a Guid ThreadId, a Guid MessageId, a string OutputKey, and a string CollatingKey.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        }
      ],
      "rejected": []
    }
  ]
}
```
