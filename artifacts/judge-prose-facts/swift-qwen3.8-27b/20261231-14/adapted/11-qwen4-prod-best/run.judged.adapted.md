# Judgement — 1

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum's task queues, the first way a queue blocks is that the runtime is oversubscribed: a worker runs up to 100 activities at once while a model has only a few slots.
  - The evidence names oversubscription as the first blocking mode and gives the 100-activity worker versus few model slots.
- **PASS** In Continuum, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states that a worker runs up to 100 activities at once and that this is the SDK's default.
- **FAIL** In Continuum, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once. — unsupported, unfaithful
  - The evidence gives the worker's 100 concurrent activities and the model's few slots, but does not say the model's slots are far fewer than 100.
- **PASS** In Continuum, the excess activities beyond a model's few slots queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence says the excess queues inside LM Studio with each activity's StartToClose already running, and the surrounding text identifies the excess as beyond the model's slots.
- **PASS** In Continuum, when a burst queues inside LM Studio it times out and retries into the same queue, because each activity's StartToClose is already running there.
  - The evidence links the LM Studio queueing, already-running StartToClose, burst timeout, and retry into the same queue.
- **PASS** In Continuum, waiting belongs at Temporal, because no StartToClose timer runs at Temporal.
  - The evidence states that waiting belongs at Temporal and gives the reason that no StartToClose runs there.
- **FAIL** In Continuum, Temporal runs no StartToClose timer. — wrong kind (should be Behaviour)
  - The evidence says no StartToClose runs at Temporal, which the claim restates as Temporal running no StartToClose timer.
- **PASS** In Continuum, FIFO backlog is a way a task queue blocks: the task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence defines FIFO backlog as in-order serving that makes a fast task after slow tasks wait for all of them.
- **PASS** Today in Continuum, 760 fact records were found queued behind 760 extractions.
  - The evidence reports today that 760 fact records were queued behind 760 extractions.
- **PASS** Today in Continuum, no fact record landed for 13 minutes.
  - The evidence reports today that no fact landed for 13 minutes.
- **PASS** In Continuum, slot starvation is a way a queue blocks: a slow activity holds one of the worker's slots for its whole run.
  - The evidence names slot starvation and states that a slow activity holds a worker slot for its whole run.
- **PASS** In Continuum, a slow activity holds one of the worker's slots for the whole duration of its run.
  - The evidence directly states that a slow activity holds one worker slot for its whole run.
- **PASS** In Continuum, when enough slow activities run, the fast activities on the same queue can't get one of the worker's slots.
  - The evidence says enough slow activities prevent fast activities on the same queue from getting a worker slot.
- **PASS** In Continuum, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
  - The evidence identifies schedule-to-start latency per queue and the queue's backlog as where queue blocking is found first.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence says nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog yet.
- **FAIL** The Continuum dogfood run was watched through Temporal's HTTP API by hand. — wrong kind (should be Status)
  - The evidence states that the dogfood run was watched through Temporal's HTTP API by hand, which is a factual state rather than a design fact.

**Missed**
- Task queues are where slow work blocks fast work.
- A task queue blocks in three ways.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** The worker for the `context` (extraction) queue is Swarm.
  - The table row gives Swarm as the worker for the `context` (extraction) queue, and the claim asserts exactly that.
- **PASS** The `context` (extraction) queue's slow work is `ExtractFacts`, a Lightning call taking 5-20 s and up to 5 min.
  - The Slow column names `ExtractFacts` as a Lightning call with the stated 5-20 s and up-to-5-minute bounds.
- **PASS** The `context` (extraction) queue carries no fast work now.
  - The Fast column says “none now,” and the claim preserves that current-time qualifier.
- **PASS** The `context` (extraction) queue runs at concurrency 2, fixed today; it was 100 against 1 slot.
  - The Concurrency column gives 2, fixed today, and the prior value of 100 against 1 slot.
- **PASS** The `context` (extraction) queue's risk is fixed.
  - The Risk column says “fixed,” and the claim asserts that the queue’s risk is fixed.
