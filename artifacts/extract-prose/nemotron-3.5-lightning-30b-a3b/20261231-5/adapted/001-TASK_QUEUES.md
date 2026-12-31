# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/TASK_QUEUES.md

- **Run** `extract-prose-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted` at 2026-12-31 06:33:17Z
- **Extractor** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

54 facts from 7 sections, 29 rejected.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

1. **[Status]** This document was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Status]** The user requested analysis of rooms for improvement on task queues getting blocked by slow activities, noting this is a common recurrence, and stated that not everything needs to be a single worker.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Status]** The status is based on an analysis from the code and one live run.
   > Status: an analysis from the code and one live run.

**Rejected**
- _[Status]_ This section requests extraction of the facts. — evidence does not appear in the section
  - evidence: "Extract the facts."

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

1. **[Behaviour]** In the task queue system, when a worker runs up to 100 activities at once but a model has only a few slots, the excess queues inside LM Studio where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
   > 1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots. The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.
2. **[Behaviour]** In the task queue system, a task queue serves in FIFO order, so a fast task scheduled after a burst of slow ones waits for all of them to complete, and today found 760 fact records queued behind 760 extractions with no fact landing for 13 minutes.
   > 2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
3. **[Behaviour]** In the task queue system, a slow activity holds one of the worker's slots for its whole run, and enough of them prevent fast activities on the same queue from getting a slot.
   > 3. **Slot starvation.** A slow activity holds one of the worker's slots for its whole run. Enough of them, and the fast activities on the same queue can't get one.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

1. **[Status]** In the context extraction queue, the concurrency is fixed at 2 today.
   > `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed
2. **[Status]** In the context extraction queue, the concurrency was 100 against 1 slot before it was fixed today.
   > `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed
3. **[Status]** In the context-record queue, the concurrency is 100 today.
   > `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions)
4. **[Status]** In the projection queue, the concurrency for embedding is fixed at 2 today.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
5. **[Status]** In the projection queue, the concurrency for non-embedding tasks is 100 today.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
6. **[Status]** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded; 761 have failed, and when the embedder loads, retries and sweeps arrive uncapped against it.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
7. **[Status]** In the projection queue, the context sweep takes 100 per 15 minutes, so about 2 hours for the backlog.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
8. **[Status]** In the inference queue, the concurrency is 100 today.
   > `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio
9. **[Status]** In the inference queue, chat-perf has 4 slots today.
   > `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio
10. **[Status]** In the chat queue, the concurrency is 100 today.
   > `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply
11. **[Status]** In the chat queue, the same 4 slots are shared between chat replies and title generation, so a title waits in the same line as a person's reply.
   > `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply
12. **[Status]** In the agent queue, the concurrency for the model is 1 today.
   > `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed
13. **[Status]** In the sessions queue, the concurrency is 100 today.
   > `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)
14. **[Status]** In the recall queue, the concurrency is 4 today, sized to the embedder.
   > `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27)
15. **[Status]** In the evaluation queue, the concurrency is 2 today, sized to the embedder.
   > `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`
16. **[Design]** In the task queue system, the embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own.
   > `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`
17. **[Design]** In the task queue system, the retention sweep sits on the evaluation queue rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection.
   > `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`
18. **[Status]** In the ingest queue, the concurrency is 4 today, built with the capacity set on 2026-09-27.
   > `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it
19. **[Status]** In the messaging queue, the concurrency is 100 today.
   > `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them
