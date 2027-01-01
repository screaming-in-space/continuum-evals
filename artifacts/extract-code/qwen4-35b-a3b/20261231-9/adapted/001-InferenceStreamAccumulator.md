# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-qwen4-35b-a3b-20261231-9-adapted` at 2027-01-01 06:28:46Z
- **Extractor** `qwen4-35b-a3b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

55 facts from 8 sections, 0 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Purpose]** InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub, with all I/O going through injected interfaces.
   > /// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis /// PubSub. All I/O goes through injected interfaces.
2. **[Design]** In InferenceStreamAccumulator the loop reading the model only buffers and enqueues, while one writer drains whatever has queued since its last write into a single chunk and fragment.
   > /// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since /// its last write into a single chunk and fragment.
3. **[Purpose]** InferenceStreamAccumulator waits nothing when tokens are sparse and lets batches grow under load, so a reply is tens of stream entries, not one per token (MILESTONE_00: never one token per entry).
   > /// load the batches grow on their own, so a reply is tens of stream entries, not one per token /// (MILESTONE_00: never one token per entry).
4. **[Design]** InferenceStreamAccumulator receives its ILogger<InferenceStreamAccumulator>, its IStreamWriter and its IConnectionMultiplexer as primary-constructor parameters rather than creating them itself.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
5. **[Design]** InferenceStreamAccumulator's flushInterval parameter is optional and defaults to null, meaning the caller supplies no explicit flush interval.
   > IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
6. **[Design]** InferenceStreamAccumulator sets its _flushInterval field to flushInterval ?? DefaultFlushInterval, falling back to the 50 ms default when no interval was supplied.
   > private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;
7. **[Rule]** InferenceStreamAccumulator caps a chunk at MaxChunkChars, the internal constant 8192, and a chunk never grows past that many characters however much has queued.
   > /// <summary>A chunk never grows past this many characters, however much has queued.</summary>     internal const int MaxChunkChars = 8192;
8. **[Definition]** InferenceStreamAccumulator's public static readonly DefaultFlushInterval is TimeSpan.FromMilliseconds(50): after a write the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).
   > /// <summary>After a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).</summary>     public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);
9. **[Rule]** InferenceStreamAccumulator is sealed, so no class can inherit from it.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger,

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes, and returns the accumulated content, reasoning and metadata.
   > /// Iterates an LLM streaming response into the output and collating streams, publishing fragments /// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.
2. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync starts WriteAsync over the pending channel's reader before enumerating updates, passing the producerDone task, context, the PubSub channel and the cancellation token.
   > var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);
3. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync takes the PubSub channel name from the thread id of the context, via RedisChannel.Literal(ChatStreams.Channel(context.ThreadId)).
   > var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));
4. **[Rule]** InferenceStreamAccumulator.AccumulateAsync enumerates updates with updates.WithCancellation(cancellationToken) and passes the same token to WriteAsync and to FinalizeStreamsAsync.
   > await foreach (var update in updates.WithCancellation(cancellationToken))
5. **[Rule]** InferenceStreamAccumulator.AccumulateAsync awaits the writer as soon as writer.IsCompleted, so a writer that has failed surfaces its failure instead of letting the whole reply be read first.
   > // A writer that has stopped has failed; surface it rather than read the whole reply first.             if (writer.IsCompleted) { await writer.ConfigureAwait(false); }
6. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync appends a non-empty TextReasoningContent's text to the pooled char buffer and enqueues it as a Piece with Collating: true.
   > reasoningBuffer.Write(reasoning.Text.AsSpan());                         pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));
7. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync logs each reasoning fragment at Debug level with the template '[Collating] {Text}' only when logger.IsEnabled(LogLevel.Debug).
   > if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug("[Collating] {Text}", reasoning.Text); }
8. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync keeps the usage details of the last UsageContent it sees, assigning usage = usageContent.Details.
   > case UsageContent usageContent:                         usage = usageContent.Details;
9. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync overwrites role, finishReason and model as updates carry them, keeping the last role and finishReason seen and the last non-empty ModelId.
   > if (update.Role is { } r) { role = r.Value; }             if (update.FinishReason is { } fr) { finishReason = fr.Value; }             if (update.ModelId is { Length: > 0 } mid) { model = mid; }
10. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync appends non-empty update.Text to the pooled char content buffer and enqueues it as a Piece with Collating: false.
   > contentBuffer.Write(text.AsSpan());                 pending.Writer.TryWrite(new Piece(Collating: false, text));
11. **[Rule]** InferenceStreamAccumulator.AccumulateAsync calls pending.Writer.TryComplete() and producerDone.TrySetResult() in a finally block, so the writer is always signalled to stop even when the read loop throws.
   > pending.Writer.TryComplete();         producerDone.TrySetResult();
12. **[Behaviour]** After the read loop, InferenceStreamAccumulator.AccumulateAsync awaits the writer for its (outputOffset, collatingOffset) tuple and then calls FinalizeStreamsAsync with those offsets, the PubSub channel and the cancellation token.
   > var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);      await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);
13. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult whose reasoning and content are null unless the corresponding buffer has WrittenCount > 0, in which case it returns the buffered characters as a string.
   > reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null,         contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null,
14. **[Design]** InferenceStreamAccumulator.AccumulateAsync creates an unbounded Channel<Piece> configured with SingleReader = true and SingleWriter = true, matching one reading writer and one enqueuing loop.
   > var pending = Channel.CreateUnbounded<Piece>(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });
15. **[Design]** InferenceStreamAccumulator.AccumulateAsync creates the producerDone TaskCompletionSource with TaskCreationOptions.RunContinuationsAsynchronously so continuations do not run inline on the signalling thread.
   > var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
16. **[Design]** InferenceStreamAccumulator.AccumulateAsync holds its reasoningBuffer and contentBuffer as ArrayPoolBufferWriter<char> declared with using var, so they are disposed when the method's scope ends.
   > using var reasoningBuffer = new ArrayPoolBufferWriter<char>();     using var contentBuffer = new ArrayPoolBufferWriter<char>();

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Design]** Piece is a record struct declared private inside InferenceStreamAccumulator, carrying two components: a bool Collating and a string Text.
   > private readonly record struct Piece(bool Collating, string Text)
2. **[Rule]** Because InferenceStreamAccumulator.Piece is declared readonly, its Collating and Text components cannot be reassigned once a Piece exists.
   > private readonly record struct Piece(bool Collating, string Text)
3. **[Rule]** Piece is private, so only code inside InferenceStreamAccumulator can name or use it.
   > private readonly record struct Piece(bool Collating, string Text)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.WriteAsync drains the queue in order, emitting one chunk per run of reasoning or content.
   > /// <summary>Drains the queue in order, one chunk per run of reasoning or content.</summary>
2. **[Behaviour]** InferenceStreamAccumulator.WriteAsync puts the first token out at once and makes later writes wait out the flush interval, except once the reply has ended.
   > /// <remarks>The first token goes out at once; later writes wait out the interval, unless the reply has ended.</remarks>
3. **[Behaviour]** The FlushAsync helper inside InferenceStreamAccumulator.WriteAsync returns without writing or publishing when the chunk's Length is 0.
   > if (chunk.Length == 0) { return; }
4. **[Behaviour]** WriteAsync's FlushAsync writes a collating chunk to context.CollatingKey via WriteAndPublishAsync with contentType ChatConstants.CollatingContentType, passing context.MessageId, pubSubChannel and the cancellation token.
   > collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);
5. **[Behaviour]** WriteAsync's FlushAsync writes a non-collating chunk to context.OutputKey via WriteAndPublishAsync with contentType: null, passing context.MessageId, pubSubChannel and the cancellation token.
   > output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);
6. **[Rule]** WriteAsync flushes the chunk before appending any piece that would push it past MaxChunkChars characters, so a chunk never grows beyond MaxChunkChars.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
7. **[Behaviour]** WriteAsync flushes the current chunk whenever an incoming piece's Collating flag differs from the chunk's, keeping reasoning and content in separate chunks.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
8. **[Behaviour]** While producerDone is not completed, WriteAsync waits up to _flushInterval for it before the next read, suppressing exceptions from that wait with ConfigureAwaitOptions.SuppressThrowing.
   > await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);
9. **[Behaviour]** InferenceStreamAccumulator.WriteAsync skips the _flushInterval pacing delay altogether once producerDone has completed, so no wait happens when the reply has ended.
   > if (!producerDone.IsCompleted)
10. **[Behaviour]** WriteAsync honours its cancellationToken while waiting for pieces and calls cancellationToken.ThrowIfCancellationRequested() after each pacing delay, so it aborts on cancellation.
   > cancellationToken.ThrowIfCancellationRequested();
11. **[Behaviour]** WriteAsync returns an (Output, Collating) tuple holding the totals carried across its awaited WriteAndPublishAsync calls, starting both counters at 0.
   > return (output, collating);

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync appends the encoded text to the Redis stream at streamKey and offset via IStreamWriter.AppendChunkAsync and publishes the text as a ChatFragment on the given RedisChannel, awaiting both.
   >         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));          await Task.WhenAll(append, publish).ConfigureAwait(false);
2. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the result awaited from the stream append task, not from the PubSub publish.
   >         return await append.ConfigureAwait(false);
3. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync issues the append and the publish together with Task.WhenAll so Redis keeps their order and they share a round trip.
   >         // Issued together on one connection, so Redis keeps their order and they share a round trip.
4. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync encodes the UTF-8 text into a byte buffer rented from ArrayPool<byte>.Shared and sized by Encoding.UTF8.GetMaxByteCount(text.Length), to avoid a byte[] allocation per chunk.
   >         var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);         var rentedBytes = ArrayPool<byte>.Shared.Rent(maxByteCount);
5. **[Rule]** The buffer rented for the chunk is always handed back to ArrayPool<byte>.Shared, in the finally block, so it is returned even if the append or publish fails.
   >         ArrayPool<byte>.Shared.Return(rentedBytes);
6. **[Behaviour]** The ChatFragment published by InferenceStreamAccumulator.WriteAndPublishAsync carries the messageId argument, a fresh Guid.CreateVersion7(), the text, the caller's contentType, and IsFinal set to false.
   >         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));
7. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync forwards its cancellationToken to the IStreamWriter.AppendChunkAsync stream append.
   > streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating stream through streamWriter.FinalizeAsync at context.CollatingKey, at collatingOffset, only when collatingOffset is greater than 0.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
2. **[Behaviour]** When collatingOffset is greater than 0, InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final, empty ChatFragment on pubSubChannel carrying ContentType: ChatConstants.CollatingContentType and a fresh Guid.CreateVersion7() id.
   >         await PublishFragmentAsync(pubSubChannel, new ChatFragment(             context.MessageId, Guid.CreateVersion7(), string.Empty,             IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);
3. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync finalizes only the output stream, through streamWriter.FinalizeAsync at context.OutputKey with outputOffset, when outputOffset is greater than 0.
   >     if (outputOffset > 0)     {         await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)
4. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync always ends by publishing one final empty ChatFragment with IsFinal: true on pubSubChannel, which signals stream completion to the Dashboard.
   >     // Final fragment signals stream completion to Dashboard.     await PublishFragmentAsync(pubSubChannel, new ChatFragment(         context.MessageId, Guid.CreateVersion7(), string.Empty,         IsFinal: true)).ConfigureAwait(false);
5. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync awaits every streamWriter.FinalizeAsync and PublishFragmentAsync call with ConfigureAwait(false), so none of its continuations resume on the caller's captured context.
   >             .ConfigureAwait(false);
6. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync hands its cancellationToken parameter to each streamWriter.FinalizeAsync call, so those writes honour cancellation.
   > await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync serializes the ChatFragment with JsonSerializer.Serialize and publishes the resulting payload on the given RedisChannel.
   > var payload = JsonSerializer.Serialize(fragment);
2. **[Design]** InferenceStreamAccumulator.PublishFragmentAsync publishes through the injected IConnectionMultiplexer by taking its subscriber and calling PublishAsync on it, rather than through a stream writer.
   > await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
3. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync awaits the Redis publish with ConfigureAwait(false), so it does not resume on the captured caller context.
   > .ConfigureAwait(false);

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-qwen4-35b-a3b-20261231-9-adapted",
  "startedAt": "2027-01-01T06:28:46.2371961Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs",
  "extractor": {
    "modelKey": "qwen4-35b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cfef-c220-74f7-8770-0ee349c51694",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-7b6e-9e64-3c50d6a5af77",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub, with all I/O going through injected interfaces.",
          "evidence": "/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In InferenceStreamAccumulator the loop reading the model only buffers and enqueues, while one writer drains whatever has queued since its last write into a single chunk and fragment.",
          "evidence": "/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator waits nothing when tokens are sparse and lets batches grow under load, so a reply is tens of stream entries, not one per token (MILESTONE_00: never one token per entry).",
          "evidence": "/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator receives its ILogger\u003CInferenceStreamAccumulator\u003E, its IStreamWriter and its IConnectionMultiplexer as primary-constructor parameters rather than creating them itself.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator\u0027s flushInterval parameter is optional and defaults to null, meaning the caller supplies no explicit flush interval.",
          "evidence": "IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator sets its _flushInterval field to flushInterval ?? DefaultFlushInterval, falling back to the 50 ms default when no interval was supplied.",
          "evidence": "private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator caps a chunk at MaxChunkChars, the internal constant 8192, and a chunk never grows past that many characters however much has queued.",
          "evidence": "/// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator\u0027s public static readonly DefaultFlushInterval is TimeSpan.FromMilliseconds(50): after a write the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).",
          "evidence": "/// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator is sealed, so no class can inherit from it.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger,"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-7042-8cc7-55d519983d61",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes, and returns the accumulated content, reasoning and metadata.",
          "evidence": "/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync starts WriteAsync over the pending channel\u0027s reader before enumerating updates, passing the producerDone task, context, the PubSub channel and the cancellation token.",
          "evidence": "var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync takes the PubSub channel name from the thread id of the context, via RedisChannel.Literal(ChatStreams.Channel(context.ThreadId)).",
          "evidence": "var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.AccumulateAsync enumerates updates with updates.WithCancellation(cancellationToken) and passes the same token to WriteAsync and to FinalizeStreamsAsync.",
          "evidence": "await foreach (var update in updates.WithCancellation(cancellationToken))"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits the writer as soon as writer.IsCompleted, so a writer that has failed surfaces its failure instead of letting the whole reply be read first.",
          "evidence": "// A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync appends a non-empty TextReasoningContent\u0027s text to the pooled char buffer and enqueues it as a Piece with Collating: true.",
          "evidence": "reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync logs each reasoning fragment at Debug level with the template \u0027[Collating] {Text}\u0027 only when logger.IsEnabled(LogLevel.Debug).",
          "evidence": "if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync keeps the usage details of the last UsageContent it sees, assigning usage = usageContent.Details.",
          "evidence": "case UsageContent usageContent:\n                        usage = usageContent.Details;"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync overwrites role, finishReason and model as updates carry them, keeping the last role and finishReason seen and the last non-empty ModelId.",
          "evidence": "if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync appends non-empty update.Text to the pooled char content buffer and enqueues it as a Piece with Collating: false.",
          "evidence": "contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.AccumulateAsync calls pending.Writer.TryComplete() and producerDone.TrySetResult() in a finally block, so the writer is always signalled to stop even when the read loop throws.",
          "evidence": "pending.Writer.TryComplete();\n        producerDone.TrySetResult();"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "After the read loop, InferenceStreamAccumulator.AccumulateAsync awaits the writer for its (outputOffset, collatingOffset) tuple and then calls FinalizeStreamsAsync with those offsets, the PubSub channel and the cancellation token.",
          "evidence": "var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult whose reasoning and content are null unless the corresponding buffer has WrittenCount \u003E 0, in which case it returns the buffered characters as a string.",
          "evidence": "reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync creates an unbounded Channel\u003CPiece\u003E configured with SingleReader = true and SingleWriter = true, matching one reading writer and one enqueuing loop.",
          "evidence": "var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync creates the producerDone TaskCompletionSource with TaskCreationOptions.RunContinuationsAsynchronously so continuations do not run inline on the signalling thread.",
          "evidence": "var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync holds its reasoningBuffer and contentBuffer as ArrayPoolBufferWriter\u003Cchar\u003E declared with using var, so they are disposed when the method\u0027s scope ends.",
          "evidence": "using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-7910-a169-8f4ed8cf6dcd",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Piece is a record struct declared private inside InferenceStreamAccumulator, carrying two components: a bool Collating and a string Text.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Because InferenceStreamAccumulator.Piece is declared readonly, its Collating and Text components cannot be reassigned once a Piece exists.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Piece is private, so only code inside InferenceStreamAccumulator can name or use it.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-7f0f-ba82-d466f3859d43",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003C(long Output, long Collating)\u003E WriteAsync(ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E\n/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\nprivate async Task\u003C(long Output, long Collating)\u003E WriteAsync(\n    ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    long output = 0;\n    long collating = 0;\n    var chunk = new StringBuilder();\n    var chunkCollating = false;\n\n    async Task FlushAsync()\n    {\n        if (chunk.Length == 0) { return; }\n\n        var text = chunk.ToString();\n        chunk.Clear();\n\n        if (chunkCollating)\n        {\n            collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n        else\n        {\n            output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n    }\n\n    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))\n        {\n            if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))\n            {\n                await FlushAsync().ConfigureAwait(false);\n            }\n\n            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);\n        }\n\n        await FlushAsync().ConfigureAwait(false);\n\n        if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();\n        }\n    }\n\n    return (output, collating);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.WriteAsync drains the queue in order, emitting one chunk per run of reasoning or content.",
          "evidence": "/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync puts the first token out at once and makes later writes wait out the flush interval, except once the reply has ended.",
          "evidence": "/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The FlushAsync helper inside InferenceStreamAccumulator.WriteAsync returns without writing or publishing when the chunk\u0027s Length is 0.",
          "evidence": "if (chunk.Length == 0) { return; }"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "WriteAsync\u0027s FlushAsync writes a collating chunk to context.CollatingKey via WriteAndPublishAsync with contentType ChatConstants.CollatingContentType, passing context.MessageId, pubSubChannel and the cancellation token.",
          "evidence": "collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "WriteAsync\u0027s FlushAsync writes a non-collating chunk to context.OutputKey via WriteAndPublishAsync with contentType: null, passing context.MessageId, pubSubChannel and the cancellation token.",
          "evidence": "output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "WriteAsync flushes the chunk before appending any piece that would push it past MaxChunkChars characters, so a chunk never grows beyond MaxChunkChars.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "WriteAsync flushes the current chunk whenever an incoming piece\u0027s Collating flag differs from the chunk\u0027s, keeping reasoning and content in separate chunks.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "While producerDone is not completed, WriteAsync waits up to _flushInterval for it before the next read, suppressing exceptions from that wait with ConfigureAwaitOptions.SuppressThrowing.",
          "evidence": "await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync skips the _flushInterval pacing delay altogether once producerDone has completed, so no wait happens when the reply has ended.",
          "evidence": "if (!producerDone.IsCompleted)"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "WriteAsync honours its cancellationToken while waiting for pieces and calls cancellationToken.ThrowIfCancellationRequested() after each pacing delay, so it aborts on cancellation.",
          "evidence": "cancellationToken.ThrowIfCancellationRequested();"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "WriteAsync returns an (Output, Collating) tuple holding the totals carried across its awaited WriteAndPublishAsync calls, starting both counters at 0.",
          "evidence": "return (output, collating);"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-765e-9771-d09f4027d00a",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync appends the encoded text to the Redis stream at streamKey and offset via IStreamWriter.AppendChunkAsync and publishes the text as a ChatFragment on the given RedisChannel, awaiting both.",
          "evidence": "        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the result awaited from the stream append task, not from the PubSub publish.",
          "evidence": "        return await append.ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync issues the append and the publish together with Task.WhenAll so Redis keeps their order and they share a round trip.",
          "evidence": "        // Issued together on one connection, so Redis keeps their order and they share a round trip."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync encodes the UTF-8 text into a byte buffer rented from ArrayPool\u003Cbyte\u003E.Shared and sized by Encoding.UTF8.GetMaxByteCount(text.Length), to avoid a byte[] allocation per chunk.",
          "evidence": "        var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n        var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The buffer rented for the chunk is always handed back to ArrayPool\u003Cbyte\u003E.Shared, in the finally block, so it is returned even if the append or publish fails.",
          "evidence": "        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The ChatFragment published by InferenceStreamAccumulator.WriteAndPublishAsync carries the messageId argument, a fresh Guid.CreateVersion7(), the text, the caller\u0027s contentType, and IsFinal set to false.",
          "evidence": "        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync forwards its cancellationToken to the IStreamWriter.AppendChunkAsync stream append.",
          "evidence": "streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-77ab-a260-30d270561dd4",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating stream through streamWriter.FinalizeAsync at context.CollatingKey, at collatingOffset, only when collatingOffset is greater than 0.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When collatingOffset is greater than 0, InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final, empty ChatFragment on pubSubChannel carrying ContentType: ChatConstants.CollatingContentType and a fresh Guid.CreateVersion7() id.",
          "evidence": "        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync finalizes only the output stream, through streamWriter.FinalizeAsync at context.OutputKey with outputOffset, when outputOffset is greater than 0.",
          "evidence": "    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync always ends by publishing one final empty ChatFragment with IsFinal: true on pubSubChannel, which signals stream completion to the Dashboard.",
          "evidence": "    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync awaits every streamWriter.FinalizeAsync and PublishFragmentAsync call with ConfigureAwait(false), so none of its continuations resume on the caller\u0027s captured context.",
          "evidence": "            .ConfigureAwait(false);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync hands its cancellationToken parameter to each streamWriter.FinalizeAsync call, so those writes honour cancellation.",
          "evidence": "await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfef-c220-7c5e-ba31-d8946b6d2fb9",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync serializes the ChatFragment with JsonSerializer.Serialize and publishes the resulting payload on the given RedisChannel.",
          "evidence": "var payload = JsonSerializer.Serialize(fragment);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync publishes through the injected IConnectionMultiplexer by taking its subscriber and calling PublishAsync on it, rather than through a stream writer.",
          "evidence": "await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync awaits the Redis publish with ConfigureAwait(false), so it does not resume on the captured caller context.",
          "evidence": ".ConfigureAwait(false);"
        }
      ],
      "rejected": []
    }
  ]
}
```