- **PASS** The worker for the `context-record` queue is Swarm.
  - The table row gives Swarm as the worker for the `context-record` queue.
- **PASS** The `context-record` queue carries no slow work.
  - The Slow column says “none,” and the claim states that the queue carries no slow work.
- **PASS** The `context-record` queue's fast work is `RecordFacts`.
  - The Fast column names `RecordFacts` as the queue’s fast work.
- **PASS** The `context-record` queue runs at concurrency 100.
  - The Concurrency column gives 100 for the `context-record` queue.
- **PASS** The `context-record` queue's risk is fixed today; records had queued behind extractions.
  - The Risk column says “fixed today” and explains that records had queued behind extractions.
- **PASS** The worker for the `projection` / `projection-embed` queue is Swarm.
  - The table row gives Swarm as the worker for the `projection` / `projection-embed` queues.
- **PASS** The slow work on the `projection` / `projection-embed` queue is `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep, which takes up to 10 min.
  - The Slow column names embedding for entries and facts plus the orphan sweep with its up-to-10-minute bound.
- **PASS** The fast work on the `projection` / `projection-embed` queue is Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The Fast column lists Qdrant and FalkorDB writes, marking projected, and the drift query.
- **PASS** The `projection` / `projection-embed` queues run at concurrency 2 for embedding, fixed today, and 100 for the rest.
  - The Concurrency column gives 2 for embedding, fixed today, and 100 for the rest.
- **PASS** The `projection` / `projection-embed` queues' risk is fixed today, and was found live.
  - The Risk column says the risk is fixed today and found live.
- **PASS** On the `projection` queues, 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, and 761 have failed.
  - The Risk cell reports the live incident counts of started and failed projections.
- **PASS** On the `projection` queues, when the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
  - The Risk cell says that when the embedder loads, retries and sweeps arrive together, uncapped, against a parallelism-ineffective embedder.
- **PASS** On the `projection` queues, the sweeps wait behind the bulk.
  - The Risk cell explicitly says the sweeps wait behind the bulk.
- **PASS** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
  - The Risk cell states repair is slow because the context sweep takes 100 per 15 minutes, about 2 hours for this backlog.
- **PASS** The worker for the `inference` queue is Swarm.
  - The table row gives Swarm as the worker for the `inference` queue.
- **PASS** The `inference` queue's slow work is `ExecuteInference`, a streamed chat model call taking up to 5 min.
  - The Slow column identifies `ExecuteInference` as a streamed chat-model call up to 5 minutes.
- **PASS** The `inference` queue has no fast work; the rest of its activities are local activities.
  - The Fast column says none, with the remaining activities described as local.
- **PASS** The `inference` queue runs at concurrency 100.
  - The Concurrency column gives 100 for the `inference` queue.
- **PASS** The `inference` queue's risk is 1: `chat-perf` has 4 slots, and a burst beyond 4 queues in LM Studio.
  - The Risk column gives risk 1 and explains the 4-slot `chat-perf` and burst condition in LM Studio.
- **PASS** The worker for the `chat` queue is Swarm.
  - The table row gives Swarm as the worker for the `chat` queue.
- **PASS** The `chat` queue's slow work is `GenerateResponse` and the title, both model calls.
  - The Slow column names `GenerateResponse` and the title as model calls.
- **PASS** The `chat` queue's fast work is purge activities.
  - The Fast column lists purge activities for the `chat` queue.
- **PASS** The `chat` queue runs at concurrency 100.
  - The Concurrency column gives 100 for the `chat` queue.
- **PASS** The `chat` queue's risk is 1 and 2: the same 4 slots, and a title waits in the same line as a person's reply.
  - The Risk column gives risks 1 and 2 with the shared 4 slots and title-queueing explanation.
- **PASS** The worker for the `agent` queue is Swarm.
  - The table row gives Swarm as the worker for the `agent` queue.
- **PASS** The `agent` queue's slow work is `CallLlm` and tools that ingest documents.
  - The Slow column names `CallLlm` and tools that ingest documents.
- **PASS** The `agent` queue's fast work is the other tools.
  - The Fast column lists the other tools for the `agent` queue.
- **PASS** The `agent` queue runs at concurrency 100.
  - The Concurrency column gives 100 for the `agent` queue.
- **PASS** The `agent` queue's risk is 1 for the model, and tool calls are mixed.
  - The Risk column says risk 1 applies to the model and that tool calls are mixed.
- **PASS** The worker for the `sessions` queue is Swarm.
  - The table row gives Swarm as the worker for the `sessions` queue.
- **PASS** The `sessions` queue's slow work is `RunTurn`, a Claude Code CLI turn taking up to 20 min.
  - The Slow column identifies `RunTurn` as a Claude Code CLI turn up to 20 minutes.
- **PASS** The `sessions` queue's fast work is `Preflight`.
  - The Fast column names `Preflight` for the `sessions` queue.
- **PASS** The `sessions` queue runs at concurrency 100.
  - The Concurrency column gives 100 for the `sessions` queue.
- **PASS** The `sessions` queue's risk is low today; the preflight can load models while a benchmark holds the card (the GPU lease).
  - The Risk column says the risk is low today and gives the GPU-lease condition.
- **PASS** The worker for the `recall` queue is Swarm (model).
  - The table row gives Swarm (model) as the worker for the `recall` queue.
- **PASS** The `recall` queue's slow work is `RecallCommand`: the bot's `/recall`, one embedding call then the stores.
  - The Slow column describes `RecallCommand` as the bot’s `/recall`, one embedding call then the stores.
- **PASS** The `recall` queue carries no fast work.
  - The Fast column says none for the `recall` queue.
- **PASS** The `recall` queue runs at concurrency 4, sized to the embedder.
  - The Concurrency column gives 4 and says it is sized to the embedder.
- **PASS** The `recall` queue was built with the capacity set on 2026-09-27.
  - The Risk/status cell says it was built with the capacity set on 2026-09-27.
- **PASS** The worker for the `evaluation` queue is Swarm (model).
  - The table row gives Swarm (model) as the worker for the `evaluation` queue.
- **PASS** The `evaluation` queue's slow work is an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep, one `DELETE` batch per activity.
  - The Slow column lists experiment retrieval per trial and the trace retention sweep with its DELETE batch behavior.
- **PASS** The `evaluation` queue's fast work is the experiment workflow itself.
  - The Fast column identifies the experiment workflow itself as the fast work.
- **PASS** The `evaluation` queue runs at concurrency 2, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment.
  - The Concurrency cell gives 2 sized to the embedder and the one-at-a-time `model-chat` behavior for trial answers.
- **PASS** The `evaluation` queue was built on 2026-09-28.
  - The Risk/status cell says it was built on 2026-09-28.
- **FAIL** No: the embedder's cap is shared, not set once, and `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together. — unfaithful, not standalone
  - The evidence supports the shared-cap design fact, but the claim adds the unsupported “No:” framing and is not cleanly standalone.
