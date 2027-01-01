# Judgement — 1

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK's default) while a model has only a few slots.
  - The evidence states oversubscription with the worker/model capacity mismatch, and the claim restates that mismatch and cause without adding a substantive fact.
- **PASS** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states that a worker runs up to 100 activities at once as the SDK default.
- **PASS** In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.
  - The evidence states a model has a few slots alongside the worker's up-to-100 concurrency, so the comparative claim is grounded in the stated contrast.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence directly states the excess queues inside LM Studio with StartToClose already running.
- **PASS** When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity's StartToClose already running.
  - The evidence states the LM Studio queueing and that a burst times out and retries into the same queue, supporting the causal restatement.
- **FAIL** Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs. — unsupported, unfaithful
  - The quoted evidence supports waiting belonging at Temporal because no StartToClose runs there, but the 'rather than inside LM Studio' contrast is not in the quoted evidence.
- **FAIL** At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity's StartToClose is already running. — unsupported, unfaithful, not atomic
  - The quoted evidence only supports the Temporal half; the LM Studio StartToClose half and the contrast are not in the quoted evidence.
- **PASS** In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence defines FIFO backlog through in-order service and a fast task waiting for slow tasks, though 'one of the three ways' relies on list context rather than the quote alone.
- **PASS** In Continuum Engine, a task queue serves tasks in order.
  - The evidence directly states that a task queue serves in order.
- **PASS** Today 760 fact records were found queued behind 760 extractions on Continuum Engine's task queue.
  - The evidence directly reports 760 fact records queued behind 760 extractions found today.
- **FAIL** Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions. — not atomic
  - The evidence directly reports no fact landed for 13 minutes alongside the 760-behind-760 queueing, but the claim bundles the duration and queue-count facts into one statement.
- **PASS** In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker's slots for its whole run.
  - The evidence defines slot starvation as a slow activity holding a worker slot for its whole run, though 'one of the three ways' relies on list context.
- **PASS** In Continuum Engine, a slow activity holds one of the worker's slots for the whole duration of its run.
  - The evidence directly states a slow activity holds one worker slot for its whole run.
- **PASS** In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
  - The evidence states that enough of the slot-holding activities leave fast activities on the same queue unable to get a slot.
- **FAIL** In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog. — wrong kind (should be Behaviour)
  - The evidence states blocking is found first in schedule-to-start latency and backlog, which is a diagnostic manifestation rather than a must/must-not rule.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence states nothing in Continuum reports either metric yet, supporting the current-status claim.
- **FAIL** The Continuum Engine dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Behaviour)
  - The evidence states the dogfood run was watched through Temporal's HTTP API by hand, but the claim does not preserve a 'today' qualifier and reports a past method rather than a current status.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** For Projection, the change to put `Embed` on its own queue, capped at the embedder's capacity, was done 2026-09-27.
  - Evidence marks the Embed queue change done 2026-09-27, matching the claim's status and date.
- **PASS** The Projection queue that carries `Embed`, capped at the embedder's capacity, is `projection-embed`.
  - Evidence names projection-embed as the queue for the capped Embed change.
- **PASS** `Continuum:Projection:MaxConcurrentEmbeddings` caps the Projection embed queue at 2.
  - Evidence gives Continuum:Projection:MaxConcurrentEmbeddings with value 2 for that queue.
- **PASS** The `projection-embed` queue serves Projection entries and facts.
  - Evidence states the queue change applies for entries and facts.
- **PASS** The `projection-embed` queue is behind `Workflow.Patched`.
  - Evidence places the projection-embed change behind Workflow.Patched.
- **PASS** The `projection-embed` queue has no schedule-to-close on it because it may wait behind a bulk.
  - Evidence states no schedule-to-close since it may wait behind a bulk, giving rule and reason together.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - Evidence gives batch 2,000 as done and notes the live schedule was checked to carry 2,000.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - Evidence states the scheduler now updates existing schedules to the current definition so a changed sweep reaches it.
- **PASS** Moving the reconcile and orphan sweeps to a `maintenance` queue was done 2026-09-27, read back from the live schedule.
  - Evidence marks moving reconcile and orphan sweeps to maintenance done 2026-09-27 and read back from the live schedule.
- **PASS** Both the reconcile and the orphan schedules start their sweeps on the `maintenance` queue.
  - Evidence states both schedules start their sweeps on the maintenance queue.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - Evidence states the sweeps start their repairs on projection by name.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches rather than starting one workflow each.
  - Evidence gives the long-term batching intention, and the claim preserves long term and meant to.
- **PASS** Messaging replaces `AwaitChatReply`'s poll with a signal; this was built 2026-09-27.
  - Evidence marks replacing AwaitChatReply's poll with a signal as built 2026-09-27.
- **PASS** The signal-based Messaging change is built but not yet run live.
  - Evidence explicitly says built 2026-09-27, not yet run live.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - Evidence states the chat turn signals ChatReplyReady to the conversation workflow named in its prompt.
- **PASS** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
  - Evidence states the conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
- **PASS** The signal-based Messaging change is behind `Workflow.Patched("chat-reply-by-signal")`.
  - Evidence places the signal change behind Workflow.Patched("chat-reply-by-signal").
- **PASS** In the Messaging change, no slot is held while a model writes.
  - Evidence states no slot is held while a model writes.
