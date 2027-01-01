# Judgement — 1

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK's default) while a model has only a few slots.
  - The evidence states the worker limit, the SDK default, the model's small slot count, and labels that combination as runtime oversubscription, which supports the claim as a design explanation.
- **FAIL** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default. — wrong kind (should be Design)
  - The evidence directly states that a worker runs up to 100 activities at once and identifies that as the SDK's default.
- **FAIL** In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence says a model has a few slots, but the claim adds the stronger comparative judgment that this is far fewer than the worker's up-to-100 concurrency.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence states that the excess queues inside LM Studio and that each activity's StartToClose is already running there.
- **PASS** When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity's StartToClose already running.
  - The evidence gives the LM Studio queueing condition as the reason a burst times out and retries into the same queue.
- **PASS** Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs.
  - The evidence states that waiting belongs at Temporal because no StartToClose runs there, and the immediately surrounding context contrasts this with LM Studio.
- **PASS** At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity's StartToClose is already running.
  - The section contrasts Temporal, where no StartToClose runs while waiting, with LM Studio, where each queued activity's StartToClose is already running.
- **PASS** In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them.
  - The section lists FIFO backlog as one of the three blocking ways and explains it as in-order service causing a fast task to wait behind slow tasks.
- **PASS** In Continuum Engine, a task queue serves tasks in order.
  - The evidence directly states that a task queue serves in order.
- **PASS** Today 760 fact records were found queued behind 760 extractions on Continuum Engine's task queue.
  - The evidence reports that today 760 fact records were found queued behind 760 extractions.
- **FAIL** Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions. — not atomic
  - The evidence supports both the 13-minute no-fact observation and the 760-record backlog, but the claim combines two separable observations into one fact.
- **PASS** In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker's slots for its whole run.
  - The section lists slot starvation as one of the three blocking ways and defines it by a slow activity holding a worker slot for its whole run.
- **PASS** In Continuum Engine, a slow activity holds one of the worker's slots for the whole duration of its run.
  - The evidence directly states that a slow activity holds one of the worker's slots for its whole run.
- **PASS** In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
  - The evidence states that enough slow activities holding slots prevents fast activities on the same queue from getting one.
- **FAIL** In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog. — wrong kind (should be Behaviour)
  - The evidence identifies schedule-to-start latency per queue and queue backlog as where the blocking is found first, but this is an observational statement rather than a requirement.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence states that nothing in Continuum reports schedule-to-start latency per queue or queue backlog yet.
- **FAIL** The Continuum Engine dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Behaviour)
  - The evidence states that the dogfood run was watched through Temporal's HTTP API by hand, which is a factual observation about how monitoring was done.

**Missed**
- The section names the three blocking mechanisms collectively: runtime oversubscription, FIFO backlog, and slot starvation.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** For Projection, the change to put `Embed` on its own queue, capped at the embedder's capacity, was done 2026-09-27.
  - The evidence marks the Embed-on-own-queue Projection change as done 2026-09-27, which is exactly the status asserted.
- **PASS** The Projection queue that carries `Embed`, capped at the embedder's capacity, is `projection-embed`.
  - The evidence names `projection-embed` as the completed queue for the capped Embed change, so the claim is sound.
- **PASS** `Continuum:Projection:MaxConcurrentEmbeddings` caps the Projection embed queue at 2.
  - The evidence gives the configuration key with value `(2)` for the Projection embedding cap, which supports the claim.
- **FAIL** The `projection-embed` queue serves Projection entries and facts. — wrong kind (should be Behaviour)
  - The evidence says the queue is for entries and facts within the Projection item, supporting the claim, though the answer is about what the queue serves rather than design parts.
- **PASS** The `projection-embed` queue is behind `Workflow.Patched`.
  - The evidence explicitly says the queue is behind `Workflow.Patched`, so the claim is supported.
- **FAIL** The `projection-embed` queue has no schedule-to-close on it because it may wait behind a bulk. — wrong kind (should be Design)
  - The evidence states there is no schedule-to-close because it may wait behind a bulk, but this is a design configuration with a reason rather than a normative rule.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence says the context sweep batch is 2,000 and that the live schedule was checked to carry 2,000, supporting the status claim.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence says the scheduler updates an existing schedule to the current definition so a changed sweep reaches it, matching the behavioural claim.
- **PASS** Moving the reconcile and orphan sweeps to a `maintenance` queue was done 2026-09-27, read back from the live schedule.
  - The evidence marks moving the reconcile and orphan sweeps to maintenance as done 2026-09-27 and read back from the live schedule.
- **PASS** Both the reconcile and the orphan schedules start their sweeps on the `maintenance` queue.
  - The evidence says both schedules start their sweeps there, where `there` is the maintenance queue from the item heading.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - The evidence says the sweeps start their repairs on `projection` by name, supporting the claim.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches rather than starting one workflow each.
  - The evidence explicitly labels the batched section embedding as long term, making the claim a faithful future intent.
