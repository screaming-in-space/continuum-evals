# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20270101-1-adapted` at 2027-01-01 11:09:49Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

6 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs

_No facts._

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

1. **[Purpose]** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
   > /// Identifies the Redis stream keys and message context for a single inference accumulation.
2. **[Design]** StreamAccumulatorContext has a ThreadId of type Guid.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
3. **[Design]** StreamAccumulatorContext has a MessageId of type Guid.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
4. **[Design]** StreamAccumulatorContext has an OutputKey of type string.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
5. **[Design]** StreamAccumulatorContext has a CollatingKey of type string.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
6. **[Rule]** StreamAccumulatorContext is sealed, so no type can derive from StreamAccumulatorContext.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20270101-1-adapted",
  "startedAt": "2027-01-01T11:09:49.0135561Z",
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
      "entryId": "01a2d0f1-1057-7ef7-b006-16ab29f286ba",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs",
      "content": "\u0060\u0060\u0060csharp\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2d0f1-1057-74c6-982a-f641dac8c404",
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
          "kind": "Design",
          "statement": "StreamAccumulatorContext has a ThreadId of type Guid.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext has a MessageId of type Guid.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext has an OutputKey of type string.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext has a CollatingKey of type string.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "StreamAccumulatorContext is sealed, so no type can derive from StreamAccumulatorContext.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        }
      ],
      "rejected": []
    }
  ]
}
```