- **FAIL** No: every chat turn's recall reaches the embedder with no cap of its own. — unfaithful, not standalone
  - The evidence supports the uncapped chat-recall point, but the claim adds the unsupported “No:” framing and is not cleanly standalone.
- **PASS** The embedder's shared cap is measured nowhere.
  - The cell says the shared cap is measured nowhere, and the claim states exactly that.
- **PASS** The fix for the embedder's shared cap is one embedding queue or an embedder lease, not a cap per queue.
  - The cell states the chosen fix is one embedding queue or an embedder lease, not a cap per queue.
- **PASS** The trace retention sweep sits on the `evaluation` queue rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`.
  - The cell says the retention sweep sits on `evaluation` rather than `maintenance`, with the worker-location detail.
- **PASS** The worker for the `ingest` queue is Swarm (ingest).
  - The table row gives Swarm (ingest) as the worker for the `ingest` queue.
- **PASS** The `ingest` queue's slow work is `IngestCommand`: the bot's `/ingest`, a download and a split.
  - The Slow column describes `IngestCommand` as the bot’s `/ingest`, a download and split.
- **PASS** The `ingest` queue's fast work is `RememberCommand`: a few Postgres writes.
  - The Fast column describes `RememberCommand` as a few Postgres writes.
- **PASS** The `ingest` queue runs at concurrency 4.
  - The Concurrency column gives 4 for the `ingest` queue.
- **PASS** The `ingest` queue was built with the capacity set on 2026-09-27.
  - The Risk/status cell says it was built with the capacity set on 2026-09-27.
- **FAIL** No: the `ingest` queue has no model call on it. — unfaithful, not standalone, wrong kind (should be Design)
  - The evidence supports the no-model-call fact, but the claim adds the unsupported “No:” framing and is not cleanly standalone.
- **PASS** The worker for the `messaging` queue is Events.
  - The table row gives Events as the worker for the `messaging` queue.
- **PASS** The `messaging` queue's slow work is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
  - The Slow column identifies `AwaitChatReply` with its 500 ms polling and 15-minute bound.
- **PASS** The `messaging` queue's fast work is deliveries, catch-up, and `SendSessionReply`.
  - The Fast column lists deliveries, catch-up, and `SendSessionReply`.
- **PASS** The `messaging` queue runs at concurrency 100.
  - The Concurrency column gives 100 for the `messaging` queue.
- **PASS** The `messaging` queue's risk is 3: every chat turn on a channel holds a slot for its whole reply.
  - The Risk column gives risk 3 and explains that each chat turn holds a slot for its whole reply.
- **PASS** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
  - The Risk cell states the hundred-concurrent-chats consequence for slot exhaustion and queuing.
- **FAIL** Workflow tasks aren't the problem anywhere because they are short, and each worker has its own pool. — wrong kind (should be Status)
  - The final sentence says workflow tasks are not the problem anywhere because they are short and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** The Projection change in the Task queues change order was already live.
  - The evidence says the Projection item “was live,” and the claim states that same status.
- **PASS** Putting `Embed` on its own queue, capped at the embedder's capacity, is done as of 2026-09-27.
  - The evidence marks the Embed queue change as done on 2026-09-27, matching the claim.
- **PASS** In Continuum Engine, `Embed` runs on its own queue, `projection-embed`, capped at the embedder's capacity.
  - The evidence states Embed was put on its own `projection-embed` queue and capped at the embedder's capacity.
- **PASS** `Continuum:Projection:MaxConcurrentEmbeddings` caps `Embed` at 2 concurrent embeddings, for entries and facts.
  - The evidence names `Continuum:Projection:MaxConcurrentEmbeddings` with value 2 for entries and facts.
- **PASS** The `projection-embed` change is behind `Workflow.Patched`.
  - The evidence says the projection embed change is behind `Workflow.Patched`.
- **PASS** The `projection-embed` queue carries no schedule-to-close, since embedding may wait behind a bulk.
  - The evidence says there is no schedule-to-close on `projection-embed` because it may wait behind a bulk.
- **PASS** Raising the context sweep's batch is done, at 2,000.
  - The evidence marks raising the context sweep batch as done at 2,000.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
  - The evidence says the scheduler now updates an existing schedule to the current definition so a changed sweep reaches it.
- **PASS** The live context sweep schedule carries a batch of 2,000, checked.
  - The evidence says the live schedule was checked and carries 2,000.
- **PASS** Moving the reconcile and orphan sweeps to a `maintenance` queue is done as of 2026-09-27.
  - The evidence marks moving the reconcile and orphan sweeps to `maintenance` as done on 2026-09-27.
- **PASS** The reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule.
  - The evidence says both schedules start their sweeps on `maintenance` and were read back from the live schedule.
- **PASS** The reconcile and orphan sweeps start their repairs on the `projection` queue by name.
  - The evidence says the sweeps start their repairs on `projection` by name.
- **PASS** In the long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
  - The evidence lists this as a long-term change, and the claim frames it as the intended long-term behaviour.
- **PASS** The Messaging change, replacing `AwaitChatReply`'s poll with a signal, was built on 2026-09-27 and is not yet run live.
  - The evidence says the Messaging change was built on 2026-09-27 and not yet run live.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, replacing `AwaitChatReply`'s poll.
  - The evidence says the chat turn signals `ChatReplyReady` to the named conversation workflow, replacing the poll.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks.
  - The evidence says the conversation workflow waits on durable timers with a 10-second typing activity between ticks.
- **PASS** The conversation workflow records the chat reply in one short activity.
  - The evidence says the conversation workflow records the reply in one short activity.
- **PASS** The Messaging signal change is behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence says the Messaging signal change is behind `Workflow.Patched("chat-reply-by-signal")`.
- **PASS** In the Messaging signal design, no slot is held while a model writes.
  - The evidence says no slot is held while a model writes.
- **PASS** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
  - The evidence says the turn stays in the chat workflow rather than a child because it only had to tell its waiter.
- **PASS** The chat-model calls change, moving chat-model calls onto a `model-chat` queue capped at `chat-perf`'s 4 slots, is done as of 2026-09-27.
  - The evidence marks the chat-model calls change as done on 2026-09-27.
- **PASS** The chat-model calls change was proven live at 12:00 by four Gateway inferences, each history recording the patch and `ExecuteInference` on `model-chat`.
  - The evidence says the change was proven live at 12:00 by four Gateway inferences with histories recording the patch and `ExecuteInference`.
- **PASS** `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` run on the `model-chat` queue.
  - The evidence lists `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` on `model-chat`.
- **FAIL** `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set at 4, cap the `model-chat` queue at `chat-perf`'s 4 slots. — unsupported, unfaithful
  - The evidence gives the concurrency value as 4 and the queue as capped at 4 slots, but does not say `ModelQueues` itself caps the queue.
