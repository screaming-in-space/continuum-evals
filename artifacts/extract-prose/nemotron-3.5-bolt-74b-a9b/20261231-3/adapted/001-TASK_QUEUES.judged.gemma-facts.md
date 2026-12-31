# Judgement — TASK_QUEUES.md

Extractor `nvidia-nemotron-3.5-bolt-74b-a9b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** TASK_QUEUES.md was written on 2026-09-27.
  - The evidence explicitly provides the date the document was written.
- **FAIL** The user asked for analysis of task queues getting blocked by slow activities and stated that not everything needs to be a single worker. — not atomic, wrong kind (should be Purpose)
  - The evidence contains the specific quotes of the user's request and their statement about workers.
- **PASS** The current status is an analysis of task queues from the code and one live run.
  - The evidence directly states the current status of the analysis.
- **FAIL** In task queues, extraction and projection are fixed, and the rest are proposals. — not atomic
  - The evidence specifies which components are fixed and which are proposals.

**Missed**
- The fact-extraction dogfood run hit the task queues twice in one morning.
- The user noted that task queue blocking is a common recurrence and expressed a desire for proactivity.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states the worker's activity capacity and the SDK default, matching the claim.
- **FAIL** In Continuum, a worker runs up to 100 activities at once but a model has a few slots. — wrong kind (should be Behaviour)
  - The evidence describes both the worker's capacity and the model's capacity, which the claim captures.
- **PASS** In Continuum, excess activities queue inside LM Studio when the runtime is oversubscribed.
  - The evidence, within the context of an oversubscribed runtime, states that excess activities queue in LM Studio.
- **PASS** In Continuum, when excess activities queue inside LM Studio, a burst times out and retries into the same queue.
  - The evidence explicitly states that a burst times out and retries when excess activities are queuing in LM Studio.
- **PASS** In Continuum, waiting belongs at Temporal.
  - The evidence explicitly states that waiting should occur at Temporal.
- **PASS** In Temporal, no StartToClose runs.
  - The evidence states that no StartToClose runs in Temporal.
- **FAIL** In Continuum, a task queue serves in order. — wrong kind (should be Behaviour)
  - The evidence states that a task queue serves in order.
- **PASS** In Continuum, because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence provides both the rule of serving in order and the consequence of fast tasks waiting for slow ones.
- **PASS** Today 760 fact records were queued behind 760 extractions.
  - The evidence provides the specific quantity of fact records queued behind extractions observed today.
- **PASS** Today no fact landed for 13 minutes.
  - The evidence specifies the duration for which no facts landed.
- **PASS** In Continuum, a slow activity holds one of the worker's slots for its whole run.
  - The evidence states that a slow activity holds a worker slot for its entire run.
- **FAIL** In Continuum, when enough slow activities hold worker slots, the fast activities on the same queue can't get one. — wrong kind (should be Behaviour)
  - The evidence describes the consequence that fast activities cannot get a slot when enough slow activities hold them.
- **PASS** In Continuum, blocking is found first in schedule-to-start latency per queue and the queue's backlog.
  - The evidence identifies the specific metrics used to find blocking.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog yet.
  - The evidence confirms that Continuum currently lacks reporting for those specific metrics.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand.
  - The evidence states how the dogfood run was monitored.

**Missed**
- When excess activities queue inside LM Studio, each activity's StartToClose is already running.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** Today workflow tasks are not the problem anywhere because they are short, and each worker has its own pool.
  - The claim accurately reflects the concluding sentence of the section.
- **PASS** Today the context extraction queue has a concurrency of 2, fixed; it was 100 against 1 slot before.
  - The claim matches the data provided in the 'context' queue row.
- **PASS** In the context extraction queue the slow work is ExtractFacts, a Lightning call of 5 to 20 seconds and up to 5 minutes, and there is no fast work now.
  - The claim accurately describes the slow and fast work columns for the context queue.
- **PASS** Today the context-record queue is fixed because records no longer queue behind extractions.
  - The claim accurately reflects the status and reasoning in the 'context-record' risk column.
- **PASS** In the context-record queue there is no slow work and the fast work is RecordFacts with a concurrency of 100.
  - The claim accurately describes the slow/fast work and concurrency for the context-record queue.
- **PASS** Today the projection and projection-embed queues have a concurrency of 2 for embedding, fixed today, and 100 for the rest.
  - The claim accurately summarizes the concurrency information for the projection queues.
- **PASS** In the projection and projection-embed queues the slow work is Embed for entries and facts, the embedder compute-bound, and the orphan sweep of up to 10 minutes, and the fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The claim accurately identifies the slow and fast work for the projection queues.
- **PASS** 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, and 761 have failed.
  - The claim accurately reports the specific numbers and circumstances mentioned in the risk column.
- **PASS** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
  - The claim accurately describes the behavior of the embedder upon loading as stated in the risk column.
- **FAIL** Repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog. — wrong kind (should be Behaviour)
  - The claim is an observation of behavior/status rather than a rule, making the kind incorrect.
- **PASS** The slow work of the projection and projection-embed queues is Embed for entries and facts, the embedder compute-bound, and the orphan sweep of up to 10 minutes, and the fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The claim is a duplicate of claim 7 and is accurate.
- **FAIL** Today the projection and projection-embed queues are fixed and found live: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests; the sweeps wait behind the bulk and repair is slow because the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog. — not atomic
  - The claim is not atomic as it combines status, historical failure data, predicted future behavior, and reasoning for repair speed into one assertion.
- **PASS** The inference queue has a risk of 1 because chat-perf has 4 slots and a burst beyond 4 queues in LM Studio queues in line.
  - The claim accurately represents the risk and its reasoning for the inference queue.
- **PASS** In the inference queue the slow work is ExecuteInference, the chat model streamed for up to 5 minutes, and there is no fast work because the rest are local activities.
  - The claim accurately describes the slow and fast work for the inference queue.
- **PASS** The chat queue has risks 1 and 2 because the same 4 slots are used and a title waits in the same line as a person's reply.
  - The claim accurately describes the risk and its reasoning for the chat queue.
- **PASS** In the chat queue the slow work is GenerateResponse and the title, both model calls, and the fast work is purge activities.
  - The claim accurately describes the slow and fast work for the chat queue.
- **PASS** The agent queue has a risk of 1 for the model because tool calls are mixed.
  - The claim accurately describes the risk and its reasoning for the agent queue.
- **PASS** In the agent queue the slow work is CallLlm and tools that ingest documents, and the fast work is other tools.
  - The claim accurately describes the slow and fast work for the agent queue.
- **PASS** Today the sessions queue has low risk, but the preflight can load models while a benchmark holds the card, the GPU lease below.
  - The claim accurately describes the current risk status for the sessions queue.
- **PASS** In the sessions queue the slow work is RunTurn, a Claude Code CLI turn for up to 20 minutes, and the fast work is Preflight.
  - The claim accurately describes the slow and fast work for the sessions queue.
- **PASS** The recall queue was built on 2026-09-27 with a capacity of 4, sized to the embedder.
  - The claim accurately captures the build date and capacity for the recall queue.
- **PASS** In the recall queue the slow work is RecallCommand, the bot's /recall, one embedding call then the stores, and there is no fast work.
  - The claim accurately describes the slow and fast work for the recall queue.
- **PASS** The evaluation queue was built on 2026-09-28 with a concurrency of 2, sized to the embedder.
  - The claim accurately describes the build date, concurrency, and sizing for the evaluation queue.
- **PASS** In the evaluation queue each trial's answer runs on model-chat, one at a time per experiment.
  - The claim accurately describes the specific behavioral detail about trial answers in the evaluation queue.
- **PASS** The embedder's cap is shared and not set once because projection-embed with a concurrency of 2 in the ingest role, recall with a concurrency of 4, and evaluation with a concurrency of 2 can reach it together, beside every chat turn's recall, which has no cap of its own.
  - The claim accurately describes how the embedder's capacity is shared across different queues.
- **PASS** The fix is one embedding queue or an embedder lease, not a cap per queue, and it is measured nowhere.
  - The claim accurately states the proposed fix and its current measurement status.
- **PASS** The retention sweep sits on the evaluation queue rather than on maintenance because the maintenance worker is built inside Continuum.Workflows.Projection.
  - The claim accurately describes the design reason for the retention sweep's location.
- **PASS** In the evaluation queue the slow work is an experiment's retrieval per trial, one query embedding then the stores, and the trace retention sweep, one DELETE batch per activity, and the fast work is the experiment workflow itself.
  - The claim accurately describes the slow and fast work for the evaluation queue.
- **PASS** The ingest queue was built on 2026-09-27 with a capacity of 4 and has no model call on it.
  - The claim accurately captures the build date, capacity, and model call status for the ingest queue.
- **PASS** In the ingest queue the slow work is IngestCommand, the bot's /ingest, a download and a split, and the fast work is RememberCommand, a few Postgres writes.
  - The claim accurately describes the slow and fast work for the ingest queue.
- **PASS** The messaging queue has a risk of 3 because every chat turn on a channel holds a slot for its whole reply; a hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them.
  - The claim accurately describes the risk level and its reasoning for the messaging queue.
- **PASS** In the messaging queue the slow work is AwaitChatReply, which polls Postgres every 500 ms for up to 15 minutes, and the fast work is deliveries, catch-up, and SendSessionReply.
  - The claim accurately describes the slow and fast work for the messaging queue.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **FAIL** In Continuum Engine's task queues, a bounded resource sets its worker's concurrency. — wrong kind (should be Rule)
  - The evidence states a principle about bounded resources and concurrency, which the claim asserts as a behavior of the engine's task queues.
- **PASS** In Continuum Engine's task queues, fast work never shares a queue with slow work.
  - The evidence explicitly states that fast work never shares a queue with slow work, which the claim repeats as a rule.
- **PASS** In Continuum Engine's task queues, for an activity that calls a model, a queue's `MaxConcurrentActivities` is that model's slots.
  - The evidence defines the relationship between model slots and `MaxConcurrentActivities` for activities calling a model, which the claim asserts as a rule.
- **PASS** In Continuum Engine's task queues, the runtime table knows `chat-perf` as 4 slots and extraction as 1 slot, plus one to keep the next request ready.
  - The evidence provides specific values and a calculation detail known by the runtime table, which the claim asserts as a design detail.
- **PASS** In Continuum Engine's task queues, writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
  - The evidence describes the queue assignment for specific activity types, which the claim asserts as a system behavior.
- **PASS** In Continuum Engine's task queues, anything that waits for something else waits by signal, never by holding a slot.
  - The evidence states that waiting occurs by signal rather than by holding a slot, which the claim asserts as a rule.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** The turn stays in the chat workflow rather than a child.
  - The claim accurately reflects the structural design described in the evidence.
- **PASS** The turn only had to tell its waiter.
  - The claim correctly identifies the action the turn takes as stated in the evidence.
- **FAIL** On 2026-09-27, `Embed` was put on its own queue, `projection-embed`, capped at the embedder's capacity, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it. — wrong kind (should be Status)
  - The claim provides a complete and faithful summary of the implementation details for the Embed queue.
- **PASS** The `Embed` queue has no schedule-to-close because it may wait behind a bulk.
  - The claim correctly states the rule and its associated reason found in the evidence.
- **PASS** Long-term, step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
  - The claim is a direct and faithful extraction of the long-term intention.
- **FAIL** On 2026-09-27, proven live, `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. — not atomic
  - The claim is not atomic because it combines the descriptions of two different tools: 'continuum ops queues' and 'continuum ops sweep'.
