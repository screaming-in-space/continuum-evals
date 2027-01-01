# Judgement — TASK_QUEUES.md

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The task-queues analysis was written on 2026-09-27.
  - The evidence explicitly provides the date the analysis was written.
- **FAIL** The task-queues analysis was prompted by the fact-extraction dogfood run hitting the problem of task queues being blocked by slow activities twice in one morning. — wrong kind (should be Purpose)
  - The evidence implies the dogfood run prompted the analysis by stating the writing occurred after the run hit the task queues twice.
- **FAIL** The user asked for an analysis of any other room for improvement on task queues getting blocked by slow activities. — wrong kind (should be Purpose)
  - The evidence is a direct quote of the user's request for analysis.
- **FAIL** The user characterized the problem of task queues getting blocked by slow activities as a common recurrence. — wrong kind (should be Purpose)
  - The evidence contains the user's direct characterization of the problem as a common recurrence.
- **FAIL** The user said that not everything needs to be a single worker. — wrong kind (should be Purpose)
  - The evidence is a direct quote of the user's statement regarding single workers.
- **PASS** The task-queues analysis is an analysis based on the code and one live run.
  - The evidence explicitly defines what the analysis is based on.
- **PASS** In the task-queues analysis, extraction and projection are fixed.
  - The evidence explicitly states that extraction and projection are fixed.
- **PASS** In the task-queues analysis, the remaining items beyond extraction and projection are proposals.
  - The evidence explicitly states that the remaining items in the analysis are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** One of the three ways a queue blocks in Continuum Engine is when the runtime is oversubscribed.
  - The evidence is a heading that identifies one of the three ways a queue blocks.
- **PASS** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence explicitly states the number of activities and the default status.
- **PASS** In Continuum Engine, a model has only a few slots.
  - The evidence directly states that a model has a few slots.
- **FAIL** When the runtime is oversubscribed in Continuum Engine, the excess queues inside LM Studio. — unsupported
  - The claim is an incomplete sentence that fails to make a full assertion.
- **PASS** When the runtime is oversubscribed in Continuum Engine, the excess queues inside LM Studio where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
  - The claim describes the causal chain of what happens when the runtime is oversubscribed, as stated in the evidence.
- **PASS** In Continuum Engine, waiting belongs at Temporal, where no StartToClose runs.
  - The evidence specifies where waiting belongs and the condition of that environment.
- **PASS** One of the three ways a queue blocks in Continuum Engine is a FIFO backlog.
  - The evidence is a heading that identifies the second way a queue blocks.
- **PASS** In Continuum Engine, a task queue serves tasks in order.
  - The evidence explicitly states that the task queue serves in order.
- **PASS** In Continuum Engine, a fast task scheduled after a burst of slow ones waits for all of the slow ones because the task queue serves in order.
  - The evidence links the behavior of waiting to the cause of the FIFO order.
- **PASS** Today in Continuum Engine, 760 fact records were queued behind 760 extractions, and no fact landed for 13 minutes.
  - The evidence provides the specific observed counts and time duration for a FIFO backlog.
- **PASS** One of the three ways a queue blocks in Continuum Engine is slot starvation.
  - The evidence is a heading that identifies the third way a queue blocks.
- **PASS** In Continuum Engine, a slow activity holds one of the worker's slots for its whole run.
  - The evidence states the behavior of a slow activity regarding worker slots.
- **PASS** In Continuum Engine, when there are enough slow activities on the same queue, the fast activities on that queue can't get a slot.
  - The evidence describes the consequence of having enough slow activities on a queue.
- **PASS** In Continuum Engine, queue blocking is found first through schedule-to-start latency per queue and the queue's backlog.
  - The evidence explicitly states how queue blocking is first identified.
- **PASS** Nothing in Continuum reports schedule-to-start latency or queue backlog yet.
  - The evidence states that the specified metrics are not currently reported in Continuum.
- **FAIL** The dogfood run was watched through Temporal's HTTP API by hand. — wrong kind (should be Status)
  - The evidence states how the dogfood run was monitored.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** The `context` (extraction) queue uses the Swarm worker.
  - The evidence shows the context (extraction) queue uses the Swarm worker.
- **PASS** The slow task on the `context` (extraction) queue is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
  - The evidence explicitly identifies ExtractFacts as the slow task and provides its duration.
- **PASS** The `context` (extraction) queue has no fast task today.
  - The evidence states there are no fast tasks currently for the context (extraction) queue.
