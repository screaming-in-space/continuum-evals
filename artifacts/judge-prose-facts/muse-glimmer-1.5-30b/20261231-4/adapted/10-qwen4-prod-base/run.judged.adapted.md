# Judgement — 1

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK's default) while a model has only a few slots.
  - The evidence states oversubscription from the 100-activity worker default against a few model slots, matching the claim's cause.
- **PASS** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states a worker runs up to 100 activities at once as the SDK's default.
- **PASS** In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.
  - The evidence states a model has a few slots alongside the worker's up-to-100 concurrency, supporting the comparison.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence directly states excess queues inside LM Studio with StartToClose already running.
- **PASS** When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity's StartToClose already running.
  - The evidence states the LM Studio queuing with running StartToClose leads to a burst timing out and retrying into the same queue.
- **PASS** Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs.
  - The evidence states waiting belongs at Temporal where no StartToClose runs, supporting the normative placement and reason.
- **FAIL** At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity's StartToClose is already running. — unsupported, unfaithful, not atomic
  - The quoted evidence only states no StartToClose runs at Temporal and does not state the LM Studio StartToClose contrast asserted in the claim.
- **FAIL** In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them. — not atomic
  - The evidence defines FIFO backlog through in-order service and a fast task waiting behind slow tasks, supporting the definition but the claim also adds the one-of-three classification not in the quote.
- **PASS** In Continuum Engine, a task queue serves tasks in order.
  - The evidence directly states a task queue serves in order.
- **PASS** Today 760 fact records were found queued behind 760 extractions on Continuum Engine's task queue.
  - The evidence directly states 760 fact records were found today queued behind 760 extractions.
- **FAIL** Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions. — not atomic
  - The evidence states both the 760/760 queue counts and that no fact landed for 13 minutes, but the claim bundles the duration with the separate queue-count assertions.
- **FAIL** In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker's slots for its whole run. — not atomic
  - The evidence defines slot starvation as a slow activity holding a worker slot for its whole run, supporting the definition but the claim also adds the one-of-three classification not in the quote.
- **PASS** In Continuum Engine, a slow activity holds one of the worker's slots for the whole duration of its run.
  - The evidence directly states a slow activity holds one of the worker's slots for its whole run.
- **PASS** In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
  - The evidence states enough slow activities leave fast activities on the same queue unable to get a slot.
- **FAIL** In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog. — wrong kind (should be Behaviour)
  - The evidence identifies schedule-to-start latency and backlog as where blocking is found first, which is a diagnostic behaviour rather than a must/may rule.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence states nothing in Continuum reports either metric yet, supporting the today/not-yet status for both.
- **FAIL** The Continuum Engine dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Behaviour)
  - The evidence states the dogfood run was watched through Temporal's HTTP API by hand, describing how monitoring was done rather than a today/not-yet status.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** For Projection, the change to put `Embed` on its own queue, capped at the embedder's capacity, was done 2026-09-27.
  - Evidence states the Embed queue change was done 2026-09-27, matching the claim's status and date.
- **PASS** The Projection queue that carries `Embed`, capped at the embedder's capacity, is `projection-embed`.
  - Evidence names projection-embed as the queue for Embed, matching the claim.
- **PASS** `Continuum:Projection:MaxConcurrentEmbeddings` caps the Projection embed queue at 2.
  - Evidence gives Continuum:Projection:MaxConcurrentEmbeddings with value 2 for the embed queue, matching the claim.
- **PASS** The `projection-embed` queue serves Projection entries and facts.
  - Evidence says the projection-embed queue is for entries and facts, matching the claim.
- **PASS** The `projection-embed` queue is behind `Workflow.Patched`.
  - Evidence places the projection-embed change behind Workflow.Patched, matching the claim.
- **PASS** The `projection-embed` queue has no schedule-to-close on it because it may wait behind a bulk.
  - Evidence states there is no schedule-to-close since the queue may wait behind a bulk, matching the rule and its reason.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - Evidence gives the batch as 2,000 and states the live schedule was checked to carry 2,000, matching the claim.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - Evidence states the scheduler updates existing schedules to the current definition so a changed sweep reaches it, matching the claim.
- **PASS** Moving the reconcile and orphan sweeps to a `maintenance` queue was done 2026-09-27, read back from the live schedule.
  - Evidence states the maintenance move was done 2026-09-27 and read back from the live schedule, matching the claim.
- **PASS** Both the reconcile and the orphan schedules start their sweeps on the `maintenance` queue.
  - Evidence states both schedules start their sweeps on the maintenance queue, matching the claim.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - Evidence states the sweeps start their repairs on projection by name, matching the claim.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches rather than starting one workflow each.
  - Evidence gives a long-term batching plan instead of one workflow each, matching the claim's future intent.
- **PASS** Messaging replaces `AwaitChatReply`'s poll with a signal; this was built 2026-09-27.
  - Evidence states Messaging replaces the poll with a signal and was built 2026-09-27, matching the claim.
- **PASS** The signal-based Messaging change is built but not yet run live.
  - Evidence explicitly says built 2026-09-27 but not yet run live, matching the claim.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - Evidence states the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, matching the claim.
- **PASS** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
  - Evidence describes durable timers, a 10-second typing activity between ticks, and recording the reply in one short activity, matching the claim.
- **PASS** The signal-based Messaging change is behind `Workflow.Patched("chat-reply-by-signal")`.
  - Evidence places the change behind Workflow.Patched("chat-reply-by-signal"), matching the claim.
- **PASS** In the Messaging change, no slot is held while a model writes.
  - Evidence states no slot is held while a model writes, matching the claim.
