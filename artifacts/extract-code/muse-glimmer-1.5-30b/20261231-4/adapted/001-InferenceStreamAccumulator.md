# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-muse-glimmer-1.5-30b-20261231-4-adapted` at 2026-12-31 03:17:52Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

47 facts from 8 sections, 6 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Purpose]** InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.
   > /// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis /// PubSub. All I/O goes through injected interfaces.
2. **[Rule]** InferenceStreamAccumulator is sealed, so nothing can inherit from it.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
3. **[Design]** InferenceStreamAccumulator does all I/O through injected interfaces: ILogger<InferenceStreamAccumulator>, IStreamWriter, and IConnectionMultiplexer.
   > /// PubSub. All I/O goes through injected interfaces. public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
4. **[Behaviour]** InferenceStreamAccumulator's reading loop only buffers and enqueues, and one writer drains what has queued since the writer's last write into a single chunk and fragment.
   > /// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since /// its last write into a single chunk and fragment.
5. **[Rule]** InferenceStreamAccumulator.MaxChunkChars is the internal constant 8192, and a chunk never grows past 8192 characters, however much has queued.
   >     /// <summary>A chunk never grows past this many characters, however much has queued.</summary>     internal const int MaxChunkChars = 8192;
6. **[Definition]** InferenceStreamAccumulator.DefaultFlushInterval is the public static readonly TimeSpan of 50 milliseconds, and after a write the next write waits at least that long.
   >     /// <summary>After a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).</summary>     public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator batches queued tokens so a reply is tens of stream entries, not one per token, and nothing waits when tokens are sparse. — evidence does not appear in the section
  - evidence: "/// Nothing waits when tokens are sparse, and under load the batches grow on their own, so a reply is tens of stream entries, not one per token
/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25."
- _[Design]_ InferenceStreamAccumulator uses the supplied flushInterval, or DefaultFlushInterval when flushInterval is null. — evidence does not appear in the section
  - evidence: "public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishes fragments for the Dashboard while iterating, and returns the accumulated content, reasoning, and metadata.
   > /// <summary> /// Iterates an LLM streaming response into the output and collating streams, publishing fragments /// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata. /// </summary>
2. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync starts WriteAsync on pending.Reader, with producerDone.Task, context, pubSubChannel, and cancellationToken, before iterating updates.
   >     var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);      try     {         await foreach (var update in updates.WithCancellation(cancellationToken))
3. **[Design]** InferenceStreamAccumulator.AccumulateAsync creates an unbounded Channel<Piece> with SingleReader and SingleWriter set to true, and a TaskCompletionSource with RunContinuationsAsynchronously.
   >     var pending = Channel.CreateUnbounded<Piece>(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });     var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
4. **[Design]** InferenceStreamAccumulator.AccumulateAsync buffers reasoning and content separately in two using ArrayPoolBufferWriter<char> instances, reasoningBuffer and contentBuffer, disposing both when AccumulateAsync exits.
   >     using var reasoningBuffer = new ArrayPoolBufferWriter<char>();     using var contentBuffer = new ArrayPoolBufferWriter<char>();
5. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync uses RedisChannel.Literal(ChatStreams.Channel(context.ThreadId)) as pubSubChannel for the thread identified by context.ThreadId.
   >     var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));
6. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync awaits writer immediately when writer.IsCompleted, surfacing a writer failure instead of reading the whole reply first.
   >             // A writer that has stopped has failed; surface it rather than read the whole reply first.             if (writer.IsCompleted) { await writer.ConfigureAwait(false); }
7. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync writes non-empty TextReasoningContent text to reasoningBuffer and enqueues Piece(Collating: true, reasoning.Text) on pending.
   >                     case TextReasoningContent reasoning when reasoning.Text is { Length: > 0 }:                         reasoningBuffer.Write(reasoning.Text.AsSpan());                         pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));
8. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync logs '[Collating] {Text}' at LogLevel.Debug when logger.IsEnabled(LogLevel.Debug) for each non-empty reasoning fragment.
   >                         if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug("[Collating] {Text}", reasoning.Text); }
9. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync sets usage to usageContent.Details for each UsageContent encountered in update.Contents.
   >                     case UsageContent usageContent:                         usage = usageContent.Details;
10. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync captures role and finishReason from update.Role and update.FinishReason, and model from update.ModelId only when ModelId is non-empty.
   >             if (update.Role is { } r) { role = r.Value; }             if (update.FinishReason is { } fr) { finishReason = fr.Value; }             if (update.ModelId is { Length: > 0 } mid) { model = mid; }
11. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync writes non-empty update.Text to contentBuffer and enqueues Piece(Collating: false, text) on pending.
   >             if (update.Text is { Length: > 0 } text)             {                 contentBuffer.Write(text.AsSpan());                 pending.Writer.TryWrite(new Piece(Collating: false, text));
12. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync completes pending.Writer and sets producerDone in a finally block, so completion happens after the update loop finishes or unwinds.
   >     finally     {         pending.Writer.TryComplete();         producerDone.TrySetResult();     }
13. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync awaits writer to obtain outputOffset and collatingOffset, then calls FinalizeStreamsAsync with context, both offsets, pubSubChannel, and cancellationToken.
   >     var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);      await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);
14. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns StreamAccumulatorResult with role, finishReason, model, and usage, and with reasoning and content as strings only when their buffers have WrittenCount greater than 0, otherwise null.
   >     return new StreamAccumulatorResult(         role, finishReason,         reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null,         contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null,         model, usage);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.AccumulateAsync honours cancellationToken by enumerating updates.WithCancellation(cancellationToken) and passing cancellationToken to WriteAsync and FinalizeStreamsAsync. — evidence does not appear in the section
  - evidence: "    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);
        await foreach (var update in updates.WithCancellation(cancellationToken))
    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Design]** InferenceStreamAccumulator.Piece is declared as a private readonly record struct.
   > private readonly record struct Piece(bool Collating, string Text)
2. **[Design]** InferenceStreamAccumulator.Piece holds a bool Collating and a string Text.
   > private readonly record struct Piece(bool Collating, string Text)
3. **[Rule]** InferenceStreamAccumulator.Piece is private, so only code inside InferenceStreamAccumulator can use InferenceStreamAccumulator.Piece.
   > private readonly record struct Piece(bool Collating, string Text)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.WriteAsync drains the queue in order, one chunk per run of reasoning or content.
   > /// <summary>Drains the queue in order, one chunk per run of reasoning or content.</summary>
2. **[Behaviour]** InferenceStreamAccumulator.WriteAsync waits for the reader to be readable with cancellationToken, then drains every currently available piece in order with reader.TryRead.
   >     while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))     {         while (reader.TryRead(out var piece))
3. **[Behaviour]** InferenceStreamAccumulator.WriteAsync accumulates each piece by setting chunkCollating from piece.Collating and appending piece.Text to the StringBuilder chunk.
   >             chunkCollating = piece.Collating;             chunk.Append(piece.Text);
4. **[Behaviour]** InferenceStreamAccumulator.WriteAsync flushes the current chunk before appending a piece whose Collating differs from chunkCollating, when the chunk is non-empty.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
5. **[Rule]** InferenceStreamAccumulator.WriteAsync flushes the current chunk before appending a piece that would make chunk.Length plus piece.Text.Length exceed MaxChunkChars (8192).
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
6. **[Behaviour]** InferenceStreamAccumulator.WriteAsync does nothing in FlushAsync when chunk.Length is 0, returning without a write.
   > if (chunk.Length == 0) { return; }
7. **[Behaviour]** InferenceStreamAccumulator.WriteAsync copies the chunk to text and clears the chunk before calling WriteAndPublishAsync.
   >         var text = chunk.ToString();         chunk.Clear();
8. **[Behaviour]** For a collating chunk, InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync with context.CollatingKey, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel and cancellationToken, storing the result in collating.
   > collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);
9. **[Behaviour]** For a non-collating chunk, InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync with context.OutputKey, context.MessageId, contentType: null, pubSubChannel and cancellationToken, storing the result in output.
   > output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);
10. **[Behaviour]** InferenceStreamAccumulator.WriteAsync returns (output, collating), the accumulated counts for content and collating writes.
   > return (output, collating);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.WriteAsync sends the first token at once, waits up to _flushInterval (50 ms by default) for producerDone on later writes, and skips that wait when producerDone is already completed. — evidence does not appear in the section
  - evidence: "/// <remarks>The first token goes out at once; later writes wait out the interval, unless the reply has ended.</remarks>
        if (!producerDone.IsCompleted)
            await producerDone.WaitAsync(_flushInterval, cancellationToken, ConfigureAwaitOptions.SuppressThrowing);"
