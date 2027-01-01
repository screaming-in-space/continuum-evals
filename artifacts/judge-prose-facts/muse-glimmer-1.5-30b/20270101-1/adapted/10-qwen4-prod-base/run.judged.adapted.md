# Judgement — 1

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK's default) while a model has only a few slots.
  - The evidence states the runtime is oversubscribed because the worker runs up to 100 activities while a model has few slots, and the claim asserts exactly that capacity mismatch, so it is sound.
- **PASS** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence gives the worker's up-to-100 concurrency as the SDK default, and the claim asserts only that, so it is sound.
- **PASS** In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.
  - The evidence contrasts the worker's up to 100 activities with a model having a few slots, and the claim asserts only that limited model capacity, so it is sound.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence states excess work queues inside LM Studio with StartToClose already running, and the claim asserts exactly that, so it is sound.
- **PASS** When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity's StartToClose already running.
  - The evidence states queueing inside LM Studio with StartToClose running leads to a burst timing out and retrying into the same queue, and the claim asserts that sequence, so it is sound.
- **PASS** Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs.
  - The evidence states waiting belongs at Temporal where no StartToClose runs, and the claim asserts that placement and reason against the LM Studio queueing described in the preceding sentence, so it is sound.
- **PASS** At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity's StartToClose is already running.
  - The evidence for Temporal is in the quote and the LM Studio StartToClose detail is in the preceding sentence of the section, and the claim contrasts exactly those two timings, so it is sound.
- **PASS** In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence defines FIFO backlog through in-order service causing a later fast task to wait for all slow tasks, and the numbered section context places it among the three blocking ways, so the claim is sound.
- **PASS** In Continuum Engine, a task queue serves tasks in order.
  - The evidence states a task queue serves in order, and the claim asserts only that service order, so it is sound.
- **PASS** Today 760 fact records were found queued behind 760 extractions on Continuum Engine's task queue.
  - The evidence reports 760 fact records found today queued behind 760 extractions, and the claim asserts only those counts and timing, so it is sound.
- **PASS** Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions.
  - The evidence reports both the 760-behind-760 queueing found today and no fact landing for 13 minutes, and the claim asserts both parts together, so it is sound.
- **PASS** In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker's slots for its whole run.
  - The evidence states a slow activity holds a worker slot for its whole run and the numbered section places slot starvation among the three blocking ways, and the claim asserts exactly that definition, so it is sound.
- **PASS** In Continuum Engine, a slow activity holds one of the worker's slots for the whole duration of its run.
  - The evidence states a slow activity holds one worker slot for its whole run, and the claim asserts only that holding duration, so it is sound.
- **PASS** In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
  - The preceding sentence makes 'them' the slow slot-holding activities, and the evidence states enough of them leave fast activities on the same queue without a slot, which the claim asserts, so it is sound.
- **FAIL** In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog. — wrong kind (should be Behaviour)
  - The evidence lists schedule-to-start latency per queue and backlog as where blocking is found first, but the claim states a diagnostic manifestation rather than a must or must-not rule, so its content is supported while its kind is wrong.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence states nothing in Continuum reports either measure yet, and the claim asserts only that absence today for schedule-to-start latency and backlog, so it is sound.
- **FAIL** The Continuum Engine dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Behaviour)
  - The evidence states the dogfood run was watched through Temporal's HTTP API by hand, but the claim reports a past observation rather than a today or not-yet status, so its content is supported while its kind is wrong.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** For Projection, the change to put `Embed` on its own queue, capped at the embedder's capacity, was done 2026-09-27.
  - The evidence gives a done 2026-09-27 date for putting Embed on its own capped queue and the claim asserts only that status.
- **PASS** The Projection queue that carries `Embed`, capped at the embedder's capacity, is `projection-embed`.
  - The evidence names projection-embed as the Embed queue and the claim asserts that identification.
- **PASS** `Continuum:Projection:MaxConcurrentEmbeddings` caps the Projection embed queue at 2.
  - The evidence lists Continuum:Projection:MaxConcurrentEmbeddings with value 2 under a capped queue and the claim asserts that cap.
- **PASS** The `projection-embed` queue serves Projection entries and facts.
  - The evidence says the Embed change is for entries and facts and the claim asserts the projection-embed queue serves entries and facts.
- **PASS** The `projection-embed` queue is behind `Workflow.Patched`.
  - The evidence places the projection-embed change behind Workflow.Patched and the claim asserts that gating.
- **PASS** The `projection-embed` queue has no schedule-to-close on it because it may wait behind a bulk.
  - The evidence states there is no schedule-to-close since the work may wait behind a bulk and the claim asserts that configuration with its reason.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence gives a done batch of 2,000 and a check that the live schedule carries 2,000 and the claim asserts both status points.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence says the scheduler now updates existing schedules to the current definition so changed sweeps reach them and the claim asserts that behaviour.
- **PASS** Moving the reconcile and orphan sweeps to a `maintenance` queue was done 2026-09-27, read back from the live schedule.
  - The evidence gives done 2026-09-27 and read-back from the live schedule for moving both sweeps to maintenance and the claim asserts that status.