- **FAIL** The Visibility change replaced the hand-run polls. — wrong kind (should be Status)
  - The claim accurately captures the transition described in the evidence.
- **PASS** The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
  - The claim accurately describes the path of the metrics as stated in the evidence.
- **FAIL** On 2026-09-27, proven live, `continuum lease take|release|list` (`lease_*` over MCP) was added for the GPU lease, and a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy. — not atomic
  - The claim is not atomic because it combines the addition of commands with two distinct resulting behaviors.

**Missed**
- The context sweep's batch was raised to 2,000.
- The scheduler now updates an existing schedule to the current definition.
- Reconcile and orphan sweeps start their sweeps in the 'maintenance' queue and their repairs on 'projection' by name.
- The chat turn signals 'ChatReplyReady' to the conversation workflow named in its prompt.
- The conversation workflow waits on durable timers with a 10-second typing activity between ticks.
- The chat reply is recorded in one short activity behind 'Workflow.Patched("chat-reply-by-signal")'.
- No slot is held while a model writes during the chat reply process.
- The 'model-chat' queue includes 'ExecuteInference', 'GenerateResponse', the title, and 'CallLlm'.
- The 'model-chat' queue is capped at 4 slots.
- The 'model-chat' queue is served by one worker, the Swarm Worker's host.
- Titles are scheduled after replies so they wait behind them.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Multiple workers with role arguments look like one app externally, whereas starting one worker per role shows each workload apart in the dashboard, the health tree and the traces. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The evidence only describes the poor visibility of role-argument workers, while the claim includes a contrast regarding the visibility of role-based workers.
- **PASS** On 2026-09-27, the model, ingest and sessions roles were built and proven live as the continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker workers.
  - The evidence explicitly states the roles, the date, and the worker names.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence directly states that after the restart every queue showed one poller.
