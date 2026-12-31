# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/TASK_QUEUES.md

- **Run** `extract-prose-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted` at 2026-12-31 01:51:42Z
- **Extractor** `nvidia-nemotron-3.5-bolt-74b-a9b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

93 facts from 7 sections, 27 rejected.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

1. **[Status]** TASK_QUEUES.md was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Status]** The user asked for analysis of task queues getting blocked by slow activities and stated that not everything needs to be a single worker.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Status]** The current status is an analysis of task queues from the code and one live run.
   > **Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals.
4. **[Status]** In task queues, extraction and projection are fixed, and the rest are proposals.
   > **Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

1. **[Behaviour]** In Continuum, a worker runs up to 100 activities at once, which is the SDK's default.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Design]** In Continuum, a worker runs up to 100 activities at once but a model has a few slots.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Behaviour]** In Continuum, excess activities queue inside LM Studio when the runtime is oversubscribed.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
4. **[Behaviour]** In Continuum, when excess activities queue inside LM Studio, a burst times out and retries into the same queue.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Rule]** In Continuum, waiting belongs at Temporal.
   > Waiting belongs at Temporal, where no StartToClose runs.
6. **[Behaviour]** In Temporal, no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Design]** In Continuum, a task queue serves in order.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
8. **[Rule]** In Continuum, because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
9. **[Status]** Today 760 fact records were queued behind 760 extractions.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
10. **[Status]** Today no fact landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
11. **[Behaviour]** In Continuum, a slow activity holds one of the worker's slots for its whole run.
   > A slow activity holds one of the worker's slots for its whole run.
12. **[Rule]** In Continuum, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
   > Enough of them, and the fast activities on the same queue can't get one.
13. **[Behaviour]** In Continuum, blocking is found first in schedule-to-start latency per queue and the queue's backlog.
   > schedule-to-start latency per queue, and the queue's backlog.
14. **[Status]** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog yet.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
15. **[Behaviour]** The dogfood run was watched through Temporal's HTTP API by hand.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

1. **[Status]** Today workflow tasks are not the problem anywhere because they are short, and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.
2. **[Status]** Today the context extraction queue has a concurrency of 2, fixed; it was 100 against 1 slot before.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Behaviour]** In the context extraction queue the slow work is ExtractFacts, a Lightning call of 5 to 20 seconds and up to 5 minutes, and there is no fast work now.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
4. **[Status]** Today the context-record queue is fixed because records no longer queue behind extractions.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
5. **[Behaviour]** In the context-record queue there is no slow work and the fast work is RecordFacts with a concurrency of 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
6. **[Status]** Today the projection and projection-embed queues have a concurrency of 2 for embedding, fixed today, and 100 for the rest.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
7. **[Behaviour]** In the projection and projection-embed queues the slow work is Embed for entries and facts, the embedder compute-bound, and the orphan sweep of up to 10 minutes, and the fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
8. **[Status]** 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, and 761 have failed.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
9. **[Behaviour]** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
10. **[Rule]** Repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
11. **[Behaviour]** The slow work of the projection and projection-embed queues is Embed for entries and facts, the embedder compute-bound, and the orphan sweep of up to 10 minutes, and the fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
12. **[Status]** Today the projection and projection-embed queues are fixed and found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests; the sweeps wait behind the bulk and repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
13. **[Rule]** The inference queue has a risk of 1 because chat-perf has 4 slots and a burst beyond 4 queues in LM Studio queues in line.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
14. **[Behaviour]** In the inference queue the slow work is ExecuteInference, the chat model streamed for up to 5 minutes, and there is no fast work because the rest are local activities.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
15. **[Rule]** The chat queue has risks 1 and 2 because the same 4 slots are used and a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
16. **[Behaviour]** In the chat queue the slow work is GenerateResponse and the title, both model calls, and the fast work is purge activities.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
17. **[Rule]** The agent queue has a risk of 1 for the model because tool calls are mixed.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
18. **[Behaviour]** In the agent queue the slow work is CallLlm and tools that ingest documents, and the fast work is other tools.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
19. **[Status]** Today the sessions queue has low risk, but the preflight can load models while a benchmark holds the card, the GPU lease below.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
20. **[Behaviour]** In the sessions queue the slow work is RunTurn, a Claude Code CLI turn for up to 20 minutes, and the fast work is Preflight.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
21. **[Status]** The recall queue was built on 2026-09-27 with a capacity of 4, sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
22. **[Behaviour]** In the recall queue the slow work is RecallCommand, the bot's /recall, one embedding call then the stores, and there is no fast work.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
23. **[Status]** The evaluation queue was built on 2026-09-28 with a concurrency of 2, sized to the embedder.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
24. **[Behaviour]** In the evaluation queue each trial's answer runs on model-chat, one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
25. **[Design]** The embedder's cap is shared and not set once because projection-embed with a concurrency of 2 in the ingest role, recall with a concurrency of 4, and evaluation with a concurrency of 2 can reach it together, beside every chat turn's recall, which has no cap of its own.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
26. **[Rule]** The fix is one embedding queue or an embedder lease, not a cap per queue, and it is measured nowhere.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
27. **[Design]** The retention sweep sits on the evaluation queue rather than on maintenance because the maintenance worker is built inside Continuum.Workflows.Projection.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
28. **[Behaviour]** In the evaluation queue the slow work is an experiment's retrieval per trial, one query embedding then the stores, and the trace retention sweep, one DELETE batch per activity, and the fast work is the experiment workflow itself.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
29. **[Status]** The ingest queue was built on 2026-09-27 with a capacity of 4 and has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
30. **[Behaviour]** In the ingest queue the slow work is IngestCommand, the bot's /ingest, a download and a split, and the fast work is RememberCommand, a few Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
31. **[Rule]** The messaging queue has a risk of 3 because every chat turn on a channel holds a slot for its whole reply; a hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
32. **[Behaviour]** In the messaging queue the slow work is AwaitChatReply, which polls Postgres every 500 ms for up to 15 minutes, and the fast work is deliveries, catch-up, and SendSessionReply.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

1. **[Behaviour]** In Continuum Engine's task queues, a bounded resource sets its worker's concurrency.
   > A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.
2. **[Rule]** In Continuum Engine's task queues, fast work never shares a queue with slow work.
   > A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.
3. **[Rule]** In Continuum Engine's task queues, for an activity that calls a model, a queue's `MaxConcurrentActivities` is that model's slots.
   > - Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Design]** In Continuum Engine's task queues, the runtime table knows `chat-perf` as 4 slots and extraction as 1 slot, plus one to keep the next request ready.
   > - Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
5. **[Behaviour]** In Continuum Engine's task queues, writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
   > - Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
6. **[Rule]** In Continuum Engine's task queues, anything that waits for something else waits by signal, never by holding a slot.
   > - Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

1. **[Design]** The turn stays in the chat workflow rather than a child.
   > the turn stays in the chat workflow rather than a child: it only had to tell its waiter.
2. **[Behaviour]** The turn only had to tell its waiter.
   > the turn stays in the chat workflow rather than a child: it only had to tell its waiter.
3. **[Behaviour]** On 2026-09-27, `Embed` was put on its own queue, `projection-embed`, capped at the embedder's capacity, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Rule]** The `Embed` queue has no schedule-to-close because it may wait behind a bulk.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
5. **[Intent]** Long-term, step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
6. **[Behaviour]** On 2026-09-27, proven live, `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
7. **[Behaviour]** The Visibility change replaced the hand-run polls.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
8. **[Design]** The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
9. **[Behaviour]** On 2026-09-27, proven live, `continuum lease take|release|list` (`lease_*` over MCP) was added for the GPU lease, and a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

