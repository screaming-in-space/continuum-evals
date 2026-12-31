# Judgement — 1

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK's default) while a model has only a few slots.
  - The evidence explicitly states the runtime is oversubscribed and provides the reasons (worker activity count vs model slots).
- **PASS** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states the number of activities a worker runs and that it is the SDK's default.
- **FAIL** In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once. — unfaithful
  - The claim adds the descriptor 'far fewer', which is an interpretation of the text rather than a direct quote.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
  - The evidence directly describes the queuing behavior in LM Studio and the state of the activities.
- **PASS** When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity's StartToClose already running.
  - The evidence provides the causal link between activities being queued with StartToClose running and the resulting timeout/retry behavior.
- **FAIL** Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs. — unsupported, unfaithful
  - The quoted evidence only discusses Temporal and does not mention LM Studio, making the comparison in the claim unsupported by the specific quote.
- **FAIL** At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity's StartToClose is already running. — unsupported, unfaithful
  - The quoted evidence describes Temporal but contains no information about LM Studio's StartToClose state.
- **PASS** In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence provides the definition of FIFO backlog and its reason for causing blocking.
- **PASS** In Continuum Engine, a task queue serves tasks in order.
  - The evidence states that the task queue serves in order.
- **PASS** Today 760 fact records were found queued behind 760 extractions on Continuum Engine's task queue.
  - The evidence directly confirms the specific numbers and the situation found today.
- **PASS** Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions.
  - The evidence directly confirms the duration for which no facts landed and the context of the backlog.
- **PASS** In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker's slots for its whole run.
  - The evidence provides the definition of slot starvation and its mechanism.
- **PASS** In Continuum Engine, a slow activity holds one of the worker's slots for the whole duration of its run.
  - The evidence states that a slow activity holds a slot for its whole run.
- **PASS** In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
  - The evidence explains the consequence of enough slow activities holding slots.
- **FAIL** In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog. — wrong kind (should be Design)
  - The evidence specifies where the blocking phenomenon is first observed.
- **PASS** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
  - The evidence confirms that Continuum does not yet report the specified metrics.
- **PASS** The Continuum Engine dogfood run was watched by hand through Temporal's HTTP API.
  - The evidence confirms how the dogfood run was monitored.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** For Projection, the change to put `Embed` on its own queue, capped at the embedder's capacity, was done 2026-09-27.
  - The evidence explicitly states the task was done on the specified date.
- **FAIL** The Projection queue that carries `Embed`, capped at the embedder's capacity, is `projection-embed`. — wrong kind (should be Definition)
  - The evidence links the task description to the name `projection-embed`.
- **PASS** `Continuum:Projection:MaxConcurrentEmbeddings` caps the Projection embed queue at 2.
  - The evidence shows the setting `MaxConcurrentEmbeddings` is set to 2.
- **PASS** The `projection-embed` queue serves Projection entries and facts.
  - The evidence states the queue is for entries and facts.
- **PASS** The `projection-embed` queue is behind `Workflow.Patched`.
  - The evidence explicitly states it is behind `Workflow.Patched`.
- **PASS** The `projection-embed` queue has no schedule-to-close on it because it may wait behind a bulk.
  - The evidence provides the condition (no schedule-to-close) and the reason (may wait behind a bulk).
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence states the batch was raised to 2,000 and notes the check.
- **PASS** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence describes how the scheduler works now.
- **PASS** Moving the reconcile and orphan sweeps to a `maintenance` queue was done 2026-09-27, read back from the live schedule.
  - The evidence states the date and that it was read back from the live schedule.
