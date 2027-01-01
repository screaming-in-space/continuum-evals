# Judgement — InferenceStreamingExtensions.cs

Extractor `qwen4-35b-a3b` (extract-code-facts/3+code-notes/csharp/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-code-claims/4.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions

- **PASS** InferenceStreamingExtensions is declared as a public static class, so no type can derive from it.
  - The quoted code `public static class InferenceStreamingExtensions` declares the class as static, which in C# prevents any type from deriving from it; the fact correctly asserts this Rule constraint.

---

## InferenceStreamingExtensions.cs > InferenceStreamingExtensions.cs > public static class InferenceStreamingExtensions > public static IServiceCollection AddInferenceStreamAccumulator(this IServiceCollection services)

- **PASS** InferenceStreamingExtensions.AddInferenceStreamAccumulator registers the InferenceStreamAccumulator as a singleton service.
  - The doc summary explicitly states the method registers the InferenceStreamAccumulator as a singleton, and the method body calls TryAddSingleton<InferenceStreamAccumulator>(), which registers it as a singleton. The fact accurately captures the purpose from the evidence.
- **FAIL** AddInferenceStreamAccumulator requires Continuum.Streaming.IStreamWriter and StackExchange.Redis.IConnectionMultiplexer to already be registered in the service collection. — unsupported, unfaithful, not standalone
  - The doc comment lists requirements for IStreamWriter and IConnectionMultiplexer to be registered, but the quoted evidence only says "Requires ... to be registered" without specifying "already" or "in the service collection". The fact adds those phrasings beyond what the evidence shows.
- **FAIL** AddInferenceStreamAccumulator uses TryAddSingleton, so an InferenceStreamAccumulator already registered in the collection is kept instead of being replaced. — not standalone
  - The code uses TryAddSingleton<InferenceStreamAccumulator>(), which by design does not replace existing registrations. The fact correctly describes this behavior based on the evidence.
- **FAIL** AddInferenceStreamAccumulator returns the IServiceCollection it was handed, so calls such as service registration can be chained. — not standalone
  - The method ends with `return services;`, returning the incoming IServiceCollection parameter, which enables fluent chaining. The evidence directly matches the fact's statement.