- **PASS** The chat-model calls change is behind `Workflow.Patched`.
  - The evidence says the chat-model calls change is behind `Workflow.Patched`.
- **PASS** One worker serves the `model-chat` queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
  - The evidence says one worker serves the queue, composed by the Swarm Worker's host, because a queue's activities must be registered on the polling worker.
- **PASS** In Continuum Engine, all of a queue's activities must be registered on the worker that polls that queue.
  - The evidence states the rule that a queue's activities must all be registered on the worker that polls it.
- **PASS** On the `model-chat` queue, titles share the queue with chat replies: a title is scheduled after its reply, so it waits behind replies, never ahead.
  - The evidence says titles share `model-chat`, are scheduled after their reply, and therefore wait behind replies.
- **PASS** The Visibility change is done as of 2026-09-27 and proven live.
  - The evidence marks Visibility as done on 2026-09-27 and proven live.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence says `continuum ops queues` and MCP `ops_status`'s `queues` scope read those queue details from `DescribeTaskQueue`.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence says `continuum ops queues` exits 1 when work waits with nobody polling.
- **FAIL** `continuum ops sweep`, exposed over MCP as `ops_sweep`, now runs the reconcile sweeps. — unsupported, unfaithful
  - The evidence says `continuum ops sweep` is `ops_sweep` and runs the reconcile sweeps, but it does not state that it is exposed over MCP.
