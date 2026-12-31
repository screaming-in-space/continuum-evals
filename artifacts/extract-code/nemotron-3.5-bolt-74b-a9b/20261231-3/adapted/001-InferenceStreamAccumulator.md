# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs

- **Run** `extract-code-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted` at 2026-12-31 02:00:36Z
- **Extractor** `nvidia-nemotron-3.5-bolt-74b-a9b`
- **Config** extract-code-facts/3+code-notes/csharp/1 / fact/1 (config 0, `none`)

41 facts from 8 sections, 10 rejected.

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs

_No facts._

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)

1. **[Design]** InferenceStreamAccumulator is a public sealed class, so nothing can inherit from it.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
2. **[Design]** InferenceStreamAccumulator's constructor takes an ILogger, an IStreamWriter, an IConnectionMultiplexer and an optional flushInterval.
   > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)
3. **[Design]** InferenceStreamAccumulator's constructor defaults flushInterval to null.
   > TimeSpan? flushInterval = null
4. **[Definition]** InferenceStreamAccumulator.DefaultFlushInterval holds a TimeSpan of 50 milliseconds.
   > public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);
5. **[Rule]** InferenceStreamAccumulator.MaxChunkChars bounds a chunk at 8192 characters no matter how much has queued.
   >     internal const int MaxChunkChars = 8192;
6. **[Behaviour]** InferenceStreamAccumulator sets _flushInterval to the constructor's flushInterval when it is not null, otherwise to DefaultFlushInterval.
   >     private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;
7. **[Behaviour]** InferenceStreamAccumulator's model-reading loop only buffers and enqueues tokens, while one writer drains whatever has queued since its last write into a single chunk and fragment.
   > /// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since
8. **[Behaviour]** InferenceStreamAccumulator batches replies into tens of stream entries rather than one per token, so replies stream in chunks.
   > /// load the batches grow on their own, so a reply is tens of stream entries, not one per token

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments through Redis PubSub, routing all I/O through injected interfaces. — evidence does not appear in the section
  - evidence: "/// <summary>Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.</summary>"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > public async Task<StreamAccumulatorResult> AccumulateAsync(IAsyncEnumerable<ChatResponseUpdate> updates, StreamAccumulatorContext context, CancellationToken cancellationToken)

1. **[Purpose]** InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishing Dashboard fragments as it goes, and returns the accumulated content, reasoning and metadata.
   > /// <summary> /// Iterates an LLM streaming response into the output and collating streams, publishing fragments /// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata. /// </summary>
2. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync enumerates the updates with updates.WithCancellation(cancellationToken), so the supplied cancellation token cancels the update loop.
   > await foreach (var update in updates.WithCancellation(cancellationToken))
3. **[Rule]** InferenceStreamAccumulator.AccumulateAsync awaits the writer when it has completed, surfacing its failure instead of continuing to read updates.
   > // A writer that has stopped has failed; surface it rather than read the whole reply first.             if (writer.IsCompleted) { await writer.ConfigureAwait(false); }
4. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync writes non-empty reasoning text to the reasoning buffer, enqueues a collating piece, and logs it at debug when enabled.
   > case TextReasoningContent reasoning when reasoning.Text is { Length: > 0 }:                         reasoningBuffer.Write(reasoning.Text.AsSpan());                         pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));                         if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug("[Collating] {Text}", reasoning.Text); }                         break;
5. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync records the usage details from any UsageContent update.
   > case UsageContent usageContent:                         usage = usageContent.Details;                         break;
6. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync stores the role, finish reason and model id whenever an update supplies one, and uses the model id only when it is non-empty.
   > if (update.Role is { } r) { role = r.Value; }             if (update.FinishReason is { } fr) { finishReason = fr.Value; }             if (update.ModelId is { Length: > 0 } mid) { model = mid; }
7. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync writes non-empty update text to the content buffer and enqueues a non-collating piece.
   > if (update.Text is { Length: > 0 } text)             {                 contentBuffer.Write(text.AsSpan());                 pending.Writer.TryWrite(new Piece(Collating: false, text));             }
8. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync always tries to complete the pending channel and set the producer task to finished in a finally block.
   > finally     {         pending.Writer.TryComplete();         producerDone.TrySetResult();     }
9. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync awaits the writer to get the output and collating offsets.
   > var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);
10. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync calls FinalizeStreamsAsync with the context, both offsets, the pub/sub channel and the cancellation token to finalize the streams.
   > await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);
11. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult with role, finish reason, model id, usage, and reasoning or content only when something was written.
   > return new StreamAccumulatorResult(         role, finishReason,         reasoningBuffer.WrittenCount > 0 ? new string(reasoningBuffer.WrittenSpan) : null,         contentBuffer.WrittenCount > 0 ? new string(contentBuffer.WrittenSpan) : null,         model, usage);
12. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync creates a Redis pub/sub channel from ChatStreams.Channel for the context thread ID.
   > var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));
13. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync creates an unbounded single-reader, single-writer channel of Piece to queue output and reasoning fragments.
   > var pending = Channel.CreateUnbounded<Piece>(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });
14. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync starts WriteAsync with the pending reader, producer task, context, pub/sub channel and cancellation token.
   > var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);
15. **[Behaviour]** InferenceStreamAccumulator.AccumulateAsync uses ArrayPoolBufferWriter<char> buffers for reasoning and content.
   > using var reasoningBuffer = new ArrayPoolBufferWriter<char>();     using var contentBuffer = new ArrayPoolBufferWriter<char>();

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private readonly record struct Piece(bool Collating, string Text)

1. **[Design]** InferenceStreamAccumulator.Piece is a private readonly record struct.
   > private readonly record struct Piece(bool Collating, string Text)

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<(long Output, long Collating)> WriteAsync(ChannelReader<Piece> reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAsync returns the total number of output characters and the total number of collating characters written.
   > return (output, collating);
2. **[Rule]** InferenceStreamAccumulator.WriteAsync throws when the cancellation token is cancelled.
   > cancellationToken.ThrowIfCancellationRequested();
3. **[Behaviour]** InferenceStreamAccumulator.WriteAsync waits for producerDone with a timeout of _flushInterval, suppressing any exception from the wait.
   > await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);
4. **[Behaviour]** InferenceStreamAccumulator.WriteAsync publishes a collating chunk by calling WriteAndPublishAsync with the collating key, the current collating total, the message ID, the collating content type, and the pub/sub channel.
   > collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);

**Rejected**
- _[Purpose]_ InferenceStreamAccumulator.WriteAsync drains the queue in order, one chunk per run of reasoning or content. — evidence does not appear in the section
  - evidence: "/// &lt;summary&gt;Drains the queue in order, one chunk per run of reasoning or content.&lt;/summary&gt;"
- _[Behaviour]_ InferenceStreamAccumulator.WriteAsync sends the first token out at once, and later writes wait out the flush interval unless the reply has ended. — evidence does not appear in the section
  - evidence: "/// &lt;remarks&gt;The first token goes out at once; later writes wait out the interval, unless the reply has ended.&lt;/remarks&gt;"
- _[Rule]_ InferenceStreamAccumulator.WriteAsync flushes the chunk when adding a piece would make it longer than MaxChunkChars characters. — evidence does not appear in the section
  - evidence: "if (chunk.Length &gt; 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length &gt; MaxChunkChars))"
- _[Behaviour]_ InferenceStreamAccumulator.WriteAsync waits for the channel reader to have data and reads pieces one at a time until none remain. — evidence does not appear in the section
  - evidence: "while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\nwhile (reader.TryRead(out var piece))"
- _[Behaviour]_ InferenceStreamAccumulator.WriteAsync flushes the current chunk when the collating mode changes, when the chunk would exceed MaxChunkChars, or after reading all available pieces. — evidence does not appear in the section
  - evidence: "if (chunk.Length &gt; 0 && (piece.Collating != chunkCollating || chunk.Length + piece.Text.Length &gt; MaxChunkChars))\nawait FlushAsync().ConfigureAwait(false);"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task<long> WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync passes its CancellationToken to streamWriter.AppendChunkAsync and PublishFragmentAsync.
   >         var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);         var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));
2. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync calls streamWriter.AppendChunkAsync with the rented encoded bytes, streamKey, offset and the cancellation token to append one chunk to the stream.
   > var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);
3. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync calls PublishFragmentAsync with pubSubChannel and a ChatFragment carrying messageId, a version 7 GUID, the text, IsFinal false and contentType to publish a non-final fragment.
   > var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(             messageId, Guid.CreateVersion7(), text,             IsFinal: false, ContentType: contentType));
4. **[Behaviour]** InferenceStreamAccumulator.WriteAndPublishAsync starts the append and publish together, awaits Task.WhenAll with ConfigureAwait(false), and returns the completed append's byte count.
   > await Task.WhenAll(append, publish).ConfigureAwait(false); return await append.ConfigureAwait(false);

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.WriteAndPublishAsync computes the worst-case UTF-8 byte count for text and rents a shared byte buffer of that size so it can encode the whole text without allocating a new array per chunk. — evidence does not appear in the section
  - evidence: "var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);
var rentedBytes = ArrayPool&lt;byte&gt;.Shared.Rent(maxByteCount);"
- _[Behaviour]_ InferenceStreamAccumulator.WriteAndPublishAsync returns the rented buffer to the shared pool in a finally block, even if the append or publish fails. — evidence does not appear in the section
  - evidence: "finally
    {
        ArrayPool&lt;byte&gt;.Shared.Return(rentedBytes);
    }"
- _[Behaviour]_ InferenceStreamAccumulator.WriteAndPublishAsync has no catch clause, so failures in the append or fragment publication propagate while the rented buffer is still returned in the finally block. — evidence does not appear in the section
  - evidence: "try
    {
        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);

        // Issued together on one connection, so Redis keeps their order and they share a round trip.
        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);
        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(
            messageId, Guid.CreateVersion7(), text,
            IsFinal: false, ContentType: contentType));

        await Task.WhenAll(append, publish).ConfigureAwait(false);
        return await append.ConfigureAwait(false);
    }
    finally
    {
        ArrayPool&lt;byte&gt;.Shared.Return(rentedBytes);
    }"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)

1. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync accepts a CancellationToken and passes it to streamWriter.FinalizeAsync so the work can be cancelled.
   >     RedisChannel pubSubChannel, CancellationToken cancellationToken) {     if (collatingOffset > 0) {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
2. **[Behaviour]** When collatingOffset is greater than 0, InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating stream and publishes a final collating fragment.
   > if (collatingOffset > 0) {         await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
3. **[Behaviour]** When outputOffset is greater than 0, InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the output stream.
   > if (outputOffset > 0) {         await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)
4. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync always publishes a final fragment that signals stream completion to the Dashboard.
   > // Final fragment signals stream completion to Dashboard.     await PublishFragmentAsync(pubSubChannel, new ChatFragment(         context.MessageId, Guid.CreateVersion7(), string.Empty,         IsFinal: true)).ConfigureAwait(false);
5. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync returns a completed Task once it has published the final fragment.
   > private async Task FinalizeStreamsAsync(
6. **[Behaviour]** InferenceStreamAccumulator.FinalizeStreamsAsync uses ChatConstants.CollatingContentType as the content type for the final collating fragment.
   > ContentType: ChatConstants.CollatingContentType

**Rejected**
- _[Behaviour]_ InferenceStreamAccumulator.FinalizeStreamsAsync calls the injected IStreamWriter through streamWriter to finalize the collating and output streams. — evidence does not appear in the section
  - evidence: "await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)
        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"

---

## InferenceStreamAccumulator.cs > InferenceStreamAccumulator.cs > public sealed class InferenceStreamAccumulator(ILogger<InferenceStreamAccumulator> logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

1. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync serializes a ChatFragment to JSON with JsonSerializer and publishes the resulting payload to the given Redis channel through redis.GetSubscriber.
   >     var payload = JsonSerializer.Serialize(fragment);     await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);
2. **[Behaviour]** InferenceStreamAccumulator.PublishFragmentAsync returns a Task that completes once the fragment has been published to Redis.
   > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)
3. **[Design]** InferenceStreamAccumulator.PublishFragmentAsync is private, so it can only be called from within InferenceStreamAccumulator.
   > private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-code-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted",
  "startedAt": "2026-12-31T02:00:36.306584Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-code/InferenceStreamAccumulator.cs",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-bolt-74b-a9b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-code-facts/3\u002Bcode-notes/csharp/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9d3-e2d5-78cc-a1f5-f1bb0860a1ab",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs",
      "content": "\u0060\u0060\u0060csharp\nusing System.Buffers;\nusing System.Text;\nusing System.Text.Json;\nusing System.Threading.Channels;\nusing CommunityToolkit.HighPerformance.Buffers;\nusing Continuum.Chat.Contracts;\nusing Continuum.Streaming;\nusing Microsoft.Extensions.AI;\nusing Microsoft.Extensions.Logging;\nusing StackExchange.Redis;\nnamespace Continuum.Inference.Streaming;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2c9d3-e2d5-7e0b-a86c-7c80ca408b6a",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "language": "csharp",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator is a public sealed class, so nothing can inherit from it.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator\u0027s constructor takes an ILogger, an IStreamWriter, an IConnectionMultiplexer and an optional flushInterval.",
          "evidence": "public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator\u0027s constructor defaults flushInterval to null.",
          "evidence": "TimeSpan? flushInterval = null"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "InferenceStreamAccumulator.DefaultFlushInterval holds a TimeSpan of 50 milliseconds.",
          "evidence": "public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.MaxChunkChars bounds a chunk at 8192 characters no matter how much has queued.",
          "evidence": "    internal const int MaxChunkChars = 8192;"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator sets _flushInterval to the constructor\u0027s flushInterval when it is not null, otherwise to DefaultFlushInterval.",
          "evidence": "    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator\u0027s model-reading loop only buffers and enqueues tokens, while one writer drains whatever has queued since its last write into a single chunk and fragment.",
          "evidence": "/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator batches replies into tens of stream entries rather than one per token, so replies stream in chunks.",
          "evidence": "/// load the batches grow on their own, so a reply is tens of stream entries, not one per token"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator accumulates streamed LLM tokens into Redis streams and publishes real-time fragments through Redis PubSub, routing all I/O through injected interfaces.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u003Csummary\u003EAccumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis PubSub. All I/O goes through injected interfaces.\u003C/summary\u003E"
        }
      ]
    },
    {
      "entryId": "01a2c9d3-e2d5-7b06-ab03-ebf13a99feb0",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E public async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(IAsyncEnumerable\u003CChatResponseUpdate\u003E updates, StreamAccumulatorContext context, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E\npublic async Task\u003CStreamAccumulatorResult\u003E AccumulateAsync(\n    IAsyncEnumerable\u003CChatResponseUpdate\u003E updates,\n    StreamAccumulatorContext context,\n    CancellationToken cancellationToken)\n{\n    string? role = null;\n    string? finishReason = null;\n    string? model = null;\n    UsageDetails? usage = null;\n    using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n\n    var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));\n\n    var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });\n    var producerDone = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);\n    var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);\n\n    try\n    {\n        await foreach (var update in updates.WithCancellation(cancellationToken))\n        {\n            // A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }\n\n            foreach (var content in update.Contents)\n            {\n                switch (content)\n                {\n                    case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;\n\n                    case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;\n                }\n            }\n\n            if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }\n\n            if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }\n        }\n    }\n    finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }\n\n    var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);\n\n    await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);\n\n    return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.AccumulateAsync iterates an LLM streaming response into the output and collating streams, publishing Dashboard fragments as it goes, and returns the accumulated content, reasoning and metadata.",
          "evidence": "/// \u003Csummary\u003E\n/// Iterates an LLM streaming response into the output and collating streams, publishing fragments\n/// for the Dashboard as it goes. Returns the accumulated content, reasoning, and metadata.\n/// \u003C/summary\u003E"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync enumerates the updates with updates.WithCancellation(cancellationToken), so the supplied cancellation token cancels the update loop.",
          "evidence": "await foreach (var update in updates.WithCancellation(cancellationToken))"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits the writer when it has completed, surfacing its failure instead of continuing to read updates.",
          "evidence": "// A writer that has stopped has failed; surface it rather than read the whole reply first.\n            if (writer.IsCompleted) { await writer.ConfigureAwait(false); }"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty reasoning text to the reasoning buffer, enqueues a collating piece, and logs it at debug when enabled.",
          "evidence": "case TextReasoningContent reasoning when reasoning.Text is { Length: \u003E 0 }:\n                        reasoningBuffer.Write(reasoning.Text.AsSpan());\n                        pending.Writer.TryWrite(new Piece(Collating: true, reasoning.Text));\n                        if (logger.IsEnabled(LogLevel.Debug)) { logger.LogDebug(\u0022[Collating] {Text}\u0022, reasoning.Text); }\n                        break;"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync records the usage details from any UsageContent update.",
          "evidence": "case UsageContent usageContent:\n                        usage = usageContent.Details;\n                        break;"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync stores the role, finish reason and model id whenever an update supplies one, and uses the model id only when it is non-empty.",
          "evidence": "if (update.Role is { } r) { role = r.Value; }\n            if (update.FinishReason is { } fr) { finishReason = fr.Value; }\n            if (update.ModelId is { Length: \u003E 0 } mid) { model = mid; }"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync writes non-empty update text to the content buffer and enqueues a non-collating piece.",
          "evidence": "if (update.Text is { Length: \u003E 0 } text)\n            {\n                contentBuffer.Write(text.AsSpan());\n                pending.Writer.TryWrite(new Piece(Collating: false, text));\n            }"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync always tries to complete the pending channel and set the producer task to finished in a finally block.",
          "evidence": "finally\n    {\n        pending.Writer.TryComplete();\n        producerDone.TrySetResult();\n    }"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync awaits the writer to get the output and collating offsets.",
          "evidence": "var (outputOffset, collatingOffset) = await writer.ConfigureAwait(false);"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync calls FinalizeStreamsAsync with the context, both offsets, the pub/sub channel and the cancellation token to finalize the streams.",
          "evidence": "await FinalizeStreamsAsync(context, outputOffset, collatingOffset, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync returns a StreamAccumulatorResult with role, finish reason, model id, usage, and reasoning or content only when something was written.",
          "evidence": "return new StreamAccumulatorResult(\n        role, finishReason,\n        reasoningBuffer.WrittenCount \u003E 0 ? new string(reasoningBuffer.WrittenSpan) : null,\n        contentBuffer.WrittenCount \u003E 0 ? new string(contentBuffer.WrittenSpan) : null,\n        model, usage);"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync creates a Redis pub/sub channel from ChatStreams.Channel for the context thread ID.",
          "evidence": "var pubSubChannel = RedisChannel.Literal(ChatStreams.Channel(context.ThreadId));"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync creates an unbounded single-reader, single-writer channel of Piece to queue output and reasoning fragments.",
          "evidence": "var pending = Channel.CreateUnbounded\u003CPiece\u003E(new UnboundedChannelOptions { SingleReader = true, SingleWriter = true });"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync starts WriteAsync with the pending reader, producer task, context, pub/sub channel and cancellation token.",
          "evidence": "var writer = WriteAsync(pending.Reader, producerDone.Task, context, pubSubChannel, cancellationToken);"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.AccumulateAsync uses ArrayPoolBufferWriter\u003Cchar\u003E buffers for reasoning and content.",
          "evidence": "using var reasoningBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();\n    using var contentBuffer = new ArrayPoolBufferWriter\u003Cchar\u003E();"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9d3-e2d5-7d43-8334-f8ed0f2ef507",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private readonly record struct Piece(bool Collating, string Text)",
      "content": "\u0060\u0060\u0060csharp\nprivate readonly record struct Piece(bool Collating, string Text)\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.Piece is a private readonly record struct.",
          "evidence": "private readonly record struct Piece(bool Collating, string Text)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9d3-e2d5-71d8-8163-f633a30eaa47",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003C(long Output, long Collating)\u003E WriteAsync(ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003EDrains the queue in order, one chunk per run of reasoning or content.\u003C/summary\u003E\n/// \u003Cremarks\u003EThe first token goes out at once; later writes wait out the interval, unless the reply has ended.\u003C/remarks\u003E\nprivate async Task\u003C(long Output, long Collating)\u003E WriteAsync(\n    ChannelReader\u003CPiece\u003E reader, Task producerDone, StreamAccumulatorContext context, RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    long output = 0;\n    long collating = 0;\n    var chunk = new StringBuilder();\n    var chunkCollating = false;\n\n    async Task FlushAsync()\n    {\n        if (chunk.Length == 0) { return; }\n\n        var text = chunk.ToString();\n        chunk.Clear();\n\n        if (chunkCollating)\n        {\n            collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n        else\n        {\n            output = await WriteAndPublishAsync(text, context.OutputKey, output, context.MessageId, contentType: null, pubSubChannel, cancellationToken).ConfigureAwait(false);\n        }\n    }\n\n    while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\n    {\n        while (reader.TryRead(out var piece))\n        {\n            if (chunk.Length \u003E 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u003E MaxChunkChars))\n            {\n                await FlushAsync().ConfigureAwait(false);\n            }\n\n            chunkCollating = piece.Collating;\n            chunk.Append(piece.Text);\n        }\n\n        await FlushAsync().ConfigureAwait(false);\n\n        if (!producerDone.IsCompleted)\n        {\n            await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);\n            cancellationToken.ThrowIfCancellationRequested();\n        }\n    }\n\n    return (output, collating);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync returns the total number of output characters and the total number of collating characters written.",
          "evidence": "return (output, collating);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync throws when the cancellation token is cancelled.",
          "evidence": "cancellationToken.ThrowIfCancellationRequested();"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync waits for producerDone with a timeout of _flushInterval, suppressing any exception from the wait.",
          "evidence": "await producerDone.WaitAsync(_flushInterval, cancellationToken).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync publishes a collating chunk by calling WriteAndPublishAsync with the collating key, the current collating total, the message ID, the collating content type, and the pub/sub channel.",
          "evidence": "collating = await WriteAndPublishAsync(text, context.CollatingKey, collating, context.MessageId, ChatConstants.CollatingContentType, pubSubChannel, cancellationToken).ConfigureAwait(false);"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "InferenceStreamAccumulator.WriteAsync drains the queue in order, one chunk per run of reasoning or content.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u0026lt;summary\u0026gt;Drains the queue in order, one chunk per run of reasoning or content.\u0026lt;/summary\u0026gt;"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync sends the first token out at once, and later writes wait out the flush interval unless the reply has ended.",
          "reason": "evidence does not appear in the section",
          "evidence": "/// \u0026lt;remarks\u0026gt;The first token goes out at once; later writes wait out the interval, unless the reply has ended.\u0026lt;/remarks\u0026gt;"
        },
        {
          "kind": "Rule",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the chunk when adding a piece would make it longer than MaxChunkChars characters.",
          "reason": "evidence does not appear in the section",
          "evidence": "if (chunk.Length \u0026gt; 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u0026gt; MaxChunkChars))"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync waits for the channel reader to have data and reads pieces one at a time until none remain.",
          "reason": "evidence does not appear in the section",
          "evidence": "while (await reader.WaitToReadAsync(cancellationToken).ConfigureAwait(false))\\nwhile (reader.TryRead(out var piece))"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAsync flushes the current chunk when the collating mode changes, when the chunk would exceed MaxChunkChars, or after reading all available pieces.",
          "reason": "evidence does not appear in the section",
          "evidence": "if (chunk.Length \u0026gt; 0 \u0026\u0026 (piece.Collating != chunkCollating || chunk.Length \u002B piece.Text.Length \u0026gt; MaxChunkChars))\\nawait FlushAsync().ConfigureAwait(false);"
        }
      ]
    },
    {
      "entryId": "01a2c9d3-e2d5-759d-9b74-e0333fe03932",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task\u003Clong\u003E WriteAndPublishAsync(string text, string streamKey, long offset, Guid messageId, string? contentType, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task\u003Clong\u003E WriteAndPublishAsync(\n    string text, string streamKey, long offset,\n    Guid messageId, string? contentType,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    // Encode to a rented buffer \u2014 avoids a byte[] allocation per chunk.\n    var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\n    var rentedBytes = ArrayPool\u003Cbyte\u003E.Shared.Rent(maxByteCount);\n    try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u003Cbyte\u003E.Shared.Return(rentedBytes);\n    }\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync passes its CancellationToken to streamWriter.AppendChunkAsync and PublishFragmentAsync.",
          "evidence": "        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync calls streamWriter.AppendChunkAsync with the rented encoded bytes, streamKey, offset and the cancellation token to append one chunk to the stream.",
          "evidence": "var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync calls PublishFragmentAsync with pubSubChannel and a ChatFragment carrying messageId, a version 7 GUID, the text, IsFinal false and contentType to publish a non-final fragment.",
          "evidence": "var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync starts the append and publish together, awaits Task.WhenAll with ConfigureAwait(false), and returns the completed append\u0027s byte count.",
          "evidence": "await Task.WhenAll(append, publish).ConfigureAwait(false);\nreturn await append.ConfigureAwait(false);"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync computes the worst-case UTF-8 byte count for text and rents a shared byte buffer of that size so it can encode the whole text without allocating a new array per chunk.",
          "reason": "evidence does not appear in the section",
          "evidence": "var maxByteCount = Encoding.UTF8.GetMaxByteCount(text.Length);\nvar rentedBytes = ArrayPool\u0026lt;byte\u0026gt;.Shared.Rent(maxByteCount);"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync returns the rented buffer to the shared pool in a finally block, even if the append or publish fails.",
          "reason": "evidence does not appear in the section",
          "evidence": "finally\n    {\n        ArrayPool\u0026lt;byte\u0026gt;.Shared.Return(rentedBytes);\n    }"
        },
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.WriteAndPublishAsync has no catch clause, so failures in the append or fragment publication propagate while the rented buffer is still returned in the finally block.",
          "reason": "evidence does not appear in the section",
          "evidence": "try\n    {\n        var bytesWritten = Encoding.UTF8.GetBytes(text, rentedBytes);\n\n        // Issued together on one connection, so Redis keeps their order and they share a round trip.\n        var append = streamWriter.AppendChunkAsync(rentedBytes.AsMemory(0, bytesWritten), streamKey, offset, cancellationToken);\n        var publish = PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            messageId, Guid.CreateVersion7(), text,\n            IsFinal: false, ContentType: contentType));\n\n        await Task.WhenAll(append, publish).ConfigureAwait(false);\n        return await append.ConfigureAwait(false);\n    }\n    finally\n    {\n        ArrayPool\u0026lt;byte\u0026gt;.Shared.Return(rentedBytes);\n    }"
        }
      ]
    },
    {
      "entryId": "01a2c9d3-e2d5-7b37-8952-8020defa059a",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task FinalizeStreamsAsync(StreamAccumulatorContext context, long outputOffset, long collatingOffset, RedisChannel pubSubChannel, CancellationToken cancellationToken)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task FinalizeStreamsAsync(\n    StreamAccumulatorContext context, long outputOffset, long collatingOffset,\n    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n            .ConfigureAwait(false);\n\n        await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n            context.MessageId, Guid.CreateVersion7(), string.Empty,\n            IsFinal: true, ContentType: ChatConstants.CollatingContentType)).ConfigureAwait(false);\n    }\n\n    if (outputOffset \u003E 0)\n    {\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)\n            .ConfigureAwait(false);\n    }\n\n    // Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync accepts a CancellationToken and passes it to streamWriter.FinalizeAsync so the work can be cancelled.",
          "evidence": "    RedisChannel pubSubChannel, CancellationToken cancellationToken)\n{\n    if (collatingOffset \u003E 0)\n{\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When collatingOffset is greater than 0, InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the collating stream and publishes a final collating fragment.",
          "evidence": "if (collatingOffset \u003E 0)\n{\n        await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When outputOffset is greater than 0, InferenceStreamAccumulator.FinalizeStreamsAsync finalizes the output stream.",
          "evidence": "if (outputOffset \u003E 0)\n{\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync always publishes a final fragment that signals stream completion to the Dashboard.",
          "evidence": "// Final fragment signals stream completion to Dashboard.\n    await PublishFragmentAsync(pubSubChannel, new ChatFragment(\n        context.MessageId, Guid.CreateVersion7(), string.Empty,\n        IsFinal: true)).ConfigureAwait(false);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync returns a completed Task once it has published the final fragment.",
          "evidence": "private async Task FinalizeStreamsAsync("
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync uses ChatConstants.CollatingContentType as the content type for the final collating fragment.",
          "evidence": "ContentType: ChatConstants.CollatingContentType"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.FinalizeStreamsAsync calls the injected IStreamWriter through streamWriter to finalize the collating and output streams.",
          "reason": "evidence does not appear in the section",
          "evidence": "await streamWriter.FinalizeAsync(context.CollatingKey, collatingOffset, cancellationToken)\n        await streamWriter.FinalizeAsync(context.OutputKey, outputOffset, cancellationToken)"
        }
      ]
    },
    {
      "entryId": "01a2c9d3-e2d5-762b-a67b-2d33f1ea3cd1",
      "sectionPath": "InferenceStreamAccumulator.cs \u003E InferenceStreamAccumulator.cs \u003E public sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null) \u003E private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)",
      "content": "\u0060\u0060\u0060csharp\nprivate async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)\n{\n    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);\n}\n\u0060\u0060\u0060",
      "language": "csharp",
      "context": "\u0060\u0060\u0060csharp\n/// \u003Csummary\u003E\n/// Accumulates streamed LLM tokens into Redis streams and publishes real-time fragments via Redis\n/// PubSub. All I/O goes through injected interfaces.\n/// \u003C/summary\u003E\n/// \u003Cremarks\u003E\n/// The loop reading the model only buffers and enqueues; one writer drains whatever has queued since\n/// its last write into a single chunk and fragment. Nothing waits when tokens are sparse, and under\n/// load the batches grow on their own, so a reply is tens of stream entries, not one per token\n/// (MILESTONE_00: never one token per entry). Measured in docs/benchmarks/2026-09-25.\n/// \u003C/remarks\u003E\npublic sealed class InferenceStreamAccumulator(ILogger\u003CInferenceStreamAccumulator\u003E logger, IStreamWriter streamWriter, IConnectionMultiplexer redis, TimeSpan? flushInterval = null)\n\n    /// \u003Csummary\u003EA chunk never grows past this many characters, however much has queued.\u003C/summary\u003E\n    internal const int MaxChunkChars = 8192;\n    /// \u003Csummary\u003EAfter a write, the next waits at least this long, so a reply streams in 50 ms chunks (MILESTONE_00: 50-200 ms).\u003C/summary\u003E\n    public static readonly TimeSpan DefaultFlushInterval = TimeSpan.FromMilliseconds(50);\n    private readonly TimeSpan _flushInterval = flushInterval ?? DefaultFlushInterval;\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync serializes a ChatFragment to JSON with JsonSerializer and publishes the resulting payload to the given Redis channel through redis.GetSubscriber.",
          "evidence": "    var payload = JsonSerializer.Serialize(fragment);\n    await redis.GetSubscriber().PublishAsync(channel, payload).ConfigureAwait(false);"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync returns a Task that completes once the fragment has been published to Redis.",
          "evidence": "private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "InferenceStreamAccumulator.PublishFragmentAsync is private, so it can only be called from within InferenceStreamAccumulator.",
          "evidence": "private async Task PublishFragmentAsync(RedisChannel channel, ChatFragment fragment)"
        }
      ],
      "rejected": []
    }
  ]
}
```
