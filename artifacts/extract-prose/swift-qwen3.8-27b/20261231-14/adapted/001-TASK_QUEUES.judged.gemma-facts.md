# Judgement — TASK_QUEUES.md

Extractor `swift-qwen3.8-27b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The Task Queues analysis was written on 2026-09-27.
  - The evidence explicitly provides the date the analysis was written.
- **FAIL** The Task Queues analysis was written after the fact-extraction dogfood run hit the issue of slow work blocking fast work twice in one morning. — wrong kind (should be Status)
  - The evidence describes the timing of the writing, but the claim incorrectly labels this temporal context as the purpose.
- **FAIL** The user requested an analysis of room for improvement on task queues getting blocked by slow activities, noting it is a common recurrence and that not everything needs to be a single worker. — not atomic, wrong kind (should be Status)
  - The claim combines a request and two separate observations from the user into one assertion and uses the incorrect kind.
- **PASS** The Task Queues analysis is based on the code and one live run.
  - The evidence confirms the basis of the analysis.
- **PASS** In the Task Queues analysis, extraction and projection are fixed.
  - The evidence confirms that extraction and projection are fixed.
- **PASS** In the Task Queues analysis, the rest of the items are proposals.
  - The evidence confirms that the rest of the items are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** A worker runs up to 100 activities at once by the SDK's default.
  - The evidence explicitly states the worker's activity capacity and that it is the SDK's default.
- **PASS** A model has a few slots.
  - The evidence explicitly states that a model has a few slots.
- **PASS** When the runtime is oversubscribed, the excess of activities queues inside LM Studio.
  - The evidence describes the consequence of oversubscription: excess activities queueing in LM Studio.
- **PASS** Inside LM Studio, each activity's StartToClose is already running.
  - The evidence confirms that each activity's StartToClose is running in the context of excess queuing in LM Studio.
- **PASS** When the runtime is oversubscribed, a burst times out and retries into the same queue because each activity's StartToClose is already running inside LM Studio.
  - The evidence links the running of StartToClose to the burst timing out and retrying.
- **PASS** Waiting for activities belongs at Temporal, where no StartToClose runs.
  - The evidence provides this prescriptive statement about where waiting should occur.
- **PASS** A task queue serves tasks in order.
  - The evidence states the queue serves in order.
- **PASS** A fast task scheduled after a burst of slow ones waits for all of them because a task queue serves in order.
  - The evidence describes the specific outcome of the FIFO behavior.
- **PASS** Today, 760 fact records were found queued behind 760 extractions, and no fact landed for 13 minutes.
  - The evidence provides the specific stats mentioned in the claim for the current day.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence explicitly states the duration for which a slow activity holds a slot.
- **PASS** When enough slow activities hold slots, the fast activities on the same queue can't get one.
  - The evidence describes the starvation effect when enough slow activities occupy slots.
- **PASS** Queue blocking is found first in schedule-to-start latency per queue, and the queue's backlog.
  - The evidence identifies the metrics used to find queue blocking.
- **PASS** Nothing in Continuum reports schedule-to-start latency or the queue's backlog yet.
  - The evidence states that Continuum does not yet report the two metrics mentioned.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand.
  - The evidence explicitly describes how the dogfood run was monitored.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** A bounded resource sets the concurrency of its worker.
  - The evidence directly states that a bounded resource sets its worker's concurrency, which matches the claim.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence directly states that fast work never shares a queue with slow work, which matches the claim.
- **PASS** Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots.
  - The evidence directly states that model-calling activities run on queues with MaxConcurrentActivities equal to model slots.
- **PASS** In the runtime table, the model slots are 4 for chat-perf, 1 for extraction, plus one to keep the next request ready.
  - The evidence provides the specific slot counts for chat-perf and extraction, as well as the extra slot requirement.
- **PASS** Writes, notifications, deliveries and sweeps get queues of their own, which are uncapped or capped by their store.
  - The evidence directly states the queue assignment and capacity rules for writes, notifications, deliveries, and sweeps.
- **PASS** Anything that waits for something else, such as a chat reply or a person, waits by signal, never by holding a slot.
  - The evidence directly states that waiting for external factors must be done by signal rather than by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In the long term, the ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
  - The claim accurately reflects the 'long term' goal stated in the text.
- **PASS** The chat reply mechanism holds no slot while a model writes.
  - The claim directly matches the statement regarding the chat reply mechanism.
- **PASS** The chat turn stays in the chat workflow rather than a child because it only had to tell its waiter.
  - The claim captures the structural reason provided in the text for why the turn stays in the chat workflow.
- **PASS** One worker serves the `model-chat` queue.
  - The claim correctly identifies that one worker serves the specified queue.
- **PASS** The worker that serves the `model-chat` queue is composed by the Swarm Worker's host.
  - The claim accurately describes the composition of the worker serving the queue.
- **PASS** All activities on a queue must be registered on the worker that polls it, so one worker serves the `model-chat` queue.
  - The claim correctly combines the rule and its consequence as found in the evidence.
- **PASS** Titles are scheduled after their reply, so they wait behind replies and never ahead.
  - The claim accurately describes the scheduling logic for titles.
- **PASS** The `continuum ops sweep` command runs the reconcile sweeps.
  - The claim correctly identifies the function of the `continuum ops sweep` command.
- **PASS** The `continuum ops queues` and `continuum ops sweep` commands replaced the hand-run polls.
  - The claim correctly identifies the status change of the polling process.
- **PASS** The SDK's `temporal_activity_schedule_to_start_latency` metrics go through OpenTelemetry to the same place as the rest.
  - The claim accurately describes the path of the SDK metrics.

**Missed**
- The `projection-embed` queue is behind `Workflow.Patched` and has no schedule-to-close.
- The scheduler now updates existing schedules to the current definition instead of leaving them alone.
- Reconcile and orphan sweeps are moved to a `maintenance` queue and target the `projection` queue by name.
- The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt and uses durable timers with 10-second typing activity.
- `continuum ops queues` reads queue information from `DescribeTaskQueue` and exits 1 if work is waiting without pollers.
- GPU lease load, unload, or restart operations are refused while another owner holds the `gpu`.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint because it all looks like one app externally.
  - The claim accurately reflects Tristan's critique of the visibility consequences of a specific worker configuration.
- **PASS** On 2026-09-27, three roles were built and proven live: model, ingest, and sessions.
  - The evidence explicitly confirms the date and the three specific roles mentioned.
- **PASS** The model, ingest, and sessions roles correspond to continuum-swarm-worker, continuum-ingest-worker, and continuum-sessions-worker.
  - The evidence provides a direct mapping between the roles and their worker names in parentheses.
- **PASS** After the restart on 2026-09-27, every queue showed exactly one poller.
  - The evidence explicitly states that every queue showed one poller after the restart.
- **PASS** Model-chat activities need the model role's registrations in the same process.
  - The evidence directly states the requirement for model-chat's activities.
- **PASS** Extraction shares the ingest role with its records and embedding until a second model host makes the split worth it.
  - The evidence describes the current sharing arrangement and the condition under which it will change.
- **FAIL** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves. — wrong kind (should be Behaviour)
  - The evidence describes the AppHost's action of starting multiple Swarm Workers with role arguments.
- **PASS** The Continuum__Worker__Roles setting names the queues a Swarm Worker role serves.
  - The evidence shows the specific setting name used for assigning queues to roles.
- **PASS** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store, and continuum-worker-sessions.
  - The evidence lists the specific resource names for the different Swarm Worker roles.
- **PASS** The dashboard, the health tree, and the traces show each workload apart, including its restarts and its load.
  - The evidence describes the information provided by the dashboard, health tree, and traces.
- **PASS** Today the dashboard, health tree, and traces all read as one app.
  - The evidence explicitly states that the monitoring tools currently read as a single app.
- **PASS** The one-binary-many-roles design costs no new project.
  - The evidence directly states that this design approach costs no new project.
- **PASS** A role moves to another machine by starting it there.
  - The evidence describes the mechanism for moving a role to a different machine.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence explicitly defines the process structure of the Swarm Worker.
- **PASS** Queues give each workload its own slots.
  - The evidence states that queues provide individual slots for workloads.
- **PASS** Processes give each workload its own failure, memory, and scaling.
  - The evidence states that processes provide individual failure, memory, and scaling.
- **PASS** There is one model worker per model host.
  - The evidence states there is one model worker per model host.
- **PASS** Today the 5090 runs a model worker.
  - The evidence implies the 5090 is the current model host.
- **PASS** Model workers run only the model-calling queues.
  - The evidence states that model workers run only specific queues.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence states that model workers are capped by their model's slots.
- **PASS** Adding a GPU is adding a worker.
  - The evidence directly states that adding a GPU is equivalent to adding a worker.
- **FAIL** The store worker handles records, projections' writes, purges, and sweeps. — wrong kind (should be Behaviour)
  - The evidence lists the specific tasks handled by the store worker.
- **PASS** The store worker is CPU and I/O bound.
  - The evidence explicitly describes the store worker as being CPU and I/O bound.
- **PASS** The store worker is uncapped.
  - The evidence explicitly states that the store worker is uncapped.
- **PASS** The Events Worker exists.
  - The evidence explicitly states that the Events Worker exists.
- **FAIL** The Events Worker handles signals and deliveries. — wrong kind (should be Behaviour)
  - The evidence describes the specific tasks handled by the Events Worker.
- **PASS** The Events Worker contains no model code.
  - The evidence states the Events Worker has no model code.
- **FAIL** The Sessions worker handles Claude Code turns. — wrong kind (should be Behaviour)
  - The evidence links the Sessions worker to Claude Code turns.
- **PASS** Claude Code turns run for minutes.
  - The evidence states that Claude Code turns run for several minutes.
- **PASS** Claude Code turns spawn processes.
  - The evidence states that Claude Code turns spawn processes.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states each model worker polls only the queues its model serves.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence provides the full rule and its consequence regarding the runtime's slot availability.

**Missed**
- The laptop's GPU will eventually serve as a model host.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity that allows a record or a title to jump ahead in one queue.
  - The evidence provides a definition of task queue priority and its effect on queue ordering.
- **PASS** Task queue priority is available in newer Temporal servers and SDKs.
  - The evidence states that task queue priority is included in newer versions of Temporal servers and SDKs.
- **PASS** Whether the dev server and Temporalio support Task queue priority is unchecked.
  - The evidence explicitly mentions that the support status for the dev server and Temporalio is unverified.
- **PASS** Separate queues work today regardless of whether the dev server and Temporalio support Task queue priority.
  - The evidence implies that the functionality of separate queues is independent of the support status of task queue priority.

