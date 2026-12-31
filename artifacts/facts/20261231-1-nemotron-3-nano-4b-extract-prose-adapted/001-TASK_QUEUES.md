# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/TASK_QUEUES.md

- **Run** `20261231-1-nemotron-3-nano-4b-extract-prose-adapted` at 2026-12-31 00:14:45Z
- **Extractor** `nvidia-nemotron-3-nano-4b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

68 facts from 7 sections, 129 rejected.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

1. **[Status]** The Task queues section was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Definition]** The user requested an analysis of any other room for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am"
3. **[Design]** Not everything needs to be a single worker; task queues support distributed processing.
   > "Not everything needs to be a single worker".
4. **[Status]** Extraction and projection are fixed in the Task queues section.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

1. **[Rule]** In LM Studio, a burst of slow activities times out because each activity's StartToClose is already running, exhausting the worker's slots.
   > The runtime is oversubscribed. A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots. The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.
2. **[Rule]** A fast task waits in the queue because it is served FIFO, after all slow tasks in the current batch.
   > FIFO backlog. A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
3. **[Status]** Today there are 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
   > FIFO backlog. A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
4. **[Rule]** A slow activity holds a worker's slot for its whole run, preventing fast activities on the same queue from acquiring a slot.
   > Slot starvation. A slow activity holds one of the worker's slots for its whole run. Enough of them, and the fast activities on the same queue can't get one.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built


**Rejected**
- _[Design]_ In Continuum Engine, the `context` queue's worker is Swarm and it extracts facts using ExtractFacts, a Lightning call taking 5-20 seconds up to 5 minutes. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Design]_ In Continuum Engine, the `context` queue has fixed concurrency 2 today, previously 100 against 1 slot. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Rule]_ In Continuum Engine, the risk of the `context` queue is fixed today. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Design]_ In Continuum Engine, the `context-record` queue's worker is Swarm and it records facts using RecordFacts, which is fast. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm worker, no slow, RecordFacts fast, concurrency 100, risk fixed today (records had queued behind extractions)"
- _[Design]_ In Continuum Engine, the `context-record` queue has concurrency 100 today. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm worker, no slow, RecordFacts fast, concurrency 100, risk fixed today (records had queued behind extractions)"
- _[Rule]_ In Continuum Engine, the risk of the `context-record` queue is fixed today. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm worker, no slow, RecordFacts fast, concurrency 100, risk fixed today (records had queued behind extractions)"
- _[Design]_ In Continuum Engine, the `projection` queue's worker is Swarm and it embeds entries and facts using Embed, a compute-bound process. — evidence does not appear in the section
  - evidence: "Projection queue / projection-embed: Swarm worker, Embed slow (compute-bound), orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today found live 761 entry projections and 77 fact projections failed, sweeps wait behind bulk, repair slow context sweep 100 per 15 min about 2 hours"
- _[Design]_ In Continuum Engine, the `projection` queue has concurrency 2 for embedding fixed today, 100 for the rest. — evidence does not appear in the section
  - evidence: "Projection queue / projection-embed: Swarm worker, Embed slow (compute-bound), orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today found live 761 entry projections and 77 fact projections failed, sweeps wait behind bulk, repair slow context sweep 100 per 15 min about 2 hours"
- _[Rule]_ In Continuum Engine, the risk of the `projection` queue is fixed today, found live 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded. — evidence does not appear in the section
  - evidence: "Projection queue / projection-embed: Swarm worker, Embed slow (compute-bound), orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today found live 761 entry projections and 77 fact projections failed, sweeps wait behind bulk, repair slow context sweep 100 per 15 min about 2 hours"
- _[Design]_ In Continuum Engine, the `inference` queue's worker is Swarm and it executes inference using ExecuteInference, the chat model streamed up to 5 minutes. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Design]_ In Continuum Engine, the `inference` queue has concurrency 100 today. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Rule]_ In Continuum Engine, the risk of the `inference` queue is 1: chat-perf has 4 slots, a burst beyond 4 queues in LM Studio. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Design]_ In Continuum Engine, the `chat` queue's worker is Swarm and it generates responses and titles using GenerateResponse and title, both model calls. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title both model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Design]_ In Continuum Engine, the `chat` queue has concurrency 100 today. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title both model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Rule]_ In Continuum Engine, the risk of the `chat` queue is 1 and 2: the same 4 slots, a title waits in the same line as a person's reply. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title both model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Design]_ In Continuum Engine, the `agent` queue's worker is Swarm and it calls CallLlm and tools that ingest documents, other tools. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Design]_ In Continuum Engine, the `agent` queue has concurrency 100 today. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Rule]_ In Continuum Engine, the risk of the `agent` queue is 1 for the model; tool calls are mixed. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Design]_ In Continuum Engine, the `sessions` queue's worker is Swarm and it runs RunTurn, a Claude Code CLI turn up to 20 minutes, with Preflight fast. — evidence does not appear in the section
  - evidence: "Session queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight fast, concurrency 100, risk low today; preflight can load models while benchmark holds GPU lease"
- _[Design]_ In Continuum Engine, the `sessions` queue has concurrency 100 today. — evidence does not appear in the section
  - evidence: "Session queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight fast, concurrency 100, risk low today; preflight can load models while benchmark holds GPU lease"
- _[Rule]_ In Continuum Engine, the risk of the `sessions` queue is low today; the preflight can load models while a benchmark holds the card (the GPU lease, below). — evidence does not appear in the section
  - evidence: "Session queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight fast, concurrency 100, risk low today; preflight can load models while benchmark holds GPU lease"
- _[Design]_ In Continuum Engine, the `recall` queue's worker is Swarm (model) and it runs RecallCommand, the bot's /recall, one embedding call then the stores. — evidence does not appear in the section
  - evidence: "Recall queue (model): Swarm worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder, built with capacity set (2026-09-27), risk 1 for the model; embedder cap shared not set once; projection-embed (2), recall (4), evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own, measured nowhere; retention sweep sits here rather than on maintenance"
- _[Design]_ In Continuum Engine, the `recall` queue has concurrency 4 sized to the embedder built with the capacity set on 2026-09-27. — evidence does not appear in the section
  - evidence: "Recall queue (model): Swarm worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder, built with capacity set (2026-09-27), risk 1 for the model; embedder cap shared not set once; projection-embed (2), recall (4), evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own, measured nowhere; retention sweep sits here rather than on maintenance"
- _[Rule]_ In Continuum Engine, the risk of the `recall` queue is 1 for the model; embedder cap is shared, not set once; projection-embed (2), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. — evidence does not appear in the section
  - evidence: "Recall queue (model): Swarm worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder, built with capacity set (2026-09-27), risk 1 for the model; embedder cap shared not set once; projection-embed (2), recall (4), evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own, measured nowhere; retention sweep sits here rather than on maintenance"
- _[Design]_ In Continuum Engine, the `evaluation` queue's worker is Swarm (model) and it runs an experiment's retrieval per trial, one query embedding then the stores, with trace retention sweep one DELETE batch per activity. — evidence does not appear in the section
  - evidence: "Evaluation queue (model): Swarm worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, concurrency 2 sized to embedder, built 2026-09-28, risk 1: embedder's cap is shared, not set once; retention sweep sits here rather than on maintenance"
- _[Design]_ In Continuum Engine, the `evaluation` queue has concurrency 2 sized to the embedder, built 2026-09-28. — evidence does not appear in the section
  - evidence: "Evaluation queue (model): Swarm worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, concurrency 2 sized to embedder, built 2026-09-28, risk 1: embedder's cap is shared, not set once; retention sweep sits here rather than on maintenance"
- _[Rule]_ In Continuum Engine, the risk of the `evaluation` queue is 1: embedder's cap is shared, not set once; retention sweep sits here rather than on maintenance. — evidence does not appear in the section
  - evidence: "Evaluation queue (model): Swarm worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, concurrency 2 sized to embedder, built 2026-09-28, risk 1: embedder's cap is shared, not set once; retention sweep sits here rather than on maintenance"
- _[Design]_ In Continuum Engine, the `ingest` queue's worker is Swarm (ingest) and it runs IngestCommand, the bot's /ingest, a download and a split, and RememberCommand, a few Postgres writes. — evidence does not appear in the section
  - evidence: "Ingest queue (ingest): Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand a few Postgres writes, concurrency 4, built with capacity set (2026-09-27), no model call on it"
- _[Design]_ In Continuum Engine, the `ingest` queue has concurrency 4 today. — evidence does not appear in the section
  - evidence: "Ingest queue (ingest): Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand a few Postgres writes, concurrency 4, built with capacity set (2026-09-27), no model call on it"
- _[Rule]_ In Continuum Engine, the risk of the `ingest` queue is built with the capacity set (2026-09-27); no model call on it. — evidence does not appear in the section
  - evidence: "Ingest queue (ingest): Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand a few Postgres writes, concurrency 4, built with capacity set (2026-09-27), no model call on it"
- _[Design]_ In Continuum Engine, the `messaging` queue's worker is Events and it performs AwaitChatReply, polling Postgres every 500 ms up to 15 min, with deliveries, catch-up, SendSessionReply. — evidence does not appear in the section
  - evidence: "Messaging queue (events): AwaitChatReply (polls Postgres every 500 ms up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents' messages and catch-up wait behind them"
- _[Design]_ In Continuum Engine, the `messaging` queue has concurrency 100 today. — evidence does not appear in the section
  - evidence: "Messaging queue (events): AwaitChatReply (polls Postgres every 500 ms up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents' messages and catch-up wait behind them"
- _[Rule]_ In Continuum Engine, the risk of the `messaging` queue is 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents' messages and catch-up wait behind them. — evidence does not appear in the section
  - evidence: "Messaging queue (events): AwaitChatReply (polls Postgres every 500 ms up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents' messages and catch-up wait behind them"
- _[Behaviour]_ The Context queue's slow task is ExtractFacts, a Lightning call taking 5-20 seconds up to 5 minutes. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Behaviour]_ The Context queue has no fast tasks. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Status]_ Today the Context queue's concurrency is fixed at 2. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Status]_ Before today, the Context queue had concurrency 100 against 1 slot. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Status]_ The Context queue's risk is fixed today. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
- _[Design]_ The Record queue has no slow tasks; it is built with RecordFacts as fast. — evidence does not appear in the section
  - evidence: "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
- _[Behaviour]_ The Record queue's fast task is RecordFacts. — evidence does not appear in the section
  - evidence: "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
- _[Status]_ The Record queue's concurrency is 100 fixed today. — evidence does not appear in the section
  - evidence: "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
- _[Design]_ Before today, records queued behind extractions. — evidence does not appear in the section
  - evidence: "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
- _[Status]_ The Record queue's risk is fixed today. — evidence does not appear in the section
  - evidence: "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
- _[Design]_ The Projection queue's slow task is the orphan sweep up to 10 minutes. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
- _[Design]_ The Projection queue's fast task is Embed for entries and facts. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
- _[Status]_ Today the Projection queue's concurrency is 2 for embedding and 100 for the rest. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
- _[Status]_ The Projection queue's risk is fixed today, found live: 761 entry projections and 77 fact projections failed. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
- _[Design]_ In the Projection queue, retries and sweeps arrive at once, uncapped, against an embedder that gains nothing from parallel requests. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
- _[Design]_ The context sweep takes 100 per 15 minutes, about 2 hours for the backlog. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
- _[Design]_ The Inference queue's slow task is ExecuteInference, the chat model streamed up to 5 minutes. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Design]_ The Inference queue has no fast tasks; the rest are local activities. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Status]_ Today the Inference queue's concurrency is 100. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Status]_ Today the Inference queue's risk is 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
- _[Design]_ The Chat queue's slow task is GenerateResponse and title, both model calls. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Design]_ The Chat queue has purge activities as fast tasks. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Status]_ Today the Chat queue's concurrency is 100. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Status]_ Today the Chat queue's risk is 1 and 2: same 4 slots, title waits in same line as person's reply. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person's reply"
- _[Design]_ The Agent queue's slow task is CallLlm, the chat model. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Design]_ The Agent queue's fast tasks are tools that ingest documents and other tools. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Status]_ Today the Agent queue's concurrency is 100. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Status]_ Today the Agent queue's risk is 1 for the model; tool calls are mixed. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
- _[Design]_ The Sessions queue's slow task is RunTurn, a Claude Code CLI turn up to 20 minutes. — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
- _[Design]_ The Sessions queue's fast task is Preflight. — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
- _[Status]_ Today the Sessions queue's concurrency is 100. — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
- _[Status]_ Low today; the preflight can load models while a benchmark holds the card (the GPU lease, below). — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
- _[Design]_ The Recall queue's slow task is RecallCommand: the bot's /recall one embedding call then the stores. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model) worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
- _[Design]_ The Recall queue has no fast tasks. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model) worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
- _[Status]_ Today the Recall queue's concurrency is 4 sized to the embedder. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model) worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
- _[Status]_ Today the Recall queue's risk is 4, sized to the embedder. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model) worker, RecallCommand bot's /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
- _[Design]_ The Evaluation queue's slow task is the trace retention sweep one DELETE batch per activity. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The Evaluation queue's fast task is an experiment's retrieval per trial: one query embedding then the stores. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Status]_ Today the Evaluation queue's concurrency is 2 sized to the embedder. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Status]_ Today the Evaluation queue's risk is 2, sized to the embedder; each trial's answer runs on model-chat one at a time per experiment. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The Evaluation queue's design is the embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ Today the Evaluation queue's current limit is the embedder's cap shared with recall and chat turn recall. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The Evaluation queue's fix is one embedding queue or an embedder lease, not a cap per queue. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ Today the retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model) worker, experiment's retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial's answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The Ingest queue's slow task is IngestCommand: the bot's /ingest download and split. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
- _[Design]_ The Ingest queue's fast task is RememberCommand: a few Postgres writes. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
- _[Status]_ Today the Ingest queue's concurrency is 4. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
- _[Status]_ Today the Ingest queue's risk is 4. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
- _[Design]_ Today the Ingest queue's design is no model call on it. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest) worker, IngestCommand bot's /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
- _[Design]_ The Messaging queue's slow task is AwaitChatReply: polls Postgres every 500 ms, up to 15 min. — evidence does not appear in the section
  - evidence: "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Design]_ The Messaging queue's fast tasks are deliveries, catch-up, SendSessionReply. — evidence does not appear in the section
  - evidence: "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Status]_ Today the Messaging queue's concurrency is 100. — evidence does not appear in the section
  - evidence: "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Status]_ Today the Messaging queue's risk is 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them. — evidence does not appear in the section
  - evidence: "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Design]_ The context queue for extraction runs ExtractFacts, a Lightning call taking 5-20 seconds up to 5 minutes, with none of it now, 2 concurrency fixed today (was 100), and it is fixed. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm, ExtractFacts (a Lightning call, 5-20 s, up to 5 min), none now, 2 concurrency (fixed today; was 100 against 1 slot), fixed"
- _[Design]_ The context queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm, ExtractFacts (a Lightning call, 5-20 s, up to 5 min), none now, 2 concurrency (fixed today; was 100 against 1 slot), fixed"
- _[Rule]_ The risk of the context queue is fixed today. — evidence does not appear in the section
  - evidence: "Context (extraction) queue: Swarm, ExtractFacts (a Lightning call, 5-20 s, up to 5 min), none now, 2 concurrency (fixed today; was 100 against 1 slot), fixed"
- _[Design]_ The context-record queue runs RecordFacts with none now, 100 concurrency, and it is fixed today as records had queued behind extractions. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
- _[Design]_ The context-record queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
- _[Design]_ The context-record queue has 100 concurrency. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
- _[Rule]_ The risk of the context-record queue is fixed today. — evidence does not appear in the section
  - evidence: "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
- _[Design]_ The projection queue runs Embed for entries and facts, the embedder compute-bound, the orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding fixed today, 100 for the rest, and it is fixed today, found live: 761 entry projections and 77 fact projections started by ingest while embedder unloaded, 761 failed, and when it loads, retries and sweeps arrive at once, uncapped, against an embedder that gains nothing from parallel requests, the sweeps wait behind,  — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
- _[Design]_ The projection queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
- _[Design]_ The projection queue has 2 for embedding fixed today, 100 for the rest. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
- _[Rule]_ The risk of the projection queue is fixed today. — evidence does not appear in the section
  - evidence: "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
- _[Design]_ The inference queue runs ExecuteInference, the chat model streamed up to 5 min, with none (the rest are local activities), 100 concurrency, and 1: chat-perf has 4 slots, a burst beyond 4 queues in LM Studio. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
- _[Design]_ The inference queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
- _[Design]_ The inference queue has 100 concurrency. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
- _[Rule]_ The risk of the inference queue is 1: chat-perf has 4 slots. — evidence does not appear in the section
  - evidence: "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
- _[Design]_ The chat queue runs GenerateResponse and the title both model calls, purge activities, 100 concurrency, 1 and 2: the same 4 slots, a title waits in the same line as a person's reply. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person's reply"
- _[Design]_ The chat queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person's reply"
- _[Design]_ The chat queue has 100 concurrency. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person's reply"
- _[Rule]_ The risk of the chat queue is 1 and 2: the same 4 slots. — evidence does not appear in the section
  - evidence: "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person's reply"
- _[Design]_ The agent queue runs CallLlm and tools that ingest documents, other tools, 100 concurrency, 1 for the model, tool calls are mixed. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
- _[Design]_ The agent queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
- _[Design]_ The agent queue has 100 concurrency. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
- _[Rule]_ The risk of the agent queue is 1 for the model. — evidence does not appear in the section
  - evidence: "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
- _[Design]_ The sessions queue runs RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100 concurrency, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below). — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
- _[Design]_ The sessions queue uses Swarm as the worker. — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
- _[Design]_ The sessions queue has 100 concurrency. — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
- _[Rule]_ The risk of the sessions queue is low today. — evidence does not appear in the section
  - evidence: "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
- _[Design]_ The recall queue runs RecallCommand: the bot's /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model), RecallCommand: the bot's /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
- _[Design]_ The recall queue uses Swarm (model) as the worker. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model), RecallCommand: the bot's /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
- _[Design]_ The recall queue has 4. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model), RecallCommand: the bot's /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
- _[Rule]_ The risk of the recall queue is 4, sized to the embedder. — evidence does not appear in the section
  - evidence: "Recall queue: Swarm (model), RecallCommand: the bot's /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
- _[Design]_ The evaluation queue runs an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder, each trial's answer runs on model-chat, one at a time per experiment, built 2026-09-28. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model), an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial's answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The evaluation queue uses Swarm (model) as the worker. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model), an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial's answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The evaluation queue has 2, sized to the embedder. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model), an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial's answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Rule]_ The risk of the evaluation queue is 2, sized to the embedder. — evidence does not appear in the section
  - evidence: "Evaluation queue: Swarm (model), an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial's answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
- _[Design]_ The ingest queue runs IngestCommand: the bot's /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest), IngestCommand: the bot's /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
- _[Design]_ The ingest queue uses Swarm (ingest) as the worker. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest), IngestCommand: the bot's /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
- _[Design]_ The ingest queue has 4. — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest), IngestCommand: the bot's /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
- _[Rule]_ The risk of the ingest queue is built with the capacity set (2026-09-27). — evidence does not appear in the section
  - evidence: "Ingest queue: Swarm (ingest), IngestCommand: the bot's /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
- _[Design]_ The messaging queue runs AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100 concurrency, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them. — evidence does not appear in the section
  - evidence: "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Design]_ The messaging queue uses Events as the worker. — evidence does not appear in the section
  - evidence: "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Design]_ The messaging queue has 100 concurrency. — evidence does not appear in the section
  - evidence: "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"
- _[Rule]_ The risk of the messaging queue is 3: every chat turn on a channel holds a slot for its whole reply. — evidence does not appear in the section
  - evidence: "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them"

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

1. **[Design]** A bounded resource sets its worker's concurrency to the number of its slots.
   > A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.
2. **[Rule]** Fast work never shares a queue with slow work.
   > A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.
3. **[Definition]** In Continuum Engine, the MaxConcurrentActivities for the chat-perf model is 4.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Definition]** In Continuum Engine, the MaxConcurrentActivities for the extraction model is 1.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
5. **[Design]** The plus one in the MaxConcurrentActivities value is to keep the next request ready.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
6. **[Design]** Writes, notifications, deliveries and sweeps each get their own queue.
   > Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
7. **[Rule]** A queue is capped by its store.
   > Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
8. **[Design]** A chat reply is waited for by signal, never by holding a slot.
   > Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.
9. **[Design]** A person is waited for by signal, never by holding a slot.
   > Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

1. **[Design]** In Continuum, the Projection queue is a dedicated queue for embedding entries and facts, capped at the embedder's capacity.
   > Projection (it was live): put Embed on its own queue, capped at the embedder's capacity.
2. **[Design]** In Continuum, the Projection queue has a concurrency limit of 2, enforced by `Continuum:Projection:MaxConcurrentEmbeddings` (2).
   > done 2026-09-27: `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** In Continuum, the Projection queue has no schedule-to-close, so it may wait behind bulk workflows.
   > done 2026-09-27: `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Design]** In Continuum, the context sweep's batch size is 2,000.
   > raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
5. **[Design]** In Continuum, the scheduler updates the existing schedule to the current definition when a sweep changes.
   > raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
6. **[Design]** In Continuum, the reconcile and orphan sweeps use the maintenance queue.
   > move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
7. **[Design]** In Continuum, the reconciliation sweep uses the maintenance queue.
   > move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
8. **[Design]** In Continuum, the orphan sweep uses the maintenance queue.
   > move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
9. **[Intent]** In Continuum, the ingestion workflow embeds a source's sections in batches, not one workflow per section.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
10. **[Design]** In Continuum, `AwaitChatReply`'s poll is replaced by a signal.
   > Messaging: replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
11. **[Design]** In Continuum, the signal is `ChatReplyReady`.
   > Messaging: replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
12. **[Design]** In Continuum, the chat reply is recorded in one short activity behind `Workflow.Patched("chat-reply-by-signal")`.
   > Messaging: replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
13. **[Design]** In Continuum, the conversation workflow waits on durable timers with a 10-second typing activity between ticks.
   > Messaging: replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
14. **[Design]** In Continuum, no slot is held while a model writes.
   > Messaging: ... No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
15. **[Design]** In Continuum, the chat turn stays in the chat workflow.
   > Messaging: ... No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
16. **[Design]** In Continuum, the chat turn only had to tell its waiter.
   > Messaging: ... No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
17. **[Design]** In Continuum, the model-chat queue is a dedicated queue for chat-model calls.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
18. **[Design]** In Continuum, the model-chat queue is capped at 4 slots, matching `chat-perf`'s 4.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
19. **[Design]** In Continuum, the model-chat queue runs `ExecuteInference` and `GenerateResponse`.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
20. **[Design]** In Continuum, titles share the model-chat queue and are scheduled after replies.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
21. **[Design]** In Continuum, a title is scheduled after its reply, so it waits behind replies, never ahead.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
22. **[Design]** In Continuum, one worker serves the model-chat queue, composed by the Swarm Worker's host.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
23. **[Design]** In Continuum, the model-chat queue has a concurrency limit of 4, registered as `Continuum:Workers:ModelChatConcurrency`.
   > Chat-model calls on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
24. **[Design]** In Continuum, `continuum ops queues` reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
   > Visibility~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
25. **[Design]** In Continuum, `continuum ops queues` exits 1 when work waits with nobody polling.
   > Visibility~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
26. **[Design]** In Continuum, the `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
   > Visibility~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