**Rejected**
- _[Behaviour]_ In projection work, the Embed activity is placed on its own queue, capped at the embedder's capacity, for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — evidence does not appear in the section
  - evidence: "**Projection** (it was live): put `Embed` on its own queue, capped at the embedder's capacity, for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk."
- _[Rule]_ There is no schedule-to-close on the Embed queue in projection work since it may wait behind a bulk. — evidence does not appear in the section
  - evidence: "**Projection** (it was live): put `Embed` on its own queue, capped at the embedder's capacity, for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk."
- _[Behaviour]_ The context sweep's batch is 2,000. — evidence does not appear in the section
  - evidence: "raise the context sweep's batch to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it, and the live schedule carries 2,000."
- _[Behaviour]_ The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — evidence does not appear in the section
  - evidence: "raise the context sweep's batch to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it, and the live schedule carries 2,000."
- _[Status]_ The live schedule carries 2,000. — evidence does not appear in the section
  - evidence: "raise the context sweep's batch to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it, and the live schedule carries 2,000."
- _[Behaviour]_ The reconcile and orphan sweeps run on a maintenance queue, with both schedules starting their sweeps there. — evidence does not appear in the section
  - evidence: "move the reconcile and orphan sweeps to a maintenance queue, both schedules start their sweeps there, and the sweeps start their repairs on projection by name."
