# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs

- **Run** `extract-code-qwen4-35b-a3b-20261231-9-adapted` at 2027-01-01 06:28:52Z
- **Extractor** `qwen4-35b-a3b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

5 facts from 3 sections, 0 rejected.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

1. **[Rule]** InferenceStreamingExtensions is declared as a public static class, so no type can derive from it.
   > public static class InferenceStreamingExtensions

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

1. **[Purpose]** InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator as a singleton service.
   > /// Registers the <see cref="InferenceStreamAccumulator"/> singleton.
2. **[Rule]** AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to already be registered in the service collection.
   > /// Requires <see cref="Continuum.Streaming.IStreamWriter"/> and /// <see cref="StackExchange.Redis.IConnectionMultiplexer"/> to be registered.
3. **[Rule]** AddInferenceStreamAccumulator uses TryAddSingleton, so an InferenceStreamAccumulator already registered in the collection is kept instead of being replaced.
   > services.TryAddSingleton<InferenceStreamAccumulator>();
4. **[Behaviour]** AddInferenceStreamAccumulator returns the IServiceCollection it was handed, so calls such as service registration can be chained.
   > return services;

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-qwen4-35b-a3b-20261231-9-adapted",
  "startedAt": "2027-01-01T06:28:52.5960555Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs",
  "extractor": {
    "modelKey": "qwen4-35b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cfef-daf5-786d-b65f-730b466c9b34",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.DependencyInjection;\nusing Microsoft.Extensions.DependencyInjection.Extensions;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-daf5-7617-a312-bac7987b123d",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions",
      "content": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamingExtensions is declared as a public static class, so no type can derive from it.",
          "evidence": "public static class InferenceStreamingExtensions"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-daf5-7cc0-b3b5-03156649b1b8",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions \u003E public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Registers the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton.\n/// Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and\n/// \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered.\n/// \u003C/summary\u003E\npublic static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)\n{\n    services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();\n    return services;\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator as a singleton service.",
          "evidence": "/// Registers the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to already be registered in the service collection.",
          "evidence": "/// Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and\n/// \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "AddInferenceStreamAccumulator uses TryAddSingleton, so an InferenceStreamAccumulator already registered in the collection is kept instead of being replaced.",
          "evidence": "services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AddInferenceStreamAccumulator returns the IServiceCollection it was handed, so calls such as service registration can be chained.",
          "evidence": "return services;"
        }
      ],
      "rejected": []
    }
  ]
}
```