- **PASS** Both the reconcile and the orphan schedules start their sweeps on the `maintenance` queue.
  - The evidence says both schedules start their sweeps on maintenance and the claim asserts that design.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - The evidence says the sweeps start repairs on projection by name and the claim asserts that design.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches rather than starting one workflow each.
  - The evidence presents batching sections long term instead of one workflow each and the claim preserves that as a meant-to intent.
- **PASS** Messaging replaces `AwaitChatReply`'s poll with a signal; this was built 2026-09-27.
  - The evidence gives built 2026-09-27 for replacing AwaitChatReply's poll with a signal and the claim asserts that status.
- **PASS** The signal-based Messaging change is built but not yet run live.
  - The evidence explicitly says built 2026-09-27, not yet run live and the claim asserts that same status.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence says the chat turn signals ChatReplyReady to the conversation workflow named in its prompt and the claim asserts that behaviour.
- **PASS** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence describes durable timers with a 10-second typing activity between ticks and then one short recording activity and the claim asserts that sequence.
- **PASS** The signal-based Messaging change is behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the change behind Workflow.Patched("chat-reply-by-signal") and the claim asserts that gating.
- **PASS** In the Messaging change, no slot is held while a model writes.
  - The evidence states no slot is held while a model writes and the claim asserts that behaviour.
- **PASS** In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.
  - The evidence states the turn stays in the chat workflow rather than a child because it only had to tell its waiter and the claim asserts that decision with its reason.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` were put on a `model-chat` queue capped at `chat-perf`'s 4 slots, done 2026-09-27 and proven live at 12:00.
  - The evidence gives the four listed calls on model-chat capped at 4, done 2026-09-27 and proven live at 12:00 and the claim asserts that status.
- **PASS** The `model-chat` queue is configured through `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set to 4.
  - The evidence lists ModelQueues and Continuum:Workers:ModelChatConcurrency with 4 and the claim asserts that configuration.
- **PASS** The move of chat-model calls onto the `model-chat` queue is behind `Workflow.Patched`.
  - The evidence places the model-chat move behind Workflow.Patched and the claim asserts that gating.
- **PASS** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
  - The evidence says one worker serves the queue and is composed by the Swarm Worker's host and the claim asserts that arrangement.
- **PASS** One worker serves the `model-chat` queue because a queue's activities must all be registered on the worker that polls it.
  - The evidence gives one worker because activities must all be registered on the polling worker and the claim asserts that constraint with its reason.
- **PASS** Titles share the `model-chat` queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.
  - The evidence says titles share the queue, are scheduled after their reply, and therefore wait behind replies never ahead and the claim asserts that ordering.
- **PASS** The Visibility change was done 2026-09-27 and proven live.
  - The evidence gives done 2026-09-27, proven live for Visibility and the claim asserts that status.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence says continuum ops queues and the MCP queues scope read pollers, backlog, oldest wait and rates from DescribeTaskQueue and the claim asserts that behaviour.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence states the queue command exits 1 when work waits with nobody polling and the claim asserts that behaviour.
- **PASS** `continuum ops sweep`, also exposed as `ops_sweep`, now runs the reconcile sweeps.
  - The evidence gives continuum ops sweep (ops_sweep) running the reconcile sweeps now and the claim asserts that behaviour.
- **PASS** The Visibility commands replaced the hand-run polls.
  - The evidence states they replaced the hand-run polls and the claim names the Visibility commands as doing so.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - The evidence says the SDK metrics including temporal_activity_schedule_to_start_latency go through OpenTelemetry to the same place as the rest and the claim asserts that routing.
- **PASS** The GPU lease change was done 2026-09-27 and proven live.
  - The evidence gives done 2026-09-27, proven live for the GPU lease and the claim asserts that status.
- **PASS** The GPU lease is provided by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence gives continuum lease take|release|list and lease_* over MCP and the claim asserts that interface design.
- **PASS** A GPU load, unload or restart refuses while another owner holds `gpu`.
  - The evidence states load, unload or restart refuses while another owner holds gpu and the claim asserts that rule.
- **PASS** The session preflight reports the GPU busy when it is held.
  - The evidence states the session preflight reports it busy in the context of another owner holding gpu and the claim asserts that reporting behaviour.

**Missed**
- At 12:00 the model-chat proof was four Gateway inferences, each of whose histories recorded the patch and ExecuteInference on model-chat.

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
  - The evidence lists scheduling actors onto workers and isolating, suspending, resuming and snapshotting them, and the claim attributes exactly that list to Agent Substrate.
- **PASS** Agent Substrate also handles actors' networking, egress policies and credential injection.
  - The evidence says it also handles their networking, egress policies and credential injection, and the claim attributes exactly that handling of actors to Agent Substrate.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence directly describes Agent Substrate as a low-opinion system in terms of agentic abstractions, and the claim repeats that description unchanged.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence states that AX and Agent Substrate are orthogonal besides task execution, and the claim preserves both the relationship and that qualifier.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence says AX is aiming to grow into an agentic platform covering the listed areas, and the claim preserves both the aiming qualifier and the full list.
- **PASS** Google is building AX as its portable agentic platform.
  - The evidence says they are building it at Google as their portable agentic platform, and the claim restates that as Google building AX as its portable agentic platform while omitting only the deployment detail.
- **PASS** The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the platform as one that runs the same way inside Google, on customer clusters and on-prem, and the claim restates those three environments for AX as its intended portability.

