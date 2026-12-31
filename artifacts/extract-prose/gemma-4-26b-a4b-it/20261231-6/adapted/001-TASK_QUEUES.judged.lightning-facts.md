# Judgement — TASK_QUEUES.md

Extractor `gemma-4-26b-a4b-it` (extract-facts/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-claims/4.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The TASK_QUEUES.md document was written on 2026-09-27.
  - The evidence provides the writing date 2026-09-27; the claim asserts the document was written on that date, which is sound.
- **PASS** The status of the TASK_QUEUES.md document is an analysis from the code and one live run.
  - The evidence explicitly states the status is an analysis from the code and one live run; the claim asserts the same, so it is sound.
- **PASS** In TASK_QUEUES.md, extraction and projection are fixed.
  - The evidence says extraction and projection are fixed (below); the claim asserts that extraction and projection are fixed, which is directly supported.
- **PASS** In TASK_QUEUES.md, the items other than extraction and projection are proposals.
  - The evidence states that the rest (other than extraction and projection) are proposals; the claim asserts that items other than extraction and projection are proposals, matching the evidence.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** The runtime is oversubscribed when a worker runs up to 100 activities at once, which is the SDK's default, but a model has only a few slots.
  - The evidence states a worker runs up to 100 activities at once (the SDK's default), but a model has only a few slots; the claim defines "runtime is oversubscribed" accordingly.
- **FAIL** When the runtime is oversubscribed, excess activities queue inside LM Studio where each activity's StartToClose is already running, causing a burst to time out and retry into the same queue. — unfaithful, not standalone
  - The evidence describes excess activities queuing inside LM Studio where StartToClose is already running, causing bursts to time out and retry; the claim adds "When the runtime is oversubscribed" as contextual framing.
- **PASS** Waiting belongs at Temporal, where no StartToClose runs.
  - The evidence states waiting belongs at Temporal where no StartToClose runs; the claim asserts the same rule.
- **PASS** A FIFO backlog occurs because a task queue serves in order, causing a fast task scheduled after a burst of slow ones to wait for all of them.
  - The evidence states a task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them; the claim defines "FIFO backlog" accordingly.
- **PASS** Today, a FIFO backlog was found where 760 fact records were queued behind 760 extractions, resulting in no facts landing for 13 minutes.
  - The evidence found today 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes; the claim asserts the same status with the qualifier "Today".
- **PASS** Slot starvation is when a slow activity holds one of the worker's slots for its whole run.
  - The evidence defines slot starvation as a slow activity holding one worker slot for its whole run; the claim asserts the same definition.
- **FAIL** If enough slow activities hold worker slots, fast activities on the same queue cannot get a slot. — unfaithful
  - The evidence states enough slow activities hold worker slots, and fast activities on the same queue can't get one; the claim adds "If" as a conditional structure and makes explicit "hold worker slots".
- **PASS** The ways a queue blocks are found first by looking at schedule-to-start latency per queue and the queue's backlog.
  - The evidence lists schedule-to-start latency per queue and the queue's backlog as the first places the ways a queue blocks are found; the claim restates this design observation.
- **PASS** Today, nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence states nothing in Continuum reports schedule-to-start latency or backlog yet; the dogfood run was watched through Temporal's HTTP API by hand. The claim asserts the same status.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand because Continuum does not yet report latency or backlog.
  - The evidence states nothing in Continuum reports latency or backlog; the dogfood run was watched through Temporal's HTTP API by hand. The claim repeats the same assertion with slightly different phrasing.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In TASK_QUEUES.md, the 'context' (extraction) queue uses Swarm as a worker and contains slow 'ExtractFacts' Lightning calls lasting 5-20 seconds or up to 5 minutes.
  - The evidence gives the queue name, worker Swarm, and slow task ExtractFacts with duration 5-20 s up to 5 min; the claim asserts that the queue uses Swarm and contains slow ExtractFacts calls lasting those durations, which matches.
- **PASS** Today the concurrency for the 'context' (extraction) queue is fixed at 2, whereas it was previously 100 against 1 slot.
  - The evidence gives concurrency 2 (fixed today) and that it was previously 100 against 1 slot; the claim asserts today it is fixed at 2 whereas previously 100 against 1 slot, which matches.
- **PASS** In TASK_QUEUES.md, the 'context-record' queue uses Swarm as a worker and features 'RecordFacts' as a fast task with a concurrency of 100.
  - The evidence gives worker Swarm, fast task RecordFacts, and concurrency 100; the claim asserts that the queue uses Swarm and features RecordFacts as a fast task with concurrency 100, which matches.
- **PASS** The risk for the 'context-record' queue was that records had queued behind extractions, a problem that is fixed today.
  - The evidence gives risk that records queued behind extractions and that it is fixed today; the claim asserts that risk and that it is fixed today, which matches.
- **PASS** In TASK_QUEUES.md, the 'projection' / 'projection-embed' queue uses Swarm and includes slow 'Embed' tasks and an orphan sweep of up to 10 minutes.
  - The evidence gives slow Embed tasks and orphan sweep up to 10 min; the claim asserts that the queue includes slow Embed tasks and an orphan sweep of up to 10 minutes, which matches.
- **PASS** The concurrency for the 'projection' / 'projection-embed' queue is 2 for embedding and 100 for the rest, which is a fix implemented today.
  - The evidence gives concurrency 2 for embedding and 100 for the rest, and that it is a fix implemented today; the claim asserts that concurrency is 2 for embedding and 100 for the rest, which is a fix implemented today, which matches.
- **PASS** While the embedder was unloaded, the ingest started 761 entry projections and 77 fact projections that subsequently failed.
  - The evidence states that 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded and that 761 have failed; the claim asserts that while the embedder was unloaded, the ingest started 761 entry projections and 77 fact projections that subsequently failed, which matches.
- **PASS** When the embedder loads, retries and sweeps arrive at once and uncapped against an embedder that gains nothing from parallel requests.
  - The evidence says when the embedder loads, retries and sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests; the claim asserts that behavior, which matches.
- **PASS** Repairing the projection backlog is slow because the context sweep takes 100 per 15 minutes, requiring about 2 hours for this backlog.
  - The evidence says repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog; the claim asserts that repairing the projection backlog is slow because the context sweep takes 100 per 15 minutes, requiring about 2 hours for this backlog, which matches.
- **PASS** In TASK_QUEUES.md, the 'inference' queue uses Swarm and includes slow, streamed 'ExecuteInference' chat model calls lasting up to 5 minutes.
  - The evidence gives slow, streamed ExecuteInference chat model calls lasting up to 5 min; the claim asserts that the inference queue uses Swarm and includes slow, streamed ExecuteInference chat model calls lasting up to 5 minutes, which matches.
- **PASS** The risk for the 'inference' queue is that 'chat-perf' has only 4 slots, so a burst beyond 4 queues in LM Studio causes issues.
  - The evidence gives risk that chat-perf has only 4 slots and a burst beyond 4 queues in LM Studio causes issues; the claim asserts that risk, which matches.
- **PASS** In TASK_QUEUES.md, the 'chat' queue uses Swarm and contains slow 'GenerateResponse' and title model calls.
  - The evidence gives slow GenerateResponse and title model calls; the claim asserts that the chat queue uses Swarm and contains slow GenerateResponse and title model calls, which matches.
- **PASS** The 'chat' queue shares the same 4 slots as inference, meaning a title waits in the same line as a person's reply.
  - The evidence gives that the chat queue shares the same 4 slots as inference and a title waits in the same line as a person's reply; the claim asserts that rule, which matches.
- **PASS** In TASK_QUEUES.md, the 'agent' queue uses Swarm and includes slow 'CallLlm' tasks and tools that ingest documents.
  - The evidence gives slow CallLlm tasks and tools that ingest documents; the claim asserts that the agent queue uses Swarm and includes slow CallLlm tasks and tools that ingest documents, which matches.
- **PASS** The risk for the 'agent' queue is that tool calls are mixed and there is a limit of 1 for the model.
  - The evidence gives risk that tool calls are mixed and there is a limit of 1 for the model; the claim asserts that risk, which matches.
- **PASS** In TASK_QUEUES.md, the 'sessions' queue uses Swarm and includes slow 'RunTurn' Claude Code CLI turns lasting up to 20 minutes.
  - The evidence gives slow RunTurn Claude Code CLI turns lasting up to 20 min; the claim asserts that the sessions queue uses Swarm and includes slow RunTurn CLI turns lasting up to 20 minutes, which matches.
- **PASS** Today, the risk for the 'sessions' queue is low, though the preflight can load models while a benchmark holds the GPU lease.
  - The evidence gives risk low today and that the preflight can load models while a benchmark holds the GPU lease; the claim asserts that today the risk for the sessions queue is low, though the preflight can load models while a benchmark holds the GPU lease, which matches.
- **PASS** In TASK_QUEUES.md, the 'recall' queue uses Swarm (model) and includes slow 'RecallCommand' tasks which perform one embedding call and then access the stores.
  - The evidence gives slow RecallCommand tasks which perform one embedding call then the stores; the claim asserts that the recall queue uses Swarm (model) and includes slow RecallCommand tasks which perform one embedding call then the stores, which matches.
- **PASS** The 'recall' queue has a concurrency of 4, which is sized to the embedder.
  - The evidence gives concurrency 4, sized to the embedder; the claim asserts that the recall queue has a concurrency of 4, which is sized to the embedder, which matches.
- **PASS** The capacity for the 'recall' queue was set on 2026-09-27.
  - The evidence gives capacity set on 2026-09-27; the claim asserts that the capacity for the recall queue was set on that date, which matches.
- **PASS** In TASK_QUEUES.md, the 'evaluation' queue uses Swarm (model) and includes slow experiment retrieval per trial and trace retention sweeps.
  - The evidence gives slow experiment retrieval per trial and trace retention sweeps; the claim asserts that the evaluation queue uses Swarm (model) and includes slow experiment retrieval per trial and trace retention sweeps, which matches.
- **PASS** The 'evaluation' queue has a concurrency of 2, sized to the embedder, and each trial's answer runs on 'model-chat' one at a time per experiment.
  - The evidence gives concurrency 2, sized to the embedder, and each trial's answer runs on model-chat one at a time per experiment; the claim asserts that the evaluation queue has a concurrency of 2, sized to the embedder, and each trial's answer runs on model-chat one at a time per experiment, which matches.
- **PASS** The 'evaluation' queue was built on 2026-09-28.
  - The evidence gives built 2026-09-28; the claim asserts that the evaluation queue was built on that date, which matches.
- **PASS** The embedder's cap is shared among 'projection-embed' (2), 'recall' (4), and 'evaluation' (2), in addition to every chat turn's recall which has no cap.
  - The evidence states that the embedder's cap is shared, not set once, among projection-embed (2), recall (4), evaluation (2), and every chat turn's recall has no cap; the claim asserts that design, which matches.
- **PASS** The fix for the shared embedder cap is one embedding queue or an embedder lease, rather than a cap per queue.
  - The evidence says the fix is one embedding queue or an embedder lease, not a cap per queue; the claim asserts that decision, which matches.
- **PASS** The trace retention sweep resides in the 'evaluation' queue rather than on 'maintenance'.
  - The evidence says the retention sweep sits in evaluation rather than on maintenance; the claim asserts that design, which matches.
- **PASS** In TASK_QUEUES.md, the 'ingest' queue uses Swarm (ingest) and includes slow 'IngestCommand' tasks and fast 'RememberCommand' Postgres writes.
  - The evidence gives slow IngestCommand tasks and fast RememberCommand Postgres writes; the claim asserts that the ingest queue uses Swarm (ingest) and includes slow IngestCommand tasks and fast RememberCommand Postgres writes, which matches.
- **PASS** The 'ingest' queue has a concurrency of 4.
  - The evidence gives concurrency 4; the claim asserts that the ingest queue has a concurrency of 4, which matches.
- **PASS** The 'ingest' queue capacity was set on 2026-09-27.
  - The evidence gives capacity set on 2026-09-27; the claim asserts that the ingest queue capacity was set on that date, which matches.
- **PASS** The 'ingest' queue has no model call on it.
  - The evidence states no model call on it; the claim asserts that the ingest queue has no model call on it, which matches.
- **PASS** In TASK_QUEUES.md, the 'messaging' queue uses Events and includes slow 'AwaitChatReply' tasks that poll Postgres every 500 ms for up to 15 minutes.
  - The evidence gives slow AwaitChatReply tasks that poll Postgres every 500 ms for up to 15 min; the claim asserts that the messaging queue uses Events and includes slow AwaitChatReply tasks that poll Postgres every 500 ms for up to 15 minutes, which matches.
- **PASS** The risk for the 'messaging' queue is that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and delay agents' messages and catch-up.
  - The evidence gives risk that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and delay agents' messages and catch-up; the claim asserts that rule, which matches.
- **PASS** Workflow tasks are not the problem anywhere because they are short and each worker has its own pool.
  - The evidence states workflow tasks aren't the problem anywhere because they're short and each worker has its own pool; the claim asserts that status, which matches.

**Missed**
- The section mentions that the 'context' queue's concurrency was previously 100 against 1 slot, but no claim explicitly states the reason for the change (e.g., slot limitation).
- The table includes a 'Risk' column for each queue, but several claims only reference the risk text without noting that the risk column is separate from the concurrency or design fields.
- The 'sessions' queue's preflight detail mentions a GPU lease; no claim captures that the preflight can load models while a benchmark holds the GPU lease beyond the status claim.
- The 'evaluation' queue's embedder cap sharing detail includes an note that it is 'measured nowhere'; no claim records that the shared cap is unmeasured.
- The 'messaging' queue's risk includes that agents' messages and catch-up would wait behind chat turns; no claim explicitly states that consequence beyond the rule.
- The trailing note 'Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.' is not captured as a standalone claim about workflow tasks.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** For a bounded resource, the resource sets its worker's concurrency.
  - The evidence states that a bounded resource sets its worker's concurrency, and the claim asserts only that part, which is sound.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence states that fast work never shares a queue with slow work, and the claim asserts only that part, which is sound.
- **PASS** In TASK_QUEUES.md, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is equal to that model's slots.
  - The evidence states that every activity calling a model runs on a queue with MaxConcurrentActivities equal to that model's slots (with additional runtime table and 'plus one' details), and the claim asserts only that core relationship, which is sound.
- **PASS** In TASK_QUEUES.md, model slots consist of the values known by the runtime table, such as 4 for chat-perf and 1 for extraction, plus one to keep the next request ready.
  - The evidence states that model slots consist of the runtime table values (chat-perf 4, extraction 1) plus one to keep the next request ready, and the claim asserts that exact description, which is sound.
- **PASS** In TASK_QUEUES.md, writes, notifications, deliveries and sweeps get queues of their own, which are either uncapped or capped by their store.
  - The evidence states that writes, notifications, deliveries and sweeps get their own queues uncapped or capped by their store, and the claim asserts that exact description, which is sound.
- **PASS** In TASK_QUEUES.md, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
  - The evidence states that anything waiting for something else (chat reply, person) waits by signal and never by holding a slot, and the claim asserts that exact rule, which is sound.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** As of 2026-09-27, the `Embed` task for entries and facts is done and uses the `projection-embed` queue, which is capped at 2 concurrent embeddings via `Continuum:Projection:MaxConcurrentEmbeddings`.
  - The evidence states the Embed task is done as of 2026-09-27 and uses the projection-embed queue capped at 2 concurrent embeddings via Continuum:Projection:MaxConcurrentEmbeddings for entries and facts.
- **PASS** In TASK_QUEUES.md, the `projection-embed` queue has no schedule-to-close because it may wait behind a bulk.
  - The evidence explicitly says the projection-embed queue has no schedule-to-close because it may wait behind a bulk.
- **PASS** In TASK_QUEUES.md, the `projection-embed` queue runs behind `Workflow.Patched`.
  - The evidence lists the projection-embed queue as being behind Workflow.Patched.
- **PASS** In TASK_QUEUES.md, the context sweep batch size is 2,000.
  - The evidence reports the context sweep batch size as 2,000.
- **PASS** In TASK_QUEUES.md, the scheduler updates an existing schedule to the current definition instead of leaving it alone so that a changed sweep reaches it.
  - The evidence states the scheduler updates an existing schedule to the current definition so a changed sweep reaches it.
- **PASS** In TASK_QUEUES.md, as of 2026-09-27, both the reconcile and orphan sweep schedules start their sweeps in a `maintenance` queue.
  - The evidence says both reconcile and orphan sweep schedules start their sweeps in a maintenance queue as of 2026-09-27.
- **PASS** In TASK_QUEUES.md, as of 2026-09-27, the sweeps start their repairs on `projection` by name.
  - The evidence mentions the sweeps start their repairs on projection by name.
- **PASS** In TASK_QUEUES.md, the long-term intent for step 1's ingestion workflow is to embed a source's sections in batches rather than using one workflow for each.
  - The evidence states the long‑term intent for step 1’s ingestion workflow is to embed a source’s sections in batches rather than one workflow each.
- **PASS** In TASK_QUEUES.md, the replacement of `AwaitChatReply`'s poll with a signal was built on 2026-09-27 but is not yet run live.
  - The evidence says the replacement was built on 2026-09-27 but is not yet run live.
- **PASS** In TASK_QUEUES.md, the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence says the chat turn signals ChatReplyReady to the conversation workflow named in its prompt.
- **PASS** In TASK_QUEUES.md, the conversation workflow waits on durable timers with a 10-second typing activity between ticks.
  - The evidence says the conversation workflow waits on durable timers with a 10‑second typing activity between ticks.
- **PASS** In TASK_QUEUES.md, the conversation workflow records the reply in one short activity behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence says the conversation workflow records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal").
- **PASS** In TASK_QUEUES.md, no slot is held while a model writes.
  - The evidence states no slot is held while a model writes.
- **PASS** In TASK_QUEUES.md, the turn stays in the chat workflow rather than a child.
  - The evidence says the turn stays in the chat workflow rather than a child.
- **PASS** In TASK_QUEUES.md, chat-model calls on a `model-chat` queue capped at 4 slots were done on 2026-09-27 and proven live at 12:00.
  - The evidence says chat‑model calls on a model‑chat queue capped at 4 slots were done on 2026‑09‑27 and proven live at 12:00.
- **PASS** In TASK_QUEUES.md, `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` run on the `model-chat` queue behind `Workflow.Patched`.
  - The evidence lists ExecuteInference, GenerateResponse, the title, and CallLlm running on the model‑chat queue behind Workflow.Patched.
- **PASS** In TASK_QUEUES.md, the `model-chat` queue is capped at 4 slots per `Continuum:Workers:ModelChatConcurrency`.
  - The evidence gives the model‑chat queue’s concurrency limit as Continuum:Workers:ModelChatConcurrency with 4 slots.
- **PASS** In TASK_QUEUES.md, the `model-chat` queue is served by one worker composed by the Swarm Worker's host.
  - The evidence says the model‑chat queue is served by one worker composed by the Swarm Worker’s host.
- **PASS** In TASK_QUEUES.md, a queue's activities must all be registered on the worker that polls it.
  - The evidence states a queue’s activities must all be registered on the worker that polls it.
- **PASS** In TASK_QUEUES.md, a title is scheduled after its reply, so it waits behind replies and never ahead.
  - The evidence says a title is scheduled after its reply, so it waits behind replies and never ahead.
- **PASS** In TASK_QUEUES.md, visibility improvements were done on 2026-09-27 and proven live.
  - The evidence says visibility improvements were done on 2026‑09‑27 and proven live.
- **PASS** In TASK_QUEUES.md, `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`.
  - The evidence says continuum ops queues (and MCP ops_status’s queues scope) reads each queue’s pollers, backlog, oldest wait and rates from DescribeTaskQueue.
- **PASS** In TASK_QUEUES.md, `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence says continuum ops queues exits 1 when work waits with nobody polling.
- **PASS** In TASK_QUEUES.md, `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps.
  - The evidence says continuum ops sweep (ops_sweep) runs the reconcile sweeps now.
- **PASS** In TASK_QUEUES.md, `continuum ops sweep` and `continuum ops queues` replaced the hand-run polls.
  - The evidence says continuum ops sweep and continuum ops queues replaced the hand‑run polls.
- **PASS** In TASK_QUEUES.md, the SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest of the data.
  - The evidence says the SDK’s metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest.
- **PASS** In TASK_QUEUES.md, the GPU lease functionality was done on 2026-09-27 and proven live.
  - The evidence says the GPU lease functionality was done on 2026‑09‑27 and proven live.
- **PASS** In TASK_QUEUES.md, `continuum lease take|release|list` (`lease_*` over MCP) are used for GPU leases.
  - The evidence says continuum lease take|release|list (lease_* over MCP) are used for GPU leases.
- **PASS** In TASK_QUEUES.md, a load, unload, or restart refuses while another owner holds `gpu`.
  - The evidence says a load, unload, or restart refuses while another owner holds gpu.
- **PASS** In TASK_QUEUES.md, the session preflight reports that the `gpu` is busy if another owner holds it.
  - The evidence says the session preflight reports that the gpu is busy if another owner holds it.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via `Continuum__Worker__Roles`, with each instance being its own resource.
  - The evidence states that the AppHost starts the Swarm Worker several times with a role naming queues, each instance its own resource; the claim asserts the same.
- **PASS** The resources created by the AppHost are `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, and `continuum-worker-sessions`.
  - The evidence enumerates the specific resource names created by the AppHost; the claim asserts those are the resources.
- **PASS** The dashboard, the health tree, and the traces show each workload apart, including its restarts and its load.
  - The evidence says the dashboard, health tree, and traces display each workload separately with restarts and load; the claim asserts that.
- **PASS** Today, the dashboard, the health tree, and the traces all read as one app.
  - The evidence states that today the dashboard, health tree, and traces read as one app; the claim asserts that status.
- **PASS** Using many roles with one binary costs no new project.
  - The evidence says using many roles with one binary costs no new project; the claim asserts that.
- **PASS** In TASK_QUEUES.md, a role moves to another machine by starting it there.
  - The evidence says a role moves to another machine by starting it there; the claim asserts that behaviour.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states the Swarm Worker runs every queue in one process; the claim asserts that.
- **PASS** Queues provide each workload its own slots.
  - The evidence says queues give each workload its own slots; the claim asserts that behaviour.
- **PASS** Processes give each workload its own failure, memory, and scaling.
  - The evidence says processes give each workload its own failure, memory and scaling; the claim asserts that behaviour.
- **PASS** In TASK_QUEUES.md, Model workers run only the model-calling queues, with one worker per model host.
  - The evidence defines model workers as running only model-calling queues, one per model host; the claim asserts that definition.
- **PASS** Today there is one Model worker per model host, such as the 5090.
  - The evidence says there is one model worker per model host, currently the 5090; the claim asserts that status.
- **PASS** Each Model worker is capped at its model's slots.
  - The evidence says each model worker is capped at its model's slots; the claim asserts that rule.
- **PASS** In TASK_QUEUES.md, adding a GPU is adding a worker.
  - The evidence implies that adding a GPU (as a model host) adds a worker; the claim asserts that design point.
- **PASS** The store worker handles records, projections' writes, purges, and sweeps.
  - The evidence defines the store worker's purpose as handling records, projections' writes, purges, and sweeps; the claim asserts that purpose.
- **PASS** The store worker is CPU and I/O bound and is uncapped.
  - The evidence states the store worker is CPU and I/O bound and uncapped; the claim asserts that design detail.
- **PASS** The Events Worker handles signals and deliveries and contains no model code.
  - The evidence defines the Events Worker's purpose as handling signals and deliveries with no model code; the claim asserts that purpose.
- **PASS** The Events Worker has no model code.
  - The evidence says the Events Worker has no model code; the claim asserts that status.
- **PASS** Sessions are for Claude Code turns, which run for minutes and spawn processes.
  - The evidence defines sessions as Claude Code turns that run for minutes and spawn processes; the claim asserts that definition.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence says each model worker polls only the queues its model serves; the claim asserts that behaviour.
- **PASS** Each model worker polls only the queues its model serves so the runtime is never offered more than it has slots for.
  - The evidence says model workers poll only their model's queues so the runtime is never offered more than its slots for; the claim asserts that rule.
- **PASS** As of 2026-09-27, the task queues have three roles: `model` (`continuum-swarm-worker`), `ingest` (`continuum-ingest-worker`), and `sessions` (`continuum-sessions-worker`).
  - The evidence states that as of 2026-09-27 the task queues have three roles with those worker names; the claim asserts that status.
- **PASS** After the restart, every queue in the task queues showed exactly one poller.
  - The evidence says after the restart every queue showed exactly one poller; the claim asserts that behaviour.
- **PASS** In the task queues, `model-chat` activities need the model role's registrations in the same process.
  - The evidence says model-chat's activities need the model role's registrations in the same process; the claim asserts that design detail.
- **PASS** In the task queues, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The evidence says extraction with its records and embedding shares the ingest role until a second model host makes the split worth it; the claim asserts that design detail.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** In Task queues, task queue priority is a priority key on an activity that allows a record or a title to jump ahead in one queue.
  - Evidence defines task queue priority as a priority key on an activity enabling a record or title to jump ahead in one queue; claim asserts the same definition.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - Evidence states it is in newer Temporal servers and SDKs; claim asserts this same status.
- **PASS** Whether the dev server and Temporalio support task queue priority is unchecked.
  - Evidence states whether the dev server and Temporalio support it is unchecked; claim asserts this unchecked status.
- **PASS** In Task queues, separate queues work today either way.
  - Evidence states separate queues work today either way; claim asserts this behavioural statement.