- _[Behaviour]_ The sweeps started by the reconcile and orphan sweeps start their repairs on projection by name. — evidence does not appear in the section
  - evidence: "move the reconcile and orphan sweeps to a maintenance queue, both schedules start their sweeps there, and the sweeps start their repairs on projection by name."
- _[Intent]_ Step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each. — evidence does not appear in the section
  - evidence: "long term, step 1's ingestion workflow embeds a source's sections in batches, not one workflow each."
- _[Behaviour]_ The chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). — evidence does not appear in the section
  - evidence: "replace AwaitChatReply's poll with a signal, built 2026-09-27, not yet run live: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal")."
- _[Status]_ The messaging change is built 2026-09-27 and is not yet run live. — evidence does not appear in the section
  - evidence: "replace AwaitChatReply's poll with a signal, built 2026-09-27, not yet run live: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal")."
- _[Rule]_ The chat turn holds no slot while a model writes. — evidence does not appear in the section
  - evidence: "replace AwaitChatReply's poll with a signal, built 2026-09-27, not yet run live: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal")."
- _[Behaviour]_ Chat-model calls run on a model-chat queue capped at chat-perf's 4 slots. — evidence does not appear in the section
  - evidence: "Chat-model calls on a model-chat queue capped at chat-perf's 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Behaviour]_ ExecuteInference, GenerateResponse, the title and CallLlm run on model-chat. — evidence does not appear in the section
  - evidence: "Chat-model calls on a model-chat queue capped at chat-perf's 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Design]_ The model-chat queue is defined by ModelQueues, Continuum:Workers:ModelChatConcurrency, and 4 slots, behind Workflow.Patched. — evidence does not appear in the section
  - evidence: "Chat-model calls on a model-chat queue capped at chat-perf's 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Design]_ One worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — evidence does not appear in the section
  - evidence: "Chat-model calls on a model-chat queue capped at chat-perf's 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Behaviour]_ A title is scheduled after its reply, so it waits behind replies, never ahead. — evidence does not appear in the section
  - evidence: "Chat-model calls on a model-chat queue capped at chat-perf's 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Status]_ The chat-model queue change was done 2026-09-27 and proven live at 12:00. — evidence does not appear in the section
  - evidence: "Chat-model calls on a model-chat queue capped at chat-perf's 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Status]_ The Visibility change was done 2026-09-27 and proven live. — evidence does not appear in the section
  - evidence: "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK's metrics go through OpenTelemetry to the same place as the rest."
- _[Behaviour]_ continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue. — evidence does not appear in the section
  - evidence: "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK's metrics go through OpenTelemetry to the same place as the rest."
- _[Rule]_ continuum ops queues exits 1 when work waits with nobody polling. — evidence does not appear in the section
  - evidence: "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK's metrics go through OpenTelemetry to the same place as the rest."
