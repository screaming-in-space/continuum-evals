# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs

- **Run** `extract-code-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted` at 2026-12-31 06:39:31Z
- **Extractor** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

2 facts from 3 sections, 1 rejected.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

1. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection after registering the singleton.
   > return services;
2. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator calls TryAddSingleton on the IServiceCollection to register InferenceStreamAccumulator as a singleton.
   > services.TryAddSingleton<InferenceStreamAccumulator>();

**Rejected**
- _[Purpose]_ InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton. — evidence does not appear in the section
  - evidence: "/// <summary>Registers the <see cref="InferenceStreamAccumulator"/> singleton.</summary>"

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted",
  "startedAt": "2026-12-31T06:39:31.3734026Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cad3-3e2f-787a-8d6f-6e6f35ff619f",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.DependencyInjection;\nusing Microsoft.Extensions.DependencyInjection.Extensions;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cad3-3e2f-7076-af07-6f7b3653cd48",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions",
      "content": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cad3-3e2f-79ea-a3c7-9a5500abfd97",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions \u003E public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Registers the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton.\n/// Requires \u003Csee cref=\u0022Continuum.Streaming.IStreamWriter\u0022/\u003E and\n/// \u003Csee cref=\u0022StackExchange.Redis.IConnectionMultiplexer\u0022/\u003E to be registered.\n/// \u003C/summary\u003E\npublic static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)\n{\n    services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();\n    return services;\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection after registering the singleton.",
          "evidence": "return services;"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator calls TryAddSingleton on the IServiceCollection to register InferenceStreamAccumulator as a singleton.",
          "evidence": "services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003ERegisters the \u003Csee cref=\u0022InferenceStreamAccumulator\u0022/\u003E singleton.\u003C/summary\u003E"
        }
      ]
    }
  ]
}
```