- **PASS** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
  - The evidence says they replaced the hand-run polls, referring to the two ops commands just named.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - The evidence says the SDK's metrics, including the named Temporal latency metric, go through OpenTelemetry to the same place.
- **PASS** The GPU lease change is done as of 2026-09-27 and proven live.
  - The evidence marks the GPU lease change as done on 2026-09-27 and proven live.
- **PASS** `continuum lease take|release|list` manages the GPU lease, exposed over MCP as `lease_*`.
  - The evidence names `continuum lease take|release|list` and `lease_*` over MCP in the GPU lease context.
- **PASS** Under the GPU lease, a load, unload or restart refuses while another owner holds `gpu`.
  - The evidence says a load, unload, or restart refuses while another owner holds `gpu`.
- **PASS** The session preflight reports `gpu` as busy while another owner holds it.
  - The evidence says the session preflight reports it busy while another owner holds the GPU.

**Missed**
- The `model-chat` queue is configured with `Continuum:Workers:ModelChatConcurrency` set to 4.
- MCP `ops_status`'s `queues` scope exits 1 when work waits with nobody polling.
- `continuum ops sweep` is `ops_sweep` and runs the reconcile sweeps now.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because externally it all looks like one app. — wrong kind (should be Behaviour)
  - The quote states that this option gives poor infrastructure visibility because it looks like one app externally, and the claim asserts exactly that consequence.