- **PASS** Both the reconcile and the orphan schedules start their sweeps on the `maintenance` queue.
  - The evidence states both schedules use the maintenance queue.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection` by name.
  - The evidence states the repair target is `projection` by name.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches rather than starting one workflow each.
  - The evidence describes a long-term plan.
- **PASS** Messaging replaces `AwaitChatReply`'s poll with a signal; this was built 2026-09-27.
  - The evidence states the replacement and the build date.
- **PASS** The signal-based Messaging change is built but not yet run live.
  - The evidence explicitly states it is built but not live.
- **PASS** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence describes the behavior of the chat turn.
- **PASS** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence describes the workflow's timing and activity behavior.
- **PASS** The signal-based Messaging change is behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence links the change to that specific patch.
- **PASS** In the Messaging change, no slot is held while a model writes.
  - The evidence states that no slot is held during model writing.
- **PASS** In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.
  - The evidence describes a design decision and its reason.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` were put on a `model-chat` queue capped at `chat-perf`'s 4 slots, done 2026-09-27 and proven live at 12:00.
  - The evidence covers the components, the queue name, the cap, and the status/time.
- **PASS** The `model-chat` queue is configured through `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set to 4.
  - The evidence lists the configuration names and the value.
- **PASS** The move of chat-model calls onto the `model-chat` queue is behind `Workflow.Patched`.
  - The evidence states it is behind the patch.
- **PASS** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
  - The evidence states how many workers serve it and its composition.
- **PASS** One worker serves the `model-chat` queue because a queue's activities must all be registered on the worker that polls it.
  - The evidence explains the reason for using one worker.
- **PASS** Titles share the `model-chat` queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.
  - The evidence describes the sharing behavior and the resulting order.
- **PASS** The Visibility change was done 2026-09-27 and proven live.
  - The evidence provides the status and date.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence states what the commands read.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence specifies the exit code condition.
- **PASS** `continuum ops sweep`, also exposed as `ops_sweep`, now runs the reconcile sweeps.
  - The evidence says `ops_sweep` runs the sweeps.
- **PASS** The Visibility commands replaced the hand-run polls.
  - The evidence states they replaced the previous method.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
  - The evidence describes how metrics are handled.
- **PASS** The GPU lease change was done 2026-09-27 and proven live.
  - The evidence provides status and date.
- **PASS** The GPU lease is provided by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence specifies the command and its exposure.
- **PASS** A GPU load, unload or restart refuses while another owner holds `gpu`.
  - The evidence states the rule for load/unload/restart.
- **PASS** The session preflight reports the GPU busy when it is held.
  - The evidence describes the preflight behavior.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** The first resume of a task also waits for the workspace to initialize, which clones the task's git repos.
  - The evidence directly states that the first resume waits for the workspace to initialize and that this involves cloning git repos.
- **PASS** The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task's git repos.
  - The evidence states that the first resume can take a while and provides the reason (workspace initialization/cloning repos).
- **PASS** If the CLI gives up first, the task keeps coming up in the background.
  - The evidence explicitly states that if the CLI gives up, the task continues in the background.
- **PASS** `ax get tasks` tells you where the task is while the task keeps coming up in the background.
  - The evidence indicates that ax get tasks can be used to find the task when it is running in the background.
- **FAIL** Every Task runs an image that is pinned by digest. — wrong kind (should be Design)
  - The evidence states that every task runs an image that is pinned by digest.
- **PASS** The image a Task runs is named by `spec.profile.image`, or by `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence specifies the three ways a task's image is named/inherited.

**Missed**
- New tasks start in a Suspended state.
- The `ax resume` command schedules the actor and starts it.
- The `ax suspend` command checkpoints and pauses a task.
- The `ax resume` command restarts a command on the saved `/workspace`.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence directly defines Agent Substrate's role as the compute runtime layer for AX.
- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence describes the architectural dependency of AX on Agent Substrate.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence describes the functional capabilities/actions of Agent Substrate regarding actors.
- **PASS** Agent Substrate also handles actors' networking, egress policies and credential injection.
  - The evidence describes additional functional responsibilities of Agent Substrate.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence states a characteristic of Agent Substrate's design philosophy.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence describes the relationship/orthogonality between AX and Agent Substrate.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence describes the future growth goal of AX.
- **PASS** Google is building AX as its portable agentic platform.
  - The evidence states the current status of AX's development by Google.
- **PASS** The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the intended portability of the AX platform.