- **FAIL** `Model-chat`'s activities need the model role's registrations in the same process. — wrong kind (should be Design)
  - The evidence confirms that model-chat's activities require model role registrations in the same process.
- **FAIL** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it. — wrong kind (should be Status)
  - The evidence confirms that extraction and embedding share the ingest role under the current condition.
- **PASS** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`).
  - The evidence confirms the AppHost starts the Swarm Worker with a role.
- **PASS** Each instance the AppHost starts of the Swarm Worker has its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
  - The evidence lists the specific resources for each Swarm Worker instance started by the AppHost.
- **PASS** The dashboard, the health tree and the traces show each workload apart, its restarts and its load.
  - The evidence confirms what the dashboard, health tree, and traces show.
- **PASS** Today the dashboard, the health tree and the traces all read as one app.
  - The evidence confirms that the dashboard, health tree, and traces currently read as one app.
- **PASS** Starting one worker per role costs no new project.
  - The evidence states that the 'one binary, many roles' approach costs no new project.
- **PASS** A role moves to another machine by starting it there.
  - The evidence confirms that a role can move to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence directly states that the Swarm Worker runs every queue in one process.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence confirms that processes provide workloads with their own failure, memory, and scaling.
- **PASS** There is one model worker per model host.
  - The evidence states there is one model worker per model host.
- **PASS** Model workers run only the model-calling queues.
  - The evidence confirms model workers only run model-calling queues.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence confirms each model worker is capped at its model's slots.
- **FAIL** Adding a GPU is adding a worker. — wrong kind (should be Design)
  - The evidence states that adding a GPU is equivalent to adding a worker.
- **PASS** The store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists the tasks handled by the store worker.
- **PASS** The store worker is CPU and I/O bound and uncapped.
  - The evidence states the store worker is CPU and I/O bound and uncapped.
- **PASS** The Events Worker handles signals and deliveries, with no model code.
  - The evidence confirms the Events Worker handles signals and deliveries without model code.
- **PASS** Sessions handle Claude Code turns, which run for minutes and spawn processes.
  - The evidence confirms that Sessions handle Claude Code turns and spawn processes.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence confirms that model workers poll only the queues they serve.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence provides the rule that model workers poll only their served queues and the reason for it.

**Missed**
- Queues give each workload its own slots.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority assigns a priority key to an activity, so a record or a title jumps ahead in one queue.
  - The evidence defines the feature and its effect, which the claim summarizes as a behavior/mechanism.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The evidence states that the feature is available in newer versions, which the claim correctly asserts.
- **PASS** It is unchecked whether the dev server and `Temporalio` here support task queue priority.
  - The evidence states that support for the dev server and Temporalio is unverified, which the claim asserts.
- **PASS** Separate queues work today either way, with or without task queue priority.
  - The evidence says separate queues work regardless of the support status, which the claim accurately paraphrases as 'with or without task queue priority'.