- _[Rule]_ InferenceStreamAccumulator.WriteAsync calls cancellationToken.ThrowIfCancellationRequested after producerDone.WaitAsync with ConfigureAwaitOptions.SuppressThrowing, so cancellation still throws. — evidence does not appear in the section
  - evidence: "            await producerDone.WaitAsync(_flushInterval, cancellationToken, ConfigureAwaitOptions.SuppressThrowing);
            cancellationToken.ThrowIfCancellationRequested();"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Design]** InferenceStreamAccumulator.WriteAndPublishAsync encodes text as UTF-8 into a buffer rented from ArrayPool<byte>.Shared, sized by Encoding.UTF8.GetMaxByteCount(text.Length), avoiding a byte[] allocation per chunk.
   >     // Encode to a rented buffer — avoids a byte[] allocation per chunk.     var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);     var rentedBytes = ArrayPool<byte>.Shared.Rent(maxByteCount);     try     {         var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);
2. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync calls streamWriter.AppendChunkAsync with only the first bytesWritten bytes of the rented buffer, plus streamKey, offset, and cancellationToken.
   >         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);
3. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync publishes a non-final ChatFragment on pubSubChannel, reusing messageId and contentType, with a new Guid.CreateVersion7() fragment id and the original text.
   >         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));
4. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync starts the stream append and the publish together, then awaits both with Task.WhenAll, so Redis keeps their order and they share a round trip.
   >         // Issued together on one connection, so Redis keeps their order and they share a round trip.         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));          await Task.WhenAll(append, publish).ConfigureAwait(false);
5. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the long result of the stream append, after both the append and the publish have completed.
   >         await Task.WhenAll(append, publish).ConfigureAwait(false);         return await append.ConfigureAwait(false);
6. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the rented buffer to ArrayPool<byte>.Shared in a finally block, after the write and publish attempt.
   >     finally     {         ArrayPool<byte>.Shared.Return(rentedBytes);     }

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.CollatingKey with collatingOffset only when collatingOffset > 0.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)             .ConfigureAwait(false);
2. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final ChatFragment for context.MessageId with a new Guid.CreateVersion7(), empty content, IsFinal true, and ContentType ChatConstants.CollatingContentType on pubSubChannel only when collatingOffset > 0.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)             .ConfigureAwait(false);          await PublishFragmentAsync(pubSubChannel, new ChatFragment(             context.MessageId, Guid.CreateVersion7(), string.Empty,             IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);
3. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.OutputKey with outputOffset only when outputOffset > 0.
   >     if (outputOffset > 0)     {         await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)             .ConfigureAwait(false);
4. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync always publishes a final ChatFragment for context.MessageId with a new Guid.CreateVersion7(), empty content, and IsFinal true on pubSubChannel, signalling stream completion to Dashboard.
   >     // Final fragment signals stream completion to Dashboard.     await PublishFragmentAsync(pubSubChannel, new ChatFragment(         context.MessageId, Guid.CreateVersion7(), string.Empty,         IsFinal: true)).ConfigureAwait(false);
5. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating stream and publishes the collating fragment first, then finalizes the output stream, then publishes the final completion fragment last.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)             .ConfigureAwait(false);          await PublishFragmentAsync(pubSubChannel, new ChatFragment(             context.MessageId, Guid.CreateVersion7(), string.Empty,             IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);     }      if (outputOffset > 0)     {         await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)             .ConfigureAwait(false);     }      // Final fragment signals stream completion to Dashboard.     await PublishFragmentAsync(pubSubChannel, new ChatFragment(         context.MessageId, Guid.CreateVersion7(), string.Empty,         IsFinal: true)).ConfigureAwait(false);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.FinalizeStreamsAsync passes cancellationToken to each streamWriter.FinalizeAsync call for the collating and output streams. — evidence does not appear in the section
  - evidence: "        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync serializes the ChatFragment argument into a JSON payload with JsonSerializer.Serialize.
   >     var payload = JsonSerializer.Serialize(fragment);
2. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync publishes the serialized JSON payload to the supplied RedisChannel via redis.GetSubscriber().PublishAsync.
   >     await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
