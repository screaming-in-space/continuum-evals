# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs

- **Run** `extract-code-gemma-4-26b-a4b-it-20261231-6-adapted` at 2026-12-31 07:49:10Z
- **Extractor** `gemma-4-26b-a4b-it`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

4 facts from 3 sections, 0 rejected.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

1. **[Purpose]** InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton.
   > /// Registers the <see cref="InferenceStreamAccumulator"/> singleton.
2. **[Rule]** InferenceStreamingExtensions.AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to be registered.
   > /// Requires <see cref="Continuum.Streaming.IStreamWriter"/> and /// <see cref="StackExchange.Redis.IConnectionMultiplexer"/> to be registered.
3. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator uses TryAddSingleton to register InferenceStreamAccumulator.
   > services.TryAddSingleton<InferenceStreamAccumulator>();
4. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection it was called on.
   > return services;

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-gemma-4-26b-a4b-it-20261231-6-adapted",
  "startedAt": "2026-12-31T07:49:10.9635918Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs",
  "extractor": {
    "modelKey": "gemma-4-26b-a4b-it",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cb13-04b5-720f-97e8-212dee93640d",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.DependencyInjection;\nusing Microsoft.Extensions.DependencyInjection.Extensions;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cb13-04b5-73c9-a398-cffbe208d6e9",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions",
      "content": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cb13-04b5-7f6b-8af0-f6445b209e36",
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
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator uses TryAddSingleton to register InferenceStreamAccumulator.",
          "evidence": "services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection it was called on.",
          "evidence": "return services;"
        }
      ],
      "rejected": []
    }
  ]
}
```