20. **[Rule]** In the messaging queue, every chat turn on a channel holds a slot for its whole reply; a hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them.
   > `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

1. **[Design]** A bounded resource sets its worker's concurrency.
   > A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.
2. **[Rule]** Fast work never shares a queue with slow work.
   > A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.
3. **[Design]** In the task queue system, every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots, as known from the runtime table.
   > Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots (the runtime table knows them: chat-perf 4, extraction 1, plus one to keep the next request ready).
4. **[Design]** The runtime table assigns chat-perf 4 slots and extraction 1 slot for its model queues.
   > Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots (the runtime table knows them: chat-perf 4, extraction 1, plus one to keep the next request ready).
5. **[Design]** One slot is kept ready on model queues to keep the next request ready.
   > Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots (the runtime table knows them: chat-perf 4, extraction 1, plus one to keep the next request ready).
6. **[Design]** Writes, notifications, deliveries and sweeps each get their own queue, uncapped or capped by their store.
   > Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
7. **[Rule]** In the task queue system, anything that waits for something else, such as a chat reply or a person, waits by signal and never holds a slot.
   > Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

1. **[Design]** In TASK_QUEUES.md, continuum ops queues (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now, replacing the hand-run polls.
   > Continuum ops queues (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls.

**Rejected**
- _[Design]_ In TASK_QUEUES.md, projection entries and facts use `projection-embed`, capped at the embedder's capacity of 2 concurrent embeddings, behind `Workflow.Patched`, with no schedule-to-close. — evidence does not appear in the section
  - evidence: "Projection entries and facts are on `projection-embed`, capped at the embedder's capacity 2, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk."
- _[Design]_ In TASK_QUEUES.md, the context sweep's batch size is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — evidence does not appear in the section
  - evidence: "The context sweep's batch is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it."
- _[Design]_ In TASK_QUEUES.md, both reconcile and orphan sweeps start their sweeps on the `maintenance` queue, and the sweeps start their repairs on `projection` by name. — evidence does not appear in the section
  - evidence: "Both reconcile and orphan sweeps start their sweeps on the `maintenance` queue, and the sweeps start their repairs on `projection` by name."
- _[Design]_ In TASK_QUEUES.md, AwaitChatReply now waits for a reply by receiving a `ChatReplyReady` signal to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. — evidence does not appear in the section
  - evidence: "AwaitChatReply's poll is replaced by a signal that sends `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ In TASK_QUEUES.md, chat-model calls use `model-chat`, capped at 4 slots (`Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`, with one worker serving it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead. — evidence does not appear in the section
  - evidence: "Chat-model calls are on `model-chat`, capped at 4 slots (`Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`, with one worker serving it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
- _[Rule]_ In TASK_QUEUES.md, GPU lease take|release|list (`lease_*` over MCP) refuses a load, unload or restart while another owner holds `gpu`, and the session preflight reports it busy. — evidence does not appear in the section
  - evidence: "GPU lease take|release|list (`lease_*` over MCP) refuses a load, unload or restart while another owner holds `gpu`, and the session preflight reports it busy."
- _[Design]_ Projection was moved to its own queue, capped at the embedder's capacity, with a max concurrency of 2, for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — evidence does not appear in the section
  - evidence: "Projection was moved to its own queue capped at the embedder's capacity."
- _[Design]_ The Projection queue has a max concurrency of 2 for entries and facts. — evidence does not appear in the section
  - evidence: "Projection was moved to its own queue capped at the embedder's capacity."
- _[Design]_ The Projection queue has no schedule-to-close on it, since it may wait behind a bulk. — evidence does not appear in the section
  - evidence: "Projection was moved to its own queue capped at the embedder's capacity."
- _[Design]_ The context sweep's batch size is 2,000. — evidence does not appear in the section
  - evidence: "The context sweep's batch was raised to 2,000."
- _[Design]_ The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — evidence does not appear in the section
  - evidence: "The context sweep's batch was raised to 2,000."
- _[Design]_ The reconcile and orphan sweeps were moved to a maintenance queue. — evidence does not appear in the section
  - evidence: "Reconcile and orphan sweeps were moved to a maintenance queue."
- _[Design]_ The sweeps start their repairs on projection by name. — evidence does not appear in the section
  - evidence: "Reconcile and orphan sweeps were moved to a maintenance queue."
- _[Design]_ AwaitChatReply's poll was replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — evidence does not appear in the section
  - evidence: "AwaitChatReply's poll was replaced with a signal."
- _[Design]_ The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). — evidence does not appear in the section
  - evidence: "AwaitChatReply's poll was replaced with a signal."
- _[Design]_ No slot is held while a model writes. — evidence does not appear in the section
  - evidence: "AwaitChatReply's poll was replaced with a signal."
- _[Design]_ Chat-model calls are on a model-chat queue capped at 4 slots. — evidence does not appear in the section
  - evidence: "Chat-model calls are on a model-chat queue capped at 4 slots."
- _[Design]_ ExecuteInference, GenerateResponse, the title and CallLlm run on model-chat. — evidence does not appear in the section
  - evidence: "Chat-model calls are on a model-chat queue capped at 4 slots."
- _[Design]_ One worker serves the model-chat queue. — evidence does not appear in the section
  - evidence: "Chat-model calls are on a model-chat queue capped at 4 slots."
- _[Design]_ The model-chat worker is composed by the Swarm Worker's host. — evidence does not appear in the section
  - evidence: "Chat-model calls are on a model-chat queue capped at 4 slots."
- _[Rule]_ A queue's activities must all be registered on the worker that polls it. — evidence does not appear in the section
  - evidence: "Chat-model calls are on a model-chat queue capped at 4 slots."
