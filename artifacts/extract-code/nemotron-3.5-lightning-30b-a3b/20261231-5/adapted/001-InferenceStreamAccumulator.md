# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted` at 2026-12-31 06:39:06Z
- **Extractor** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

34 facts from 8 sections, 8 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Rule]** InferenceStreamAccumulator.MaxChunkChars enforces a limit of 8192 characters, so a chunk never grows past this many however much has queued.
   > internal const int MaxChunkChars = 8192;
2. **[Design]** InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, serving as the default wait time after a write so a reply streams in 50 ms chunks.
   > public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);
3. **[Design]** InferenceStreamAccumulator initializes _flushInterval with DefaultFlushInterval when flushInterval is null, so the field always holds a non-null TimeSpan.
   > private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.</summary>"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync honours the cancellation token by passing it to the iteration of the LLM streaming response via updates.WithCancellation.
   > await foreach (var update in updates.WithCancellation(cancellationToken))
2. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync awaits the writer task when it is completed, surfacing failure rather than reading the whole reply first.
   > if (writer.IsCompleted) { await writer.ConfigureAwait(false); }
3. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync uses WriteAsync to offload writing collating pieces to a separate asynchronous writer, allowing the main loop to continue iterating.
   > var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);
4. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync calls FinalizeStreamsAsync to finalize and publish accumulated streams via Redis PubSub.
   > await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);
5. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync logs a debug message when collating reasoning text, including the reasoning text content.
   > if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug("[Collating] {Text}", reasoning.Text); }
6. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync constructs a Redis PubSub channel via ChatStreams.Channel indexed by thread ID to target the thread's stream.
   > var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));
7. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult containing accumulated reasoning text if present, accumulated content text if present, and metadata including role, finish reason, model, and usage details.
   > return new StreamAccumulatorResult(role, finishReason, reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null, contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null, model, usage);

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into output and collating streams, publishing fragments for the Dashboard, and returns the accumulated content, reasoning, and metadata. — evidence does not appear in the section
  - evidence: "/// <summary>Iterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.</summary>"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Design]** InferenceStreamAccumulator.Piece is a private readonly record struct with a Collating boolean and a Text string field.
   > private readonly record struct Piece(bool Collating, string Text)

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.</summary>"
- _[Behaviour]_ InferenceStreamAccumulator buffers and enqueues model tokens, with a single writer draining queued entries into chunks and fragments, growing batches under load and never waiting for sparse tokens. — evidence does not appear in the section
  - evidence: "/// <remarks>The loop reading the model only buffers and enqueues; one writer drains whatever has queued since its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under load the batches grow on their own, so a reply is tens of stream entries, not one per token (MILESTONE_00: never one token per entry).</remarks>"
- _[Rule]_ InferenceStreamAccumulator.MaxChunkChars limits chunk size to 8192 characters, regardless of how much has queued. — evidence does not appear in the section
  - evidence: "internal const int MaxChunkChars = 8192;"
- _[Rule]_ InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, setting the minimum wait after a write before streaming a reply. — evidence does not appear in the section
  - evidence: "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
- _[Design]_ InferenceStreamAccumulator._flushInterval defaults to DefaultFlushInterval when flushInterval is null. — evidence does not appear in the section
  - evidence: "private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.WriteAsync drains the queue in order, one chunk per run of reasoning or content, with the first token sent immediately and subsequent writes waiting the flush interval unless the reply has ended.
   > /// <summary>Drains the queue in order, one chunk per run of reasoning or content.</summary>
2. **[Behaviour]** InferenceStreamAccumulator.WriteAsync returns a ValueTuple of two longs, output and collating, representing respectively the output length and collating count produced.
   > return (output, collating);
3. **[Rule]** InferenceStreamAccumulator.WriteAsync stops retrying and throws OperationCanceledException when cancellationToken is requested, as invoked by cancellationToken.ThrowIfCancellationRequested().
   > cancellationToken.ThrowIfCancellationRequested();
