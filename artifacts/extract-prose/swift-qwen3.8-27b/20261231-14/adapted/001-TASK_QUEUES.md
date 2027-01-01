# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/TASK_QUEUES.md

- **Run** `extract-prose-swift-qwen3.8-27b-20261231-14-adapted` at 2027-01-01 02:03:19Z
- **Extractor** `swift-qwen3.8-27b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

72 facts from 7 sections, 25 rejected.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

1. **[Status]** The Task Queues analysis was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Purpose]** The Task Queues analysis was written after the fact-extraction dogfood run hit the issue of slow work blocking fast work twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
3. **[Behaviour]** The user requested an analysis of room for improvement on task queues getting blocked by slow activities, noting it is a common recurrence and that not everything needs to be a single worker.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
4. **[Status]** The Task Queues analysis is based on the code and one live run.
   > **Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals.
5. **[Status]** In the Task Queues analysis, extraction and projection are fixed.
   > **Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals.
6. **[Status]** In the Task Queues analysis, the rest of the items are proposals.
   > **Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

1. **[Design]** A worker runs up to 100 activities at once by the SDK's default.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Design]** A model has a few slots.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Behaviour]** When the runtime is oversubscribed, the excess of activities queues inside LM Studio.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
4. **[Behaviour]** Inside LM Studio, each activity's StartToClose is already running.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Behaviour]** When the runtime is oversubscribed, a burst times out and retries into the same queue because each activity's StartToClose is already running inside LM Studio.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
6. **[Rule]** Waiting for activities belongs at Temporal, where no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Behaviour]** A task queue serves tasks in order.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
8. **[Behaviour]** A fast task scheduled after a burst of slow ones waits for all of them because a task queue serves in order.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
9. **[Status]** Today, 760 fact records were found queued behind 760 extractions, and no fact landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
10. **[Behaviour]** A slow activity holds one of the worker's slots for its whole run.
   > A slow activity holds one of the worker's slots for its whole run.
11. **[Behaviour]** When enough slow activities hold slots, the fast activities on the same queue can't get one.
   > Enough of them, and the fast activities on the same queue can't get one.
12. **[Behaviour]** Queue blocking is found first in schedule-to-start latency per queue, and the queue's backlog.
   > Where it's found first: schedule-to-start latency per queue, and the queue's backlog.
13. **[Status]** Nothing in Continuum reports schedule-to-start latency or the queue's backlog yet.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
14. **[Status]** The dogfood run was watched through Temporal's HTTP API by hand.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

_No facts._

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

1. **[Rule]** A bounded resource sets the concurrency of its worker.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
2. **[Rule]** Fast work never shares a queue with slow work.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
3. **[Design]** Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model's slots.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Design]** In the runtime table, the model slots are 4 for chat-perf, 1 for extraction, plus one to keep the next request ready.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
5. **[Design]** Writes, notifications, deliveries and sweeps get queues of their own, which are uncapped or capped by their store.
   > Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
6. **[Rule]** Anything that waits for something else, such as a chat reply or a person, waits by signal, never by holding a slot.
   > Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

1. **[Intent]** In the long term, the ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
2. **[Rule]** The chat reply mechanism holds no slot while a model writes.
   > No slot is held while a model writes.
3. **[Design]** The chat turn stays in the chat workflow rather than a child because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
4. **[Design]** One worker serves the `model-chat` queue.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
5. **[Design]** The worker that serves the `model-chat` queue is composed by the Swarm Worker's host.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
6. **[Rule]** All activities on a queue must be registered on the worker that polls it, so one worker serves the `model-chat` queue.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
7. **[Design]** Titles are scheduled after their reply, so they wait behind replies and never ahead.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
8. **[Behaviour]** The `continuum ops sweep` command runs the reconcile sweeps.
   > `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
9. **[Status]** The `continuum ops queues` and `continuum ops sweep` commands replaced the hand-run polls.
   > They replaced the hand-run polls.
10. **[Design]** The SDK's `temporal_activity_schedule_to_start_latency` metrics go through OpenTelemetry to the same place as the rest.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.

**Rejected**
- _[Design]_ The `Embed` activity runs on the `projection-embed` queue. — evidence does not appear in the section
  - evidence: "put `Embed` on its own queue, capped at the embedder's capacity **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;"
- _[Design]_ The `Embed` activity is capped at 2 concurrent executions by `Continuum:Projection:MaxConcurrentEmbeddings`. — evidence does not appear in the section
  - evidence: "put `Embed` on its own queue, capped at the embedder's capacity **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;"
- _[Behaviour]_ The `projection-embed` queue handles embeddings for entries and facts. — evidence does not appear in the section
  - evidence: "put `Embed` on its own queue, capped at the embedder's capacity **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;"