- _[Design]_ A title is scheduled after its reply, so it waits behind replies, never ahead. — evidence does not appear in the section
  - evidence: "Chat-model calls are on a model-chat queue capped at 4 slots."
- _[Design]_ continuum ops queues reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling. — evidence does not appear in the section
  - evidence: "Visibility into task queues was improved via ops commands."
- _[Design]_ continuum ops sweep runs the reconcile sweeps now. They replaced the hand-run polls. — evidence does not appear in the section
  - evidence: "Visibility into task queues was improved via ops commands."
- _[Design]_ The SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — evidence does not appear in the section
  - evidence: "Visibility into task queues was improved via ops commands."
- _[Design]_ continuum lease take|release|list (lease_* over MCP) are available. — evidence does not appear in the section
  - evidence: "GPU lease commands were added via MCP."
- _[Rule]_ A load, unload or restart refuses while another owner holds gpu. — evidence does not appear in the section
  - evidence: "GPU lease commands were added via MCP."
- _[Status]_ the session preflight reports it busy — evidence does not appear in the section
  - evidence: "GPU lease commands were added via MCP."

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

1. **[Purpose]** Spinning up multiple workers with role arguments makes for poor visibility from an infrastructure standpoint because it all looks like one app externally.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** The multi-role worker setup was built on 2026-09-27 and proven live.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
3. **[Definition]** The multi-role worker setup has three roles: model, ingest and sessions.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
4. **[Status]** After the restart every queue showed exactly one poller.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller. Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
5. **[Design]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via Continuum__Worker__Roles, each its own resource.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
6. **[Design]** Each Swarm Worker instance has its own resource named continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store or continuum-worker-sessions.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
7. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
8. **[Design]** Queues already give each workload its own slots.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
9. **[Design]** Processes give a workload its own failure, memory and scaling.
   > The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:
10. **[Design]** There is one model worker per model host, running only the model-calling queues, each capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots. Adding a GPU is adding a worker.
11. **[Design]** Adding a GPU is adding a worker.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots. Adding a GPU is adding a worker.
12. **[Behaviour]** The store worker records, projections' writes, purges and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps. CPU and I/O bound, uncapped.
13. **[Design]** The store worker is CPU and I/O bound, uncapped.
   > - **The store worker:** records, projections' writes, purges, sweeps. CPU and I/O bound, uncapped.
14. **[Behaviour]** The Events Worker handles signals and deliveries, with no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
15. **[Behaviour]** Sessions are Claude Code turns, which run for minutes and spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
16. **[Design]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
17. **[Purpose]** So the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

1. **[Definition]** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
   > - **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Status]** Whether the dev server and Temporalio support task queue priority is unchecked.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