- **PASS** Three worker roles were built and proven live on 2026-09-27: model, ingest and sessions, running as continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The evidence names three roles, their date, their live status, and their resource names, which is what the claim asserts.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence explicitly says that after the restart every queue showed exactly one poller.
- **FAIL** The model role runs model-chat's activities because those activities need the model role's registrations in the same process. — unsupported, unfaithful
  - The evidence gives a same-process registration requirement, but it does not explicitly state that the model role runs model-chat's activities.
- **PASS** Extraction shares the ingest role with its records and embedding until a second model host makes the split worth it.
  - The evidence says extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
- **PASS** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves, set by Continuum__Worker__Roles.
  - The evidence says the AppHost starts the Swarm Worker several times with roles that name their queues, identified by Continuum__Worker__Roles.
- **PASS** Each Swarm Worker role the AppHost starts is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence says each started worker is its own resource and then lists the five resource names.
- **PASS** The dashboard, the health tree and the traces show each workload apart, including its restarts and its load.
  - The evidence says the dashboard, health tree, and traces show each workload apart, including its restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence says that today those views all read as one app, which is the same as reading all workloads as one app.
- **PASS** The one binary, many roles change costs no new project.
  - The evidence says the described one-binary, many-roles approach costs no new project.
- **PASS** A worker role moves to another machine by starting it on that machine.
  - The evidence says a role moves to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states exactly that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The evidence says queues already give each workload its own slots.
- **FAIL** Processes give each workload its own failure, memory and scaling. — wrong kind (should be Behaviour)
  - The evidence says processes give each workload its own failure, memory, and scaling, which is a provision the subject provides.
- **PASS** In the split that follows the resources there is one model worker per model host.
  - The evidence's model-worker bullet says there is one model worker per model host.
- **PASS** The model hosts named for the model workers are the 5090 today and the laptop's GPU later.
  - The evidence names the 5090 today and the laptop's GPU later as the model hosts for the model workers.
- **PASS** In the split that follows the resources, model workers run only the model-calling queues.
  - The evidence says model workers run only the model-calling queues, making this an only-rule.
- **PASS** In the split that follows the resources, each model worker is capped at its model's slots.
  - The evidence says each model worker is capped at its model's slots.
- **PASS** Under the split that follows the resources, adding a GPU means adding a worker.
  - The evidence says adding a GPU is adding a worker under the described split.
- **PASS** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence's store-worker bullet lists records, projections' writes, purges, and sweeps as its work.
- **PASS** In the split that follows the resources, the store worker is CPU and I/O bound.
  - The evidence immediately after the store-worker list says it is CPU and I/O bound.
- **PASS** In the split that follows the resources, the store worker is uncapped.
  - The evidence immediately after the store-worker list says it is uncapped.
- **PASS** In the split that follows the resources, the Events Worker handles signals and deliveries, with no model code.
  - The evidence says the Events Worker handles signals and deliveries, with no model code.
- **PASS** The Events Worker exists.
  - The evidence explicitly parenthetically says the Events Worker exists.
- **PASS** In the split that follows the resources, the Sessions worker handles Claude Code turns.
  - The evidence's Sessions bullet says Sessions handles Claude Code turns.