27. **[Design]** In Continuum, the SDK's metrics go through OpenTelemetry to the same place as the rest.
   > Visibility~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
28. **[Design]** In Continuum, the function `continuum lease take|release|list` manages GPU leases.
   > A GPU lease~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
29. **[Design]** In Continuum, the GPU lease function is a load, unload or restart refuses while another owner holds gpu.
   > A GPU lease~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
30. **[Design]** In Continuum, the session preflight reports the session busy when a GPU lease is busy.
   > A GPU lease~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
31. **[Design]** In Continuum, the GPU lease function runs over MCP.
   > A GPU lease~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

1. **[Rule]** Spawning multiple workers with role arguments makes infrastructure visibility poor, as it looks like one app externally.
   > Tristan: "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** The three roles built on 2026-09-27 and proved live are model, ingest and sessions.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Status]** The three roles after the restart are continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Status]** Each queue showed exactly one poller after the restart.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
5. **[Rule]** The model-chat workflow is coarser than the five below because its activities need model role registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Rule]** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
7. **[Behaviour]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
   > One binary, many roles. The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Design]** The Swarm Worker has five resources: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
   > One binary, many roles. The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
9. **[Status]** Today the dashboard, health tree and traces show each workload apart, its restarts and its load, but they all read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app. It costs no new project, and a role moves to another machine by starting it there.
10. **[Status]** Today the workloads read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app. It costs no new project, and a role moves to another machine by starting it there.
11. **[Design]** A role moves to another machine by starting it there.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app. It costs no new project, and a role moves to another machine by starting it there.
12. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
13. **[Design]** The process gives each workload its own failure, memory and scaling.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
14. **[Design]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
15. **[Rule]** The runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

