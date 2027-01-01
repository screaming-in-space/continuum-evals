# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20270101-1-adapted` at 2027-01-01 11:08:37Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

48 facts from 8 sections, 6 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Purpose]** InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.
   > /// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis /// PubSub. All I/O goes through injected interfaces.
2. **[Behaviour]** InferenceStreamAccumulator's reading loop only buffers and enqueues tokens, while one writer drains whatever has queued since its last write into a single chunk and fragment.
   > /// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since /// its last write into a single chunk and fragment.
3. **[Behaviour]** InferenceStreamAccumulator does not wait when tokens are sparse, and its batches grow on their own under load.
   > /// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under /// load the batches grow on their own, so a reply is tens of stream entries, not one per token
4. **[Rule]** InferenceStreamAccumulator produces tens of stream entries per reply, never one token per entry, per MILESTONE_00.
   > /// load the batches grow on their own, so a reply is tens of stream entries, not one per token /// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.
5. **[Definition]** InferenceStreamAccumulator.MaxChunkChars is 8192, the maximum number of characters a chunk can grow to however much has queued.
   > /// <summary>A chunk never grows past this many characters, however much has queued.</summary>     internal const int MaxChunkChars = 8192;
6. **[Definition]** InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, the minimum wait after a write before the next write, within the MILESTONE_00 50-200 ms range.
   > /// <summary>After a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).</summary>     public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);
7. **[Rule]** InferenceStreamAccumulator is sealed, so nothing can inherit from it.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

**Rejected**
- _[Design]_ InferenceStreamAccumulator receives an ILogger<InferenceStreamAccumulator>, an IStreamWriter, and an IConnectionMultiplexer through its constructor, with all I/O going through injected interfaces. — evidence does not appear in the section
  - evidence: "public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
/// PubSub. All I/O goes through injected interfaces."
- _[Design]_ InferenceStreamAccumulator's flushInterval constructor parameter defaults to null, in which case its flush interval uses DefaultFlushInterval. — evidence does not appear in the section
  - evidence: "public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams and publishes fragments for the Dashboard as it goes.
   > /// Iterates an LLM streaming response into the output and collating streams, publishing fragments /// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.
2. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync honours cancellationToken while iterating updates by calling updates.WithCancellation(cancellationToken).
   > await foreach (var update in updates.WithCancellation(cancellationToken))
3. **[Design]** InferenceStreamAccumulator.AccumulateAsync accumulates reasoning and content in separate using ArrayPoolBufferWriter<char> buffers, reasoningBuffer and contentBuffer.
   > using var reasoningBuffer = new ArrayPoolBufferWriter<char>(); using var contentBuffer = new ArrayPoolBufferWriter<char>();
4. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync uses RedisChannel.Literal(ChatStreams.Channel(context.ThreadId)) as its pubSubChannel.
   > var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));
5. **[Design]** InferenceStreamAccumulator.AccumulateAsync passes pieces to its writer through an unbounded Channel<Piece> configured with SingleReader = true and SingleWriter = true.
   > var pending = Channel.CreateUnbounded<Piece>(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });
6. **[Design]** InferenceStreamAccumulator.AccumulateAsync signals producer completion through a TaskCompletionSource created with TaskCreationOptions.RunContinuationsAsynchronously.
   > var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
7. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync starts WriteAsync with pending.Reader, producerDone.Task, context, pubSubChannel and cancellationToken before iterating updates.
   > var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);
8. **[Rule]** InferenceStreamAccumulator.AccumulateAsync awaits the completed writer immediately, surfacing a writer failure rather than reading the whole reply first.
   > // A writer that has stopped has failed; surface it rather than read the whole reply first. if (writer.IsCompleted) { await writer.ConfigureAwait(false); }
9. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync writes non-empty TextReasoningContent to reasoningBuffer and enqueues it as a Piece with Collating set to true.
   > case TextReasoningContent reasoning when reasoning.Text is { Length: > 0 }: reasoningBuffer.Write(reasoning.Text.AsSpan()); pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));
10. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync logs '[Collating] {Text}' at Debug level for reasoning text, but only when Debug logging is enabled.
   > if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug("[Collating] {Text}", reasoning.Text); }
11. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync records UsageContent.Details in its local usage value.
   > case UsageContent usageContent: usage = usageContent.Details;
12. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync overwrites its local role and finishReason with the latest update.Role and update.FinishReason values seen.
   > if (update.Role is { } r) { role = r.Value; } if (update.FinishReason is { } fr) { finishReason = fr.Value; }
13. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync sets model only when update.ModelId is non-empty.
   > if (update.ModelId is { Length: > 0 } mid) { model = mid; }
14. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync completes pending.Writer and signals producerDone in a finally block, so the writer is released even if iteration fails or is cancelled.
   > pending.Writer.TryComplete(); producerDone.TrySetResult();
15. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync awaits the writer for outputOffset and collatingOffset, then calls FinalizeStreamsAsync with those offsets, context, pubSubChannel and cancellationToken.
   > var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false); await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);
16. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult with the captured role, finishReason, model and usage, and reasoning and content strings only when their buffers are non-empty, otherwise null.
   > return new StreamAccumulatorResult( role, finishReason, reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null, contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null, model, usage);
17. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync initializes role, finishReason, model and usage to null, so the returned result carries null for any of them no update sets.
   > string? role = null; string? finishReason = null; string? model = null; UsageDetails? usage = null; return new StreamAccumulatorResult( role, finishReason, reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null, contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null, model, usage);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.AccumulateAsync writes non-empty update.Text to contentBuffer and enqueues it as a Piece with Collating set to false. — evidence does not appear in the section
  - evidence: "if (update.Text is { Length: > 0 } text)
contentBuffer.Write(text.AsSpan());
pending.Writer.TryWrite(new Piece(Collating: false, text));"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Definition]** InferenceStreamAccumulator.Piece is a record struct pairing a bool Collating flag with a string Text.
   > private readonly record struct Piece(bool Collating, string Text)
2. **[Rule]** InferenceStreamAccumulator.Piece is private, so only InferenceStreamAccumulator can use InferenceStreamAccumulator.Piece.
   > private readonly record struct Piece(bool Collating, string Text)
3. **[Rule]** InferenceStreamAccumulator.Piece is readonly, so Collating and Text cannot be changed after creation.
   > private readonly record struct Piece(bool Collating, string Text)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.WriteAsync drains the queue in order, producing one chunk per run of reasoning or content.
   > /// <summary>Drains the queue in order, one chunk per run of reasoning or content.</summary>
2. **[Behaviour]** InferenceStreamAccumulator.WriteAsync sends the first token at once, waits out the interval for later writes, and skips that wait when the reply has ended.
   > /// <remarks>The first token goes out at once; later writes wait out the interval, unless the reply has ended.</remarks>
3. **[Behaviour]** InferenceStreamAccumulator.WriteAsync flushes nothing when the chunk is empty, and otherwise converts the chunk to text and clears the builder.
   > if (chunk.Length == 0) { return; } var text = chunk.ToString(); chunk.Clear();
4. **[Behaviour]** InferenceStreamAccumulator.WriteAsync writes collating chunks through WriteAndPublishAsync with context.CollatingKey and ChatConstants.CollatingContentType, and other chunks with context.OutputKey and a null content type.
   > collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false); output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);
5. **[Rule]** InferenceStreamAccumulator.WriteAsync flushes before appending a piece when the chunk is non-empty and its Collating differs or adding it would exceed MaxChunkChars (8192).
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
6. **[Rule]** InferenceStreamAccumulator.WriteAsync throws when cancellation has been requested after waiting for producerDone.
   > cancellationToken.ThrowIfCancellationRequested();

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.WriteAsync waits up to _flushInterval for producerDone after a flush only when producerDone is not already completed. — evidence does not appear in the section
  - evidence: "if (!producerDone.IsCompleted)
await producerDone.WaitAsync(_flushInterval, cancellationToken, ConfigureAwaitOptions.SuppressThrowing);"
- _[Behaviour]_ InferenceStreamAccumulator.WriteAsync returns (output, collating), the running counts from WriteAndPublishAsync, once the reader has no more items to read. — evidence does not appear in the section
  - evidence: "while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))
return (output, collating);"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Design]** InferenceStreamAccumulator.WriteAndPublishAsync rents a buffer sized by Encoding.UTF8.GetMaxByteCount(text.Length) from ArrayPool<byte>.Shared.
   >     var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);     var rentedBytes = ArrayPool<byte>.Shared.Rent(maxByteCount);
2. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync encodes text into a rented buffer instead of allocating a byte[] per chunk.
   >     // Encode to a rented buffer — avoids a byte[] allocation per chunk.
3. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync calls streamWriter.AppendChunkAsync with the first bytesWritten bytes of the rented buffer, the streamKey, offset, and cancellationToken.
   >         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);
4. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync publishes a non-final ChatFragment on pubSubChannel with the given messageId, text, and contentType and a new Guid.CreateVersion7() identifier.
   >         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));
5. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync issues the stream append and the PubSub publish together on one connection before awaiting either, so Redis keeps their order and they share a round trip.
   >         // Issued together on one connection, so Redis keeps their order and they share a round trip.
6. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync awaits both the append and publish tasks with Task.WhenAll, then returns the append task's result.
   >         await Task.WhenAll(append, publish).ConfigureAwait(false);         return await append.ConfigureAwait(false);
7. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the rented buffer to ArrayPool<byte>.Shared in a finally block, even if encoding, appending, or publishing throws.
   >     finally     {         ArrayPool<byte>.Shared.Return(rentedBytes);     }

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Rule]** InferenceStreamAccumulator.FinalizeStreamsAsync is private, so only code inside InferenceStreamAccumulator can call it.
   > private async Task FinalizeStreamsAsync(
2. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.CollatingKey with collatingOffset only when collatingOffset > 0.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)             .ConfigureAwait(false);
3. **[Behaviour]** When collatingOffset > 0, InferenceStreamAccumulator.FinalizeStreamsAsync publishes an empty final ChatFragment with ContentType ChatConstants.CollatingContentType, context.MessageId, and a new version-7 GUID.
   >         await PublishFragmentAsync(pubSubChannel, new ChatFragment(             context.MessageId, Guid.CreateVersion7(), string.Empty,             IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);
4. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.OutputKey with outputOffset only when outputOffset > 0.
   >     if (outputOffset > 0)     {         await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)             .ConfigureAwait(false);
5. **[Behaviour]** After the conditional finalizations, InferenceStreamAccumulator.FinalizeStreamsAsync always publishes an empty final ChatFragment with a new version-7 GUID, signalling stream completion to Dashboard.
   >     // Final fragment signals stream completion to Dashboard.     await PublishFragmentAsync(pubSubChannel, new ChatFragment(         context.MessageId, Guid.CreateVersion7(), string.Empty,         IsFinal: true)).ConfigureAwait(false);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.FinalizeStreamsAsync passes its cancellationToken to each streamWriter.FinalizeAsync call it makes. — evidence does not appear in the section
  - evidence: "        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync serializes the ChatFragment argument with JsonSerializer.Serialize to produce the payload to publish.
   >     var payload = JsonSerializer.Serialize(fragment);
2. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync awaits publishing the serialized payload to the supplied RedisChannel via redis.GetSubscriber().PublishAsync.
   >     await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
3. **[Design]** InferenceStreamAccumulator.PublishFragmentAsync awaits PublishAsync with ConfigureAwait(false), so publishing does not capture a synchronization context.
   >     await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20270101-1-adapted",
  "startedAt": "2027-01-01T11:08:37.2530134Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs",
  "extractor": {
    "modelKey": "muse-glimmer-1.5-30b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2d0ef-f808-75b3-a01e-8137089eeeb7",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2d0ef-f808-7bac-986c-7804760a508d",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.",
          "evidence": "/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator\u0027s reading loop only buffers and enqueues tokens, while one writer drains whatever has queued since its last write into a single chunk and fragment.",
          "evidence": "/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator does not wait when tokens are sparse, and its batches grow on their own under load.",
          "evidence": "/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator produces tens of stream entries per reply, never one token per entry, per MILESTONE_00.",
          "evidence": "/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.MaxChunkChars is 8192, the maximum number of characters a chunk can grow to however much has queued.",
          "evidence": "/// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, the minimum wait after a write before the next write, within the MILESTONE_00 50-200 ms range.",
          "evidence": "/// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator is sealed, so nothing can inherit from it.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        }
      ],
      "rejected": [
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator receives an ILogger\u003CInferenceStreamAccumulator\u003E, an IStreamWriter, and an IConnectionMultiplexer through its constructor, with all I/O going through injected interfaces.",
          "reason": "evidence does not appear in the section",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n/// PubSub. All I/O goes through injected interfaces."
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator\u0027s flushInterval constructor parameter defaults to null, in which case its flush interval uses DefaultFlushInterval.",
          "reason": "evidence does not appear in the section",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
        }
      ]
    },
    {
      "entryId": "01a2d0ef-f809-71f4-94c4-9a4549010b73",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams and publishes fragments for the Dashboard as it goes.",
          "evidence": "/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync honours cancellationToken while iterating updates by calling updates.WithCancellation(cancellationToken).",
          "evidence": "await foreach (var update in updates.WithCancellation(cancellationToken))"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync accumulates reasoning and content in separate using ArrayPoolBufferWriter\u003Cchar\u003E buffers, reasoningBuffer and contentBuffer.",
          "evidence": "using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\nusing var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync uses RedisChannel.Literal(ChatStreams.Channel(context.ThreadId)) as its pubSubChannel.",
          "evidence": "var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync passes pieces to its writer through an unbounded Channel\u003CPiece\u003E configured with SingleReader = true and SingleWriter = true.",
          "evidence": "var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync signals producer completion through a TaskCompletionSource created with TaskCreationOptions.RunContinuationsAsynchronously.",
          "evidence": "var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync starts WriteAsync with pending.Reader, producerDone.Task, context, pubSubChannel and cancellationToken before iterating updates.",
          "evidence": "var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits the completed writer immediately, surfacing a writer failure rather than reading the whole reply first.",
          "evidence": "// A writer that has stopped has failed; surface it rather than read the whole reply first.\nif (writer.IsCompleted) { await writer.ConfigureAwait(false); }"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty TextReasoningContent to reasoningBuffer and enqueues it as a Piece with Collating set to true.",
          "evidence": "case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\nreasoningBuffer.Write(reasoning.Text.AsSpan());\npending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync logs \u0027[Collating] {Text}\u0027 at Debug level for reasoning text, but only when Debug logging is enabled.",
          "evidence": "if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync records UsageContent.Details in its local usage value.",
          "evidence": "case UsageContent usageContent:\nusage = usageContent.Details;"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync overwrites its local role and finishReason with the latest update.Role and update.FinishReason values seen.",
          "evidence": "if (update.Role is { } r) { role = r.Value; }\nif (update.FinishReason is { } fr) { finishReason = fr.Value; }"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync sets model only when update.ModelId is non-empty.",
          "evidence": "if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync completes pending.Writer and signals producerDone in a finally block, so the writer is released even if iteration fails or is cancelled.",
          "evidence": "pending.Writer.TryComplete();\nproducerDone.TrySetResult();"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits the writer for outputOffset and collatingOffset, then calls FinalizeStreamsAsync with those offsets, context, pubSubChannel and cancellationToken.",
          "evidence": "var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\nawait FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult with the captured role, finishReason, model and usage, and reasoning and content strings only when their buffers are non-empty, otherwise null.",
          "evidence": "return new StreamAccumulatorResult(\nrole, finishReason,\nreasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\ncontentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\nmodel, usage);"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync initializes role, finishReason, model and usage to null, so the returned result carries null for any of them no update sets.",
          "evidence": "string? role = null;\nstring? finishReason = null;\nstring? model = null;\nUsageDetails? usage = null;\nreturn new StreamAccumulatorResult(\nrole, finishReason,\nreasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\ncontentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\nmodel, usage);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty update.Text to contentBuffer and enqueues it as a Piece with Collating set to false.",
          "reason": "evidence does not appear in the section",
          "evidence": "if (update.Text is { Length: \u003E 0 } text)\ncontentBuffer.Write(text.AsSpan());\npending.Writer.TryWrite(new Piece(Collating: false, text));"
        }
      ]
    },
    {
      "entryId": "01a2d0ef-f809-7ca7-abb9-4fdc9acff6e6",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.Piece is a record struct pairing a bool Collating flag with a string Text.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.Piece is private, so only InferenceStreamAccumulator can use InferenceStreamAccumulator.Piece.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.Piece is readonly, so Collating and Text cannot be changed after creation.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0ef-f809-7ba6-bb7c-27a36796ec55",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003C(long Output, long Collating)\u003E WriteAsync(ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E\n/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\nprivate async Task\u003C(long Output, long Collating)\u003E WriteAsync(\n    ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    long output = 0;\n    long collating = 0;\n    var chunk = new StringBuilder();\n    var chunkCollating = false;\n\n    async Task FlushAsync()\n    {\n        if (chunk.Length == 0) { return; }\n\n        var text = chunk.ToString();\n        chunk.Clear();\n\n        if (chunkCollating)\n        {\n            collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n        else\n        {\n            output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n    }\n\n    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))\n        {\n            if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))\n            {\n                await FlushAsync().ConfigureAwait(false);\n            }\n\n            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);\n        }\n\n        await FlushAsync().ConfigureAwait(false);\n\n        if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();\n        }\n    }\n\n    return (output, collating);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.WriteAsync drains the queue in order, producing one chunk per run of reasoning or content.",
          "evidence": "/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync sends the first token at once, waits out the interval for later writes, and skips that wait when the reply has ended.",
          "evidence": "/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes nothing when the chunk is empty, and otherwise converts the chunk to text and clears the builder.",
          "evidence": "if (chunk.Length == 0) { return; }\nvar text = chunk.ToString();\nchunk.Clear();"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync writes collating chunks through WriteAndPublishAsync with context.CollatingKey and ChatConstants.CollatingContentType, and other chunks with context.OutputKey and a null content type.",
          "evidence": "collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\noutput = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes before appending a piece when the chunk is non-empty and its Collating differs or adding it would exceed MaxChunkChars (8192).",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync throws when cancellation has been requested after waiting for producerDone.",
          "evidence": "cancellationToken.ThrowIfCancellationRequested();"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync waits up to _flushInterval for producerDone after a flush only when producerDone is not already completed.",
          "reason": "evidence does not appear in the section",
          "evidence": "if (!producerDone.IsCompleted)\nawait producerDone.WaitAsync(_flushInterval, cancellationToken, ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync returns (output, collating), the running counts from WriteAndPublishAsync, once the reader has no more items to read.",
          "reason": "evidence does not appear in the section",
          "evidence": "while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\nreturn (output, collating);"
        }
      ]
    },
    {
      "entryId": "01a2d0ef-f809-75de-ab1a-96f175e4eccb",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync rents a buffer sized by Encoding.UTF8.GetMaxByteCount(text.Length) from ArrayPool\u003Cbyte\u003E.Shared.",
          "evidence": "    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync encodes text into a rented buffer instead of allocating a byte[] per chunk.",
          "evidence": "    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync calls streamWriter.AppendChunkAsync with the first bytesWritten bytes of the rented buffer, the streamKey, offset, and cancellationToken.",
          "evidence": "        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync publishes a non-final ChatFragment on pubSubChannel with the given messageId, text, and contentType and a new Guid.CreateVersion7() identifier.",
          "evidence": "        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync issues the stream append and the PubSub publish together on one connection before awaiting either, so Redis keeps their order and they share a round trip.",
          "evidence": "        // Issued together on one connection, so Redis keeps their order and they share a round trip."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync awaits both the append and publish tasks with Task.WhenAll, then returns the append task\u0027s result.",
          "evidence": "        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the rented buffer to ArrayPool\u003Cbyte\u003E.Shared in a finally block, even if encoding, appending, or publishing throws.",
          "evidence": "    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0ef-f809-79f1-bf14-34c9e40a602b",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync is private, so only code inside InferenceStreamAccumulator can call it.",
          "evidence": "private async Task FinalizeStreamsAsync("
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.CollatingKey with collatingOffset only when collatingOffset \u003E 0.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When collatingOffset \u003E 0, InferenceStreamAccumulator.FinalizeStreamsAsync publishes an empty final ChatFragment with ContentType ChatConstants.CollatingContentType, context.MessageId, and a new version-7 GUID.",
          "evidence": "        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.OutputKey with outputOffset only when outputOffset \u003E 0.",
          "evidence": "    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "After the conditional finalizations, InferenceStreamAccumulator.FinalizeStreamsAsync always publishes an empty final ChatFragment with a new version-7 GUID, signalling stream completion to Dashboard.",
          "evidence": "    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync passes its cancellationToken to each streamWriter.FinalizeAsync call it makes.",
          "reason": "evidence does not appear in the section",
          "evidence": "        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        }
      ]
    },
    {
      "entryId": "01a2d0ef-f809-7e89-ae8c-c06614906a18",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync serializes the ChatFragment argument with JsonSerializer.Serialize to produce the payload to publish.",
          "evidence": "    var payload = JsonSerializer.Serialize(fragment);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync awaits publishing the serialized payload to the supplied RedisChannel via redis.GetSubscriber().PublishAsync.",
          "evidence": "    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync awaits PublishAsync with ConfigureAwait(false), so publishing does not capture a synchronization context.",
          "evidence": "    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        }
      ],
      "rejected": []
    }
  ]
}
```
