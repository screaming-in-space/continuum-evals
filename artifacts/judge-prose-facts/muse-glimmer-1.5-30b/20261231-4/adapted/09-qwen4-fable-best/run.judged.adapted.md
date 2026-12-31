# Judgement — 2-fable

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **FAIL** TASK_QUEUES.md was written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. — not standalone
  - The evidence gives the 2026-09-27 date and the twice-hit trigger exactly as claimed, but the claim retains the unresolved pronoun "it" for the problem, so it cannot be read alone.
- **FAIL** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities. — wrong kind (should be Purpose)
  - The quoted user request matches the claim's analysis request in full and the claim adds no scope, condition, or certainty beyond it.
- **FAIL** The user says task queues getting blocked by slow activities is a common recurrence. — wrong kind (should be Status)
  - The evidence's "common recurrence" refers in context to task queues blocked by slow activities, which the claim states fully and without added strength.
- **FAIL** The user wishes the assistant were proactive about task queues getting blocked by slow activities like the user is. — wrong kind (should be Intent)
  - The evidence expresses a wish for proactive action in context about slow-activity blocking, which the claim restates attributed to the user and fully qualified.
- **FAIL** Not everything needs to be a single worker. — unfaithful, not standalone
  - The quoted remark is made in the task-queue worker context, but the claim universalises "everything" without that domain qualifier, so it generalises beyond the evidence and leaves its scope undefined.
- **FAIL** The status of the task-queue document is an analysis from the code and one live run. — wrong kind (should be Status)
  - The evidence labels the document under Status as an analysis from the code and one live run, so the claim describes its current basis rather than defining a term.
- **FAIL** In the task-queue document, extraction and projection are fixed (below). — wrong kind (should be Status)
  - The evidence states extraction and projection are fixed below, which is a present fact about the document rather than a choice between alternatives.
- **FAIL** In the task-queue document, the rest are proposals. — not standalone, wrong kind (should be Status)
  - The evidence states the remainder are proposals, a present classification rather than a decision, but "the rest" is unresolved without the preceding fixed items.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum's task queues, the first of the three ways a queue blocks is that the runtime is oversubscribed.
  - The evidence lists the runtime being oversubscribed as item 1, supporting the claim that it is the first of the three blocking ways.
- **PASS** In Continuum's task queues, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states a worker runs up to 100 activities at once, identified as the SDK's default.
- **PASS** In Continuum's task queues, a model has only a few slots.
  - The evidence directly states a model has a few slots, which the claim restates without adding a new fact.
- **PASS** In Continuum's task queues, when the runtime is oversubscribed the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence states excess queues inside LM Studio with StartToClose already running, matching the claim in the oversubscription context.
- **PASS** Because activities queued inside LM Studio each have StartToClose already running, a burst times out and retries into the same queue.
  - The evidence gives the LM Studio queuing with StartToClose running and the resulting timeout and retry into the same queue, matching the claim's cause and effect.
- **PASS** In Continuum's task queues, waiting belongs at Temporal rather than inside LM Studio when the runtime is oversubscribed.
  - In the paragraph contrasting LM Studio queuing with waiting at Temporal, the evidence states waiting belongs at Temporal, supporting the stated placement choice.
- **PASS** No StartToClose runs at Temporal.
  - The evidence's where clause states no StartToClose runs at Temporal, which the claim restates directly.
- **PASS** In Continuum's task queues, a FIFO backlog is the second of the three ways a queue blocks.
  - The evidence lists FIFO backlog as item 2, supporting the claim that it is the second of the three blocking ways.
- **PASS** In Continuum's task queues, a task queue serves in order.
  - The evidence directly states a task queue serves in order.
- **PASS** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of the slow ones.
  - The evidence states in-order service causes a later fast task to wait for all preceding slow ones, matching the claim.
- **PASS** Today, 760 fact records were found queued behind 760 extractions in Continuum's task queues.
  - The evidence reports found today that 760 fact records were queued behind 760 extractions, matching the claim.
- **PASS** Today, during the FIFO backlog found in Continuum's task queues, no fact landed for 13 minutes.
  - The evidence reports found today that no fact landed for 13 minutes, matching the claim in the FIFO backlog context.