- _[Design]_ The `projection-embed` queue operates behind the `Workflow.Patched` feature flag. — evidence does not appear in the section
  - evidence: "put `Embed` on its own queue, capped at the embedder's capacity **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;"
- _[Rule]_ The `projection-embed` queue has no schedule-to-close because it may wait behind a bulk. — evidence does not appear in the section
  - evidence: "put `Embed` on its own queue, capped at the embedder's capacity **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;"
- _[Design]_ The context sweep has a batch size of 2,000. — evidence does not appear in the section
  - evidence: "raise the context sweep's batch **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
- _[Behaviour]_ The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — evidence does not appear in the section
  - evidence: "raise the context sweep's batch **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
- _[Status]_ Today the live schedule for the context sweep carries a batch size of 2,000. — evidence does not appear in the section
  - evidence: "raise the context sweep's batch **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
- _[Design]_ The reconcile and orphan sweeps run on the `maintenance` queue. — evidence does not appear in the section
  - evidence: "move the reconcile and orphan sweeps to a `maintenance` queue **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;"
- _[Design]_ The reconcile and orphan sweeps start their repairs on the `projection` queue by name. — evidence does not appear in the section
  - evidence: "move the reconcile and orphan sweeps to a `maintenance` queue **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;"
- _[Status]_ Today the replacement for `AwaitChatReply` is built but not yet run live. — evidence does not appear in the section
  - evidence: "replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Behaviour]_ The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt. — evidence does not appear in the section
  - evidence: "replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ The conversation workflow waits on durable timers with a 10-second typing activity between ticks. — evidence does not appear in the section
  - evidence: "replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Behaviour]_ The conversation workflow records the reply in one short activity. — evidence does not appear in the section
  - evidence: "replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ The chat reply signal mechanism operates behind `Workflow.Patched("chat-reply-by-signal")`. — evidence does not appear in the section
  - evidence: "replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ Chat-model calls run on the `model-chat` queue. — evidence does not appear in the section
  - evidence: "`Chat-model calls` on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Design]_ The `model-chat` queue is capped at 4 slots by `Continuum:Workers:ModelChatConcurrency`. — evidence does not appear in the section
  - evidence: "`Chat-model calls` on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Design]_ The `ExecuteInference`, `GenerateResponse`, title, and `CallLlm` activities run on the `model-chat` queue. — evidence does not appear in the section
  - evidence: "`Chat-model calls` on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Design]_ The `model-chat` queue activities operate behind `Workflow.Patched`. — evidence does not appear in the section
  - evidence: "`Chat-model calls` on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Behaviour]_ The `continuum ops queues` command reads each queue's pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`. — evidence does not appear in the section
  - evidence: "`Visibility` **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling;"
- _[Behaviour]_ The `continuum ops queues` command exits with code 1 when work waits with nobody polling. — evidence does not appear in the section
  - evidence: "`Visibility` **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling;"
- _[Behaviour]_ The MCP `ops_status` `queues` scope reads each queue's pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`. — evidence does not appear in the section
  - evidence: "`Visibility` **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling;"
- _[Behaviour]_ The `continuum lease take`, `continuum lease release`, and `continuum lease list` commands are available for managing a GPU lease. — evidence does not appear in the section
  - evidence: "`A GPU lease` **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."
- _[Rule]_ A load, unload, or restart refuses to run while another owner holds the `gpu`. — evidence does not appear in the section
  - evidence: "`A GPU lease` **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."
- _[Behaviour]_ The session preflight reports the GPU as busy. — evidence does not appear in the section
  - evidence: "`A GPU lease` **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

1. **[Design]** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint because it all looks like one app externally.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** On 2026-09-27, three roles were built and proven live: model, ingest, and sessions.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Definition]** The model, ingest, and sessions roles correspond to continuum-swarm-worker, continuum-ingest-worker, and continuum-sessions-worker.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Status]** After the restart on 2026-09-27, every queue showed exactly one poller.
   > Built 2026-09-27, proven live: three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
5. **[Design]** Model-chat activities need the model role's registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Intent]** Extraction shares the ingest role with its records and embedding until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
7. **[Design]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Definition]** The Continuum__Worker__Roles setting names the queues a Swarm Worker role serves.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
9. **[Design]** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store, and continuum-worker-sessions.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
10. **[Behaviour]** The dashboard, the health tree, and the traces show each workload apart, including its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
11. **[Status]** Today the dashboard, health tree, and traces all read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
12. **[Design]** The one-binary-many-roles design costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
13. **[Behaviour]** A role moves to another machine by starting it there.
   > It costs no new project, and a role moves to another machine by starting it there.
14. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
15. **[Design]** Queues give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
16. **[Design]** Processes give each workload its own failure, memory, and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
17. **[Design]** There is one model worker per model host.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
18. **[Status]** Today the 5090 runs a model worker.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
19. **[Design]** Model workers run only the model-calling queues.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
20. **[Design]** Each model worker is capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
21. **[Behaviour]** Adding a GPU is adding a worker.
   > Adding a GPU is adding a worker.