- **PASS** The `context` (extraction) queue has a fixed concurrency of 2.
  - The evidence indicates that the context (extraction) queue concurrency is now fixed at 2.
- **PASS** The `context` (extraction) queue previously had a concurrency of 100 against 1 slot.
  - The evidence notes that the previous concurrency was 100 against 1 slot.
- **PASS** The risk of the `context` (extraction) queue is fixed.
  - The evidence states the risk for this queue is fixed.
- **PASS** The `context-record` queue uses the Swarm worker.
  - The evidence shows the context-record queue uses the Swarm worker.
- **PASS** The `context-record` queue has no slow task.
  - The evidence shows no slow tasks are listed for the context-record queue.
- **PASS** The fast task on the `context-record` queue is `RecordFacts`.
  - The evidence identifies RecordFacts as the fast task for this queue.
- **PASS** The `context-record` queue has a concurrency of 100.
  - The evidence shows the context-record queue has a concurrency of 100.
- **PASS** The risk of the `context-record` queue is fixed today.
  - The evidence states the risk for this queue was fixed today.
- **PASS** Before the fix, `context-record` records had queued behind extractions.
  - The evidence specifies that records had queued behind extractions before the fix.
- **PASS** The `projection` and `projection-embed` queues use the Swarm worker.
  - The evidence shows both projection queues use the Swarm worker.
- **PASS** The slow tasks on the `projection` / `projection-embed` queues are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
  - The evidence lists Embed and the orphan sweep as the slow tasks.
- **PASS** The fast tasks on the `projection` / `projection-embed` queues are Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The evidence lists the fast tasks for these queues.
- **PASS** The `projection` / `projection-embed` queues have a concurrency of 2 for embedding (fixed today) and 100 for the rest.
  - The evidence details the different concurrency levels for embedding and other tasks.
- **PASS** The live risk on `projection` / `projection-embed` was that 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when the embedder loads the retries and sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
  - The evidence describes the specific live risk found for the projection queues.
- **PASS** Repair of the `projection` / `projection-embed` backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for the backlog.
  - The evidence provides the details regarding the slow repair of the backlog.
- **PASS** The `inference` queue uses the Swarm worker.
  - The evidence shows the inference queue uses the Swarm worker.
- **PASS** The slow task on the `inference` queue is `ExecuteInference`, a streamed chat model call that takes up to 5 min.
  - The evidence identifies ExecuteInference as the slow task and its characteristics.
- **PASS** The `inference` queue has no fast tasks; the rest are local activities.
  - The evidence indicates there are no fast tasks on the inference queue, only local activities.
- **PASS** The `inference` queue has a concurrency of 100.
  - The evidence shows the inference queue has a concurrency of 100.
- **PASS** The risk on the `inference` queue is that `chat-perf` has only 4 slots, so a burst beyond 4 queues in LM Studio.
  - The evidence describes the risk regarding the 4 slots in chat-perf.
- **PASS** The `chat` queue uses the Swarm worker.
  - The evidence shows the chat queue uses the Swarm worker.
- **PASS** The slow tasks on the `chat` queue are `GenerateResponse` and the title, both model calls.
  - The evidence lists GenerateResponse and the title as the slow tasks.
- **PASS** The fast tasks on the `chat` queue are purge activities.
  - The evidence identifies purge activities as the fast tasks.
- **PASS** The `chat` queue has a concurrency of 100.
  - The evidence shows the chat queue has a concurrency of 100.
- **PASS** The risk on the `chat` queue is that `chat` and `chat-perf` share the same 4 slots, so a title waits in the same line as a person's reply.
  - The evidence explains the risk of sharing 4 slots between chat and chat-perf.
- **PASS** The `agent` queue uses the Swarm worker.
  - The evidence shows the agent queue uses the Swarm worker.
- **PASS** The slow tasks on the `agent` queue are `CallLlm` and tools that ingest documents.
  - The evidence identifies CallLlm and tool ingest as the slow tasks.
- **PASS** The fast tasks on the `agent` queue are the other tools.
  - The evidence identifies other tools as the fast tasks.
- **PASS** The `agent` queue has a concurrency of 100.
  - The evidence shows the agent queue has a concurrency of 100.
- **PASS** The risk on the `agent` queue is risk 1 for the model; tool calls are mixed.
  - The evidence describes the risk for the agent queue.
