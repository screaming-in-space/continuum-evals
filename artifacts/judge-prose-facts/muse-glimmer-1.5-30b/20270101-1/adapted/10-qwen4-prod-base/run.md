# lab/extract-facts/1

- **Run** `extract-facts-1-213625-run` at 2026-12-29 21:36:25Z
- **Extractor** `continuum/qwen4-35b-a3b-effort`
- **Config** extract-facts/1 /  (config 0, `none`)

67 facts from 4 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

0. **[Design]** In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK's default) while a model has only a few slots.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
1. **[Behaviour]** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Behaviour]** In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Behaviour]** When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
4. **[Behaviour]** When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity's StartToClose already running.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Rule]** Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
6. **[Design]** At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity's StartToClose is already running.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Definition]** In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them.
   > **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
8. **[Behaviour]** In Continuum Engine, a task queue serves tasks in order.
   > **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
9. **[Status]** Today 760 fact records were found queued behind 760 extractions on Continuum Engine's task queue.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
10. **[Status]** Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
11. **[Definition]** In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker's slots for its whole run.
   > **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
12. **[Behaviour]** In Continuum Engine, a slow activity holds one of the worker's slots for the whole duration of its run.
   > **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
13. **[Behaviour]** In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can't get one.
   > Enough of them, and the fast activities on the same queue can't get one.
14. **[Rule]** In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
15. **[Status]** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
16. **[Status]** The Continuum Engine dogfood run was watched by hand through Temporal's HTTP API.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

0. **[Status]** For Projection, the change to put `Embed` on its own queue, capped at the embedder's capacity, was done 2026-09-27.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
1. **[Design]** The Projection queue that carries `Embed`, capped at the embedder's capacity, is `projection-embed`.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
2. **[Design]** `Continuum:Projection:MaxConcurrentEmbeddings` caps the Projection embed queue at 2.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** The `projection-embed` queue serves Projection entries and facts.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Design]** The `projection-embed` queue is behind `Workflow.Patched`.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
5. **[Rule]** The `projection-embed` queue has no schedule-to-close on it because it may wait behind a bulk.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
6. **[Status]** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
7. **[Behaviour]** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
8. **[Status]** Moving the reconcile and orphan sweeps to a `maintenance` queue was done 2026-09-27, read back from the live schedule.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
9. **[Design]** Both the reconcile and the orphan schedules start their sweeps on the `maintenance` queue.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
10. **[Design]** The reconcile and orphan sweeps start their repairs on `projection` by name.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
11. **[Intent]** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches rather than starting one workflow each.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
12. **[Status]** Messaging replaces `AwaitChatReply`'s poll with a signal; this was built 2026-09-27.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
13. **[Status]** The signal-based Messaging change is built but not yet run live.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
14. **[Behaviour]** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
15. **[Behaviour]** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
16. **[Design]** The signal-based Messaging change is behind `Workflow.Patched("chat-reply-by-signal")`.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
17. **[Behaviour]** In the Messaging change, no slot is held while a model writes.
   > No slot is held while a model writes.
18. **[Decision]** In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
19. **[Status]** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` were put on a `model-chat` queue capped at `chat-perf`'s 4 slots, done 2026-09-27 and proven live at 12:00.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
20. **[Design]** The `model-chat` queue is configured through `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set to 4.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
21. **[Design]** The move of chat-model calls onto the `model-chat` queue is behind `Workflow.Patched`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
22. **[Design]** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
23. **[Rule]** One worker serves the `model-chat` queue because a queue's activities must all be registered on the worker that polls it.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
24. **[Rule]** Titles share the `model-chat` queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
25. **[Status]** The Visibility change was done 2026-09-27 and proven live.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
26. **[Behaviour]** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
27. **[Behaviour]** `continuum ops queues` exits 1 when work waits with nobody polling.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
28. **[Behaviour]** `continuum ops sweep`, also exposed as `ops_sweep`, now runs the reconcile sweeps.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
29. **[Status]** The Visibility commands replaced the hand-run polls.
   > They replaced the hand-run polls.
30. **[Design]** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
31. **[Status]** The GPU lease change was done 2026-09-27 and proven live.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
32. **[Design]** The GPU lease is provided by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
33. **[Rule]** A GPU load, unload or restart refuses while another owner holds `gpu`.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
34. **[Behaviour]** The session preflight reports the GPU busy when it is held.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