22. **[Design]** The store worker handles records, projections' writes, purges, and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps.
23. **[Design]** The store worker is CPU and I/O bound.
   > CPU and I/O bound, uncapped.
24. **[Design]** The store worker is uncapped.
   > CPU and I/O bound, uncapped.
25. **[Status]** The Events Worker exists.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
26. **[Design]** The Events Worker handles signals and deliveries.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
27. **[Design]** The Events Worker contains no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
28. **[Design]** The Sessions worker handles Claude Code turns.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
29. **[Behaviour]** Claude Code turns run for minutes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
30. **[Behaviour]** Claude Code turns spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
31. **[Behaviour]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
32. **[Rule]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

1. **[Definition]** Task queue priority is a priority key on an activity that allows a record or a title to jump ahead in one queue.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Status]** Task queue priority is available in newer Temporal servers and SDKs.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
3. **[Status]** Whether the dev server and Temporalio support Task queue priority is unchecked.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
4. **[Status]** Separate queues work today regardless of whether the dev server and Temporalio support Task queue priority.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-swift-qwen3.8-27b-20261231-14-adapted",
  "startedAt": "2027-01-01T02:03:19.1903091Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/TASK_QUEUES.md",
  "extractor": {
    "modelKey": "swift-qwen3.8-27b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cefc-bb19-71b8-94c2-659bf0c17928",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Task Queues analysis was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Task Queues analysis was written after the fact-extraction dogfood run hit the issue of slow work blocking fast work twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The user requested an analysis of room for improvement on task queues getting blocked by slow activities, noting it is a common recurrence and that not everything needs to be a single worker.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Task Queues analysis is based on the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the Task Queues analysis, extraction and projection are fixed.",
          "evidence": "**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the Task Queues analysis, the rest of the items are proposals.",
          "evidence": "**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefc-bb19-7ddc-9432-0616be3dfd25",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A worker runs up to 100 activities at once by the SDK\u0027s default.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A model has a few slots.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed, the excess of activities queues inside LM Studio.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Inside LM Studio, each activity\u0027s StartToClose is already running.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed, a burst times out and retries into the same queue because each activity\u0027s StartToClose is already running inside LM Studio.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Waiting for activities belongs at Temporal, where no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A task queue serves tasks in order.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A fast task scheduled after a burst of slow ones waits for all of them because a task queue serves in order.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today, 760 fact records were found queued behind 760 extractions, and no fact landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When enough slow activities hold slots, the fast activities on the same queue can\u0027t get one.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Queue blocking is found first in schedule-to-start latency per queue, and the queue\u0027s backlog.",
          "evidence": "Where it\u0027s found first: schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Nothing in Continuum reports schedule-to-start latency or the queue\u0027s backlog yet.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The dogfood run was watched through Temporal\u0027s HTTP API by hand.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefc-bb19-77b3-a2ba-c61bc65e0c00",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cefc-bb19-7cd7-83d2-c31dece84da9",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "A bounded resource sets the concurrency of its worker.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Fast work never shares a queue with slow work.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every activity that calls a model runs on a queue whose MaxConcurrentActivities is that model\u0027s slots.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the runtime table, the model slots are 4 for chat-perf, 1 for extraction, plus one to keep the next request ready.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Writes, notifications, deliveries and sweeps get queues of their own, which are uncapped or capped by their store.",
          "evidence": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Anything that waits for something else, such as a chat reply or a person, waits by signal, never by holding a slot.",
          "evidence": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefc-bb19-7c39-9dbf-5706db1a91fa",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "In the long term, the ingestion workflow is meant to embed a source\u0027s sections in batches, not one workflow each.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The chat reply mechanism holds no slot while a model writes.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The chat turn stays in the chat workflow rather than a child because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "One worker serves the \u0060model-chat\u0060 queue.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The worker that serves the \u0060model-chat\u0060 queue is composed by the Swarm Worker\u0027s host.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "All activities on a queue must be registered on the worker that polls it, so one worker serves the \u0060model-chat\u0060 queue.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Titles are scheduled after their reply, so they wait behind replies and never ahead.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060continuum ops sweep\u0060 command runs the reconcile sweeps.",
          "evidence": "\u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060continuum ops queues\u0060 and \u0060continuum ops sweep\u0060 commands replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The SDK\u0027s \u0060temporal_activity_schedule_to_start_latency\u0060 metrics go through OpenTelemetry to the same place as the rest.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        }
      ],
      "rejected": [
        {
          "kind": "Design",
          "statement": "The \u0060Embed\u0060 activity runs on the \u0060projection-embed\u0060 queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "kind": "Design",
          "statement": "The \u0060Embed\u0060 activity is capped at 2 concurrent executions by \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060projection-embed\u0060 queue handles embeddings for entries and facts.",
          "reason": "evidence does not appear in the section",
          "evidence": "put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue operates behind the \u0060Workflow.Patched\u0060 feature flag.",
          "reason": "evidence does not appear in the section",
          "evidence": "put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "kind": "Rule",
          "statement": "The \u0060projection-embed\u0060 queue has no schedule-to-close because it may wait behind a bulk.",
          "reason": "evidence does not appear in the section",
          "evidence": "put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "kind": "Design",
          "statement": "The context sweep has a batch size of 2,000.",
          "reason": "evidence does not appear in the section",
          "evidence": "raise the context sweep\u0027s batch **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "kind": "Behaviour",
          "statement": "The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "reason": "evidence does not appear in the section",
          "evidence": "raise the context sweep\u0027s batch **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "kind": "Status",
          "statement": "Today the live schedule for the context sweep carries a batch size of 2,000.",
          "reason": "evidence does not appear in the section",
          "evidence": "raise the context sweep\u0027s batch **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps run on the \u0060maintenance\u0060 queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps start their repairs on the \u0060projection\u0060 queue by name.",
          "reason": "evidence does not appear in the section",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "kind": "Status",
          "statement": "Today the replacement for \u0060AwaitChatReply\u0060 is built but not yet run live.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Behaviour",
          "statement": "The chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers with a 10-second typing activity between ticks.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Behaviour",
          "statement": "The conversation workflow records the reply in one short activity.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "The chat reply signal mechanism operates behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "Chat-model calls run on the \u0060model-chat\u0060 queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Chat-model calls\u0060 on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is capped at 4 slots by \u0060Continuum:Workers:ModelChatConcurrency\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Chat-model calls\u0060 on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Design",
          "statement": "The \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, title, and \u0060CallLlm\u0060 activities run on the \u0060model-chat\u0060 queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Chat-model calls\u0060 on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue activities operate behind \u0060Workflow.Patched\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Chat-model calls\u0060 on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060continuum ops queues\u0060 command reads each queue\u0027s pollers, backlog, oldest wait, and rates from \u0060DescribeTaskQueue\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Visibility\u0060 **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling;"
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060continuum ops queues\u0060 command exits with code 1 when work waits with nobody polling.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Visibility\u0060 **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling;"
        },
        {
          "kind": "Behaviour",
          "statement": "The MCP \u0060ops_status\u0060 \u0060queues\u0060 scope reads each queue\u0027s pollers, backlog, oldest wait, and rates from \u0060DescribeTaskQueue\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060Visibility\u0060 **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling;"
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060continuum lease take\u0060, \u0060continuum lease release\u0060, and \u0060continuum lease list\u0060 commands are available for managing a GPU lease.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060A GPU lease\u0060 **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "kind": "Rule",
          "statement": "A load, unload, or restart refuses to run while another owner holds the \u0060gpu\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060A GPU lease\u0060 **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "kind": "Behaviour",
          "statement": "The session preflight reports the GPU as busy.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060A GPU lease\u0060 **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ]
    },
    {
      "entryId": "01a2cefc-bb1a-776e-a6ba-15ba3c967cfb",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint because it all looks like one app externally.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "On 2026-09-27, three roles were built and proven live: model, ingest, and sessions.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The model, ingest, and sessions roles correspond to continuum-swarm-worker, continuum-ingest-worker, and continuum-sessions-worker.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "After the restart on 2026-09-27, every queue showed exactly one poller.",
          "evidence": "Built 2026-09-27, proven live: three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Model-chat activities need the model role\u0027s registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Extraction shares the ingest role with its records and embedding until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The Continuum__Worker__Roles setting names the queues a Swarm Worker role serves.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store, and continuum-worker-sessions.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree, and the traces show each workload apart, including its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the dashboard, health tree, and traces all read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The one-binary-many-roles design costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A role moves to another machine by starting it there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Queues give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Processes give each workload its own failure, memory, and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "There is one model worker per model host.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the 5090 runs a model worker.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Model workers run only the model-calling queues.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each model worker is capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Adding a GPU is adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker handles records, projections\u0027 writes, purges, and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker is uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Events Worker exists.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Events Worker handles signals and deliveries.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Events Worker contains no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Sessions worker handles Claude Code turns.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Claude Code turns run for minutes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Claude Code turns spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefc-bb1a-772c-b827-5b3a0e0f21e3",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Task queue priority is a priority key on an activity that allows a record or a title to jump ahead in one queue.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Task queue priority is available in newer Temporal servers and SDKs.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Whether the dev server and Temporalio support Task queue priority is unchecked.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Separate queues work today regardless of whether the dev server and Temporalio support Task queue priority.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    }
  ]
}
```