- **PASS** In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.
  - Evidence states the turn stays in the chat workflow rather than a child because it only had to tell its waiter, matching the decision and reason.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` were put on a `model-chat` queue capped at `chat-perf`'s 4 slots, done 2026-09-27 and proven live at 12:00.
  - Evidence lists the four calls on model-chat capped at 4 and states done 2026-09-27 and proven live at 12:00, matching the claim.
- **PASS** The `model-chat` queue is configured through `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set to 4.
  - Evidence gives ModelQueues and Continuum:Workers:ModelChatConcurrency with value 4, matching the claim.
- **PASS** The move of chat-model calls onto the `model-chat` queue is behind `Workflow.Patched`.
  - Evidence places the model-chat move behind Workflow.Patched, matching the claim.
- **PASS** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
  - Evidence states one worker serves the queue and is composed by the Swarm Worker's host, matching the claim.
- **PASS** One worker serves the `model-chat` queue because a queue's activities must all be registered on the worker that polls it.
  - Evidence states one worker serves it because a queue's activities must all be registered on the polling worker, matching the claim.
- **PASS** Titles share the `model-chat` queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.
  - Evidence states titles share the queue, are scheduled after their reply, and therefore wait behind replies and never ahead, matching the claim.
- **PASS** The Visibility change was done 2026-09-27 and proven live.
  - Evidence states Visibility was done 2026-09-27 and proven live, matching the claim.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - Evidence states both interfaces read pollers, backlog, oldest wait and rates from DescribeTaskQueue, matching the claim.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - Evidence states continuum ops queues exits 1 when work waits with nobody polling, matching the claim.
- **PASS** `continuum ops sweep`, also exposed as `ops_sweep`, now runs the reconcile sweeps.
  - Evidence states continuum ops sweep, also ops_sweep, now runs the reconcile sweeps, matching the claim.
- **PASS** The Visibility commands replaced the hand-run polls.
  - Evidence states they replaced the hand-run polls, matching the claim about the Visibility commands.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - Evidence states SDK metrics including temporal_activity_schedule_to_start_latency go through OpenTelemetry to the same place as the rest, matching the claim.
- **PASS** The GPU lease change was done 2026-09-27 and proven live.
  - Evidence states the GPU lease was done 2026-09-27 and proven live, matching the claim.
- **PASS** The GPU lease is provided by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - Evidence gives continuum lease take|release|list exposed over MCP as lease_*, matching the claim.
- **PASS** A GPU load, unload or restart refuses while another owner holds `gpu`.
  - Evidence states a load, unload or restart refuses while another owner holds gpu, matching the claim.
- **PASS** The session preflight reports the GPU busy when it is held.
  - Evidence states the session preflight reports it busy when gpu is held, matching the claim without adding a stronger condition.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** The first resume of a task also waits for the workspace to initialize, which clones the task's git repos.
  - The evidence says the first resume waits for workspace initialization that clones its git repos and the claim restates that waiting and cloning without adding a condition or certainty.
- **PASS** The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task's git repos.
  - The evidence says the first resume waits for workspace initialization cloning its git repos so it can take a while and the claim restates the duration and that causal reason without strengthening it.
- **PASS** If the CLI gives up first, the task keeps coming up in the background.
  - The evidence directly states that if the CLI gives up first the task keeps coming up in the background and the claim restates that conditional behaviour exactly.
- **PASS** `ax get tasks` tells you where the task is while the task keeps coming up in the background.
  - The evidence places `ax get tasks` telling where the task is in the background coming-up context after the CLI gives up and the claim restates that use with the same temporal qualifier.
- **FAIL** Every Task runs an image that is pinned by digest. — wrong kind (should be Design)
  - The evidence descriptively states that every Task runs an image pinned by digest without imposing a must and the claim faithfully states only that part but describes what a Task runs on rather than a Rule.
- **PASS** The image a Task runs is named by `spec.profile.image`, or by `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence lists `spec.profile.image`, `spec.profile.ateTemplate.name`, and inheritance from the Workspace's `spec.profile` as image naming sources and the claim restates those three alternatives as design.

**Missed**
- New tasks start in the Suspended state.
- Resuming a task schedules the actor and starts it.
- `ax ssh` lets you poke around inside the sandbox.
- Suspending a task checkpoints and pauses it.
- A subsequent `ax resume task` restarts the command on the saved `/workspace`.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence defines Agent Substrate as the compute runtime layer AX relies on, and the claim reproduces that identification without addition.
- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence states AX's dependence on Agent Substrate as its compute runtime layer, and the claim states that dependency from AX's perspective.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence lists scheduling, isolation, suspending, resuming, and snapshotting actors, and the claim gives the same actor-handling behaviour for Agent Substrate.
- **PASS** Agent Substrate also handles actors' networking, egress policies and credential injection.
  - The evidence says Agent Substrate also handles networking, egress policies, and credential injection for actors, and the claim preserves those items.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence characterizes Agent Substrate as a low-opinion system for agentic abstractions, and the claim states the same design stance.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence says AX and Agent Substrate are orthogonal besides task execution, and the claim preserves that relationship and exception.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence says AX is aiming to grow into an agentic platform covering the listed areas, and the claim preserves the aim and the full coverage list.
- **PASS** Google is building AX as its portable agentic platform.
  - The evidence says the platform is being built at Google as a portable agentic platform, and the claim states Google's current building of AX as its portable platform.
- **PASS** The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the platform as running the same way inside Google, on customer clusters, and on-prem, and the claim states that intended portability with the same three locations.