- **PASS** Messaging replaces `AwaitChatReply`'s poll with a signal; this was built 2026-09-27.
  - The evidence says the Messaging signal change was built 2026-09-27, supporting the status, though it omits the not-yet-live qualifier.
- **PASS** The signal-based Messaging change is built but not yet run live.
  - The evidence explicitly says built 2026-09-27, not yet run live, which is exactly the status asserted.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence says the chat turn signals `ChatReplyReady` to the named conversation workflow, supporting the behaviour claim.
- **PASS** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence says the conversation workflow waits on durable timers with the 10-second typing activity and then records the reply in one short activity.
- **PASS** The signal-based Messaging change is behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the Messaging signal design behind `Workflow.Patched("chat-reply-by-signal")`, supporting the claim.
- **PASS** In the Messaging change, no slot is held while a model writes.
  - The evidence explicitly says no slot is held while a model writes, supporting the behavioural claim.
- **PASS** In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.
  - The evidence gives the choice to keep the turn in the chat workflow rather than a child and the reason, so the decision claim is sound.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` were put on a `model-chat` queue capped at `chat-perf`'s 4 slots, done 2026-09-27 and proven live at 12:00.
  - The evidence lists the named chat-model calls on `model-chat`, capped at 4, done 2026-09-27 and proven live at 12:00, supporting the status claim.
- **PASS** The `model-chat` queue is configured through `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set to 4.
  - The evidence names `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` with 4 for the `model-chat` queue, supporting the design claim.
- **PASS** The move of chat-model calls onto the `model-chat` queue is behind `Workflow.Patched`.
  - The evidence says the chat-model queue move is behind `Workflow.Patched`, supporting the claim.
- **PASS** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
  - The evidence says one worker serves the queue, composed by the Swarm Worker's host, supporting the design claim.
- **PASS** One worker serves the `model-chat` queue because a queue's activities must all be registered on the worker that polls it.
  - The evidence gives the rule that a queue's activities must all be registered on the polling worker, explaining why one worker serves the queue.
- **PASS** Titles share the `model-chat` queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.
  - The evidence says titles share the queue, a title is scheduled after its reply, and therefore waits behind replies, supporting the rule claim.
- **PASS** The Visibility change was done 2026-09-27 and proven live.
  - The evidence marks Visibility as done 2026-09-27 and proven live, supporting the status claim.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence says `continuum ops queues` and MCP `ops_status`'s `queues` scope read those queue details from `DescribeTaskQueue`.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence says the command exits 1 when work waits with nobody polling, supporting the claim.
- **PASS** `continuum ops sweep`, also exposed as `ops_sweep`, now runs the reconcile sweeps.
  - The evidence says `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now, supporting the claim.
- **PASS** The Visibility commands replaced the hand-run polls.
  - The evidence says they replaced the hand-run polls, and the prior sentence identifies the Visibility commands, supporting the status claim.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - The evidence says the SDK metrics, including the named metric, go through OpenTelemetry to the same place as the rest.
- **PASS** The GPU lease change was done 2026-09-27 and proven live.
  - The evidence marks the GPU lease as done 2026-09-27 and proven live, supporting the status claim.
- **PASS** The GPU lease is provided by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence names `continuum lease take|release|list` and its MCP exposure `lease_*`, supporting the design claim.
- **PASS** A GPU load, unload or restart refuses while another owner holds `gpu`.
  - The evidence says a load, unload, or restart refuses while another owner holds `gpu`, supporting the rule claim.
- **PASS** The session preflight reports the GPU busy when it is held.
  - The evidence says the session preflight reports it busy, and the surrounding GPU-lease context makes the held-GPU condition a fair reading of that behaviour.

**Missed**
- The section says Projection was live.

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

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence defines Agent Substrate as the compute runtime layer AX relies on, and the claim repeats that definition without adding anything.
- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The same sentence states that Agent Substrate is the compute runtime layer AX relies on, so the claim's dependency statement is directly supported.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence lists scheduling, isolation, suspension, resumption, and snapshotting as actions Agent Substrate performs on actors, matching the claim.
- **PASS** Agent Substrate also handles actors' networking, egress policies and credential injection.
  - The evidence says Agent Substrate handles their networking, egress policies, and credential injection, where 'their' refers to actors.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence explicitly describes Agent Substrate as a low-opinion system in terms of agentic abstractions, which is the same property the claim states.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence states that AX and Agent Substrate are orthogonal to each other except in task execution, and the claim preserves that exception.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence says AX is aiming to grow into an agentic platform covering the listed capabilities, and the claim repeats that goal and list.
- **PASS** Google is building AX as its portable agentic platform.
  - The evidence says 'We are building it at Google as our portable agentic platform,' which supports the claim that Google is building AX as a portable agentic platform.
- **FAIL** The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem. — wrong kind (should be Design)
  - The evidence describes the platform being built as one that runs the same way inside Google, on customer clusters, and on-prem, supporting the claim's portability assertion, though it frames it as a design property.

