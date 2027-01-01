# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-swift-qwen3.8-27b-20261231-14-adapted` at 2027-01-01 02:09:48Z
- **Extractor** `swift-qwen3.8-27b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

49 facts from 8 sections, 2 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Purpose]** InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub.
   > /// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis /// PubSub. All I/O goes through injected interfaces.
2. **[Design]** InferenceStreamAccumulator keeps all I/O behind injected interfaces.
   > /// PubSub. All I/O goes through injected interfaces.
3. **[Behaviour]** InferenceStreamAccumulator's reading loop only buffers and enqueues tokens, and one writer drains the queued tokens into a single chunk and fragment per write.
   > /// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since /// its last write into a single chunk and fragment.
4. **[Behaviour]** InferenceStreamAccumulator does not wait when tokens are sparse, and under load its batches grow on their own.
   > /// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under /// load the batches grow on their own, so a reply is tens of stream entries, not one per token
5. **[Rule]** InferenceStreamAccumulator targets tens of stream entries per reply and never uses one token per entry.
   > /// load the batches grow on their own, so a reply is tens of stream entries, not one per token /// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.
6. **[Definition]** InferenceStreamAccumulator.MaxChunkChars is 8192, and a chunk never grows past that many characters.
   > /// <summary>A chunk never grows past this many characters, however much has queued.</summary>     internal const int MaxChunkChars = 8192;
7. **[Definition]** InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, and it is the minimum wait before the next write so a reply streams in 50 ms chunks.
   > /// <summary>After a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).</summary>     public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);
8. **[Design]** InferenceStreamAccumulator uses DefaultFlushInterval for _flushInterval when the primary constructor's flushInterval is null.
   >     private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;
9. **[Design]** InferenceStreamAccumulator's primary constructor gives flushInterval a null default.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
10. **[Design]** InferenceStreamAccumulator is declared sealed.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes, and returns the accumulated content, reasoning, and metadata.
   > /// Iterates an LLM streaming response into the output and collating streams, publishing fragments /// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.
2. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult holding the role, finish reason, the buffered reasoning and content strings, the model id, and the usage details.
   > return new StreamAccumulatorResult(         role, finishReason,
3. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns null for the reasoning field when no reasoning characters were buffered, and null for the content field when no content characters were buffered, otherwise the buffered text as a string.
   > reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null,         contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null,
4. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync checks writer.IsCompleted before each update and, when the writer has stopped (failed), awaits the writer to surface the failure rather than read the whole reply first.
   > // A writer that has stopped has failed; surface it rather than read the whole reply first.             if (writer.IsCompleted) { await writer.ConfigureAwait(false); }
5. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync builds its pub/sub channel with RedisChannel.Literal from ChatStreams.Channel of the context's ThreadId.
   > var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));
6. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync enqueues pieces into an unbounded single-reader, single-writer Channel of Piece while a writer task started by WriteAsync drains it.
   > var pending = Channel.CreateUnbounded<Piece>(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });     var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);
7. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync logs each non-empty reasoning text at Debug level with the [Collating] tag only when Debug logging is enabled.
   > if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug("[Collating] {Text}", reasoning.Text); }
8. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync completes the pending channel, awaits the writer for its output and collating offsets, then calls FinalizeStreamsAsync with those offsets and the pub/sub channel.
   > var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);      await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);

**Rejected**
- _[Rule]_ InferenceStreamAccumulator.AccumulateAsync wires its cancellation token into the update enumeration, the writer task, and the finalize step, so a cancellation stops all three. — evidence does not appear in the section
  - evidence: "await foreach (var update in updates.WithCancellation(cancellationToken))
    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
- _[Behaviour]_ InferenceStreamAccumulator.AccumulateAsync writes non-empty update.Text into the content buffer and a non-collating Piece, and each non-empty reasoning Text into the reasoning buffer and a collating Piece. — evidence does not appear in the section
  - evidence: "contentBuffer.Write(text.AsSpan());
                pending.Writer.TryWrite(new Piece(Collating: false, text));
                        reasoningBuffer.Write(reasoning.Text.AsSpan());
                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Design]** InferenceStreamAccumulator.Piece is declared as a private readonly record struct with a boolean Collating and a string Text.
   > private readonly record struct Piece(bool Collating, string Text)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.WriteAsync drains the queue in order, producing one chunk per run of reasoning or content.
   > /// <summary>Drains the queue in order, one chunk per run of reasoning or content.</summary>
2. **[Behaviour]** InferenceStreamAccumulator.WriteAsync sends the first token at once, and later writes wait out the interval unless the reply has ended.
   > /// <remarks>The first token goes out at once; later writes wait out the interval, unless the reply has ended.</remarks>
3. **[Behaviour]** InferenceStreamAccumulator.WriteAsync appends each piece.Text to a StringBuilder chunk while reading pieces from the channel.
   > chunk.Append(piece.Text);
4. **[Behaviour]** InferenceStreamAccumulator.WriteAsync flushes the current chunk before appending a new piece when the chunk is nonempty and piece.Collating differs from chunkCollating.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
5. **[Rule]** InferenceStreamAccumulator.WriteAsync flushes before appending a piece when a nonempty chunk plus piece.Text would exceed MaxChunkChars, 8192 characters.
   > if (chunk.Length > 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length > MaxChunkChars))
6. **[Behaviour]** InferenceStreamAccumulator.WriteAsync's FlushAsync returns immediately without writing when chunk.Length is 0.
   > if (chunk.Length == 0) { return; }
7. **[Behaviour]** InferenceStreamAccumulator.WriteAsync publishes non-collating text via WriteAndPublishAsync to context.OutputKey with contentType null and pubSubChannel.
   > output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);
8. **[Behaviour]** InferenceStreamAccumulator.WriteAsync publishes collating text via WriteAndPublishAsync to context.CollatingKey with ChatConstants.CollatingContentType and pubSubChannel.
   > collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);
9. **[Behaviour]** InferenceStreamAccumulator.WriteAsync returns a tuple of the output and collating counters, updated from the return values of WriteAndPublishAsync.
   > return (output, collating);
10. **[Behaviour]** InferenceStreamAccumulator.WriteAsync stops when reader.WaitToReadAsync(cancellationToken) reports no more data, then returns the counters.
   > while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))
11. **[Behaviour]** InferenceStreamAccumulator.WriteAsync waits for producerDone for _flushInterval after a flush only when producerDone has not completed.
   > if (!producerDone.IsCompleted)         {             await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);
12. **[Design]** InferenceStreamAccumulator.WriteAsync bounds that wait by _flushInterval, the accumulator's flush interval, 50 ms by default.
   > await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);
13. **[Rule]** InferenceStreamAccumulator.WriteAsync calls cancellationToken.ThrowIfCancellationRequested after the suppressed producerDone wait, throwing if cancellation was requested.
   > cancellationToken.ThrowIfCancellationRequested();
14. **[Behaviour]** InferenceStreamAccumulator.WriteAsync awaits producerDone with ConfigureAwaitOptions.SuppressThrowing, so that await does not propagate producerDone's failure.
   > await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync rents a buffer of Encoding.UTF8.GetMaxByteCount(text.Length) bytes from ArrayPool<byte>.Shared and encodes text into it as UTF-8, avoiding a byte[] allocation per chunk.
   >     // Encode to a rented buffer — avoids a byte[] allocation per chunk.     var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);     var rentedBytes = ArrayPool<byte>.Shared.Rent(maxByteCount);     try     {         var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);
2. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync appends the encoded bytes to streamKey at offset by calling streamWriter.AppendChunkAsync with rentedBytes.AsMemory(0, bytesWritten).
   >         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);
3. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync passes cancellationToken to streamWriter.AppendChunkAsync.
   >         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);
4. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync publishes a ChatFragment on pubSubChannel with messageId, Guid.CreateVersion7(), text, IsFinal: false, and ContentType: contentType via PublishFragmentAsync.
   >         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));
5. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync starts the append and PublishFragmentAsync together so Redis keeps their order and they share a round trip, then awaits both with Task.WhenAll.
   >         // Issued together on one connection, so Redis keeps their order and they share a round trip.         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));          await Task.WhenAll(append, publish).ConfigureAwait(false);
6. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns the long value from the append task after both append and publish have completed.
   >         return await append.ConfigureAwait(false);
7. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync returns rentedBytes to ArrayPool<byte>.Shared in a finally block, releasing the buffer after the append and publish attempts.
   >     finally     {         ArrayPool<byte>.Shared.Return(rentedBytes);     }

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final ChatFragment to pubSubChannel to signal stream completion to Dashboard.
   >     // Final fragment signals stream completion to Dashboard.     await PublishFragmentAsync(pubSubChannel, new ChatFragment(         context.MessageId, Guid.CreateVersion7(), string.Empty,         IsFinal: true)).ConfigureAwait(false);
2. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken) only when collatingOffset is greater than 0.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
3. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final ChatFragment with ContentType ChatConstants.CollatingContentType to pubSubChannel only when collatingOffset is greater than 0.
   >     if (collatingOffset > 0)     {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)             .ConfigureAwait(false);          await PublishFragmentAsync(pubSubChannel, new ChatFragment(             context.MessageId, Guid.CreateVersion7(), string.Empty,             IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);
4. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken) only when outputOffset is greater than 0.
   >     if (outputOffset > 0)     {         await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)
5. **[Design]** InferenceStreamAccumulator.FinalizeStreamsAsync is private, so only members of InferenceStreamAccumulator can invoke it directly.
   > private async Task FinalizeStreamsAsync(

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync sets payload to the result of JsonSerializer.Serialize(fragment), producing a JSON string for the fragment.
   > var payload = JsonSerializer.Serialize(fragment);
2. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync publishes payload to the supplied RedisChannel by calling redis.GetSubscriber().PublishAsync(channel, payload).
   > await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
3. **[Design]** InferenceStreamAccumulator.PublishFragmentAsync awaits the publication with ConfigureAwait(false), so it does not post its continuation to the captured synchronization context.
   > await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
4. **[Rule]** InferenceStreamAccumulator.PublishFragmentAsync is private, so only code inside InferenceStreamAccumulator can call it.
   > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-swift-qwen3.8-27b-20261231-14-adapted",
  "startedAt": "2027-01-01T02:09:48.2106181Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs",
  "extractor": {
    "modelKey": "swift-qwen3.8-27b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cf02-aab6-773e-b5c3-a8b54b393db2",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cf02-aab6-7dc8-bad5-6de90ab5af1c",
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
          "kind": "Design",
          "statement": "InferenceStreamAccumulator keeps all I/O behind injected interfaces.",
          "evidence": "/// PubSub. All I/O goes through injected interfaces."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator\u0027s reading loop only buffers and enqueues tokens, and one writer drains the queued tokens into a single chunk and fragment per write.",
          "evidence": "/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator does not wait when tokens are sparse, and under load its batches grow on their own.",
          "evidence": "/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator targets tens of stream entries per reply and never uses one token per entry.",
          "evidence": "/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.MaxChunkChars is 8192, and a chunk never grows past that many characters.",
          "evidence": "/// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.DefaultFlushInterval is 50 milliseconds, and it is the minimum wait before the next write so a reply streams in 50 ms chunks.",
          "evidence": "/// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator uses DefaultFlushInterval for _flushInterval when the primary constructor\u0027s flushInterval is null.",
          "evidence": "    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator\u0027s primary constructor gives flushInterval a null default.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator is declared sealed.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cf02-aab6-7265-b579-0defde8ad405",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishing fragments for the Dashboard as it goes, and returns the accumulated content, reasoning, and metadata.",
          "evidence": "/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult holding the role, finish reason, the buffered reasoning and content strings, the model id, and the usage details.",
          "evidence": "return new StreamAccumulatorResult(\n        role, finishReason,"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns null for the reasoning field when no reasoning characters were buffered, and null for the content field when no content characters were buffered, otherwise the buffered text as a string.",
          "evidence": "reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync checks writer.IsCompleted before each update and, when the writer has stopped (failed), awaits the writer to surface the failure rather than read the whole reply first.",
          "evidence": "// A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync builds its pub/sub channel with RedisChannel.Literal from ChatStreams.Channel of the context\u0027s ThreadId.",
          "evidence": "var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync enqueues pieces into an unbounded single-reader, single-writer Channel of Piece while a writer task started by WriteAsync drains it.",
          "evidence": "var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync logs each non-empty reasoning text at Debug level with the [Collating] tag only when Debug logging is enabled.",
          "evidence": "if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync completes the pending channel, awaits the writer for its output and collating offsets, then calls FinalizeStreamsAsync with those offsets and the pub/sub channel.",
          "evidence": "var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        }
      ],
      "rejected": [
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.AccumulateAsync wires its cancellation token into the update enumeration, the writer task, and the finalize step, so a cancellation stops all three.",
          "reason": "evidence does not appear in the section",
          "evidence": "await foreach (var update in updates.WithCancellation(cancellationToken))\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty update.Text into the content buffer and a non-collating Piece, and each non-empty reasoning Text into the reasoning buffer and a collating Piece.",
          "reason": "evidence does not appear in the section",
          "evidence": "contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));"
        }
      ]
    },
    {
      "entryId": "01a2cf02-aab6-75e4-9cde-72b8e231919f",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.Piece is declared as a private readonly record struct with a boolean Collating and a string Text.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cf02-aab6-767c-a8e6-c84674bb48ae",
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
          "statement": "InferenceStreamAccumulator.WriteAsync sends the first token at once, and later writes wait out the interval unless the reply has ended.",
          "evidence": "/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync appends each piece.Text to a StringBuilder chunk while reading pieces from the channel.",
          "evidence": "chunk.Append(piece.Text);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the current chunk before appending a new piece when the chunk is nonempty and piece.Collating differs from chunkCollating.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes before appending a piece when a nonempty chunk plus piece.Text would exceed MaxChunkChars, 8192 characters.",
          "evidence": "if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync\u0027s FlushAsync returns immediately without writing when chunk.Length is 0.",
          "evidence": "if (chunk.Length == 0) { return; }"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync publishes non-collating text via WriteAndPublishAsync to context.OutputKey with contentType null and pubSubChannel.",
          "evidence": "output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync publishes collating text via WriteAndPublishAsync to context.CollatingKey with ChatConstants.CollatingContentType and pubSubChannel.",
          "evidence": "collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync returns a tuple of the output and collating counters, updated from the return values of WriteAndPublishAsync.",
          "evidence": "return (output, collating);"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync stops when reader.WaitToReadAsync(cancellationToken) reports no more data, then returns the counters.",
          "evidence": "while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync waits for producerDone for _flushInterval after a flush only when producerDone has not completed.",
          "evidence": "if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.WriteAsync bounds that wait by _flushInterval, the accumulator\u0027s flush interval, 50 ms by default.",
          "evidence": "await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync calls cancellationToken.ThrowIfCancellationRequested after the suppressed producerDone wait, throwing if cancellation was requested.",
          "evidence": "cancellationToken.ThrowIfCancellationRequested();"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync awaits producerDone with ConfigureAwaitOptions.SuppressThrowing, so that await does not propagate producerDone\u0027s failure.",
          "evidence": "await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cf02-aab6-7b63-a5fd-27fa89519ac2",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync rents a buffer of Encoding.UTF8.GetMaxByteCount(text.Length) bytes from ArrayPool\u003Cbyte\u003E.Shared and encodes text into it as UTF-8, avoiding a byte[] allocation per chunk.",
          "evidence": "    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync appends the encoded bytes to streamKey at offset by calling streamWriter.AppendChunkAsync with rentedBytes.AsMemory(0, bytesWritten).",
          "evidence": "        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync passes cancellationToken to streamWriter.AppendChunkAsync.",
          "evidence": "        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync publishes a ChatFragment on pubSubChannel with messageId, Guid.CreateVersion7(), text, IsFinal: false, and ContentType: contentType via PublishFragmentAsync.",
          "evidence": "        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync starts the append and PublishFragmentAsync together so Redis keeps their order and they share a round trip, then awaits both with Task.WhenAll.",
          "evidence": "        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the long value from the append task after both append and publish have completed.",
          "evidence": "        return await append.ConfigureAwait(false);"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns rentedBytes to ArrayPool\u003Cbyte\u003E.Shared in a finally block, releasing the buffer after the append and publish attempts.",
          "evidence": "    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cf02-aab6-75a8-ad57-c58da4a4674a",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final ChatFragment to pubSubChannel to signal stream completion to Dashboard.",
          "evidence": "    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken) only when collatingOffset is greater than 0.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync publishes a final ChatFragment with ContentType ChatConstants.CollatingContentType to pubSubChannel only when collatingOffset is greater than 0.",
          "evidence": "    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken) only when outputOffset is greater than 0.",
          "evidence": "    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync is private, so only members of InferenceStreamAccumulator can invoke it directly.",
          "evidence": "private async Task FinalizeStreamsAsync("
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cf02-aab6-747e-b995-b9fe43518799",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync sets payload to the result of JsonSerializer.Serialize(fragment), producing a JSON string for the fragment.",
          "evidence": "var payload = JsonSerializer.Serialize(fragment);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync publishes payload to the supplied RedisChannel by calling redis.GetSubscriber().PublishAsync(channel, payload).",
          "evidence": "await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync awaits the publication with ConfigureAwait(false), so it does not post its continuation to the captured synchronization context.",
          "evidence": "await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync is private, so only code inside InferenceStreamAccumulator can call it.",
          "evidence": "private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)"
        }
      ],
      "rejected": []
    }
  ]
}
```