- **PASS** The `sessions` queue uses the Swarm worker.
  - The evidence shows the sessions queue uses the Swarm worker.
- **PASS** The slow task on the `sessions` queue is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
  - The evidence identifies RunTurn as the slow task and its duration.
- **PASS** The fast task on the `sessions` queue is `Preflight`.
  - The evidence identifies Preflight as the fast task.
- **PASS** The `sessions` queue has a concurrency of 100.
  - The evidence shows the sessions queue has a concurrency of 100.
- **PASS** The risk on the `sessions` queue is low today; the preflight can load models while a benchmark holds the card (the GPU lease).
  - The evidence describes the risk related to the preflight and the GPU lease.
- **PASS** The `recall` queue uses the Swarm (model) worker.
  - The evidence shows the recall queue uses the Swarm (model) worker.
- **PASS** The slow task on the `recall` queue is `RecallCommand`, the bot's `/recall`, which does one embedding call then queries the stores.
  - The evidence identifies RecallCommand as the slow task and its operation.
- **PASS** The `recall` queue has no fast task.
  - The evidence shows there are no fast tasks for the recall queue.
- **PASS** The `recall` queue has a concurrency of 4, sized to the embedder.
  - The evidence shows the recall queue concurrency is 4, sized to the embedder.
- **PASS** The `recall` queue was built with the capacity set on 2026-09-27.
  - The evidence states the recall queue was built with the capacity set on 2026-09-27.
- **PASS** The `evaluation` queue uses the Swarm (model) worker.
  - The evidence shows the evaluation queue uses the Swarm (model) worker.
- **PASS** The slow tasks on the `evaluation` queue are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
  - The evidence identifies the slow tasks for the evaluation queue.
- **PASS** The fast tasks on the `evaluation` queue are the experiment workflow itself.
  - The evidence identifies the experiment workflow itself as the fast task.
- **PASS** The `evaluation` queue has a concurrency of 2, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment.
  - The evidence details the evaluation queue's concurrency and the per-experiment constraint.
- **PASS** The `evaluation` queue was built on 2026-09-28.
  - The evidence states the evaluation queue was built on 2026-09-28.
- **PASS** The embedder's cap is shared, not set once.
  - The evidence states that the embedder's cap is shared and not set once.
- **PASS** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own.
  - The evidence describes which queues can reach the embedder's cap and notes the exception for chat turn's recall.
- **PASS** The shared embedder cap has been measured nowhere.
  - The evidence states the shared embedder cap has not been measured.
- **PASS** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
  - The evidence proposes a fix for the shared embedder cap.
- **PASS** The trace retention sweep sits on the `evaluation` queue rather than on `maintenance`, because the `maintenance` worker is built inside `Continuum.Workflows.Projection`.
  - The evidence explains why the trace retention sweep is on the evaluation queue instead of maintenance.
- **PASS** The `ingest` queue uses the Swarm (ingest) worker.
  - The evidence shows the ingest queue uses the Swarm (ingest) worker.
- **PASS** The slow task on the `ingest` queue is `IngestCommand`, the bot's `/ingest`, which does a download and a split.
  - The evidence identifies IngestCommand as the slow task for the ingest queue.
- **PASS** The fast task on the `ingest` queue is `RememberCommand`, which does a few Postgres writes.
  - The evidence identifies RememberCommand as the fast task for the ingest queue.
- **PASS** The `ingest` queue has a concurrency of 4.
  - The evidence shows the ingest queue has a concurrency of 4.
- **PASS** The `ingest` queue was built with the capacity set on 2026-09-27.
  - The evidence states the ingest queue was built with the capacity set on 2026-09-27.
- **PASS** The `ingest` queue has no model call on it.
  - The evidence states there are no model calls on the ingest queue.
- **PASS** The `messaging` queue uses the Events worker.
  - The evidence shows the messaging queue uses the Events worker.
- **PASS** The slow task on the `messaging` queue is `AwaitChatReply`, which polls Postgres every 500 ms for up to 15 min.
  - The evidence identifies AwaitChatReply as the slow task and its duration/polling rate.
- **PASS** The fast tasks on the `messaging` queue are deliveries, catch-up, and `SendSessionReply`.
  - The evidence identifies deliveries, catch-up, and SendSessionReply as fast tasks.
- **PASS** The `messaging` queue has a concurrency of 100.
  - The evidence shows the messaging queue has a concurrency of 100.
- **PASS** The risk on the `messaging` queue is that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
  - The evidence describes the risk regarding chat turns holding slots and blocking other messages.