- **PASS** In Continuum's task queues, slot starvation is the third of the three ways a queue blocks.
  - The evidence lists slot starvation as item 3, supporting the claim that it is the third of the three blocking ways.
- **PASS** In Continuum's task queues, a slow activity holds one of the worker's slots for its whole run.
  - The evidence directly states a slow activity holds one of the worker's slots for its whole run.
- **PASS** When enough slow activities hold slots, the fast activities on the same queue can't get a slot.
  - The evidence states that enough slow activities leave fast activities on the same queue unable to get a slot, matching the claim.
- **PASS** In Continuum's task queues, queue blocking is found first in schedule-to-start latency per queue and the queue's backlog.
  - The evidence states blocking is found first in schedule-to-start latency per queue and the queue's backlog, matching the claim.
- **PASS** Nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog yet.
  - The evidence states nothing in Continuum reports either measure yet, matching the claim's status.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand.
  - The evidence directly states the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In the in-order list of task-queue changes, the first item is the Projection change, which the list marks as having been live.
  - The heading evidence gives number 1, Projection, and '(it was live)', supporting the claim as written.
- **PASS** In the in-order list of task-queue changes, the change to put `Embed` on its own queue, capped at the embedder's capacity, is done as of 2026-09-27.
  - The evidence explicitly marks the Embed queue change 'done 2026-09-27', supporting the claim.
- **PASS** `Embed` runs on its own queue, named `projection-embed`.
  - The evidence names `projection-embed` as Embed's own queue, supporting the design claim.
- **PASS** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, the embedder's capacity.
  - The evidence gives the cap, the `Continuum:Projection:MaxConcurrentEmbeddings` setting, and its value 2, supporting the claim.
- **PASS** The `projection-embed` queue is for entries and facts.
  - The evidence states the queue setting is 'for entries and facts', supporting the claim.
- **PASS** The change putting `Embed` on its own `projection-embed` queue sits behind `Workflow.Patched`.
  - The evidence states the Embed change is 'behind `Workflow.Patched`', supporting the claim.
- **PASS** The `projection-embed` queue carries no schedule-to-close, because work on it may wait behind a bulk.
  - The evidence states there is no schedule-to-close 'since it may wait behind a bulk', supporting the claim and its reason.
- **PASS** In the in-order list of task-queue changes, the context sweep's batch is 2,000.
  - The evidence gives the context sweep batch as 2,000 and confirms the live schedule carries it, supporting the claim.
- **PASS** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so that a changed sweep reaches it.
  - The evidence states the scheduler updates existing schedules to the current definition so a changed sweep reaches it, supporting the claim.
- **PASS** The live schedule for the context sweep carries the batch of 2,000, checked against the live schedule.
  - The evidence states '(checked: the live schedule carries 2,000)', supporting the claim about the live schedule.
- **PASS** In the in-order list of task-queue changes, the move of the reconcile and orphan sweeps to a `maintenance` queue is done as of 2026-09-27.
  - The evidence marks the maintenance-queue move 'done 2026-09-27', supporting the status claim.
- **PASS** Both the reconcile and orphan schedules start their sweeps on the `maintenance` queue, read back from the live schedule.
  - The evidence states both schedules start their sweeps on the maintenance queue, read back from the live schedule, supporting the claim.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - The evidence states the sweeps start their repairs on `projection` by name, supporting the claim.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
  - The evidence gives the long-term batching intent for step 1's ingestion workflow, and the claim retains the 'long term' qualifier.