0. **[Behaviour]** The first resume of a task also waits for the workspace to initialize, which clones the task's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
1. **[Behaviour]** The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** If the CLI gives up first, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** `ax get tasks` tells you where the task is while the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Rule]** Every Task runs an image that is pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
5. **[Design]** The image a Task runs is named by `spec.profile.image`, or by `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

0. **[Definition]** Agent Substrate is the compute runtime layer that AX relies on.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
1. **[Design]** AX relies on Agent Substrate as its compute runtime layer.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate also handles actors' networking, egress policies and credential injection.
   > It also handles their networking, egress policies and credential injection.
4. **[Design]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
5. **[Design]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
6. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
7. **[Status]** Google is building AX as its portable agentic platform.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.
8. **[Intent]** The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-1-213625-run",
  "startedAt": "2026-12-29T21:36:25.8118363Z",
  "sourcePath": "lab/extract-facts/1",
  "extractor": {
    "modelKey": "continuum/qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c3bb-aad4-716e-8c92-5bb27c1b6403",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bb-aad4-79dc-8640-85ec60e64d3e",
          "kind": "Design",
          "statement": "In Continuum Engine, the runtime is oversubscribed because a worker runs up to 100 activities at once (the SDK\u0027s default) while a model has only a few slots.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bb-aad4-7066-a8cc-e51f9ab2ab8d",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bb-aad4-7f11-89fa-3294d11c1664",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bb-aad4-7526-9101-d3b4f5800141",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed, the excess activities queue inside LM Studio, where each activity\u0027s StartToClose is already running.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bb-aad4-75cd-b6be-a0cade7deef7",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed, a burst times out and retries into the same queue, because the activities are queued inside LM Studio with each activity\u0027s StartToClose already running.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bb-aad4-7ecc-ae7a-e30706699783",
          "kind": "Rule",
          "statement": "Waiting belongs at Temporal rather than inside LM Studio, because at Temporal no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bb-aad4-74bc-b899-ad0aa5451a5f",
          "kind": "Design",
          "statement": "At Temporal no StartToClose runs while an activity waits, whereas in LM Studio each queued activity\u0027s StartToClose is already running.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bb-aad4-7770-aa2c-3516b0e4affa",
          "kind": "Definition",
          "statement": "In Continuum Engine, FIFO backlog is one of the three ways a task queue blocks, because a task queue serves in order and a fast task scheduled after a burst of slow ones waits for all of them.",
          "evidence": "**FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bb-aad4-792c-b2ea-76023376a476",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a task queue serves tasks in order.",
          "evidence": "**FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3bb-aad4-7088-8c26-98f9b0d803be",
          "kind": "Status",
          "statement": "Today 760 fact records were found queued behind 760 extractions on Continuum Engine\u0027s task queue.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3bb-aad4-7bc3-9e45-d8786473616a",
          "kind": "Status",
          "statement": "Today no fact landed for 13 minutes in Continuum Engine, while the 760 fact records waited behind the 760 extractions.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3bb-aad4-7faf-ae3b-360b5a969f30",
          "kind": "Definition",
          "statement": "In Continuum Engine, slot starvation is one of the three ways a task queue blocks: a slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "**Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3bb-aad4-7f78-8e73-42731a899092",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a slow activity holds one of the worker\u0027s slots for the whole duration of its run.",
          "evidence": "**Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3bb-aad4-7ab3-8b1d-1f20ba48a04c",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, when enough slow activities hold worker slots, the fast activities on the same queue can\u0027t get one.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3bb-aad4-7a72-9ce2-cf605226dd14",
          "kind": "Rule",
          "statement": "In Continuum Engine, queue blocking is found first in schedule-to-start latency per queue and in the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3bb-aad4-7fc2-9161-9c1db68f4912",
          "kind": "Status",
          "statement": "Today nothing in Continuum reports schedule-to-start latency per queue or the queue\u0027s backlog.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3bb-aad4-7ac6-a957-e3289d677dec",
          "kind": "Status",
          "statement": "The Continuum Engine dogfood run was watched by hand through Temporal\u0027s HTTP API.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bb-aad4-751b-bb64-e18386ed7fa9",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bb-aad4-7385-bd46-cd1dc5f70d00",
          "kind": "Status",
          "statement": "For Projection, the change to put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity, was done 2026-09-27.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bb-aad4-78b1-a719-a77f394819b8",
          "kind": "Design",
          "statement": "The Projection queue that carries \u0060Embed\u0060, capped at the embedder\u0027s capacity, is \u0060projection-embed\u0060.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bb-aad4-7d69-93b3-0da90074c92f",
          "kind": "Design",
          "statement": "\u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 caps the Projection embed queue at 2.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bb-aad4-786e-8bc8-1315ae917a62",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue serves Projection entries and facts.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bb-aad4-71d9-9edb-fd78f58e9f93",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue is behind \u0060Workflow.Patched\u0060.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bb-aad4-7d83-8abf-193e6be160ce",
          "kind": "Rule",
          "statement": "The \u0060projection-embed\u0060 queue has no schedule-to-close on it because it may wait behind a bulk.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bb-aad4-741e-9a76-1eef28be0664",
          "kind": "Status",
          "statement": "The context sweep\u0027s batch was raised to 2,000, and the live schedule was checked to carry 2,000.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bb-aad4-7fd9-85ac-51380c1ceb1a",
          "kind": "Behaviour",
          "statement": "The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bb-aad4-7d1c-9964-4fd2d460e4af",
          "kind": "Status",
          "statement": "Moving the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue was done 2026-09-27, read back from the live schedule.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3bb-aad4-7082-9c65-29e79271d887",
          "kind": "Design",
          "statement": "Both the reconcile and the orphan schedules start their sweeps on the \u0060maintenance\u0060 queue.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3bb-aad4-7445-aeb6-10417c416cec",
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps start their repairs on \u0060projection\u0060 by name.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3bb-aad4-7ddb-a88d-cfd47e36b51e",
          "kind": "Intent",
          "statement": "Long term, step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches rather than starting one workflow each.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3bb-aad4-74fb-b36a-7705b2b47ca7",
          "kind": "Status",
          "statement": "Messaging replaces \u0060AwaitChatReply\u0060\u0027s poll with a signal; this was built 2026-09-27.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3bb-aad4-7faf-bb61-b163a7677f0c",
          "kind": "Status",
          "statement": "The signal-based Messaging change is built but not yet run live.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3bb-aad4-71c0-8e69-d339ecec5d77",
          "kind": "Behaviour",
          "statement": "The chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3bb-aad4-7ae9-b16a-5eadab27e9c0",
          "kind": "Behaviour",
          "statement": "The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3bb-aad4-71f2-b291-a726b4f0dd13",
          "kind": "Design",
          "statement": "The signal-based Messaging change is behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3bb-aad4-745c-8d2a-d492cafed808",
          "kind": "Behaviour",
          "statement": "In the Messaging change, no slot is held while a model writes.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 18,
          "factId": "01a2c3bb-aad4-7d7c-a0da-8cb6d94da34c",
          "kind": "Decision",
          "statement": "In Messaging, the turn stays in the chat workflow rather than becoming a child, because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3bb-aad4-7f4a-a474-38492d2b3561",
          "kind": "Status",
          "statement": "The chat-model calls \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 were put on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots, done 2026-09-27 and proven live at 12:00.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3bb-aad4-70e9-b80b-51c8651e9900",
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is configured through \u0060ModelQueues\u0060 and \u0060Continuum:Workers:ModelChatConcurrency\u0060, set to 4.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3bb-aad4-7b5c-ab67-9ce1a54398cd",
          "kind": "Design",
          "statement": "The move of chat-model calls onto the \u0060model-chat\u0060 queue is behind \u0060Workflow.Patched\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 22,
          "factId": "01a2c3bb-aad4-7987-b3cf-795ca0ad8fff",
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is served by one worker, composed by the Swarm Worker\u0027s host.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 23,
          "factId": "01a2c3bb-aad4-762e-97b1-0ceecda60df0",
          "kind": "Rule",
          "statement": "One worker serves the \u0060model-chat\u0060 queue because a queue\u0027s activities must all be registered on the worker that polls it.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 24,
          "factId": "01a2c3bb-aad4-7d7a-95ac-497790b75133",
          "kind": "Rule",
          "statement": "Titles share the \u0060model-chat\u0060 queue with replies, and since a title is scheduled after its reply, the title waits behind replies, never ahead.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 25,
          "factId": "01a2c3bb-aad4-780c-adb5-a85f2cadd87f",
          "kind": "Status",
          "statement": "The Visibility change was done 2026-09-27 and proven live.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 26,
          "factId": "01a2c3bb-aad4-7a09-9d09-5c409ea66e0b",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060, and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope, reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 27,
          "factId": "01a2c3bb-aad4-7814-9d6d-2118d2b06765",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 28,
          "factId": "01a2c3bb-aad4-7928-bdd5-274dcc0dcf0f",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops sweep\u0060, also exposed as \u0060ops_sweep\u0060, now runs the reconcile sweeps.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 29,
          "factId": "01a2c3bb-aad4-72dc-9a2b-6ca4f803c9c2",
          "kind": "Status",
          "statement": "The Visibility commands replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 30,
          "factId": "01a2c3bb-aad4-7bae-93ad-e33deec122f9",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics, including \u0060temporal_activity_schedule_to_start_latency\u0060, go through OpenTelemetry to the same place as the rest.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 31,
          "factId": "01a2c3bb-aad4-7380-81ba-896e18d89139",
          "kind": "Status",
          "statement": "The GPU lease change was done 2026-09-27 and proven live.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 32,
          "factId": "01a2c3bb-aad4-7dbf-8143-b9ae9f07f32f",
          "kind": "Design",
          "statement": "The GPU lease is provided by \u0060continuum lease take|release|list\u0060, exposed over MCP as \u0060lease_*\u0060.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 33,
          "factId": "01a2c3bb-aad4-783a-b654-bf6ad496d02f",
          "kind": "Rule",
          "statement": "A GPU load, unload or restart refuses while another owner holds \u0060gpu\u0060.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 34,
          "factId": "01a2c3bb-aad4-7926-b43d-64022c595a3b",
          "kind": "Behaviour",
          "statement": "The session preflight reports the GPU busy when it is held.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bb-aad4-742f-9299-13fbfcb9fcc1",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bb-aad4-70f6-b83f-f5ea4a1fdd0b",
          "kind": "Behaviour",
          "statement": "The first resume of a task also waits for the workspace to initialize, which clones the task\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bb-aad4-7ff5-96c2-f9a9be709575",
          "kind": "Behaviour",
          "statement": "The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bb-aad4-704c-b321-50769a6da449",
          "kind": "Behaviour",
          "statement": "If the CLI gives up first, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bb-aad4-7ec5-8aaf-774ad661ae8a",
          "kind": "Behaviour",
          "statement": "\u0060ax get tasks\u0060 tells you where the task is while the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bb-aad4-72b5-b1ca-64a0b2b6f5f1",
          "kind": "Rule",
          "statement": "Every Task runs an image that is pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bb-aad4-73b7-837f-a9cfe414a946",
          "kind": "Design",
          "statement": "The image a Task runs is named by \u0060spec.profile.image\u0060, or by \u0060spec.profile.ateTemplate.name\u0060, or is inherited from the Task\u0027s Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bb-aad4-79ff-b31a-4d5787e664d9",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E AX and Agent Substrate",
      "content": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on. It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them. It also handles their networking, egress policies and credential injection.\n\nAgent Substrate is a low-opinion system in terms of agentic abstractions.\nBesides task execution, AX and Agent Substrate are orthogonal to each other.\n\nAX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection. We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bb-aad4-79b7-b42e-07b3f51354d6",
          "kind": "Definition",
          "statement": "Agent Substrate is the compute runtime layer that AX relies on.",
          "evidence": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bb-aad4-772c-8432-42bf388140d3",
          "kind": "Design",
          "statement": "AX relies on Agent Substrate as its compute runtime layer.",
          "evidence": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bb-aad4-7160-bde8-e1a8d4402c5e",
          "kind": "Behaviour",
          "statement": "Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bb-aad4-7f64-a9dd-9bf184cda606",
          "kind": "Behaviour",
          "statement": "Agent Substrate also handles actors\u0027 networking, egress policies and credential injection.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bb-aad4-7e27-b793-f07c80d1c115",
          "kind": "Design",
          "statement": "Agent Substrate is a low-opinion system in terms of agentic abstractions.",
          "evidence": "Agent Substrate is a low-opinion system in terms of agentic abstractions."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bb-aad4-7d0d-8d50-b8c5aad679f1",
          "kind": "Design",
          "statement": "Besides task execution, AX and Agent Substrate are orthogonal to each other.",
          "evidence": "Besides task execution, AX and Agent Substrate are orthogonal to each other."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bb-aad4-7ac3-a795-5d13f977b303",
          "kind": "Intent",
          "statement": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.",
          "evidence": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bb-aad4-7230-8b47-3937d119325a",
          "kind": "Status",
          "statement": "Google is building AX as its portable agentic platform.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bb-aad4-7132-ab24-545b9e8e3507",
          "kind": "Intent",
          "statement": "The portable agentic platform AX is meant to run the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    }
  ]
}
```