- **PASS** Claude Code turns run for minutes and spawn processes.
  - The evidence says Claude Code turns run for minutes and spawn processes.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states each model worker polls only the queues its model serves.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence states the only-polling rule together with its stated consequence for the runtime.

**Missed**
- The built three-role setup is coarser than the five-role split below.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The evidence states this exact definition of agents, and the claim repeats it without adding anything.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The quote directly contrasts agents with stateless microservices and run-to-completion batch jobs, which is what the claim asserts.
- **PASS** Agents accumulate state.
  - The evidence lists accumulating state as an agent workload trait, so the claim is a faithful one-part extraction.
- **FAIL** Agents need strict isolation. — wrong kind (should be Definition)
  - The evidence says agents need strict isolation, and the claim states that need without adding a rule or time qualifier.
- **PASS** Agents call out to model APIs and tool servers.
  - The evidence explicitly says agents call out to model APIs and tool servers, matching the claim.
- **PASS** Agents can burn money in a loop if nobody is watching.
  - The evidence explicitly includes the conditional money-burning loop, so the claim is fully supported.
- **FAIL** AX gives three small primitives that handle agents' workload characteristics declaratively. — wrong kind (should be Behaviour)
  - The quote says AX gives three small declarative primitives for “all of that”, and the claim paraphrases that as handling agent workload characteristics.
- **PASS** `Task` is the AX primitive that runs untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table row identifies Task as the AX item for running untrusted agent code in a CPU/memory-limited sandbox, and the section context makes it a primitive.
- **PASS** AX's `Workspace` pre-wires Git repos, MCP servers, and skill packages so that every agent starts warm.
  - The table row says Workspace pre-wires Git repos, MCP servers, and skill packages so every agent starts warm, which is exactly the claim.
- **PASS** `Model` is the AX primitive for configuring which LLM the platform itself uses.
  - The table row identifies Model as the way to configure the platform’s LLM, and the claim omits only the credential detail.
- **PASS** `Model` takes the credentials for the LLM the platform itself uses from a Kubernetes secret.
  - The table row attaches Kubernetes-secret credentials to Model’s LLM configuration, so the claim faithfully states the credential source.
- **PASS** `Gateway` is the AX primitive that decides which hosts an agent can reach.
  - The table row gives Gateway the host-reachability decision, and the claim extracts that portion only.
- **FAIL** The `Gateway` injects credentials without the agent ever seeing them. — wrong kind (should be Behaviour)
  - The table row says Gateway injects credentials without the agent seeing them, so the claim is directly supported.
- **PASS** `ax suspend` and `ax resume` are the AX commands that pause an idle agent and resume it later with its `/workspace` intact.
  - The table row maps ax suspend and ax resume to pausing an idle agent and later resuming it with /workspace intact.
- **PASS** `ax ssh` is the AX command for shelling into a running agent to see what it is doing.
  - The table row maps ax ssh to shelling into a running agent to observe what it is doing.
- **PASS** Everything in AX is expressed as `ax.io/v1alpha1` manifests.
  - The final sentence states that everything is expressed as ax.io/v1alpha1 manifests, and the claim scopes that to AX.
- **PASS** Everything in AX is created with a single command.
  - The final sentence states that everything is created with a single command, and the claim scopes that to AX.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** The first resume of a task also waits for the workspace to initialize, which clones the task's git repos.
  - The evidence states that the first resume waits for workspace initialization by cloning its git repos, so the claim is directly supported.
- **PASS** The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task's git repos.
  - The evidence links the possible delay to the first resume waiting for workspace initialization and git repo cloning, matching the claim's reason.
- **FAIL** If the CLI gives up first, the task keeps coming up in the background. — not standalone
  - The evidence directly states that if the CLI gives up first, the task continues coming up in the background, but the claim omits the first-resume context needed to read alone.
- **FAIL** `ax get tasks` tells you where the task is while the task keeps coming up in the background. — not standalone
  - The evidence says `ax get tasks` tells you where the task is in the background-coming-up case, matching the claim, though the subject “the task” is under-specified.