- _[Behaviour]_ continuum ops sweep runs the reconcile sweeps now. — evidence does not appear in the section
  - evidence: "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK's metrics go through OpenTelemetry to the same place as the rest."
- _[Behaviour]_ The Visibility change replaced the hand-run polls. — evidence does not appear in the section
  - evidence: "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK's metrics go through OpenTelemetry to the same place as the rest."
- _[Design]_ The SDK's metrics go through OpenTelemetry to the same place as the rest. — evidence does not appear in the section
  - evidence: "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status's queues scope read each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK's metrics go through OpenTelemetry to the same place as the rest."
- _[Status]_ The GPU lease change was done 2026-09-27 and proven live. — evidence does not appear in the section
  - evidence: "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
- _[Behaviour]_ The GPU lease change adds continuum lease take, release and list commands over MCP. — evidence does not appear in the section
  - evidence: "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
- _[Rule]_ A load, unload or restart refuses while another owner holds gpu. — evidence does not appear in the section
  - evidence: "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
- _[Rule]_ The session preflight reports it busy when another owner holds gpu. — evidence does not appear in the section
  - evidence: "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

1. **[Rule]** Multiple workers with role arguments look like one app externally, whereas starting one worker per role shows each workload apart in the dashboard, the health tree and the traces.
   > > **Tristan:** "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** On 2026-09-27, the model, ingest and sessions roles were built and proven live as the continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker workers.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