- **PASS** Workflow tasks are not the problem on any queue, because they are short and each worker has its own pool.
  - The evidence states that workflow tasks are not the problem because they are short and use separate worker pools.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** In task queues, a bounded resource sets its worker's concurrency to match that resource's capacity.
  - The evidence states that a bounded resource sets worker concurrency, which the claim asserts using 'capacity' as a synonym for the bound.
- **PASS** In task queues, fast work never shares a queue with slow work.
  - The evidence explicitly states that fast work and slow work do not share queues, which the claim asserts.
- **PASS** In task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is set to that model's slots.
  - The evidence states that activities calling a model use a queue with concurrency equal to the model's slots, which the claim asserts.
- **PASS** In the runtime table, `chat-perf` has 4 slots, extraction has 1 slot, and one extra slot is kept to keep the next request ready.
  - The evidence provides specific slot counts and a buffer for certain models, which the claim describes.
- **PASS** In task queues, writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
  - The evidence describes how specific task types (writes, notifications, etc.) are assigned queues and how they are capped.
- **PASS** In task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
  - The evidence describes the waiting mechanism as being via signal rather than holding a slot, which the claim asserts.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** The Projection change was already live before the listed sub-items were applied. — unfaithful
  - The evidence states that Projection was live, but the claim incorrectly asserts that the 'change' was live before the sub-items were applied.
- **FAIL** The `projection-embed` queue was created for embedding work on 2026-09-27. — wrong kind (should be Status)
  - The evidence states that the projection-embed queue was done on 2026-09-27 for entries and facts, supporting the claim.
- **PASS** The `Continuum:Projection:MaxConcurrentEmbeddings` setting caps embedding concurrency at 2.
  - The evidence explicitly shows the setting value is 2.
- **PASS** The projection-embed queue handles embedding work for both entries and facts.
  - The evidence states the queue is for entries and facts.
- **PASS** The projection-embed queue is behind `Workflow.Patched`.
  - The evidence states the queue is behind Workflow.Patched.
- **PASS** The projection-embed queue has no schedule-to-close on it.
  - The evidence states there is no schedule-to-close on the queue.
- **PASS** The projection-embed queue has no schedule-to-close because it may wait behind a bulk operation.
  - The evidence provides the reason that it may wait behind a bulk.
- **FAIL** The context sweep's batch size was raised to 2,000. — wrong kind (should be Status)
  - The evidence states the batch size was raised to 2,000.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence describes the scheduler's behavior of updating existing schedules.
- **PASS** The live context sweep schedule carries a batch size of 2,000.
  - The evidence confirms the live schedule carries a batch size of 2,000.
- **FAIL** Both the reconcile and orphan sweeps start on the `maintenance` queue, as read back from the live schedule. — wrong kind (should be Behaviour)
  - The evidence states both schedules start their sweeps on the maintenance queue.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - The evidence states the sweeps start repairs on projection by name.
- **PASS** In the long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
  - The evidence describes the long-term intention for the ingestion workflow.
- **PASS** In the Messaging signal-based chat reply design, no slot is held while a model writes.
  - The evidence explicitly states that no slot is held while a model writes.
- **PASS** The chat turn stays in the chat workflow rather than running as a child workflow, because it only had to tell its waiter.
  - The evidence states the turn stays in the chat workflow rather than a child for the reason given.
- **PASS** One worker serves the model-chat queue, composed by the Swarm Worker's host.
  - The evidence states that one worker serves the queue and is composed by the Swarm Worker's host.
- **PASS** A queue's activities must all be registered on the worker that polls the queue.
  - The evidence provides this requirement as the reason why the worker composition is necessary.
- **PASS** Titles share the `model-chat` queue with other chat-model calls.
  - The evidence states that titles share 'it' (the model-chat queue).
- **PASS** A title is scheduled after its reply, so it waits behind replies on the model-chat queue, never ahead of them.
  - The evidence explains that a title is scheduled after its reply, causing it to wait behind replies.
- **FAIL** `continuum ops sweep` (and `ops_sweep` over MCP) runs the reconcile sweeps. — unfaithful
  - The evidence does not state that the 'ops_sweep' name is the MCP version, making the claim unfaithful.
- **FAIL** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls. — wrong kind (should be Status)
  - The evidence states that 'they' (the tools mentioned) replaced the hand-run polls.