- **PASS** In the in-order list of task-queue changes, the Messaging change that replaces `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and has not yet been run live.
  - The evidence states the Messaging change was 'built 2026-09-27, not yet run live', supporting the claim.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence states the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, supporting the claim.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks.
  - The evidence states the conversation workflow waits on durable timers with a 10-second typing activity between ticks, supporting the claim.
- **PASS** The conversation workflow records the reply in one short activity.
  - The evidence states the workflow records the reply in one short activity, supporting the claim.
- **PASS** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the change behind `Workflow.Patched("chat-reply-by-signal")`, supporting the claim.
- **PASS** In the in-order list of task-queue changes, no slot is held while a model writes.
  - The quoted sentence states 'No slot is held while a model writes', supporting the claim as written.
- **PASS** The chat turn stays in the chat workflow rather than a child, because it only had to tell its waiter.
  - The evidence gives the choice to keep the turn in the chat workflow rather than a child and its reason, supporting the decision claim.
- **PASS** In the in-order list of task-queue changes, the move of chat-model calls onto a `model-chat` queue capped at `chat-perf`'s 4 slots is done as of 2026-09-27 and was proven live at 12:00.
  - The evidence marks the model-chat change 'done 2026-09-27, proven live at 12:00' with the 4-slot cap, supporting the claim.
- **PASS** The `model-chat` change was proven live with four Gateway inferences, and each history records the patch and `ExecuteInference` on `model-chat`.
  - The evidence states four Gateway inferences proved it live and each history records the patch and `ExecuteInference` on `model-chat`, supporting the claim.
- **FAIL** `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue. — wrong kind (should be Design)
  - The evidence places those activities on `model-chat`, but running on a queue is placement/design rather than behaviour, so the kind is wrong though the content is sound.
- **PASS** The `model-chat` queue is configured by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, at 4.
  - The evidence gives `ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, and 4 for the model-chat queue, supporting the claim.
- **PASS** The chat-model calls change sits behind `Workflow.Patched`.
  - The evidence states the chat-model change is behind `Workflow.Patched`, supporting the claim.
- **PASS** One worker serves the `model-chat` queue, and that worker is composed by the Swarm Worker's host.
  - The evidence states one worker serves the queue and is composed by the Swarm Worker's host, supporting the claim.
- **PASS** All of a queue's activities must be registered on the worker that polls it.
  - The evidence states a queue's activities must all be registered on the worker that polls it, supporting the rule claim.
- **PASS** Titles share the `model-chat` queue.
  - The evidence states titles share the model-chat queue, supporting the claim.
- **PASS** A title is scheduled after its reply, so the title waits behind replies and never ahead of them.
  - The evidence states a title is scheduled after its reply, so it waits behind replies and never ahead, supporting the claim.
- **PASS** In the in-order list of task-queue changes, the Visibility item is done as of 2026-09-27 and proven live.
  - The evidence marks Visibility 'done 2026-09-27, proven live', supporting the status claim.
- **PASS** `continuum ops queues` reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence states `continuum ops queues` reads pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, supporting the claim.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence states the queue command exits 1 when work waits with nobody polling, supporting the claim.
- **PASS** MCP `ops_status`'s `queues` scope reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence includes MCP `ops_status`'s `queues` scope in the reading from `DescribeTaskQueue`, supporting the claim.
- **PASS** `continuum ops sweep`, called `ops_sweep` over MCP, runs the reconcile sweeps now.
  - The evidence states `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now, supporting the claim.
- **PASS** The `continuum ops queues` and `continuum ops sweep` commands replaced the hand-run polls.
  - The evidence states the two commands 'replaced the hand-run polls', supporting the status claim.
- **PASS** The SDK's metrics, such as `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - The evidence states the SDK's metrics go through OpenTelemetry to the same place as the rest, supporting the claim.
- **PASS** In the in-order list of task-queue changes, the GPU lease item is done as of 2026-09-27 and proven live.
  - The evidence marks the GPU lease 'done 2026-09-27, proven live', supporting the status claim.
- **PASS** The GPU lease is provided by `continuum lease take|release|list`, with `lease_*` tools over MCP.
  - The evidence gives `continuum lease take|release|list` and `lease_*` over MCP, supporting the claim.
- **PASS** A load, unload or restart refuses while another owner holds `gpu`.
  - The evidence states a load, unload or restart refuses while another owner holds `gpu`, supporting the claim.
- **PASS** The session preflight reports `gpu` busy.
  - The evidence states the session preflight reports the held `gpu` busy, supporting the claim.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** Tristan suggests spinning up multiple workers with arguments for role and so on.
  - The quote gives Tristan's suggestion to spin up multiple workers with role arguments, and the claim reports only that suggestion.