1. **[Definition]** Task queue priority is a priority key on an activity that makes a record or title jump ahead in one queue.
   > Task queue priority (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Design]** Task queue priority is available in newer Temporal servers and SDKs.
   > is in newer Temporal servers and SDKs.
3. **[Status]** Whether the dev server supports Task queue priority is unchecked, so separate queues work today either way.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
4. **[Status]** Whether `Temporalio` supports Task queue priority is unchecked, so separate queues work today either way.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
5. **[Status]** Today separate queues work either way, because support is unchecked.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

<!-- fact-run:json -->
```json
{
  "runId": "20261231-1-nemotron-3-nano-4b-extract-prose-adapted",
  "startedAt": "2026-12-31T00:14:45.166641Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/TASK_QUEUES.md",
  "extractor": {
    "modelKey": "nvidia-nemotron-3-nano-4b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c972-f9b1-7690-88cd-28b2c9d7d835",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Task queues section was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The user requested an analysis of any other room for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Not everything needs to be a single worker; task queues support distributed processing.",
          "evidence": "\u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Extraction and projection are fixed in the Task queues section.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c972-f9b2-7e38-8c37-2626d24e4d45",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In LM Studio, a burst of slow activities times out because each activity\u0027s StartToClose is already running, exhausting the worker\u0027s slots.",
          "evidence": "The runtime is oversubscribed. A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "A fast task waits in the queue because it is served FIFO, after all slow tasks in the current batch.",
          "evidence": "FIFO backlog. A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today there are 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.",
          "evidence": "FIFO backlog. A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "A slow activity holds a worker\u0027s slot for its whole run, preventing fast activities on the same queue from acquiring a slot.",
          "evidence": "Slot starvation. A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast activities on the same queue can\u0027t get one."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c972-f9b2-7f48-8b9b-0015a99a0316",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [],
      "rejected": [
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060context\u0060 queue\u0027s worker is Swarm and it extracts facts using ExtractFacts, a Lightning call taking 5-20 seconds up to 5 minutes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060context\u0060 queue has fixed concurrency 2 today, previously 100 against 1 slot.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060context\u0060 queue is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060context-record\u0060 queue\u0027s worker is Swarm and it records facts using RecordFacts, which is fast.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm worker, no slow, RecordFacts fast, concurrency 100, risk fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060context-record\u0060 queue has concurrency 100 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm worker, no slow, RecordFacts fast, concurrency 100, risk fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060context-record\u0060 queue is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm worker, no slow, RecordFacts fast, concurrency 100, risk fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060projection\u0060 queue\u0027s worker is Swarm and it embeds entries and facts using Embed, a compute-bound process.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection queue / projection-embed: Swarm worker, Embed slow (compute-bound), orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today found live 761 entry projections and 77 fact projections failed, sweeps wait behind bulk, repair slow context sweep 100 per 15 min about 2 hours"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060projection\u0060 queue has concurrency 2 for embedding fixed today, 100 for the rest.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection queue / projection-embed: Swarm worker, Embed slow (compute-bound), orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today found live 761 entry projections and 77 fact projections failed, sweeps wait behind bulk, repair slow context sweep 100 per 15 min about 2 hours"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060projection\u0060 queue is fixed today, found live 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection queue / projection-embed: Swarm worker, Embed slow (compute-bound), orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today found live 761 entry projections and 77 fact projections failed, sweeps wait behind bulk, repair slow context sweep 100 per 15 min about 2 hours"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060inference\u0060 queue\u0027s worker is Swarm and it executes inference using ExecuteInference, the chat model streamed up to 5 minutes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060inference\u0060 queue has concurrency 100 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060inference\u0060 queue is 1: chat-perf has 4 slots, a burst beyond 4 queues in LM Studio.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060chat\u0060 queue\u0027s worker is Swarm and it generates responses and titles using GenerateResponse and title, both model calls.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title both model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060chat\u0060 queue has concurrency 100 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title both model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060chat\u0060 queue is 1 and 2: the same 4 slots, a title waits in the same line as a person\u0027s reply.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title both model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060agent\u0060 queue\u0027s worker is Swarm and it calls CallLlm and tools that ingest documents, other tools.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060agent\u0060 queue has concurrency 100 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060agent\u0060 queue is 1 for the model; tool calls are mixed.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060sessions\u0060 queue\u0027s worker is Swarm and it runs RunTurn, a Claude Code CLI turn up to 20 minutes, with Preflight fast.",
          "reason": "evidence does not appear in the section",
          "evidence": "Session queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight fast, concurrency 100, risk low today; preflight can load models while benchmark holds GPU lease"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060sessions\u0060 queue has concurrency 100 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Session queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight fast, concurrency 100, risk low today; preflight can load models while benchmark holds GPU lease"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060sessions\u0060 queue is low today; the preflight can load models while a benchmark holds the card (the GPU lease, below).",
          "reason": "evidence does not appear in the section",
          "evidence": "Session queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight fast, concurrency 100, risk low today; preflight can load models while benchmark holds GPU lease"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060recall\u0060 queue\u0027s worker is Swarm (model) and it runs RecallCommand, the bot\u0027s /recall, one embedding call then the stores.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue (model): Swarm worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder, built with capacity set (2026-09-27), risk 1 for the model; embedder cap shared not set once; projection-embed (2), recall (4), evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own, measured nowhere; retention sweep sits here rather than on maintenance"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060recall\u0060 queue has concurrency 4 sized to the embedder built with the capacity set on 2026-09-27.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue (model): Swarm worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder, built with capacity set (2026-09-27), risk 1 for the model; embedder cap shared not set once; projection-embed (2), recall (4), evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own, measured nowhere; retention sweep sits here rather than on maintenance"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060recall\u0060 queue is 1 for the model; embedder cap is shared, not set once; projection-embed (2), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue (model): Swarm worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder, built with capacity set (2026-09-27), risk 1 for the model; embedder cap shared not set once; projection-embed (2), recall (4), evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own, measured nowhere; retention sweep sits here rather than on maintenance"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060evaluation\u0060 queue\u0027s worker is Swarm (model) and it runs an experiment\u0027s retrieval per trial, one query embedding then the stores, with trace retention sweep one DELETE batch per activity.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue (model): Swarm worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, concurrency 2 sized to embedder, built 2026-09-28, risk 1: embedder\u0027s cap is shared, not set once; retention sweep sits here rather than on maintenance"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060evaluation\u0060 queue has concurrency 2 sized to the embedder, built 2026-09-28.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue (model): Swarm worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, concurrency 2 sized to embedder, built 2026-09-28, risk 1: embedder\u0027s cap is shared, not set once; retention sweep sits here rather than on maintenance"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060evaluation\u0060 queue is 1: embedder\u0027s cap is shared, not set once; retention sweep sits here rather than on maintenance.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue (model): Swarm worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, concurrency 2 sized to embedder, built 2026-09-28, risk 1: embedder\u0027s cap is shared, not set once; retention sweep sits here rather than on maintenance"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060ingest\u0060 queue\u0027s worker is Swarm (ingest) and it runs IngestCommand, the bot\u0027s /ingest, a download and a split, and RememberCommand, a few Postgres writes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue (ingest): Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand a few Postgres writes, concurrency 4, built with capacity set (2026-09-27), no model call on it"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060ingest\u0060 queue has concurrency 4 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue (ingest): Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand a few Postgres writes, concurrency 4, built with capacity set (2026-09-27), no model call on it"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060ingest\u0060 queue is built with the capacity set (2026-09-27); no model call on it.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue (ingest): Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand a few Postgres writes, concurrency 4, built with capacity set (2026-09-27), no model call on it"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060messaging\u0060 queue\u0027s worker is Events and it performs AwaitChatReply, polling Postgres every 500 ms up to 15 min, with deliveries, catch-up, SendSessionReply.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue (events): AwaitChatReply (polls Postgres every 500 ms up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents\u0027 messages and catch-up wait behind them"
        },
        {
          "kind": "Design",
          "statement": "In Continuum Engine, the \u0060messaging\u0060 queue has concurrency 100 today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue (events): AwaitChatReply (polls Postgres every 500 ms up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents\u0027 messages and catch-up wait behind them"
        },
        {
          "kind": "Rule",
          "statement": "In Continuum Engine, the risk of the \u0060messaging\u0060 queue is 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents\u0027 messages and catch-up wait behind them.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue (events): AwaitChatReply (polls Postgres every 500 ms up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply, a hundred concurrent chats would take every slot, agents\u0027 messages and catch-up wait behind them"
        },
        {
          "kind": "Behaviour",
          "statement": "The Context queue\u0027s slow task is ExtractFacts, a Lightning call taking 5-20 seconds up to 5 minutes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Behaviour",
          "statement": "The Context queue has no fast tasks.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Status",
          "statement": "Today the Context queue\u0027s concurrency is fixed at 2.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Status",
          "statement": "Before today, the Context queue had concurrency 100 against 1 slot.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Status",
          "statement": "The Context queue\u0027s risk is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm worker, ExtractFacts Lightning call 5-20 s up to 5 min, no fast tasks, concurrency 2 fixed today (was 100 against 1 slot), risk fixed"
        },
        {
          "kind": "Design",
          "statement": "The Record queue has no slow tasks; it is built with RecordFacts as fast.",
          "reason": "evidence does not appear in the section",
          "evidence": "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
        },
        {
          "kind": "Behaviour",
          "statement": "The Record queue\u0027s fast task is RecordFacts.",
          "reason": "evidence does not appear in the section",
          "evidence": "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
        },
        {
          "kind": "Status",
          "statement": "The Record queue\u0027s concurrency is 100 fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "Before today, records queued behind extractions.",
          "reason": "evidence does not appear in the section",
          "evidence": "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
        },
        {
          "kind": "Status",
          "statement": "The Record queue\u0027s risk is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Record (context-record) queue: Swarm worker, no slow tasks, RecordFacts fast, concurrency 100 fixed today (records queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "The Projection queue\u0027s slow task is the orphan sweep up to 10 minutes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
        },
        {
          "kind": "Design",
          "statement": "The Projection queue\u0027s fast task is Embed for entries and facts.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
        },
        {
          "kind": "Status",
          "statement": "Today the Projection queue\u0027s concurrency is 2 for embedding and 100 for the rest.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
        },
        {
          "kind": "Status",
          "statement": "The Projection queue\u0027s risk is fixed today, found live: 761 entry projections and 77 fact projections failed.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
        },
        {
          "kind": "Design",
          "statement": "In the Projection queue, retries and sweeps arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
        },
        {
          "kind": "Design",
          "statement": "The context sweep takes 100 per 15 minutes, about 2 hours for the backlog.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm worker, Embed compute-bound, orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, drift query, concurrency 2 for embedding fixed today, 100 for the rest, risk fixed today, 761 entry projections and 77 fact projections failed, retries and sweeps arrive at once, uncapped against embedder that gains nothing, sweep wait 100 per 15 minutes about 2 hours for backlog"
        },
        {
          "kind": "Design",
          "statement": "The Inference queue\u0027s slow task is ExecuteInference, the chat model streamed up to 5 minutes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "The Inference queue has no fast tasks; the rest are local activities.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Status",
          "statement": "Today the Inference queue\u0027s concurrency is 100.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Status",
          "statement": "Today the Inference queue\u0027s risk is 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm worker, ExecuteInference chat model streamed up to 5 min, no fast tasks, concurrency 100, risk 1: chat-perf has 4 slots, burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "The Chat queue\u0027s slow task is GenerateResponse and title, both model calls.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "The Chat queue has purge activities as fast tasks.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Status",
          "statement": "Today the Chat queue\u0027s concurrency is 100.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Status",
          "statement": "Today the Chat queue\u0027s risk is 1 and 2: same 4 slots, title waits in same line as person\u0027s reply.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm worker, GenerateResponse and title model calls, purge activities, concurrency 100, risk 1 and 2: same 4 slots, title waits in same line as person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "The Agent queue\u0027s slow task is CallLlm, the chat model.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "The Agent queue\u0027s fast tasks are tools that ingest documents and other tools.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Status",
          "statement": "Today the Agent queue\u0027s concurrency is 100.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Status",
          "statement": "Today the Agent queue\u0027s risk is 1 for the model; tool calls are mixed.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm worker, CallLlm and tools that ingest documents, other tools, concurrency 100, risk 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "The Sessions queue\u0027s slow task is RunTurn, a Claude Code CLI turn up to 20 minutes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
        },
        {
          "kind": "Design",
          "statement": "The Sessions queue\u0027s fast task is Preflight.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
        },
        {
          "kind": "Status",
          "statement": "Today the Sessions queue\u0027s concurrency is 100.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
        },
        {
          "kind": "Status",
          "statement": "Low today; the preflight can load models while a benchmark holds the card (the GPU lease, below).",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm worker, RunTurn Claude Code CLI turn up to 20 min, Preflight, concurrency 100, risk low today; preflight can load models while benchmark holds the card (GPU lease, below)"
        },
        {
          "kind": "Design",
          "statement": "The Recall queue\u0027s slow task is RecallCommand: the bot\u0027s /recall one embedding call then the stores.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model) worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
        },
        {
          "kind": "Design",
          "statement": "The Recall queue has no fast tasks.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model) worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
        },
        {
          "kind": "Status",
          "statement": "Today the Recall queue\u0027s concurrency is 4 sized to the embedder.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model) worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
        },
        {
          "kind": "Status",
          "statement": "Today the Recall queue\u0027s risk is 4, sized to the embedder.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model) worker, RecallCommand bot\u0027s /recall one embedding call then stores, no fast tasks, concurrency 4 sized to embedder built with capacity set (2026-09-27), risk 4"
        },
        {
          "kind": "Design",
          "statement": "The Evaluation queue\u0027s slow task is the trace retention sweep one DELETE batch per activity.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The Evaluation queue\u0027s fast task is an experiment\u0027s retrieval per trial: one query embedding then the stores.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Status",
          "statement": "Today the Evaluation queue\u0027s concurrency is 2 sized to the embedder.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Status",
          "statement": "Today the Evaluation queue\u0027s risk is 2, sized to the embedder; each trial\u0027s answer runs on model-chat one at a time per experiment.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The Evaluation queue\u0027s design is the embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "Today the Evaluation queue\u0027s current limit is the embedder\u0027s cap shared with recall and chat turn recall.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The Evaluation queue\u0027s fix is one embedding queue or an embedder lease, not a cap per queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "Today the retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model) worker, experiment\u0027s retrieval per trial one query embedding then stores, trace retention sweep one DELETE batch per activity, the experiment workflow itself, concurrency 2 sized to embedder; each trial\u0027s answer runs on model-chat one at a time per experiment, built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; fix is one embedding queue or embedder lease, not cap per queue. Retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The Ingest queue\u0027s slow task is IngestCommand: the bot\u0027s /ingest download and split.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The Ingest queue\u0027s fast task is RememberCommand: a few Postgres writes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Status",
          "statement": "Today the Ingest queue\u0027s concurrency is 4.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Status",
          "statement": "Today the Ingest queue\u0027s risk is 4.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "Today the Ingest queue\u0027s design is no model call on it.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest) worker, IngestCommand bot\u0027s /ingest download and split, RememberCommand few Postgres writes, concurrency 4, built with capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The Messaging queue\u0027s slow task is AwaitChatReply: polls Postgres every 500 ms, up to 15 min.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Design",
          "statement": "The Messaging queue\u0027s fast tasks are deliveries, catch-up, SendSessionReply.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Status",
          "statement": "Today the Messaging queue\u0027s concurrency is 100.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Status",
          "statement": "Today the Messaging queue\u0027s risk is 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events worker, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, concurrency 100, risk 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Design",
          "statement": "The context queue for extraction runs ExtractFacts, a Lightning call taking 5-20 seconds up to 5 minutes, with none of it now, 2 concurrency fixed today (was 100), and it is fixed.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm, ExtractFacts (a Lightning call, 5-20 s, up to 5 min), none now, 2 concurrency (fixed today; was 100 against 1 slot), fixed"
        },
        {
          "kind": "Design",
          "statement": "The context queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm, ExtractFacts (a Lightning call, 5-20 s, up to 5 min), none now, 2 concurrency (fixed today; was 100 against 1 slot), fixed"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the context queue is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context (extraction) queue: Swarm, ExtractFacts (a Lightning call, 5-20 s, up to 5 min), none now, 2 concurrency (fixed today; was 100 against 1 slot), fixed"
        },
        {
          "kind": "Design",
          "statement": "The context-record queue runs RecordFacts with none now, 100 concurrency, and it is fixed today as records had queued behind extractions.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "The context-record queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "The context-record queue has 100 concurrency.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the context-record queue is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Context-record queue: Swarm, none, RecordFacts, 100, fixed today (records had queued behind extractions)"
        },
        {
          "kind": "Design",
          "statement": "The projection queue runs Embed for entries and facts, the embedder compute-bound, the orphan sweep up to 10 min, Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding fixed today, 100 for the rest, and it is fixed today, found live: 761 entry projections and 77 fact projections started by ingest while embedder unloaded, 761 failed, and when it loads, retries and sweeps arrive at once, uncapped, against an embedder that gains nothing from parallel requests, the sweeps wait behind, ",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "kind": "Design",
          "statement": "The projection queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "kind": "Design",
          "statement": "The projection queue has 2 for embedding fixed today, 100 for the rest.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the projection queue is fixed today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection / projection-embed queue: Swarm, Embed (for entries and facts, the embedder, compute-bound); the orphan sweep (up to 10 min), Qdrant and FalkorDB writes, marking projected, the drift query, 2 for embedding (fixed today), 100 for the rest, 2 for embedding (fixed today), 100 for the rest, fixed today, found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "kind": "Design",
          "statement": "The inference queue runs ExecuteInference, the chat model streamed up to 5 min, with none (the rest are local activities), 100 concurrency, and 1: chat-perf has 4 slots, a burst beyond 4 queues in LM Studio.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "The inference queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "The inference queue has 100 concurrency.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the inference queue is 1: chat-perf has 4 slots.",
          "reason": "evidence does not appear in the section",
          "evidence": "Inference queue: Swarm, ExecuteInference (the chat model, streamed, up to 5 min), none (the rest are local activities), 100, 1: chat-perf has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "kind": "Design",
          "statement": "The chat queue runs GenerateResponse and the title both model calls, purge activities, 100 concurrency, 1 and 2: the same 4 slots, a title waits in the same line as a person\u0027s reply.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "The chat queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "The chat queue has 100 concurrency.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the chat queue is 1 and 2: the same 4 slots.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat queue: Swarm, GenerateResponse, and the title (both model calls), purge activities, 100, 1 and 2: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "kind": "Design",
          "statement": "The agent queue runs CallLlm and tools that ingest documents, other tools, 100 concurrency, 1 for the model, tool calls are mixed.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "The agent queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "The agent queue has 100 concurrency.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the agent queue is 1 for the model.",
          "reason": "evidence does not appear in the section",
          "evidence": "Agent queue: Swarm, CallLlm, and tools that ingest documents, other tools, 100, 1 for the model; tool calls are mixed"
        },
        {
          "kind": "Design",
          "statement": "The sessions queue runs RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100 concurrency, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below).",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
        },
        {
          "kind": "Design",
          "statement": "The sessions queue uses Swarm as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
        },
        {
          "kind": "Design",
          "statement": "The sessions queue has 100 concurrency.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the sessions queue is low today.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions queue: Swarm, RunTurn (a Claude Code CLI turn, up to 20 min), Preflight, 100, low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
        },
        {
          "kind": "Design",
          "statement": "The recall queue runs RecallCommand: the bot\u0027s /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model), RecallCommand: the bot\u0027s /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The recall queue uses Swarm (model) as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model), RecallCommand: the bot\u0027s /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The recall queue has 4.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model), RecallCommand: the bot\u0027s /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the recall queue is 4, sized to the embedder.",
          "reason": "evidence does not appear in the section",
          "evidence": "Recall queue: Swarm (model), RecallCommand: the bot\u0027s /recall, one embedding call then the stores, none, 4, sized to the embedder, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The evaluation queue runs an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder, each trial\u0027s answer runs on model-chat, one at a time per experiment, built 2026-09-28.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model), an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial\u0027s answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The evaluation queue uses Swarm (model) as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model), an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial\u0027s answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The evaluation queue has 2, sized to the embedder.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model), an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial\u0027s answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the evaluation queue is 2, sized to the embedder.",
          "reason": "evidence does not appear in the section",
          "evidence": "Evaluation queue: Swarm (model), an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one DELETE batch per activity), the experiment workflow itself, 2, sized to the embedder; each trial\u0027s answer runs on model-chat, one at a time per experiment | built 2026-09-28. The embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection"
        },
        {
          "kind": "Design",
          "statement": "The ingest queue runs IngestCommand: the bot\u0027s /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest), IngestCommand: the bot\u0027s /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The ingest queue uses Swarm (ingest) as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest), IngestCommand: the bot\u0027s /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The ingest queue has 4.",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest), IngestCommand: the bot\u0027s /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the ingest queue is built with the capacity set (2026-09-27).",
          "reason": "evidence does not appear in the section",
          "evidence": "Ingest queue: Swarm (ingest), IngestCommand: the bot\u0027s /ingest, a download and a split, RememberCommand: a few Postgres writes, 4, built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "kind": "Design",
          "statement": "The messaging queue runs AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100 concurrency, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Design",
          "statement": "The messaging queue uses Events as the worker.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Design",
          "statement": "The messaging queue has 100 concurrency.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "kind": "Rule",
          "statement": "The risk of the messaging queue is 3: every chat turn on a channel holds a slot for its whole reply.",
          "reason": "evidence does not appear in the section",
          "evidence": "Messaging queue: Events, AwaitChatReply (polls Postgres every 500 ms, up to 15 min), deliveries, catch-up, SendSessionReply, 100, 3: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        }
      ]
    },
    {
      "entryId": "01a2c972-f9b2-7788-a139-ab30ce0168cd",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A bounded resource sets its worker\u0027s concurrency to the number of its slots.",
          "evidence": "A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Fast work never shares a queue with slow work.",
          "evidence": "A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In Continuum Engine, the MaxConcurrentActivities for the chat-perf model is 4.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In Continuum Engine, the MaxConcurrentActivities for the extraction model is 1.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The plus one in the MaxConcurrentActivities value is to keep the next request ready.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Writes, notifications, deliveries and sweeps each get their own queue.",
          "evidence": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "A queue is capped by its store.",
          "evidence": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A chat reply is waited for by signal, never by holding a slot.",
          "evidence": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A person is waited for by signal, never by holding a slot.",
          "evidence": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c972-f9b2-7c43-9a4e-0b721d86aedd",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the Projection queue is a dedicated queue for embedding entries and facts, capped at the embedder\u0027s capacity.",
          "evidence": "Projection (it was live): put Embed on its own queue, capped at the embedder\u0027s capacity."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the Projection queue has a concurrency limit of 2, enforced by \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2).",
          "evidence": "done 2026-09-27: \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the Projection queue has no schedule-to-close, so it may wait behind bulk workflows.",
          "evidence": "done 2026-09-27: \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the context sweep\u0027s batch size is 2,000.",
          "evidence": "raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the scheduler updates the existing schedule to the current definition when a sweep changes.",
          "evidence": "raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the reconcile and orphan sweeps use the maintenance queue.",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the reconciliation sweep uses the maintenance queue.",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the orphan sweep uses the maintenance queue.",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "In Continuum, the ingestion workflow embeds a source\u0027s sections in batches, not one workflow per section.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, \u0060AwaitChatReply\u0060\u0027s poll is replaced by a signal.",
          "evidence": "Messaging: replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the signal is \u0060ChatReplyReady\u0060.",
          "evidence": "Messaging: replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the chat reply is recorded in one short activity behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "evidence": "Messaging: replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the conversation workflow waits on durable timers with a 10-second typing activity between ticks.",
          "evidence": "Messaging: replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, no slot is held while a model writes.",
          "evidence": "Messaging: ... No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the chat turn stays in the chat workflow.",
          "evidence": "Messaging: ... No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the chat turn only had to tell its waiter.",
          "evidence": "Messaging: ... No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the model-chat queue is a dedicated queue for chat-model calls.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the model-chat queue is capped at 4 slots, matching \u0060chat-perf\u0060\u0027s 4.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the model-chat queue runs \u0060ExecuteInference\u0060 and \u0060GenerateResponse\u0060.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, titles share the model-chat queue and are scheduled after replies.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, a title is scheduled after its reply, so it waits behind replies, never ahead.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, one worker serves the model-chat queue, composed by the Swarm Worker\u0027s host.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the model-chat queue has a concurrency limit of 4, registered as \u0060Continuum:Workers:ModelChatConcurrency\u0060.",
          "evidence": "Chat-model calls on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, \u0060continuum ops queues\u0060 reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "Visibility~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, \u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "Visibility~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now.",
          "evidence": "Visibility~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the SDK\u0027s metrics go through OpenTelemetry to the same place as the rest.",
          "evidence": "Visibility~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the function \u0060continuum lease take|release|list\u0060 manages GPU leases.",
          "evidence": "A GPU lease~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the GPU lease function is a load, unload or restart refuses while another owner holds gpu.",
          "evidence": "A GPU lease~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the session preflight reports the session busy when a GPU lease is busy.",
          "evidence": "A GPU lease~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, the GPU lease function runs over MCP.",
          "evidence": "A GPU lease~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c972-f9b2-7984-bd2f-2b517f07d2d1",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Spawning multiple workers with role arguments makes infrastructure visibility poor, as it looks like one app externally.",
          "evidence": "Tristan: \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The three roles built on 2026-09-27 and proved live are model, ingest and sessions.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The three roles after the restart are continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Each queue showed exactly one poller after the restart.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The model-chat workflow is coarser than the five below because its activities need model role registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.",
          "evidence": "One binary, many roles. The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Swarm Worker has five resources: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.",
          "evidence": "One binary, many roles. The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the dashboard, health tree and traces show each workload apart, its restarts and its load, but they all read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app. It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the workloads read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app. It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A role moves to another machine by starting it there.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app. It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The process gives each workload its own failure, memory and scaling.",
          "evidence": "The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c972-f9b2-760e-aa50-8ec26d5716e1",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Task queue priority is a priority key on an activity that makes a record or title jump ahead in one queue.",
          "evidence": "Task queue priority (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Task queue priority is available in newer Temporal servers and SDKs.",
          "evidence": "is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Whether the dev server supports Task queue priority is unchecked, so separate queues work today either way.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Whether \u0060Temporalio\u0060 supports Task queue priority is unchecked, so separate queues work today either way.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today separate queues work either way, because support is unchecked.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    }
  ]
}
```