- **PASS** In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.
  - Evidence gives the choice to keep the turn in the chat workflow rather than a child, with the reason it only had to tell its waiter.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` were put on a `model-chat` queue capped at `chat-perf`'s 4 slots, done 2026-09-27 and proven live at 12:00.
  - Evidence lists the four calls on model-chat capped at chat-perf's 4 slots, done 2026-09-27 and proven live at 12:00.
- **PASS** The `model-chat` queue is configured through `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set to 4.
  - Evidence gives ModelQueues and Continuum:Workers:ModelChatConcurrency with value 4.
- **PASS** The move of chat-model calls onto the `model-chat` queue is behind `Workflow.Patched`.
  - Evidence places the model-chat move behind Workflow.Patched.
- **PASS** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
  - Evidence states one worker serves it, composed by the Swarm Worker's host.
- **PASS** One worker serves the `model-chat` queue because a queue's activities must all be registered on the worker that polls it.
  - Evidence gives one worker serving it because activities must all be registered on the polling worker, a must-rule with its reason.
- **PASS** Titles share the `model-chat` queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.
  - Evidence states titles share the queue, are scheduled after their reply, and so wait behind replies, never ahead.
- **PASS** The Visibility change was done 2026-09-27 and proven live.
  - Evidence marks Visibility done 2026-09-27, proven live.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - Evidence states continuum ops queues and MCP ops_status queues scope read pollers, backlog, oldest wait and rates from DescribeTaskQueue.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - Evidence states the ops queues command exits 1 when work waits with nobody polling.
- **PASS** `continuum ops sweep`, also exposed as `ops_sweep`, now runs the reconcile sweeps.
  - Evidence states continuum ops sweep, as ops_sweep, runs the reconcile sweeps now.
- **PASS** The Visibility commands replaced the hand-run polls.
  - Evidence states they replaced the hand-run polls, and the claim names the Visibility commands as subject.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - Evidence states SDK metrics, including temporal_activity_schedule_to_start_latency, go through OpenTelemetry to the same place as the rest.
- **PASS** The GPU lease change was done 2026-09-27 and proven live.
  - Evidence marks the GPU lease done 2026-09-27, proven live.
- **PASS** The GPU lease is provided by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - Evidence gives continuum lease take|release|list with lease_* over MCP.
- **PASS** A GPU load, unload or restart refuses while another owner holds `gpu`.
  - Evidence states a load, unload or restart refuses while another owner holds gpu.
- **PASS** The session preflight reports the GPU busy when it is held.
  - Evidence states the session preflight reports it busy in the context of another owner holding gpu.

**Missed**
- At 12:00 the model-chat proof consisted of four Gateway inferences, each of whose histories recorded the patch and ExecuteInference on model-chat.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** The first resume of a task also waits for the workspace to initialize, which clones the task's git repos.
  - The evidence says the first resume waits for workspace initialization that clones its git repos and the claim states the same waiting and cloning, so it is sound.
- **PASS** The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task's git repos.
  - The evidence says the first resume waits for workspace initialization and therefore can take a while and the claim preserves that duration and causal reason, so it is sound.
- **PASS** If the CLI gives up first, the task keeps coming up in the background.
  - The evidence states that if the CLI gives up first the task keeps coming up in the background and the claim repeats that conditional exactly, so it is sound.
- **PASS** `ax get tasks` tells you where the task is while the task keeps coming up in the background.
  - The evidence states that after the CLI gives up and the task keeps coming up in the background `ax get tasks` tells you where it is and the claim preserves that use and context, so it is sound.
- **FAIL** Every Task runs an image that is pinned by digest. — wrong kind (should be Design)
  - The evidence states every Task runs an image pinned by digest but the claim presents this descriptive fact about what it runs on as a Rule rather than Design, so its kind is wrong even though its content is supported.
- **PASS** The image a Task runs is named by `spec.profile.image`, or by `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence lists `spec.profile.image`, `spec.profile.ateTemplate.name`, or inheritance from the Workspace's `spec.profile` as the image source and the claim lists the same three alternatives, so it is sound.

**Missed**
- New tasks start in the Suspended state.
- Resuming a task schedules its actor and starts it.
- A task can be created by piping the remote examples/simple.yaml file into `ax create -f -`.
- `ax ssh` lets you inspect inside the sandbox, for example by listing /workspace.
- Suspending a task checkpoints and pauses it.
- Resuming a suspended task restarts the command on the saved /workspace.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence directly identifies Agent Substrate as the compute runtime layer AX relies on, and the claim repeats that identification without addition.
- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence states the same dependency from AX's side, and the claim restates that AX relies on Agent Substrate as its compute runtime layer without addition.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence says Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them, and the claim reproduces that list without addition.
- **PASS** Agent Substrate also handles actors' networking, egress policies and credential injection.
  - The evidence says Agent Substrate also handles their networking, egress policies and credential injection, and the claim attributes the same handling to actors without addition.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence directly describes Agent Substrate as a low-opinion system in terms of agentic abstractions, and the claim repeats that description unchanged.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence states that besides task execution AX and Agent Substrate are orthogonal to each other, and the claim preserves that qualifier and relationship unchanged.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence says AX is aiming to grow into an agentic platform covering the listed areas, and the claim preserves the aiming qualifier and the list without addition.
- **PASS** Google is building AX as its portable agentic platform.
  - The evidence says the platform is being built at Google as a portable agentic platform, and the claim restates that current building by Google without adding a condition or detail.
- **PASS** The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the portable platform as running the same way inside Google, on customer clusters, and on-prem, and the claim preserves those environments and the meant-to qualifier without addition.