3. **[Status]** After the restart, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
4. **[Rule]** `Model-chat`'s activities need the model role's registrations in the same process.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
5. **[Rule]** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Design]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`).
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
7. **[Design]** Each instance the AppHost starts of the Swarm Worker has its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Behaviour]** The dashboard, the health tree and the traces show each workload apart, its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
9. **[Status]** Today the dashboard, the health tree and the traces all read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
10. **[Behaviour]** Starting one worker per role costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
11. **[Behaviour]** A role moves to another machine by starting it there.
   > It costs no new project, and a role moves to another machine by starting it there.
12. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
13. **[Design]** Processes give each workload its own failure, memory and scaling.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
14. **[Design]** There is one model worker per model host.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots. Adding a GPU is adding a worker.
15. **[Behaviour]** Model workers run only the model-calling queues.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots. Adding a GPU is adding a worker.
16. **[Rule]** Each model worker is capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots. Adding a GPU is adding a worker.
17. **[Decision]** Adding a GPU is adding a worker.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots. Adding a GPU is adding a worker.
18. **[Behaviour]** The store worker handles records, projections' writes, purges and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps. CPU and I/O bound, uncapped.
19. **[Design]** The store worker is CPU and I/O bound and uncapped.
   > - **The store worker:** records, projections' writes, purges, sweeps. CPU and I/O bound, uncapped.
20. **[Behaviour]** The Events Worker handles signals and deliveries, with no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
21. **[Behaviour]** Sessions handle Claude Code turns, which run for minutes and spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
22. **[Behaviour]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
23. **[Rule]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

1. **[Behaviour]** Task queue priority assigns a priority key to an activity, so a record or a title jumps ahead in one queue.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Status]** Task queue priority is in newer Temporal servers and SDKs.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
3. **[Status]** It is unchecked whether the dev server and `Temporalio` here support task queue priority.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
4. **[Status]** Separate queues work today either way, with or without task queue priority.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted",
  "startedAt": "2026-12-31T01:51:42.3768002Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/TASK_QUEUES.md",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-bolt-74b-a9b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9cb-bd2c-78ae-b773-16cf408a8049",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "TASK_QUEUES.md was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The user asked for analysis of task queues getting blocked by slow activities and stated that not everything needs to be a single worker.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The current status is an analysis of task queues from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In task queues, extraction and projection are fixed, and the rest are proposals.",
          "evidence": "**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cb-bd2c-75c1-9086-3a643ffc1c0e",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum, a worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, a worker runs up to 100 activities at once but a model has a few slots.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum, excess activities queue inside LM Studio when the runtime is oversubscribed.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum, when excess activities queue inside LM Studio, a burst times out and retries into the same queue.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum, waiting belongs at Temporal.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Temporal, no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum, a task queue serves in order.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum, because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today 760 fact records were queued behind 760 extractions.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today no fact landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum, a slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum, when enough slow activities hold worker slots, the fast activities on the same queue can\u0027t get one.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum, blocking is found first in schedule-to-start latency per queue and the queue\u0027s backlog.",
          "evidence": "schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today nothing in Continuum reports schedule-to-start latency per queue or the queue\u0027s backlog yet.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The dogfood run was watched through Temporal\u0027s HTTP API by hand.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cb-bd2c-7f01-be00-1f38682d7609",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today workflow tasks are not the problem anywhere because they are short, and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the context extraction queue has a concurrency of 2, fixed; it was 100 against 1 slot before.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the context extraction queue the slow work is ExtractFacts, a Lightning call of 5 to 20 seconds and up to 5 minutes, and there is no fast work now.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the context-record queue is fixed because records no longer queue behind extractions.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the context-record queue there is no slow work and the fast work is RecordFacts with a concurrency of 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the projection and projection-embed queues have a concurrency of 2 for embedding, fixed today, and 100 for the rest.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the projection and projection-embed queues the slow work is Embed for entries and facts, the embedder compute-bound, and the orphan sweep of up to 10 minutes, and the fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, and 761 have failed.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow work of the projection and projection-embed queues is Embed for entries and facts, the embedder compute-bound, and the orphan sweep of up to 10 minutes, and the fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the projection and projection-embed queues are fixed and found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests; the sweeps wait behind the bulk and repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The inference queue has a risk of 1 because chat-perf has 4 slots and a burst beyond 4 queues in LM Studio queues in line.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the inference queue the slow work is ExecuteInference, the chat model streamed for up to 5 minutes, and there is no fast work because the rest are local activities.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The chat queue has risks 1 and 2 because the same 4 slots are used and a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the chat queue the slow work is GenerateResponse and the title, both model calls, and the fast work is purge activities.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The agent queue has a risk of 1 for the model because tool calls are mixed.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the agent queue the slow work is CallLlm and tools that ingest documents, and the fast work is other tools.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the sessions queue has low risk, but the preflight can load models while a benchmark holds the card, the GPU lease below.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the sessions queue the slow work is RunTurn, a Claude Code CLI turn for up to 20 minutes, and the fast work is Preflight.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The recall queue was built on 2026-09-27 with a capacity of 4, sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the recall queue the slow work is RecallCommand, the bot\u0027s /recall, one embedding call then the stores, and there is no fast work.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The evaluation queue was built on 2026-09-28 with a concurrency of 2, sized to the embedder.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the evaluation queue each trial\u0027s answer runs on model-chat, one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The embedder\u0027s cap is shared and not set once because projection-embed with a concurrency of 2 in the ingest role, recall with a concurrency of 4, and evaluation with a concurrency of 2 can reach it together, beside every chat turn\u0027s recall, which has no cap of its own.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The fix is one embedding queue or an embedder lease, not a cap per queue, and it is measured nowhere.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The retention sweep sits on the evaluation queue rather than on maintenance because the maintenance worker is built inside Continuum.Workflows.Projection.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the evaluation queue the slow work is an experiment\u0027s retrieval per trial, one query embedding then the stores, and the trace retention sweep, one DELETE batch per activity, and the fast work is the experiment workflow itself.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The ingest queue was built on 2026-09-27 with a capacity of 4 and has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the ingest queue the slow work is IngestCommand, the bot\u0027s /ingest, a download and a split, and the fast work is RememberCommand, a few Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The messaging queue has a risk of 3 because every chat turn on a channel holds a slot for its whole reply; a hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the messaging queue the slow work is AwaitChatReply, which polls Postgres every 500 ms for up to 15 minutes, and the fast work is deliveries, catch-up, and SendSessionReply.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cb-bd2c-7997-8637-c8410ab12dc9",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine\u0027s task queues, a bounded resource sets its worker\u0027s concurrency.",
          "evidence": "A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum Engine\u0027s task queues, fast work never shares a queue with slow work.",
          "evidence": "A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum Engine\u0027s task queues, for an activity that calls a model, a queue\u0027s \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots.",
          "evidence": "- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum Engine\u0027s task queues, the runtime table knows \u0060chat-perf\u0060 as 4 slots and extraction as 1 slot, plus one to keep the next request ready.",
          "evidence": "- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine\u0027s task queues, writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.",
          "evidence": "- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum Engine\u0027s task queues, anything that waits for something else waits by signal, never by holding a slot.",
          "evidence": "- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cb-bd2c-79b2-ba7d-fa51311ed781",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The turn stays in the chat workflow rather than a child.",
          "evidence": "the turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The turn only had to tell its waiter.",
          "evidence": "the turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "On 2026-09-27, \u0060Embed\u0060 was put on its own queue, \u0060projection-embed\u0060, capped at the embedder\u0027s capacity, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The \u0060Embed\u0060 queue has no schedule-to-close because it may wait behind a bulk.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Long-term, step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "On 2026-09-27, proven live, \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Visibility change replaced the hand-run polls.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "On 2026-09-27, proven live, \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP) was added for the GPU lease, and a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "In projection work, the Embed activity is placed on its own queue, capped at the embedder\u0027s capacity, for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Projection** (it was live): put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity, for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk."
        },
        {
          "kind": "Rule",
          "statement": "There is no schedule-to-close on the Embed queue in projection work since it may wait behind a bulk.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Projection** (it was live): put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity, for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk."
        },
        {
          "kind": "Behaviour",
          "statement": "The context sweep\u0027s batch is 2,000.",
          "reason": "evidence does not appear in the section",
          "evidence": "raise the context sweep\u0027s batch to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it, and the live schedule carries 2,000."
        },
        {
          "kind": "Behaviour",
          "statement": "The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "reason": "evidence does not appear in the section",
          "evidence": "raise the context sweep\u0027s batch to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it, and the live schedule carries 2,000."
        },
        {
          "kind": "Status",
          "statement": "The live schedule carries 2,000.",
          "reason": "evidence does not appear in the section",
          "evidence": "raise the context sweep\u0027s batch to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it, and the live schedule carries 2,000."
        },
        {
          "kind": "Behaviour",
          "statement": "The reconcile and orphan sweeps run on a maintenance queue, with both schedules starting their sweeps there.",
          "reason": "evidence does not appear in the section",
          "evidence": "move the reconcile and orphan sweeps to a maintenance queue, both schedules start their sweeps there, and the sweeps start their repairs on projection by name."
        },
        {
          "kind": "Behaviour",
          "statement": "The sweeps started by the reconcile and orphan sweeps start their repairs on projection by name.",
          "reason": "evidence does not appear in the section",
          "evidence": "move the reconcile and orphan sweeps to a maintenance queue, both schedules start their sweeps there, and the sweeps start their repairs on projection by name."
        },
        {
          "kind": "Intent",
          "statement": "Step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches, not one workflow each.",
          "reason": "evidence does not appear in the section",
          "evidence": "long term, step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "kind": "Behaviour",
          "statement": "The chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022).",
          "reason": "evidence does not appear in the section",
          "evidence": "replace AwaitChatReply\u0027s poll with a signal, built 2026-09-27, not yet run live: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022)."
        },
        {
          "kind": "Status",
          "statement": "The messaging change is built 2026-09-27 and is not yet run live.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace AwaitChatReply\u0027s poll with a signal, built 2026-09-27, not yet run live: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022)."
        },
        {
          "kind": "Rule",
          "statement": "The chat turn holds no slot while a model writes.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace AwaitChatReply\u0027s poll with a signal, built 2026-09-27, not yet run live: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022)."
        },
        {
          "kind": "Behaviour",
          "statement": "Chat-model calls run on a model-chat queue capped at chat-perf\u0027s 4 slots.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls on a model-chat queue capped at chat-perf\u0027s 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Behaviour",
          "statement": "ExecuteInference, GenerateResponse, the title and CallLlm run on model-chat.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls on a model-chat queue capped at chat-perf\u0027s 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Design",
          "statement": "The model-chat queue is defined by ModelQueues, Continuum:Workers:ModelChatConcurrency, and 4 slots, behind Workflow.Patched.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls on a model-chat queue capped at chat-perf\u0027s 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Design",
          "statement": "One worker serves the model-chat queue, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls on a model-chat queue capped at chat-perf\u0027s 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Behaviour",
          "statement": "A title is scheduled after its reply, so it waits behind replies, never ahead.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls on a model-chat queue capped at chat-perf\u0027s 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Status",
          "statement": "The chat-model queue change was done 2026-09-27 and proven live at 12:00.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls on a model-chat queue capped at chat-perf\u0027s 4 slots, done 2026-09-27, proven live at 12:00: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched: One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Status",
          "statement": "The Visibility change was done 2026-09-27 and proven live.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest."
        },
        {
          "kind": "Behaviour",
          "statement": "continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest."
        },
        {
          "kind": "Rule",
          "statement": "continuum ops queues exits 1 when work waits with nobody polling.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest."
        },
        {
          "kind": "Behaviour",
          "statement": "continuum ops sweep runs the reconcile sweeps now.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest."
        },
        {
          "kind": "Behaviour",
          "statement": "The Visibility change replaced the hand-run polls.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest."
        },
        {
          "kind": "Design",
          "statement": "The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility: done 2026-09-27, proven live: continuum ops queues and MCP ops_status\u0027s queues scope read each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep runs the reconcile sweeps now; they replaced the hand-run polls. The SDK\u0027s metrics go through OpenTelemetry to the same place as the rest."
        },
        {
          "kind": "Status",
          "statement": "The GPU lease change was done 2026-09-27 and proven live.",
          "reason": "evidence does not appear in the section",
          "evidence": "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
        },
        {
          "kind": "Behaviour",
          "statement": "The GPU lease change adds continuum lease take, release and list commands over MCP.",
          "reason": "evidence does not appear in the section",
          "evidence": "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
        },
        {
          "kind": "Rule",
          "statement": "A load, unload or restart refuses while another owner holds gpu.",
          "reason": "evidence does not appear in the section",
          "evidence": "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
        },
        {
          "kind": "Rule",
          "statement": "The session preflight reports it busy when another owner holds gpu.",
          "reason": "evidence does not appear in the section",
          "evidence": "A GPU lease: done 2026-09-27, proven live: continuum lease take|release|list over MCP; a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
        }
      ]
    },
    {
      "entryId": "01a2c9cb-bd2d-794c-98be-22a06c396f35",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Multiple workers with role arguments look like one app externally, whereas starting one worker per role shows each workload apart in the dashboard, the health tree and the traces.",
          "evidence": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "On 2026-09-27, the model, ingest and sessions roles were built and proven live as the continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker workers.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "After the restart, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "\u0060Model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060).",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each instance the AppHost starts of the Swarm Worker has its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree and the traces show each workload apart, its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces all read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Starting one worker per role costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A role moves to another machine by starting it there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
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
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "There is one model worker per model host.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Model workers run only the model-calling queues.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Each model worker is capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "Adding a GPU is adding a worker.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The store worker handles records, projections\u0027 writes, purges and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound and uncapped.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Events Worker handles signals and deliveries, with no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Sessions handle Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cb-bd2d-7318-bc9d-0730f4b11a08",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Task queue priority assigns a priority key to an activity, so a record or a title jumps ahead in one queue.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Task queue priority is in newer Temporal servers and SDKs.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "It is unchecked whether the dev server and \u0060Temporalio\u0060 here support task queue priority.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Separate queues work today either way, with or without task queue priority.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    }
  ]
}
```
