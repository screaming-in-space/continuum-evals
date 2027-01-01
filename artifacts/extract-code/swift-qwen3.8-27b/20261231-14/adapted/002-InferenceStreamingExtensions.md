# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs

- **Run** `extract-code-swift-qwen3.8-27b-20261231-14-adapted` at 2027-01-01 02:10:21Z
- **Extractor** `swift-qwen3.8-27b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

5 facts from 3 sections, 0 rejected.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

1. **[Design]** InferenceStreamingExtensions is declared as a public static class, so it is accessible outside its assembly and provides only static members.
   > public static class InferenceStreamingExtensions

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

1. **[Purpose]** InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton.
   > /// Registers the <see cref="InferenceStreamAccumulator"/> singleton.
2. **[Rule]** InferenceStreamingExtensions.AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to be registered.
   > /// Requires <see cref="Continuum.Streaming.IStreamWriter"/> and /// <see cref="StackExchange.Redis.IConnectionMultiplexer"/> to be registered.
3. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator calls services.TryAddSingleton<InferenceStreamAccumulator>() on the supplied IServiceCollection.
   >     services.TryAddSingleton<InferenceStreamAccumulator>();
4. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection it was given.
   >     return services;

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-swift-qwen3.8-27b-20261231-14-adapted",
  "startedAt": "2027-01-01T02:10:21.7515652Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs",
  "extractor": {
    "modelKey": "swift-qwen3.8-27b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cf03-2db9-7a0d-b5f8-e24296d958dd",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.DependencyInjection;\nusing Microsoft.Extensions.DependencyInjection.Extensions;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cf03-2db9-759c-9ac7-6a2e67884db9",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions",
      "content": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamingExtensions is declared as a public static class, so it is accessible outside its assembly and provides only static members.",
          "evidence": "public static class InferenceStreamingExtensions"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cf03-2db9-7b0e-b473-d9195f416da9",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions \u003E public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Registers the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton.\n/// Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and\n/// \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered.\n/// \u003C/summary\u003E\npublic static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)\n{\n    services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();\n    return services;\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton.",
          "evidence": "/// Registers the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to be registered.",
          "evidence": "/// Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and\n/// \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator calls services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E() on the supplied IServiceCollection.",
          "evidence": "    services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection it was given.",
          "evidence": "    return services;"
        }
      ],
      "rejected": []
    }
  ]
}
```
