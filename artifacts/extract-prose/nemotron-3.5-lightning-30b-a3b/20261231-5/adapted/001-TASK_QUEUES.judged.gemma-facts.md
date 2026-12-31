# Judgement — TASK_QUEUES.md

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** This document was written on 2026-09-27.
  - The evidence explicitly states the date the document was written.
- **FAIL** The user requested analysis of rooms for improvement on task queues getting blocked by slow activities, noting this is a common recurrence, and stated that not everything needs to be a single worker. — wrong kind (should be Purpose)
  - The claim accurately summarizes the specific requests and comments made by the user as quoted in the text.
- **PASS** The status is based on an analysis from the code and one live run.
  - The evidence directly states that the status is derived from a code analysis and a live run.

**Missed**
- Extraction and projection are fixed, while the remaining points are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the task queue system, when a worker runs up to 100 activities at once but a model has only a few slots, the excess queues inside LM Studio where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
  - The claim accurately reflects the text's description of how oversubscription causes timeouts and retries within LM Studio.
- **FAIL** In the task queue system, a task queue serves in FIFO order, so a fast task scheduled after a burst of slow ones waits for all of them to complete, and today found 760 fact records queued behind 760 extractions with no fact landing for 13 minutes. — not atomic
  - The claim combines a general behavioral rule about FIFO queues with a specific historical observation/status instance.
- **PASS** In the task queue system, a slow activity holds one of the worker's slots for its whole run, and enough of them prevent fast activities on the same queue from getting a slot.
  - The claim correctly summarizes the mechanism and result of slot starvation as described in the text.

**Missed**
- Waiting for activities should occur at Temporal because no StartToClose runs there.
- Schedule-to-start latency per queue and queue backlog are the metrics used to identify where a queue is blocking first.
- Continuum does not yet report schedule-to-start latency or queue backlog.
- The dogfood run was monitored manually through Temporal's HTTP API.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today.
  - The evidence directly states the concurrency for the context extraction queue is 2 and was fixed today.
- **PASS** In the context extraction queue, the concurrency was 100 against 1 slot before it was fixed today.
  - The evidence explicitly mentions that the concurrency was previously 100 against 1 slot.
- **PASS** In the context-record queue, the concurrency is 100 today.
  - The evidence shows the concurrency for the context-record queue is 100.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today.
  - The evidence confirms that embedding concurrency in the projection queue is fixed at 2 today.
- **PASS** In the projection queue, the concurrency for non-embedding tasks is 100 today.
  - The evidence states that the concurrency for the rest (non-embedding) tasks in the projection queue is 100.
- **PASS** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded; 761 have failed, and when the embedder loads, retries and sweeps arrive uncapped against it.
  - The evidence details the failed projections and the behavior of retries/sweeps when the embedder loads.
- **PASS** In the projection queue, the context sweep takes 100 per 15 minutes, so about 2 hours for the backlog.
  - The evidence provides the specific rate and total time for the context sweep backlog.
- **PASS** In the inference queue, the concurrency is 100 today.
  - The evidence shows the concurrency for the inference queue is 100.
- **PASS** In the inference queue, chat-perf has 4 slots today.
  - The evidence confirms that chat-perf has 4 slots.
- **PASS** In the chat queue, the concurrency is 100 today.
  - The evidence shows the concurrency for the chat queue is 100.
- **FAIL** In the chat queue, the same 4 slots are shared between chat replies and title generation, so a title waits in the same line as a person's reply. — not standalone
  - The evidence describes the sharing of slots and the waiting behavior, but the claim is not standalone due to the phrase 'the same 4 slots'.
- **PASS** In the agent queue, the concurrency for the model is 1 today.
  - The evidence specifies that there is 1 slot for the model in the agent queue.
- **PASS** In the sessions queue, the concurrency is 100 today.
  - The evidence confirms the concurrency for the sessions queue is 100.
- **PASS** In the recall queue, the concurrency is 4 today, sized to the embedder.
  - The evidence states the recall queue concurrency is 4 and that it is sized to the embedder.
- **PASS** In the evaluation queue, the concurrency is 2 today, sized to the embedder.
  - The evidence confirms the evaluation queue concurrency is 2 and sized to the embedder.
- **PASS** In the task queue system, the embedder's cap is shared, not set once: projection-embed (2, ingest role), recall (4) and evaluation (2) can reach it together, beside every chat turn's recall, which has no cap of its own.
  - The evidence explains how the embedder's capacity is shared across multiple queues.
- **PASS** In the task queue system, the retention sweep sits on the evaluation queue rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection.
  - The evidence describes the placement of the retention sweep and the location of its worker.
- **PASS** In the ingest queue, the concurrency is 4 today, built with the capacity set on 2026-09-27.
  - The evidence confirms the ingest queue concurrency is 4 and notes when the capacity was set.
- **PASS** In the messaging queue, the concurrency is 100 today.
  - The evidence shows the concurrency for the messaging queue is 100.
- **PASS** In the messaging queue, every chat turn on a channel holds a slot for its whole reply; a hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them.
  - The evidence describes the rule regarding slot usage by chat turns and the resulting impact on other messages.

