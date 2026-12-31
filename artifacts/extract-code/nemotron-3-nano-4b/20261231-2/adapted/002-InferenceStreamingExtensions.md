# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs

- **Run** `extract-code-nemotron-3-nano-4b-20261231-2-adapted` at 2026-12-31 01:19:43Z
- **Extractor** `nvidia-nemotron-3-nano-4b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

2 facts from 3 sections, 2 rejected.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

1. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator returns IServiceCollection after registering the InferenceStreamAccumulator.
   > return services;
2. **[Design]** InferenceStreamingExtensions.AddInferenceStreamAccumulator is a static method that takes IServiceCollection and returns IServiceCollection.
   > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

**Rejected**
- _[Purpose]_ InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton. — evidence does not appear in the section
  - evidence: "/// <summary>Registers the <see cref="InferenceStreamAccumulator"/> singleton.</summary>"
- _[Rule]_ InferenceStreamingExtensions.AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to be registered. — evidence does not appear in the section
  - evidence: "Requires <see cref="Continuum.Streaming.IStreamWriter"/> and <see cref="StackExchange.Redis.IConnectionMultiplexer"/> to be registered."

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3-nano-4b-20261231-2-adapted",
  "startedAt": "2026-12-31T01:19:43.8226667Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3-nano-4b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9ae-76d0-7ec0-b97c-86f0da08c4dd",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.DependencyInjection;\nusing Microsoft.Extensions.DependencyInjection.Extensions;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9ae-76d0-7477-8a03-5aea9b71fdc5",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions",
      "content": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9ae-76d0-7cd2-86a7-96a112070374",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions \u003E public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Registers the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton.\n/// Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and\n/// \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered.\n/// \u003C/summary\u003E\npublic static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)\n{\n    services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();\n    return services;\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator returns IServiceCollection after registering the InferenceStreamAccumulator.",
          "evidence": "return services;"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator is a static method that takes IServiceCollection and returns IServiceCollection.",
          "evidence": "public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003ERegisters the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton.\u003C/summary\u003E"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to be registered.",
          "reason": "evidence does not appear in the section",
          "evidence": "Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered."
        }
      ]
    }
  ]
}
```