3. **[Status]** Separate queues work today either way.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted",
  "startedAt": "2026-12-31T06:33:17.7513118Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/TASK_QUEUES.md",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cacd-8aba-7a04-8f9d-17605239e30e",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "This document was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The user requested analysis of rooms for improvement on task queues getting blocked by slow activities, noting this is a common recurrence, and stated that not everything needs to be a single worker.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The status is based on an analysis from the code and one live run.",
          "evidence": "Status: an analysis from the code and one live run."
        }
      ],
      "rejected": [
        {
          "kind": "Status",
          "statement": "This section requests extraction of the facts.",
          "reason": "evidence does not appear in the section",
          "evidence": "Extract the facts."
        }
      ]
    },
    {
      "entryId": "01a2cacd-8aba-74db-93b7-96ca07a87686",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the task queue system, when a worker runs up to 100 activities at once but a model has only a few slots, the excess queues inside LM Studio where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue.",
          "evidence": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the task queue system, a task queue serves in FIFO order, so a fast task scheduled after a burst of slow ones waits for all of them to complete, and today found 760 fact records queued behind 760 extractions with no fact landing for 13 minutes.",
          "evidence": "2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the task queue system, a slow activity holds one of the worker\u0027s slots for its whole run, and enough of them prevent fast activities on the same queue from getting a slot.",
          "evidence": "3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast activities on the same queue can\u0027t get one."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cacd-8abb-75fe-800b-cb2f5e275abf",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the context extraction queue, the concurrency is fixed at 2 today.",
          "evidence": "\u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the context extraction queue, the concurrency was 100 against 1 slot before it was fixed today.",
          "evidence": "\u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the context-record queue, the concurrency is 100 today.",
          "evidence": "\u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions)"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the projection queue, the concurrency for embedding is fixed at 2 today.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the projection queue, the concurrency for non-embedding tasks is 100 today.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded; 761 have failed, and when the embedder loads, retries and sweeps arrive uncapped against it.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the projection queue, the context sweep takes 100 per 15 minutes, so about 2 hours for the backlog.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the inference queue, the concurrency is 100 today.",
          "evidence": "\u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the inference queue, chat-perf has 4 slots today.",
          "evidence": "\u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the chat queue, the concurrency is 100 today.",
          "evidence": "\u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the chat queue, the same 4 slots are shared between chat replies and title generation, so a title waits in the same line as a person\u0027s reply.",
          "evidence": "\u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the agent queue, the concurrency for the model is 1 today.",
          "evidence": "\u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the sessions queue, the concurrency is 100 today.",
          "evidence": "\u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the recall queue, the concurrency is 4 today, sized to the embedder.",
          "evidence": "\u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27)"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the evaluation queue, the concurrency is 2 today, sized to the embedder.",
          "evidence": "\u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the task queue system, the embedder\u0027s cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own.",
          "evidence": "\u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the task queue system, the retention sweep sits on the evaluation queue rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection.",
          "evidence": "\u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the ingest queue, the concurrency is 4 today, built with the capacity set on 2026-09-27.",
          "evidence": "\u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the messaging queue, the concurrency is 100 today.",
          "evidence": "\u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the messaging queue, every chat turn on a channel holds a slot for its whole reply; a hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "\u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cacd-8abb-7a28-bafd-665b78f547eb",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A bounded resource sets its worker\u0027s concurrency.",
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
          "kind": "Design",
          "statement": "In the task queue system, every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model\u0027s slots, as known from the runtime table.",
          "evidence": "Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model\u0027s slots (the runtime table knows them: chat-perf 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The runtime table assigns chat-perf 4 slots and extraction 1 slot for its model queues.",
          "evidence": "Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model\u0027s slots (the runtime table knows them: chat-perf 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "One slot is kept ready on model queues to keep the next request ready.",
          "evidence": "Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model\u0027s slots (the runtime table knows them: chat-perf 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Writes, notifications, deliveries and sweeps each get their own queue, uncapped or capped by their store.",
          "evidence": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the task queue system, anything that waits for something else, such as a chat reply or a person, waits by signal and never holds a slot.",
          "evidence": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cacd-8abb-7a24-aa3a-20c134fcaac1",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, continuum ops queues (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now, replacing the hand-run polls.",
          "evidence": "Continuum ops queues (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls."
        }
      ],
      "rejected": [
        {
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, projection entries and facts use \u0060projection-embed\u0060, capped at the embedder\u0027s capacity of 2 concurrent embeddings, behind \u0060Workflow.Patched\u0060, with no schedule-to-close.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection entries and facts are on \u0060projection-embed\u0060, capped at the embedder\u0027s capacity 2, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk."
        },
        {
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, the context sweep\u0027s batch size is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "reason": "evidence does not appear in the section",
          "evidence": "The context sweep\u0027s batch is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it."
        },
        {
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, both reconcile and orphan sweeps start their sweeps on the \u0060maintenance\u0060 queue, and the sweeps start their repairs on \u0060projection\u0060 by name.",
          "reason": "evidence does not appear in the section",
          "evidence": "Both reconcile and orphan sweeps start their sweeps on the \u0060maintenance\u0060 queue, and the sweeps start their repairs on \u0060projection\u0060 by name."
        },
        {
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, AwaitChatReply now waits for a reply by receiving a \u0060ChatReplyReady\u0060 signal to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "AwaitChatReply\u0027s poll is replaced by a signal that sends \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, chat-model calls use \u0060model-chat\u0060, capped at 4 slots (\u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060, with one worker serving it composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it, and titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on \u0060model-chat\u0060, capped at 4 slots (\u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060, with one worker serving it composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it, and titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "kind": "Rule",
          "statement": "In TASK_QUEUES.md, GPU lease take|release|list (\u0060lease_*\u0060 over MCP) refuses a load, unload or restart while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
          "reason": "evidence does not appear in the section",
          "evidence": "GPU lease take|release|list (\u0060lease_*\u0060 over MCP) refuses a load, unload or restart while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "kind": "Design",
          "statement": "Projection was moved to its own queue, capped at the embedder\u0027s capacity, with a max concurrency of 2, for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection was moved to its own queue capped at the embedder\u0027s capacity."
        },
        {
          "kind": "Design",
          "statement": "The Projection queue has a max concurrency of 2 for entries and facts.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection was moved to its own queue capped at the embedder\u0027s capacity."
        },
        {
          "kind": "Design",
          "statement": "The Projection queue has no schedule-to-close on it, since it may wait behind a bulk.",
          "reason": "evidence does not appear in the section",
          "evidence": "Projection was moved to its own queue capped at the embedder\u0027s capacity."
        },
        {
          "kind": "Design",
          "statement": "The context sweep\u0027s batch size is 2,000.",
          "reason": "evidence does not appear in the section",
          "evidence": "The context sweep\u0027s batch was raised to 2,000."
        },
        {
          "kind": "Design",
          "statement": "The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "reason": "evidence does not appear in the section",
          "evidence": "The context sweep\u0027s batch was raised to 2,000."
        },
        {
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps were moved to a maintenance queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "Reconcile and orphan sweeps were moved to a maintenance queue."
        },
        {
          "kind": "Design",
          "statement": "The sweeps start their repairs on projection by name.",
          "reason": "evidence does not appear in the section",
          "evidence": "Reconcile and orphan sweeps were moved to a maintenance queue."
        },
        {
          "kind": "Design",
          "statement": "AwaitChatReply\u0027s poll was replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt.",
          "reason": "evidence does not appear in the section",
          "evidence": "AwaitChatReply\u0027s poll was replaced with a signal."
        },
        {
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022).",
          "reason": "evidence does not appear in the section",
          "evidence": "AwaitChatReply\u0027s poll was replaced with a signal."
        },
        {
          "kind": "Design",
          "statement": "No slot is held while a model writes.",
          "reason": "evidence does not appear in the section",
          "evidence": "AwaitChatReply\u0027s poll was replaced with a signal."
        },
        {
          "kind": "Design",
          "statement": "Chat-model calls are on a model-chat queue capped at 4 slots.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots."
        },
        {
          "kind": "Design",
          "statement": "ExecuteInference, GenerateResponse, the title and CallLlm run on model-chat.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots."
        },
        {
          "kind": "Design",
          "statement": "One worker serves the model-chat queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots."
        },
        {
          "kind": "Design",
          "statement": "The model-chat worker is composed by the Swarm Worker\u0027s host.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots."
        },
        {
          "kind": "Rule",
          "statement": "A queue\u0027s activities must all be registered on the worker that polls it.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots."
        },
        {
          "kind": "Design",
          "statement": "A title is scheduled after its reply, so it waits behind replies, never ahead.",
          "reason": "evidence does not appear in the section",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots."
        },
        {
          "kind": "Design",
          "statement": "continuum ops queues reads each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility into task queues was improved via ops commands."
        },
        {
          "kind": "Design",
          "statement": "continuum ops sweep runs the reconcile sweeps now. They replaced the hand-run polls.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility into task queues was improved via ops commands."
        },
        {
          "kind": "Design",
          "statement": "The SDK\u0027s metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest.",
          "reason": "evidence does not appear in the section",
          "evidence": "Visibility into task queues was improved via ops commands."
        },
        {
          "kind": "Design",
          "statement": "continuum lease take|release|list (lease_* over MCP) are available.",
          "reason": "evidence does not appear in the section",
          "evidence": "GPU lease commands were added via MCP."
        },
        {
          "kind": "Rule",
          "statement": "A load, unload or restart refuses while another owner holds gpu.",
          "reason": "evidence does not appear in the section",
          "evidence": "GPU lease commands were added via MCP."
        },
        {
          "kind": "Status",
          "statement": "the session preflight reports it busy",
          "reason": "evidence does not appear in the section",
          "evidence": "GPU lease commands were added via MCP."
        }
      ]
    },
    {
      "entryId": "01a2cacd-8abb-7e69-9d76-409b98c60717",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "Spinning up multiple workers with role arguments makes for poor visibility from an infrastructure standpoint because it all looks like one app externally.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The multi-role worker setup was built on 2026-09-27 and proven live.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The multi-role worker setup has three roles: model, ingest and sessions.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "After the restart every queue showed exactly one poller.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via Continuum__Worker__Roles, each its own resource.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each Swarm Worker instance has its own resource named continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store or continuum-worker-sessions.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Queues already give each workload its own slots.",
          "evidence": "The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Processes give a workload its own failure, memory and scaling.",
          "evidence": "The Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it its own failure, memory and scaling. The split that follows the resources:"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "There is one model worker per model host, running only the model-calling queues, each capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Adding a GPU is adding a worker.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The store worker records, projections\u0027 writes, purges and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound, uncapped.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Events Worker handles signals and deliveries, with no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Sessions are Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "So the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cacd-8abb-758a-abc3-bfa5b08b0b9a",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.",
          "evidence": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Whether the dev server and Temporalio support task queue priority is unchecked.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Separate queues work today either way.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    }
  ]
}
```
