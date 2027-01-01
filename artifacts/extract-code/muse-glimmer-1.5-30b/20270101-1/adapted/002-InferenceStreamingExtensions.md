# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20270101-1-adapted` at 2027-01-01 11:09:20Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

6 facts from 3 sections, 0 rejected.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs

_No facts._

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

1. **[Design]** InferenceStreamingExtensions is declared as a public static class.
   > public static class InferenceStreamingExtensions

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

1. **[Purpose]** InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator singleton.
   > /// Registers the <see cref="InferenceStreamAccumulator"/> singleton.
2. **[Rule]** InferenceStreamingExtensions.AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to be registered.
   > /// Requires <see cref="Continuum.Streaming.IStreamWriter"/> and /// <see cref="StackExchange.Redis.IConnectionMultiplexer"/> to be registered.
3. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator uses TryAddSingleton for InferenceStreamAccumulator, so an existing registration is left in place.
   >     services.TryAddSingleton<InferenceStreamAccumulator>();
4. **[Design]** InferenceStreamingExtensions.AddInferenceStreamAccumulator is an extension method on IServiceCollection, so it is called on a services instance.
   > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)
5. **[Behaviour]** InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection passed in as services.
   >     return services;

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20270101-1-adapted",
  "startedAt": "2027-01-01T11:09:20.6238698Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamingExtensions.cs",
  "extractor": {
    "modelKey": "muse-glimmer-1.5-30b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2d0f0-a172-72d3-ba55-b91d42ecbe27",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs",
      "content": "\u0060\u0060\u0060csharp\nusing Microsoft.Extensions.DependencyInjection;\nusing Microsoft.Extensions.DependencyInjection.Extensions;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2d0f0-a172-7358-890b-cb00d4ea2254",
      "sectionPath": "InferenceStreamingExtensions.cs \u003E InferenceStreamingExtensions.cs \u003E public static class InferenceStreamingExtensions",
      "content": "\u0060\u0060\u0060csharp\npublic static class InferenceStreamingExtensions\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamingExtensions is declared as a public static class.",
          "evidence": "public static class InferenceStreamingExtensions"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0f0-a172-75be-bbcd-2202314ade62",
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
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator uses TryAddSingleton for InferenceStreamAccumulator, so an existing registration is left in place.",
          "evidence": "    services.TryAddSingleton\u003CInferenceStreamAccumulator\u003E();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator is an extension method on IServiceCollection, so it is called on a services instance.",
          "evidence": "public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamingExtensions.AddInferenceStreamAccumulator returns the IServiceCollection passed in as services.",
          "evidence": "    return services;"
        }
      ],
      "rejected": []
    }
  ]
}
```