- **FAIL** Spinning up multiple workers with arguments for role and so on makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally. — wrong kind (should be Behaviour)
  - The quote states poor visibility and that it all looks like one app externally, which the claim presents as effect and explanation.
- **FAIL** The model, ingest and sessions roles were built on 2026-09-27 and are proven live. — not atomic
  - The evidence gives both the 2026-09-27 build date and proven-live status, but those answer when it was built and whether it is proven as separate questions.
- **PASS** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The evidence lists the three roles alongside the three named workers in corresponding order, supporting the claimed mapping.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence directly states that after the restart every queue showed exactly one poller.
- **PASS** The built roles are coarser than the five below because model-chat's activities need the model role's registrations in the same process.
  - The evidence states the built roles are coarser than the five and gives model-chat's need for the model role's registrations in the same process as the reason.
- **PASS** Extraction shares the ingest role, together with extraction's records and embedding, until a second model host makes the split worth it.
  - The evidence states extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
- **PASS** The AppHost starts the Swarm Worker several times, each start given a role naming the queues that start serves.
  - The evidence states the AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
- **PASS** Continuum__Worker__Roles gives each started Swarm Worker a role that names the queues that Swarm Worker serves.
  - The evidence parenthetically ties the role naming the served queues to Continuum__Worker__Roles, supporting the claim about that setting.
- **PASS** The AppHost starts the Swarm Worker as its own resource per role: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence states each start is its own resource and lists the five continuum-worker resources named in the claim.
- **FAIL** The dashboard, the health tree and the traces show each workload apart, along with that workload's restarts and load. — unfaithful, not standalone, wrong kind (should be Intent)
  - The evidence says the dashboard, health tree and traces 'then' show each workload apart with restarts and load, so the claim drops the future conditional qualifier and presents it as present behaviour.
- **PASS** Today the dashboard, the health tree and the traces show all the workloads reading as one app.
  - The evidence states 'where today they all read as one app', directly supporting the claim's present-day status.
- **PASS** The one binary, many roles arrangement costs no new project.
  - The evidence states the arrangement costs no new project, and the claim names that arrangement instead of relying on the pronoun.
- **PASS** A role moves to another machine by starting that role there.
  - The evidence states a role moves to another machine by starting it there, matching the claim.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states verbatim that the Swarm Worker runs every queue in one process.
- **FAIL** Queues already give each workload its own slots. — wrong kind (should be Behaviour)
  - The evidence states queues already give each workload its own slots, which describes what queues provide rather than their internal construction.
- **FAIL** Processes give each workload its own failure, memory and scaling. — wrong kind (should be Behaviour)
  - The evidence states processes give each workload its own failure, memory and scaling, which describes what processes provide.
- **PASS** The split of queues into workers follows the resources.
  - The evidence introduces the following split as the split that follows the resources, supporting the claim about its basis.
- **PASS** Under the resource-following split there is one model worker per model host: the 5090 today and the laptop's GPU later.
  - The evidence states one model worker per model host, with the 5090 today and the laptop's GPU later, preserving both temporal qualifiers.
- **PASS** The model workers run only the model-calling queues.
  - The evidence states model workers run only the model-calling queues, a restriction the claim preserves.
- **PASS** Each model worker is capped at that model worker's model's slots.
  - The evidence states each model worker is capped at its model's slots, matching the claim's cap.
- **PASS** Adding a GPU means adding a worker.
  - The evidence states adding a GPU is adding a worker, which the claim paraphrases as meaning adding a worker.
- **FAIL** The store worker handles records, projections' writes, purges and sweeps. — wrong kind (should be Behaviour)
  - The evidence lists records, projections' writes, purges and sweeps under the store worker, describing what it handles.
- **PASS** The store worker is CPU and I/O bound.
  - The evidence describes the store worker as CPU and I/O bound, matching the claim's characterization.
- **PASS** The store worker is uncapped.
  - The evidence describes the store worker as uncapped, matching the claim.
- **PASS** The Events Worker handles signals and deliveries.
  - The evidence lists signals and deliveries under the Events Worker, describing what it handles.
- **PASS** The Events Worker contains no model code.
  - The evidence states the Events Worker has no model code, matching the claim about its composition.