**Missed**
- In the context-record queue, records had previously queued behind extractions.
- The embedder for the projection queue gains nothing from parallel requests.
- In the agent queue, tool calls are mixed.
- In the sessions queue, the preflight can load models while a benchmark holds the card.
- In the evaluation queue, each trial's answer runs on model-chat, one at a time per experiment.
- The suggested fix for the embedder capacity is one embedding queue or an embedder lease.
- Workflow tasks are short and each worker has its own pool.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **FAIL** A bounded resource sets its worker's concurrency. — wrong kind (should be Rule)
  - The text explicitly labels this principle under 'The rule', so it is a Rule rather than a Design description.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence directly states this rule.
- **PASS** In the task queue system, every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots, as known from the runtime table.
  - The evidence describes the mechanics of how model activities are assigned to queues.
- **PASS** The runtime table assigns chat-perf 4 slots and extraction 1 slot for its model queues.
  - The evidence confirms the specific slot counts known by the runtime table.
- **PASS** One slot is kept ready on model queues to keep the next request ready.
  - The evidence specifies that an extra slot is included to ensure readiness.
- **PASS** Writes, notifications, deliveries and sweeps each get their own queue, uncapped or capped by their store.
  - The evidence describes how these specific task types are allocated queues.
- **PASS** In the task queue system, anything that waits for something else, such as a chat reply or a person, waits by signal and never holds a slot.
  - The evidence states a rule regarding how waiting tasks must behave.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In TASK_QUEUES.md, continuum ops queues (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now, replacing the hand-run polls. — not atomic
  - The claim accurately summarizes the text describing the function and implementation of the visibility tools, although it combines two distinct functional descriptions into one claim.

**Missed**
- The `projection-embed` queue is capped at 2 concurrent embeddings and is behind `Workflow.Patched`.
- The context sweep batch size is 2,000 and the scheduler updates existing schedules to the current definition.
- The reconcile and orphan sweeps are moved to a `maintenance` queue.
- Messaging replaces `AwaitChatReply`'s poll with `ChatReplyReady` signals so that no slot is held while a model writes.
- The `model-chat` queue is capped at 4 slots and is served by a single worker.
- The SDK's metrics are sent via OpenTelemetry to the same place as the rest of the visibility tools.
- GPU lease operations refuse load, unload, or restart if another owner holds the `gpu`.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Spinning up multiple workers with role arguments makes for poor visibility from an infrastructure standpoint because it all looks like one app externally. — wrong kind (should be Behaviour)
  - The claim correctly identifies the consequence of the action described in Tristan's quote, though the kind is more accurately 'Behaviour' than 'Purpose'.
- **PASS** The multi-role worker setup was built on 2026-09-27 and proven live.
  - The claim accurately reflects the build date and live status mentioned in the text.
- **PASS** The multi-role worker setup has three roles: model, ingest and sessions.
  - The claim correctly defines the three roles mentioned in the text.
- **PASS** After the restart every queue showed exactly one poller.
  - The claim accurately reports the status of the queues after the restart as stated in the text.
- **PASS** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via Continuum__Worker__Roles, each its own resource.
  - The claim accurately describes the design of how AppHost starts the Swarm Worker.
- **PASS** Each Swarm Worker instance has its own resource named continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store or continuum-worker-sessions.
  - The claim accurately lists the specific resources assigned to the Swarm Worker instances.
- **PASS** The Swarm Worker runs every queue in one process.
  - The claim directly repeats the design fact that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The claim accurately reflects the design property of queues providing slots.
- **PASS** Processes give a workload its own failure, memory and scaling.
  - The claim accurately reflects the design property of processes providing failure, memory, and scaling.
- **PASS** There is one model worker per model host, running only the model-calling queues, each capped at its model's slots.
  - The claim accurately summarizes the design of the model workers as described.
- **PASS** Adding a GPU is adding a worker.
  - The claim accurately states the design principle regarding adding a GPU.
- **PASS** The store worker records, projections' writes, purges and sweeps.
  - The claim accurately identifies the tasks performed by the store worker.
- **PASS** The store worker is CPU and I/O bound, uncapped.
  - The claim accurately describes the design constraints (CPU/IO bound and uncapped) of the store worker.
- **PASS** The Events Worker handles signals and deliveries, with no model code.
  - The claim accurately describes the behaviour and composition of the Events Worker.
- **PASS** Sessions are Claude Code turns, which run for minutes and spawn processes.
  - The claim accurately describes the nature of Sessions as stated.
- **PASS** Each model worker polls only the queues its model serves.
  - The claim accurately states the design of how model workers poll queues.
- **FAIL** So the runtime is never offered more than it has slots for, wherever the work comes from. — not standalone
  - The claim is a fragment that lacks a subject, making it not standalone, even though it correctly identifies the purpose.

**Missed**
- The dashboard, health tree, and traces show each workload's restarts and load, but they all read as one app today.
- A role can be moved to another machine by starting it there.
- model-chat's activities require the model role's registrations to be in the same process.
- Extraction and embedding share the ingest role until a second model host makes the split worthwhile.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence contains a parenthetical definition for task queue priority that matches the claim.
- **PASS** Whether the dev server and Temporalio support task queue priority is unchecked.
  - The evidence explicitly states that support for the dev server and Temporalio is unchecked.
- **PASS** Separate queues work today either way.
  - The evidence states that separate queues work today regardless of the support status.

**Missed**
- Task queue priority is available in newer Temporal servers and SDKs.

