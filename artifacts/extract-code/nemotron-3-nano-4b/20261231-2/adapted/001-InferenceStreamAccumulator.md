# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-nemotron-3-nano-4b-20261231-2-adapted` at 2026-12-31 01:19:35Z
- **Extractor** `nvidia-nemotron-3-nano-4b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

16 facts from 8 sections, 27 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Design]** InferenceStreamAccumulator never lets a chunk grow past 8192 characters.
   > internal const int MaxChunkChars = 8192;
2. **[Design]** InferenceStreamAccumulator flushes at most 50 milliseconds after a write.
   > public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);
3. **[Design]** InferenceStreamAccumulator is sealed, preventing inheritance.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.</summary>"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Behaviour]** It writes each non‑empty text as a Piece into pending, with Collating true for reasoning and false for content.
   > pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text)); pending.Writer.TryWrite(new Piece(Collating: false, text));
2. **[Behaviour]** It returns a StreamAccumulatorResult containing role, finishReason, reasoning, content, model, usage.
   > return new StreamAccumulatorResult(role, finishReason, reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null, contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null, model, usage);

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator.AccumulateAsync iterates LLM streaming updates, buffers them, and publishes fragments via Redis PubSub, returning an accumulated result. — evidence does not appear in the section
  - evidence: "/// <summary>Iterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.</summary>"
- _[Rule]_ If writer.IsCompleted, it awaits writer.ConfigureAwait. — evidence does not appear in the section
  - evidence: "if (writer.IsCompleted) { await writer.ConfigureAwait(); }"
- _[Rule]_ The flush interval defaults to 50 ms. — evidence does not appear in the section
  - evidence: "var _flushInterval = flushInterval ?? DefaultFlushInterval;"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Definition]** InferenceStreamAccumulator.Piece is a record struct storing a collation flag and text.
   > private readonly record struct Piece(bool Collating, string Text)

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.</summary>"
- _[Rule]_ InferenceStreamAccumulator never creates a chunk larger than 8192 characters. — evidence does not appear in the section
  - evidence: "internal const int MaxChunkChars = 8192;"
- _[Rule]_ InferenceStreamAccumulator waits at least 50 ms between writes. — evidence does not appear in the section
  - evidence: "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
- _[Design]_ InferenceStreamAccumulator uses IStreamWriter to write fragments. — evidence does not appear in the section
  - evidence: "/// <remarks>one writer drains whatever has queued into a single chunk and fragment.</remarks>"
- _[Design]_ InferenceStreamAccumulator stores stream entries in Redis. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.</summary>"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAsync returns a tuple of output and collating counts.
   > return (output, collating);
2. **[Rule]** InferenceStreamAccumulator.WriteAsync returns immediately if the chunk is empty.
   > if (chunk.Length == 0) { return; }
3. **[Rule]** InferenceStreamAccumulator.WriteAsync flushes the chunk when the piece’s collating type differs or adding it would exceed 8192 characters.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars)) { await FlushAsync(); }
4. **[Rule]** InferenceStreamAccumulator.WriteAsync aborts if cancellation is requested.
   > cancellationToken.ThrowIfCancellationRequested();
5. **[Rule]** InferenceStreamAccumulator.WaitAsync waits up to 50 milliseconds for producerDone.
   > await producerDone.WaitAsync(_flushInterval, cancellationToken)
6. **[Rule]** InferenceStreamAccumulator.WriteAsync does nothing when the chunk is empty.
   > if (chunk.Length == 0) { return; }

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.</summary>"
- _[Definition]_ InferenceStreamAccumulator never sends a chunk larger than 8192 characters. — evidence does not appear in the section
  - evidence: "internal const int MaxChunkChars = 8192;"
- _[Definition]_ InferenceStreamAccumulator flushes batches within 50 milliseconds. — evidence does not appear in the section
  - evidence: "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
- _[Design]_ InferenceStreamAccumulator.WriteAsync sends text to the Redis PubSub channel. — evidence does not appear in the section
  - evidence: "await WriteAndPublishAsync(text, context.OutputKey, output, ...)"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the number of bytes appended.
   > return await append;
2. **[Purpose]** InferenceStreamAccumulator uses streamWriter.AppendChunkAsync to send the chunk to Redis.
   > var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. All I/O goes through injected interfaces.</summary>"
- _[Rule]_ A chunk never grows past 8192 characters. — evidence does not appear in the section
  - evidence: "internal const int MaxChunkChars = 8192;"
- _[Rule]_ After a write, the next waits at least 50 ms. — evidence does not appear in the section
  - evidence: "/// <remarks>After a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).</remarks>"
- _[Rule]_ A reply is tens of stream entries, not one per token. — evidence does not appear in the section
  - evidence: "/// <remarks>... a reply is tens of stream entries, not one per token (MILESTONE_00: never one token per entry)....</remarks>"
- _[Purpose]_ InferenceStreamAccumulator publishes a fragment via Redis PubSub. — evidence does not appear in the section
  - evidence: "var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(...)"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)


**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub using injected interfaces. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.</summary>/// <remarks>...//>+"
- _[Definition]_ InferenceStreamAccumulator's MaxChunkChars is 8192 characters. — evidence does not appear in the section
  - evidence: "internal const int MaxChunkChars = 8192;"
- _[Rule]_ InferenceStreamAccumulator's DefaultFlushInterval is 50 ms, and must be between 50 and 200 ms. — evidence does not appear in the section
  - evidence: "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
- _[Rule]_ InferenceStreamAccumulator is sealed, so it cannot be inherited. — evidence does not appear in the section
  - evidence: "public sealed class InferenceStreamAccumulator(...)"
- _[Behaviour]_ InferenceStreamAccumulator.FinalizeStreamsAsync returns a Task. — evidence does not appear in the section
  - evidence: "private async Task FinalizeStreamsAsync(...)"
- _[Design]_ InferenceStreamAccumulator publishes fragments via Redis PubSub using the pubSubChannel. — evidence does not appear in the section
  - evidence: "await PublishFragmentAsync(pubSubChannel, new ChatFragment(...))"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** PublishFragmentAsync returns Task.
   > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)
2. **[Behaviour]** PublishFragmentAsync publishes JSON fragment to Redis channel.
   > await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. All I/O goes through injected interfaces.</summary>"
- _[Rule]_ MaxChunkChars is 8192. — evidence does not appear in the section
  - evidence: "internal const int MaxChunkChars = 8192;"
- _[Rule]_ DefaultFlushInterval is 50 ms. — evidence does not appear in the section
  - evidence: "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3-nano-4b-20261231-2-adapted",
  "startedAt": "2026-12-31T01:19:35.1643682Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3-nano-4b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9ae-54ff-7196-89bd-49570a307aa8",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9ae-54ff-7457-80c2-8e75092345af",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator never lets a chunk grow past 8192 characters.",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator flushes at most 50 milliseconds after a write.",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator is sealed, preventing inheritance.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.\u003C/summary\u003E"
        }
      ]
    },
    {
      "entryId": "01a2c9ae-54ff-7a35-b73c-cc9a4abb5994",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "It writes each non\u2011empty text as a Piece into pending, with Collating true for reasoning and false for content.",
          "evidence": "pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text)); pending.Writer.TryWrite(new Piece(Collating: false, text));"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "It returns a StreamAccumulatorResult containing role, finishReason, reasoning, content, model, usage.",
          "evidence": "return new StreamAccumulatorResult(role, finishReason, reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null, contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null, model, usage);"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates LLM streaming updates, buffers them, and publishes fragments via Redis PubSub, returning an accumulated result.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EIterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\u003C/summary\u003E"
        },
        {
          "kind": "Rule",
          "statement": "If writer.IsCompleted, it awaits writer.ConfigureAwait.",
          "reason": "evidence does not appear in the section",
          "evidence": "if (writer.IsCompleted) { await writer.ConfigureAwait(); }"
        },
        {
          "kind": "Rule",
          "statement": "The flush interval defaults to 50 ms.",
          "reason": "evidence does not appear in the section",
          "evidence": "var _flushInterval = flushInterval ?? DefaultFlushInterval;"
        }
      ]
    },
    {
      "entryId": "01a2c9ae-54ff-7501-aa76-2574983fd32e",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.Piece is a record struct storing a collation flag and text.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.\u003C/summary\u003E"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator never creates a chunk larger than 8192 characters.",
          "reason": "evidence does not appear in the section",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator waits at least 50 ms between writes.",
          "reason": "evidence does not appear in the section",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator uses IStreamWriter to write fragments.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Cremarks\u003Eone writer drains whatever has queued into a single chunk and fragment.\u003C/remarks\u003E"
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator stores stream entries in Redis.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.\u003C/summary\u003E"
        }
      ]
    },
    {
      "entryId": "01a2c9ae-54ff-7670-b38e-9f409d4b7cac",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003C(long Output, long Collating)\u003E WriteAsync(ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E\n/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\nprivate async Task\u003C(long Output, long Collating)\u003E WriteAsync(\n    ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    long output = 0;\n    long collating = 0;\n    var chunk = new StringBuilder();\n    var chunkCollating = false;\n\n    async Task FlushAsync()\n    {\n        if (chunk.Length == 0) { return; }\n\n        var text = chunk.ToString();\n        chunk.Clear();\n\n        if (chunkCollating)\n        {\n            collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n        else\n        {\n            output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n    }\n\n    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))\n        {\n            if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))\n            {\n                await FlushAsync().ConfigureAwait(false);\n            }\n\n            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);\n        }\n\n        await FlushAsync().ConfigureAwait(false);\n\n        if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();\n        }\n    }\n\n    return (output, collating);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync returns a tuple of output and collating counts.",
          "evidence": "return (output, collating);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync returns immediately if the chunk is empty.",
          "evidence": "if (chunk.Length == 0) { return; }"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the chunk when the piece\u2019s collating type differs or adding it would exceed 8192 characters.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars)) { await FlushAsync(); }"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync aborts if cancellation is requested.",
          "evidence": "cancellationToken.ThrowIfCancellationRequested();"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WaitAsync waits up to 50 milliseconds for producerDone.",
          "evidence": "await producerDone.WaitAsync(_flushInterval, cancellationToken)"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync does nothing when the chunk is empty.",
          "evidence": "if (chunk.Length == 0) { return; }"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.\u003C/summary\u003E"
        },
        {
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator never sends a chunk larger than 8192 characters.",
          "reason": "evidence does not appear in the section",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator flushes batches within 50 milliseconds.",
          "reason": "evidence does not appear in the section",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.WriteAsync sends text to the Redis PubSub channel.",
          "reason": "evidence does not appear in the section",
          "evidence": "await WriteAndPublishAsync(text, context.OutputKey, output, ...)"
        }
      ]
    },
    {
      "entryId": "01a2c9ae-54ff-7213-ae62-3159733ce01a",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the number of bytes appended.",
          "evidence": "return await append;"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator uses streamWriter.AppendChunkAsync to send the chunk to Redis.",
          "evidence": "var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. All I/O goes through injected interfaces.\u003C/summary\u003E"
        },
        {
          "kind": "Rule",
          "statement": "A chunk never grows past 8192 characters.",
          "reason": "evidence does not appear in the section",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "kind": "Rule",
          "statement": "After a write, the next waits at least 50 ms.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Cremarks\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/remarks\u003E"
        },
        {
          "kind": "Rule",
          "statement": "A reply is tens of stream entries, not one per token.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Cremarks\u003E... a reply is tens of stream entries, not one per token (MILESTONE_00: never one token per entry)....\u003C/remarks\u003E"
        },
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator publishes a fragment via Redis PubSub.",
          "reason": "evidence does not appear in the section",
          "evidence": "var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(...)"
        }
      ]
    },
    {
      "entryId": "01a2c9ae-54ff-7357-b984-f63e1e36a342",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub using injected interfaces.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.\u003C/summary\u003E/// \u003Cremarks\u003E...//\u003E\u002B"
        },
        {
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator\u0027s MaxChunkChars is 8192 characters.",
          "reason": "evidence does not appear in the section",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator\u0027s DefaultFlushInterval is 50 ms, and must be between 50 and 200 ms.",
          "reason": "evidence does not appear in the section",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator is sealed, so it cannot be inherited.",
          "reason": "evidence does not appear in the section",
          "evidence": "public sealed class InferenceStreamAccumulator(...)"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync returns a Task.",
          "reason": "evidence does not appear in the section",
          "evidence": "private async Task FinalizeStreamsAsync(...)"
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator publishes fragments via Redis PubSub using the pubSubChannel.",
          "reason": "evidence does not appear in the section",
          "evidence": "await PublishFragmentAsync(pubSubChannel, new ChatFragment(...))"
        }
      ]
    },
    {
      "entryId": "01a2c9ae-54ff-7034-be14-54886f7f02ff",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "PublishFragmentAsync returns Task.",
          "evidence": "private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "PublishFragmentAsync publishes JSON fragment to Redis channel.",
          "evidence": "await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis. All I/O goes through injected interfaces.\u003C/summary\u003E"
        },
        {
          "kind": "Rule",
          "statement": "MaxChunkChars is 8192.",
          "reason": "evidence does not appear in the section",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "kind": "Rule",
          "statement": "DefaultFlushInterval is 50 ms.",
          "reason": "evidence does not appear in the section",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        }
      ]
    }
  ]
}
```