4. **[Rule]** InferenceStreamAccumulator.WriteAsync limits chunk size to MaxChunkChars characters, flushing when adding another piece would exceed this limit.
   > chunk.Length + piece.Text.Length > MaxChunkChars
5. **[Behaviour]** InferenceStreamAccumulator.WriteAsync awaits the producer completion with the configured flush interval, delaying the next iteration unless cancelled.
   > await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);
6. **[Behaviour]** InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync to publish text to the output Redis channel with the message ID and no content type.
   > output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);
7. **[Behaviour]** InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync to publish text to the collating Redis channel with ChatConstants.CollatingContentType and the message ID.
   > collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);
8. **[Rule]** InferenceStreamAccumulator.WriteAsync flushes the current chunk before reading the next piece when the piece's collating flag differs or the combined text would exceed MaxChunkChars.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))

**Rejected**
- _[Design]_ InferenceStreamAccumulator.WriteAsync uses a default flush interval of 50 milliseconds when flushInterval is null, as defined by DefaultFlushInterval. — evidence does not appear in the section
  - evidence: "_flushInterval = flushInterval ?? DefaultFlushInterval"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the number of bytes appended to the Redis stream, as the result of AppendChunkAsync.
   > return await append.ConfigureAwait(false);
2. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync passes the cancellation token to AppendChunkAsync and PublishFragmentAsync, allowing cancellation to propagate through the Redis operations.
   > AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken)
3. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync appends encoded text to a Redis stream via streamWriter and publishes a ChatFragment through a Redis PubSub channel, both on a single connection for ordered delivery.
   > // Issued together on one connection, so Redis keeps their order and they share a round trip.
4. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync rents a byte buffer from ArrayPool<byte>.Shared to encode the text without allocating a new byte[] per chunk.
   > var rentedBytes = ArrayPool<byte>.Shared.Rent(maxByteCount);
5. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync uses a finally block to return the rented byte buffer to ArrayPool<byte>.Shared, preventing allocation leaks.
   > finally     {         ArrayPool<byte>.Shared.Return(rentedBytes);     }
6. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync encodes the text to bytes using Encoding.UTF8.GetBytes, writing into the rented buffer.
   > var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating key via streamWriter when collatingOffset is greater than zero.
   > if (collatingOffset > 0)
2. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the output key via streamWriter when outputOffset is greater than zero.
   > if (outputOffset > 0)
3. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync always publishes a final fragment signalling stream completion after the offset checks.
   > await PublishFragmentAsync(pubSubChannel, new ChatFragment(context.MessageId, Guid.CreateVersion7(), string.Empty, IsFinal: true))
4. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync passes the cancellation token to streamWriter.FinalizeAsync and PublishFragmentAsync, honouring cancellation requests.
   > streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
5. **[Design]** InferenceStreamAccumulator.FinalizeStreamsAsync uses the injected IStreamWriter to finalize collating and output keys.
   > streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)
6. **[Design]** InferenceStreamAccumulator.FinalizeStreamsAsync calls PublishFragmentAsync to publish chat fragments via Redis PubSub.
   > await PublishFragmentAsync(pubSubChannel, new ChatFragment(context.MessageId, Guid.CreateVersion7(), string.Empty, IsFinal: true, ContentType: ChatConstants.CollatingContentType))
7. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync returns a Task that completes after publishing the final fragment and finalizing stream keys.
   > await PublishFragmentAsync(pubSubChannel, new ChatFragment(context.MessageId, Guid.CreateVersion7(), string.Empty, IsFinal: true)).ConfigureAwait(false)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync uses the Redis subscriber to publish a serialized ChatFragment to a Redis channel.
   > await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
2. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync returns a Task that completes after the fragment is published to Redis via the subscriber.
   > await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted",
  "startedAt": "2026-12-31T06:39:06.3122562Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cad2-dc4b-75ca-b59b-160dbf85efe8",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cad2-dc4b-740a-bf5b-f77edd884b9f",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.MaxChunkChars enforces a limit of 8192 characters, so a chunk never grows past this many however much has queued.",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, serving as the default wait time after a write so a reply streams in 50 ms chunks.",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator initializes _flushInterval with DefaultFlushInterval when flushInterval is null, so the field always holds a non-null TimeSpan.",
          "evidence": "private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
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
      "entryId": "01a2cad2-dc4b-7b47-b075-f12803ce6001",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync honours the cancellation token by passing it to the iteration of the LLM streaming response via updates.WithCancellation.",
          "evidence": "await foreach (var update in updates.WithCancellation(cancellationToken))"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits the writer task when it is completed, surfacing failure rather than reading the whole reply first.",
          "evidence": "if (writer.IsCompleted) { await writer.ConfigureAwait(false); }"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync uses WriteAsync to offload writing collating pieces to a separate asynchronous writer, allowing the main loop to continue iterating.",
          "evidence": "var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync calls FinalizeStreamsAsync to finalize and publish accumulated streams via Redis PubSub.",
          "evidence": "await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync logs a debug message when collating reasoning text, including the reasoning text content.",
          "evidence": "if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync constructs a Redis PubSub channel via ChatStreams.Channel indexed by thread ID to target the thread\u0027s stream.",
          "evidence": "var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult containing accumulated reasoning text if present, accumulated content text if present, and metadata including role, finish reason, model, and usage details.",
          "evidence": "return new StreamAccumulatorResult(role, finishReason, reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null, contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null, model, usage);"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into output and collating streams, publishing fragments for the Dashboard, and returns the accumulated content, reasoning, and metadata.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EIterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\u003C/summary\u003E"
        }
      ]
    },
    {
      "entryId": "01a2cad2-dc4b-7726-9ae8-b2c3ce518df1",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.Piece is a private readonly record struct with a Collating boolean and a Text string field.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.\u003C/summary\u003E"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator buffers and enqueues model tokens, with a single writer draining queued entries into chunks and fragments, growing batches under load and never waiting for sparse tokens.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Cremarks\u003EThe loop reading the model only buffers and enqueues; one writer drains whatever has queued since its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under load the batches grow on their own, so a reply is tens of stream entries, not one per token (MILESTONE_00: never one token per entry).\u003C/remarks\u003E"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.MaxChunkChars limits chunk size to 8192 characters, regardless of how much has queued.",
          "reason": "evidence does not appear in the section",
          "evidence": "internal const int MaxChunkChars = 8192;"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, setting the minimum wait after a write before streaming a reply.",
          "reason": "evidence does not appear in the section",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator._flushInterval defaults to DefaultFlushInterval when flushInterval is null.",
          "reason": "evidence does not appear in the section",
          "evidence": "private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
        }
      ]
    },
    {
      "entryId": "01a2cad2-dc4b-7802-a794-cd07c842b96f",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003C(long Output, long Collating)\u003E WriteAsync(ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E\n/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\nprivate async Task\u003C(long Output, long Collating)\u003E WriteAsync(\n    ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    long output = 0;\n    long collating = 0;\n    var chunk = new StringBuilder();\n    var chunkCollating = false;\n\n    async Task FlushAsync()\n    {\n        if (chunk.Length == 0) { return; }\n\n        var text = chunk.ToString();\n        chunk.Clear();\n\n        if (chunkCollating)\n        {\n            collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n        else\n        {\n            output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n    }\n\n    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))\n        {\n            if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))\n            {\n                await FlushAsync().ConfigureAwait(false);\n            }\n\n            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);\n        }\n\n        await FlushAsync().ConfigureAwait(false);\n\n        if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();\n        }\n    }\n\n    return (output, collating);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.WriteAsync drains the queue in order, one chunk per run of reasoning or content, with the first token sent immediately and subsequent writes waiting the flush interval unless the reply has ended.",
          "evidence": "/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync returns a ValueTuple of two longs, output and collating, representing respectively the output length and collating count produced.",
          "evidence": "return (output, collating);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync stops retrying and throws OperationCanceledException when cancellationToken is requested, as invoked by cancellationToken.ThrowIfCancellationRequested().",
          "evidence": "cancellationToken.ThrowIfCancellationRequested();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync limits chunk size to MaxChunkChars characters, flushing when adding another piece would exceed this limit.",
          "evidence": "chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync awaits the producer completion with the configured flush interval, delaying the next iteration unless cancelled.",
          "evidence": "await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync to publish text to the output Redis channel with the message ID and no content type.",
          "evidence": "output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync to publish text to the collating Redis channel with ChatConstants.CollatingContentType and the message ID.",
          "evidence": "collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the current chunk before reading the next piece when the piece\u0027s collating flag differs or the combined text would exceed MaxChunkChars.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        }
      ],
      "rejected": [
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.WriteAsync uses a default flush interval of 50 milliseconds when flushInterval is null, as defined by DefaultFlushInterval.",
          "reason": "evidence does not appear in the section",
          "evidence": "_flushInterval = flushInterval ?? DefaultFlushInterval"
        }
      ]
    },
    {
      "entryId": "01a2cad2-dc4b-7fb9-82a4-a0665e9d5e2c",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the number of bytes appended to the Redis stream, as the result of AppendChunkAsync.",
          "evidence": "return await append.ConfigureAwait(false);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync passes the cancellation token to AppendChunkAsync and PublishFragmentAsync, allowing cancellation to propagate through the Redis operations.",
          "evidence": "AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync appends encoded text to a Redis stream via streamWriter and publishes a ChatFragment through a Redis PubSub channel, both on a single connection for ordered delivery.",
          "evidence": "// Issued together on one connection, so Redis keeps their order and they share a round trip."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync rents a byte buffer from ArrayPool\u003Cbyte\u003E.Shared to encode the text without allocating a new byte[] per chunk.",
          "evidence": "var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync uses a finally block to return the rented byte buffer to ArrayPool\u003Cbyte\u003E.Shared, preventing allocation leaks.",
          "evidence": "finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync encodes the text to bytes using Encoding.UTF8.GetBytes, writing into the rented buffer.",
          "evidence": "var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cad2-dc4b-758b-9459-6e2d080558e6",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating key via streamWriter when collatingOffset is greater than zero.",
          "evidence": "if (collatingOffset \u003E 0)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the output key via streamWriter when outputOffset is greater than zero.",
          "evidence": "if (outputOffset \u003E 0)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync always publishes a final fragment signalling stream completion after the offset checks.",
          "evidence": "await PublishFragmentAsync(pubSubChannel, new ChatFragment(context.MessageId, Guid.CreateVersion7(), string.Empty, IsFinal: true))"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync passes the cancellation token to streamWriter.FinalizeAsync and PublishFragmentAsync, honouring cancellation requests.",
          "evidence": "streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync uses the injected IStreamWriter to finalize collating and output keys.",
          "evidence": "streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls PublishFragmentAsync to publish chat fragments via Redis PubSub.",
          "evidence": "await PublishFragmentAsync(pubSubChannel, new ChatFragment(context.MessageId, Guid.CreateVersion7(), string.Empty, IsFinal: true, ContentType: ChatConstants.CollatingContentType))"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync returns a Task that completes after publishing the final fragment and finalizing stream keys.",
          "evidence": "await PublishFragmentAsync(pubSubChannel, new ChatFragment(context.MessageId, Guid.CreateVersion7(), string.Empty, IsFinal: true)).ConfigureAwait(false)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cad2-dc4b-715d-bb6e-022e8db648e9",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync uses the Redis subscriber to publish a serialized ChatFragment to a Redis channel.",
          "evidence": "await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync returns a Task that completes after the fragment is published to Redis via the subscriber.",
          "evidence": "await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        }
      ],
      "rejected": []
    }
  ]
}
```