- **FAIL** Every Task runs an image that is pinned by digest. — wrong kind (should be Design)
  - The evidence states that every Task runs an image pinned by digest, supporting the property without adding a normative rule.
- **PASS** The image a Task runs is named by `spec.profile.image`, or by `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence lists exactly the spec fields and inheritance source that name the Task's image, so the claim is sound.

**Missed**
- New tasks start in the Suspended state.
- `ax resume task simple-task` schedules the actor and starts it.
- `ax get tasks` output includes the columns NAME, ATESPACE, STATE, ACTOR, and AGE.
- `ax ssh simple-task -- ls -la /workspace` is used to poke around inside the sandbox.
- `ax suspend task simple-task` checkpoints and pauses the task.
- Resuming a suspended task restarts the command on the saved /workspace.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide at docs/quickstart.md is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence states exactly the Quickstart guide's purpose at the cited path, and the claim restates it without adding anything.
- **PASS** The Local Installer guide at docs/local_installer.md is for walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
  - The evidence gives the Local Installer guide's purpose, including the listed commands and Kind-to-GKE promotion, matching the claim.
- **PASS** The AX Studio guide, hosted at github.com/agentexecutor/studio, is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence identifies the AX Studio GitHub location and its stated purpose, which the claim faithfully restates.
- **PASS** The Concepts guide at docs/concepts.md is for learning what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence states the Concepts guide teaches the named concepts and task phase/condition movement, matching the claim.
- **FAIL** The Manifests guide at docs/manifests.md is for writing your own YAML, and provides an annotated example of every kind. — not atomic
  - The evidence gives the Manifests guide's purpose and its annotated example, but the claim mixes a purpose assertion with a separate content assertion.
- **PASS** The Sandbox guide at docs/sandbox.md is for seeing what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
  - The evidence states the Sandbox guide shows the runner boot behaviour and the reliable command environment items, matching the claim.
- **PASS** The Runners guide at docs/runner.md is for understanding the contract between the control plane and the task container.
  - The evidence includes understanding the control-plane/task-container contract as a purpose of the Runners guide, and the claim states only that supported part.
- **PASS** The Runners guide is for building your own runner image to replace the default runner image.
  - The evidence includes building a replacement runner image as a purpose of the Runners guide, and the claim restates that part faithfully.
- **PASS** The Sessions guide at docs/session.md is for associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence states the Sessions guide's purpose for multi-turn tasks, sessionId association, and custom storage, matching the claim.
- **PASS** The Networking guide at docs/networking.md is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence states the Networking guide's purpose of reaching tasks via atenet from the listed sources, matching the claim.
- **PASS** The Observability guide at docs/observability.md is for collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The evidence states the Observability guide's purpose of collecting ax-server telemetry and configuring its destination, matching the claim.
- **PASS** The Architecture guide, in DESIGN.md, is for understanding how the control plane fits together.
  - The evidence states the Architecture guide in DESIGN.md is for understanding the control plane, and the claim omits only the API-reference addition.
- **PASS** The API reference is documented in DESIGN.md, linked from the Architecture guide.
  - The evidence links the API reference to a DESIGN.md anchor in the Architecture row, supporting that the API reference is in DESIGN.md and associated with the Architecture guide.
- **PASS** The Development guide at docs/development.md is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence states the Development guide's purposes of source build/run, e2e tour, and testing, matching the claim.
- **PASS** The Roadmap guide at docs/roadmap.md is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence states the Roadmap guide shows planned milestones across the listed areas, matching the claim.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the user's active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context, which is what the claim asserts, with “user's” being a harmless clarification of “your”.
- **PASS** When a cluster is switched, `ax` resolves and tunnels in the background to the control plane of the switched-to cluster.
  - The evidence directly states that when clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background, which is what the claim asserts.

**Missed**
- `ax` can target a specific context without switching the active context by using `--context=<context>`.