- **FAIL** Sessions covers Claude Code turns. — wrong kind (should be Behaviour)
  - The evidence places Claude Code turns under Sessions, describing what Sessions covers.
- **FAIL** Claude Code turns run for minutes and spawn processes. — not atomic, wrong kind (should be Behaviour)
  - The evidence gives two separate properties of Claude Code turns, duration and spawning processes, which answer different questions in one claim.
- **PASS** Each model worker polls only the queues that model worker's model serves.
  - The evidence states each model worker polls only the queues its model serves, matching the claim's restriction.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence gives the polling restriction together with its reason that the runtime is never offered more than it has slots for, wherever the work comes from.

**Missed**
- The Events Worker already exists.
- The five-role proposal comprises model-chat, extraction, embedding, store and sessions workers, distinct from the three built roles.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The evidence states agents are a new kind of workload and the claim repeats that classification without addition, so it is sound.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states agents are neither stateless microservices nor run-to-completion batch jobs and the claim repeats that distinction without addition, so it is sound.
- **PASS** Agents accumulate state.
  - The evidence lists accumulate state among agent characteristics and the claim isolates only that characteristic, so it is sound.
- **PASS** Agents need strict isolation.
  - The evidence lists need strict isolation among agent characteristics and the claim isolates only that requirement, so it is sound.
- **PASS** Agents call out to model APIs and tool servers.
  - The evidence lists calling out to model APIs and tool servers and the claim isolates only that behaviour, so it is sound.
- **PASS** Agents can burn money in a loop if nobody is watching.
  - The evidence states agents can burn money in a loop if nobody is watching and the claim repeats that conditional behaviour without addition, so it is sound.
- **PASS** AX gives you three small primitives that handle the characteristics of agents declaratively.
  - The evidence states AX gives three small primitives that handle all of that declaratively and the claim paraphrases all of that as the agent characteristics without addition, so it is sound.
- **PASS** In AX, `Task` is the primitive that lets you run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table row pairs running untrusted agent code in an isolated sandbox with CPU/memory limits with Task and the claim states that mapping, so it is sound.
- **PASS** In AX, `Workspace` is the primitive that pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table row pairs pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm with Workspace and the claim states that mapping, so it is sound.
- **PASS** In AX, `Model` is the primitive that configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The table row pairs configuring which LLM the platform itself uses with credentials from a Kubernetes secret with Model and the claim states that mapping, so it is sound.
- **PASS** In AX, `Gateway` is the primitive you use to decide which hosts an agent can reach.
  - The table row pairs deciding which hosts an agent can reach with Gateway and the claim states only that part of the mapping, so it is sound.
- **PASS** In AX, `Gateway` injects credentials without the agent ever seeing them.
  - The table row states Gateway injects credentials without the agent ever seeing them and the claim isolates that must-never visibility condition, so it is sound.
- **PASS** In AX, `ax suspend` and `ax resume` are what you use to pause an idle agent and resume it later with its `/workspace` intact.
  - The table row pairs pausing an idle agent and resuming it later with its /workspace intact with ax suspend and ax resume and the claim states that paired mapping, so it is sound.
- **PASS** In AX, `ax ssh` is what you use to shell into a running agent to see what it is doing.
  - The table row pairs shelling into a running agent to see what it is doing with ax ssh and the claim states that mapping, so it is sound.
- **PASS** Everything in AX is expressed as `ax.io/v1alpha1` manifests.
  - The evidence states everything is expressed as ax.io/v1alpha1 manifests and the claim isolates only that expression format, so it is sound.
- **PASS** Everything in AX is created with a single command.
  - The evidence states everything is created with a single command and the claim isolates only that creation method, so it is sound.

---

## _ref/ax/README.md > README.md > License

- **FAIL** _ref/ax is released under the Apache License 2.0. — wrong kind (should be Decision)
  - Under the License heading for _ref/ax the evidence states Apache License 2.0, which supports the claim that _ref/ax is under that license without adding anything material.
- **FAIL** For details of the _ref/ax Apache License 2.0, a reader must consult the LICENSE file. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence merely says See LICENSE for details, a directional pointer, while the claim strengthens it into a must-consult obligation that the text does not state.