- **PASS** The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest of the metrics.
  - The evidence states that the SDK's metrics go through OpenTelemetry to the same place as the rest.

**Missed**
- continuum ops queues reads pollers, backlog, oldest wait, and rates from DescribeTaskQueue.
- continuum ops queues exits 1 when work waits with nobody polling.
- The chat turn signals ChatReplyReady to the conversation workflow named in its prompt.
- The conversation workflow waits on durable timers with a 10-second typing activity between ticks.
- The chat reply is recorded in one short activity behind Workflow.Patched("chat-reply-by-signal").
- A load, unload, or restart refuses while another owner holds the gpu.
- The session preflight reports the gpu is busy.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Running multiple workers with arguments for role etc. creates poor visibility from an infrastructure standpoint, because it all looks like one app externally. — wrong kind (should be Design)
  - The evidence is a direct quote stating that spinning up multiple workers with arguments causes poor visibility because they look like one app.
- **PASS** Three worker roles were built and proven live on 2026-09-27: model (continuum-swarm-worker), ingest (continuum-ingest-worker), and sessions (continuum-sessions-worker).
  - The evidence explicitly lists the three roles built and proven live on the specified date.
- **PASS** After the restart of the three worker roles, every queue showed exactly one poller.
  - The evidence states that after the restart, every queue showed exactly one poller.
- **PASS** The three-role split is coarser than the five-role split because model-chat's activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The evidence explains that the current three-role setup is coarser than the five-role setup for specific process-sharing reasons.
- **PASS** The design principle for worker deployment is one binary with many roles.
  - The evidence explicitly states 'One binary, many roles' as the heading/principle.
- **PASS** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via Continuum__Worker__Roles, each its own resource.
  - The evidence describes how the AppHost starts workers with roles via a specific configuration key.
- **PASS** The five Swarm Worker resources are continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store, and continuum-worker-sessions.
  - The evidence lists the five specific resource names mentioned.
- **PASS** The one-binary-many-roles design enables the dashboard, the health tree, and the traces to show each workload apart, including its restarts and its load, where today they all read as one app.
  - The evidence confirms that the new design allows the dashboard and traces to show workloads separately.
- **PASS** The one-binary-many-roles design costs no new project.
  - The evidence states that the approach costs no new project.
- **PASS** In the one-binary-many-roles design, a role moves to another machine by starting it there.
  - The evidence states that a role can move to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence explicitly states the Swarm Worker runs every queue in one process.
- **PASS** Queues give each workload its own slots.
  - The evidence explicitly states that queues give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory, and scaling.
  - The evidence explicitly states that processes provide failure, memory, and scaling for workloads.
- **PASS** The worker split follows the resources.
  - The evidence indicates that the split is based on following the resources.
- **PASS** Model workers are one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
  - The evidence provides a detailed definition of model workers including their count, purpose, and constraints.
- **PASS** The 5090 is the model host today.
  - The evidence identifies the 5090 as the current model host.
- **PASS** Adding a GPU means adding a worker.
  - The evidence states that adding a GPU is equivalent to adding a worker.
- **PASS** The store worker handles records, projections' writes, purges, and sweeps.
  - The evidence lists the specific tasks handled by the store worker.
- **PASS** The store worker is CPU and I/O bound, and uncapped.
  - The evidence states the store worker is CPU/IO bound and uncapped.
- **PASS** The Events Worker handles signals and deliveries, with no model code.
  - The evidence states the Events Worker handles signals/deliveries and contains no model code.
- **PASS** The Events Worker exists.
  - The evidence explicitly notes that the Events Worker exists.
- **PASS** The Sessions worker handles Claude Code turns, which run for minutes and spawn processes.
  - The evidence describes the Sessions worker as handling Claude Code turns which are long-running.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states each model worker polls only its served queues.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence explains that polling only served queues ensures the runtime is not over-offered work.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The claim correctly identifies the definition provided in the parenthetical text of the evidence.
- **PASS** Task queue priority is available in newer Temporal servers and SDKs.
  - The evidence states priority 'is in' newer servers/SDKs, which implies availability.
- **PASS** Whether the dev server and Temporalio support task queue priority is unchecked.
  - The claim accurately reflects the evidence stating that support for the dev server and Temporalio is unchecked.
- **PASS** Separate queues work today regardless of whether the dev server and Temporalio support task queue priority.
  - The claim correctly interprets 'either way' in the context of the preceding sentence regarding the unchecked support status.

