# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs

- **Run** `extract-code-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted` at 2026-12-31 02:01:52Z
- **Extractor** `nvidia-nemotron-3.5-bolt-74b-a9b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

4 facts from 2 sections, 0 rejected.

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs

_No facts._

---

## StreamAccumulatorContext.cs > StreamAccumulatorContext.cs > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

1. **[Purpose]** StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.
   > /// <summary> /// Identifies the Redis stream keys and message context for a single inference accumulation. /// </summary>
2. **[Design]** StreamAccumulatorContext is sealed, so nothing can inherit from it.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
3. **[Design]** StreamAccumulatorContext is public.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)
4. **[Design]** StreamAccumulatorContext carries Guid values for ThreadId and MessageId, and string values for OutputKey and CollatingKey.
   > public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted",
  "startedAt": "2026-12-31T02:01:52.3626339Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/StreamAccumulatorContext.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-bolt-74b-a9b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9d5-0bed-70e1-94b8-d22e984952f1",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs",
      "content": "\u0060\u0060\u0060csharp\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9d5-0bed-7fc8-9c7f-079ee0738f09",
      "sectionPath": "StreamAccumulatorContext.cs \u003E StreamAccumulatorContext.cs \u003E public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Identifies the Redis stream keys and message context for a single inference accumulation.\n/// \u003C/summary\u003E\npublic sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "StreamAccumulatorContext identifies the Redis stream keys and message context for a single inference accumulation.",
          "evidence": "/// \u003Csummary\u003E\n/// Identifies the Redis stream keys and message context for a single inference accumulation.\n/// \u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext is sealed, so nothing can inherit from it.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext is public.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "StreamAccumulatorContext carries Guid values for ThreadId and MessageId, and string values for OutputKey and CollatingKey.",
          "evidence": "public sealed record StreamAccumulatorContext(Guid ThreadId, Guid MessageId, string OutputKey, string CollatingKey)"
        }
      ],
      "rejected": []
    }
  ]
}
```
