# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs

- **Run** `extract-code-nemotron-3-nano-4b-20261231-2-adapted` at 2026-12-31 01:19:47Z
- **Extractor** `nvidia-nemotron-3-nano-4b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

1 facts from 2 sections, 1 rejected.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs

_No facts._

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

1. **[Behaviour]** StreamAccumulatorContext returns a record with ThreadId, MessageId, OutputKey, and CollatingKey.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

**Rejected**
- _[Purpose]_ StreamAccumulatorContext identifies the Redis stream OutputKey and CollatingKey for a single inference accumulation. — evidence does not appear in the section
  - evidence: "/// <summary>Identifies the Redis stream keys and message context for a single inference accumulation.</summary>"

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3-nano-4b-20261231-2-adapted",
  "startedAt": "2026-12-31T01:19:47.4458475Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3-nano-4b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9ae-84f7-7c40-b8e2-1b1f7bfd57e1",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs",
      "content": "\u0060\u0060\u0060csharp\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9ae-84f7-79e5-8bff-b49f29607ae6",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs \u003E public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Identifies the Redis stream keys and message context for a single inference accumulation.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "StreamAccumulatorContext returns a record with ThreadId, MessageId, OutputKey, and CollatingKey.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "StreamAccumulatorContext identifies the Redis stream OutputKey and CollatingKey for a single inference accumulation.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EIdentifies the Redis stream keys and message context for a single inference accumulation.\u003C/summary\u003E"
        }
      ]
    }
  ]
}
```