3. **[Design]** InferenceStreamAccumulator.PublishFragmentAsync awaits the publish with ConfigureAwait(false).
   >     await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-muse-glimmer-1.5-30b-20261231-4-adapted",
  "startedAt": "2026-12-31T03:17:52.4693889Z",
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
      "entryId": "01a2ca1a-a0d8-7f34-994d-feedcae0d556",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2ca1a-a0d8-7587-920c-9345e3e61ced",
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
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator is sealed, so nothing can inherit from it.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator does all I/O through injected interfaces: ILogger\u003CInferenceStreamAccumulator\u003E, IStreamWriter, and IConnectionMultiplexer.",
          "evidence": "/// PubSub. All I/O goes through injected interfaces.\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator\u0027s reading loop only buffers and enqueues, and one writer drains what has queued since the writer\u0027s last write into a single chunk and fragment.",
          "evidence": "/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.MaxChunkChars is the internal constant 8192, and a chunk never grows past 8192 characters, however much has queued.",
          "evidence": "    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.DefaultFlushInterval is the public static readonly TimeSpan of 50 milliseconds, and after a write the next write waits at least that long.",
          "evidence": "    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator batches queued tokens so a reply is tens of stream entries, not one per token, and nothing waits when tokens are sparse.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// Nothing waits when tokens are sparse, and under load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25."
        },
        {
          "kind": "Design",
          "statement": "InferenceStreamAccumulator uses the supplied flushInterval, or DefaultFlushInterval when flushInterval is null.",
          "reason": "evidence does not appear in the section",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
        }
      ]
    },
    {
      "entryId": "01a2ca1a-a0d8-76c1-8f79-e07cfeb07339",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishes fragments for the Dashboard while iterating, and returns the accumulated content, reasoning, and metadata.",
          "evidence": "/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync starts WriteAsync on pending.Reader, with producerDone.Task, context, pubSubChannel, and cancellationToken, before iterating updates.",
          "evidence": "    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync creates an unbounded Channel\u003CPiece\u003E with SingleReader and SingleWriter set to true, and a TaskCompletionSource with RunContinuationsAsynchronously.",
          "evidence": "    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.AccumulateAsync buffers reasoning and content separately in two using ArrayPoolBufferWriter\u003Cchar\u003E instances, reasoningBuffer and contentBuffer, disposing both when AccumulateAsync exits.",
          "evidence": "    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync uses RedisChannel.Literal(ChatStreams.Channel(context.ThreadId)) as pubSubChannel for the thread identified by context.ThreadId.",
          "evidence": "    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits writer immediately when writer.IsCompleted, surfacing a writer failure instead of reading the whole reply first.",
          "evidence": "            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty TextReasoningContent text to reasoningBuffer and enqueues Piece(Collating: true, reasoning.Text) on pending.",
          "evidence": "                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync logs \u0027[Collating] {Text}\u0027 at LogLevel.Debug when logger.IsEnabled(LogLevel.Debug) for each non-empty reasoning fragment.",
          "evidence": "                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync sets usage to usageContent.Details for each UsageContent encountered in update.Contents.",
          "evidence": "                    case UsageContent usageContent:\n                        usage = usageContent.Details;"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync captures role and finishReason from update.Role and update.FinishReason, and model from update.ModelId only when ModelId is non-empty.",
          "evidence": "            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty update.Text to contentBuffer and enqueues Piece(Collating: false, text) on pending.",
          "evidence": "            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync completes pending.Writer and sets producerDone in a finally block, so completion happens after the update loop finishes or unwinds.",
          "evidence": "    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits writer to obtain outputOffset and collatingOffset, then calls FinalizeStreamsAsync with context, both offsets, pubSubChannel, and cancellationToken.",
          "evidence": "    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns StreamAccumulatorResult with role, finishReason, model, and usage, and with reasoning and content as strings only when their buffers have WrittenCount greater than 0, otherwise null.",
          "evidence": "    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync honours cancellationToken by enumerating updates.WithCancellation(cancellationToken) and passing cancellationToken to WriteAsync and FinalizeStreamsAsync.",
          "reason": "evidence does not appear in the section",
          "evidence": "    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        }
      ]
    },
    {
      "entryId": "01a2ca1a-a0d8-7b3d-b9ca-80051487331b",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.Piece is declared as a private readonly record struct.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.Piece holds a bool Collating and a string Text.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.Piece is private, so only code inside InferenceStreamAccumulator can use InferenceStreamAccumulator.Piece.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca1a-a0d8-72e5-81dd-bd9d6e1043d4",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003C(long Output, long Collating)\u003E WriteAsync(ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E\n/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\nprivate async Task\u003C(long Output, long Collating)\u003E WriteAsync(\n    ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    long output = 0;\n    long collating = 0;\n    var chunk = new StringBuilder();\n    var chunkCollating = false;\n\n    async Task FlushAsync()\n    {\n        if (chunk.Length == 0) { return; }\n\n        var text = chunk.ToString();\n        chunk.Clear();\n\n        if (chunkCollating)\n        {\n            collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n        else\n        {\n            output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n    }\n\n    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))\n        {\n            if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))\n            {\n                await FlushAsync().ConfigureAwait(false);\n            }\n\n            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);\n        }\n\n        await FlushAsync().ConfigureAwait(false);\n\n        if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();\n        }\n    }\n\n    return (output, collating);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.WriteAsync drains the queue in order, one chunk per run of reasoning or content.",
          "evidence": "/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync waits for the reader to be readable with cancellationToken, then drains every currently available piece in order with reader.TryRead.",
          "evidence": "    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync accumulates each piece by setting chunkCollating from piece.Collating and appending piece.Text to the StringBuilder chunk.",
          "evidence": "            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the current chunk before appending a piece whose Collating differs from chunkCollating, when the chunk is non-empty.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the current chunk before appending a piece that would make chunk.Length plus piece.Text.Length exceed MaxChunkChars (8192).",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync does nothing in FlushAsync when chunk.Length is 0, returning without a write.",
          "evidence": "if (chunk.Length == 0) { return; }"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync copies the chunk to text and clears the chunk before calling WriteAndPublishAsync.",
          "evidence": "        var text = chunk.ToString();\n        chunk.Clear();"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "For a collating chunk, InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync with context.CollatingKey, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel and cancellationToken, storing the result in collating.",
          "evidence": "collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "For a non-collating chunk, InferenceStreamAccumulator.WriteAsync calls WriteAndPublishAsync with context.OutputKey, context.MessageId, contentType: null, pubSubChannel and cancellationToken, storing the result in output.",
          "evidence": "output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync returns (output, collating), the accumulated counts for content and collating writes.",
          "evidence": "return (output, collating);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync sends the first token at once, waits up to _flushInterval (50 ms by default) for producerDone on later writes, and skips that wait when producerDone is already completed.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\n        if (!producerDone.IsCompleted)\n            await producerDone.WaitAsync(_flushInterval, cancellationToken, ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync calls cancellationToken.ThrowIfCancellationRequested after producerDone.WaitAsync with ConfigureAwaitOptions.SuppressThrowing, so cancellation still throws.",
          "reason": "evidence does not appear in the section",
          "evidence": "            await producerDone.WaitAsync(_flushInterval, cancellationToken, ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();"
        }
      ]
    },
    {
      "entryId": "01a2ca1a-a0d8-7bdf-aecb-f1ea244cd0be",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync encodes text as UTF-8 into a buffer rented from ArrayPool\u003Cbyte\u003E.Shared, sized by Encoding.UTF8.GetMaxByteCount(text.Length), avoiding a byte[] allocation per chunk.",
          "evidence": "    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync calls streamWriter.AppendChunkAsync with only the first bytesWritten bytes of the rented buffer, plus streamKey, offset, and cancellationToken.",
          "evidence": "        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync publishes a non-final ChatFragment on pubSubChannel, reusing messageId and contentType, with a new Guid.CreateVersion7() fragment id and the original text.",
          "evidence": "        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync starts the stream append and the publish together, then awaits both with Task.WhenAll, so Redis keeps their order and they share a round trip.",
          "evidence": "        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the long result of the stream append, after both the append and the publish have completed.",
          "evidence": "        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the rented buffer to ArrayPool\u003Cbyte\u003E.Shared in a finally block, after the write and publish attempt.",
          "evidence": "    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca1a-a0d8-7b55-a79f-48abec28f8eb",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.CollatingKey with collatingOffset only when collatingOffset \u003E 0.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final ChatFragment for context.MessageId with a new Guid.CreateVersion7(), empty content, IsFinal true, and ContentType ChatConstants.CollatingContentType on pubSubChannel only when collatingOffset \u003E 0.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync on context.OutputKey with outputOffset only when outputOffset \u003E 0.",
          "evidence": "    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync always publishes a final ChatFragment for context.MessageId with a new Guid.CreateVersion7(), empty content, and IsFinal true on pubSubChannel, signalling stream completion to Dashboard.",
          "evidence": "    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating stream and publishes the collating fragment first, then finalizes the output stream, then publishes the final completion fragment last.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync passes cancellationToken to each streamWriter.FinalizeAsync call for the collating and output streams.",
          "reason": "evidence does not appear in the section",
          "evidence": "        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        }
      ]
    },
    {
      "entryId": "01a2ca1a-a0d8-72d0-b3d5-cc7d263dbe9c",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync serializes the ChatFragment argument into a JSON payload with JsonSerializer.Serialize.",
          "evidence": "    var payload = JsonSerializer.Serialize(fragment);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync publishes the serialized JSON payload to the supplied RedisChannel via redis.GetSubscriber().PublishAsync.",
          "evidence": "    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync awaits the publish with ConfigureAwait(false).",
          "evidence": "    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        }
      ],
      "rejected": []
    }
  ]
}
```
