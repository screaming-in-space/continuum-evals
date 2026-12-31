# Judgement — TASK_QUEUES.md

Extractor `nvidia-nemotron-3-nano-4b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The Task queues section was written on 2026-09-27.
  - The evidence directly states the date the section was written.
- **FAIL** The user requested an analysis of any other room for improvement on task queues getting blocked by slow activities. — wrong kind (should be Purpose)
  - The evidence is a direct quote of the user's request for an analysis.
- **FAIL** Not everything needs to be a single worker; task queues support distributed processing. — unsupported, unfaithful, not atomic
  - The evidence only states that not everything needs to be a single worker, without mentioning distributed processing.
- **PASS** Extraction and projection are fixed in the Task queues section.
  - The evidence confirms that extraction and projection are fixed.

**Missed**
- The section was written after the fact-extraction dogfood run hit it twice in one morning.
- The analysis is based on code and one live run.
- The rest of the section consists of proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **FAIL** In LM Studio, a burst of slow activities times out because each activity's StartToClose is already running, exhausting the worker's slots. — unfaithful, wrong kind (should be Behaviour)
  - The claim attributes the timeout to the exhaustion of the worker's slots, but the text uses the term 'slots' to refer to the model's capacity, contrasting it with the worker's activity count.
- **FAIL** A fast task waits in the queue because it is served FIFO, after all slow tasks in the current batch. — unfaithful, wrong kind (should be Behaviour)
  - The claim introduces the word 'batch' to describe the slow tasks, whereas the text only refers to a 'burst'.
- **PASS** Today there are 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
  - The claim is a faithful and accurate restatement of the specific data provided in the evidence.
- **FAIL** A slow activity holds a worker's slot for its whole run, preventing fast activities on the same queue from acquiring a slot. — wrong kind (should be Behaviour)
  - The claim is a faithful restatement of the text describing the mechanism of slot starvation.

**Missed**
- Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **FAIL** A bounded resource sets its worker's concurrency to the number of its slots. — unsupported
  - The evidence states that a bounded resource sets its concurrency, but does not mention that it is set to the number of its slots.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence explicitly states this rule.
- **FAIL** In Continuum Engine, the MaxConcurrentActivities for the chat-perf model is 4. — unfaithful, wrong kind (should be Status)
  - The evidence confirms the value for the chat-perf model, but the claim adds 'In Continuum Engine', which is not in the text.
- **FAIL** In Continuum Engine, the MaxConcurrentActivities for the extraction model is 1. — unfaithful, wrong kind (should be Status)
  - The evidence confirms the value for the extraction model, but the claim adds 'In Continuum Engine', which is not in the text.
- **PASS** The plus one in the MaxConcurrentActivities value is to keep the next request ready.
  - The evidence explicitly states the reason for adding one to the MaxConcurrentActivities.
- **PASS** Writes, notifications, deliveries and sweeps each get their own queue.
  - The evidence states that these specific entities receive their own queues.
- **FAIL** A queue is capped by its store. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence states that queues can be either uncapped or capped, but the claim asserts they are capped.
- **FAIL** A chat reply is waited for by signal, never by holding a slot. — wrong kind (should be Rule)
  - The evidence explicitly describes the mechanism for waiting for a chat reply.
- **FAIL** A person is waited for by signal, never by holding a slot. — wrong kind (should be Rule)
  - The evidence explicitly describes the mechanism for waiting for a person.

**Missed**
- Writes, notifications, deliveries and sweeps can be uncapped.
- The runtime table contains the number of slots for each model.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In Continuum, the Projection queue is a dedicated queue for embedding entries and facts, capped at the embedder's capacity.
  - The evidence states the Embed queue is its own queue for entries and facts and is capped at the embedder's capacity, supporting the claim.
- **PASS** In Continuum, the Projection queue has a concurrency limit of 2, enforced by `Continuum:Projection:MaxConcurrentEmbeddings` (2).
  - The evidence explicitly links the `projection-embed` queue to the `Continuum:Projection:MaxConcurrentEmbeddings` setting with a value of 2.
- **PASS** In Continuum, the Projection queue has no schedule-to-close, so it may wait behind bulk workflows.
  - The evidence states the queue has no schedule-to-close because it may wait behind a bulk.
- **PASS** In Continuum, the context sweep's batch size is 2,000.
  - The evidence confirms the context sweep's batch was raised to 2,000.
- **PASS** In Continuum, the scheduler updates the existing schedule to the current definition when a sweep changes.
  - The evidence confirms the scheduler updates existing schedules to the current definition.
- **PASS** In Continuum, the reconcile and orphan sweeps use the maintenance queue.
  - The evidence confirms both the reconcile and orphan sweeps start their sweeps in the maintenance queue.
- **PASS** In Continuum, the reconciliation sweep uses the maintenance queue.
  - The evidence confirms the reconciliation sweep starts in the maintenance queue.
- **PASS** In Continuum, the orphan sweep uses the maintenance queue.
  - The evidence confirms the orphan sweep starts in the maintenance queue.
- **PASS** In Continuum, the ingestion workflow embeds a source's sections in batches, not one workflow per section.
  - The evidence explicitly states that the long-term plan is to embed sections in batches rather than one workflow each.
- **PASS** In Continuum, `AwaitChatReply`'s poll is replaced by a signal.
  - The evidence confirms the replacement of the poll with a signal.
- **PASS** In Continuum, the signal is `ChatReplyReady`.
  - The evidence specifies the signal is `ChatReplyReady`.
- **PASS** In Continuum, the chat reply is recorded in one short activity behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence states the reply is recorded in one short activity behind the specified workflow.
- **PASS** In Continuum, the conversation workflow waits on durable timers with a 10-second typing activity between ticks.
  - The evidence describes the conversation workflow waiting on durable timers with a 10-second typing activity between ticks.
- **PASS** In Continuum, no slot is held while a model writes.
  - The evidence explicitly states that no slot is held while a model writes.
- **PASS** In Continuum, the chat turn stays in the chat workflow.
  - The evidence confirms the turn stays in the chat workflow instead of a child.
- **PASS** In Continuum, the chat turn only had to tell its waiter.
  - The evidence confirms the turn only had to tell its waiter.
- **PASS** In Continuum, the model-chat queue is a dedicated queue for chat-model calls.
  - The evidence indicates the `model-chat` queue is used for chat-model calls.
- **PASS** In Continuum, the model-chat queue is capped at 4 slots, matching `chat-perf`'s 4.
  - The evidence confirms the queue is capped at 4 slots, matching the `chat-perf` capacity.
- **PASS** In Continuum, the model-chat queue runs `ExecuteInference` and `GenerateResponse`.
  - The evidence lists `ExecuteInference` and `GenerateResponse` as activities on the `model-chat` queue.
- **PASS** In Continuum, titles share the model-chat queue and are scheduled after replies.
  - The evidence states that titles share the queue and are scheduled after replies.
- **PASS** In Continuum, a title is scheduled after its reply, so it waits behind replies, never ahead.
  - The evidence states that a title is scheduled after its reply so it waits behind replies.
- **PASS** In Continuum, one worker serves the model-chat queue, composed by the Swarm Worker's host.
  - The evidence confirms that one worker, composed by the Swarm Worker's host, serves the queue.
- **PASS** In Continuum, the model-chat queue has a concurrency limit of 4, registered as `Continuum:Workers:ModelChatConcurrency`.
  - The evidence confirms the concurrency limit of 4 and its registration via `Continuum:Workers:ModelChatConcurrency`.
- **PASS** In Continuum, `continuum ops queues` reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence states that `continuum ops queues` reads pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`.
- **PASS** In Continuum, `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence confirms that `continuum ops queues` exits with code 1 when work waits with no polling.
- **PASS** In Continuum, the `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
  - The evidence confirms `continuum ops sweep` runs the reconcile sweeps.
- **PASS** In Continuum, the SDK's metrics go through OpenTelemetry to the same place as the rest.
  - The evidence states that SDK metrics go through OpenTelemetry to the same place as the rest.
- **PASS** In Continuum, the function `continuum lease take|release|list` manages GPU leases.
  - The evidence identifies `continuum lease take|release|list` as the way to manage GPU leases.
- **FAIL** In Continuum, the GPU lease function is a load, unload or restart refuses while another owner holds gpu. — unsupported, unfaithful
  - The claim is ungrammatical and incorrectly asserts that the function *is* a refusal, rather than describing its behavior.
- **PASS** In Continuum, the session preflight reports the session busy when a GPU lease is busy.
  - The evidence states that the session preflight reports the GPU/owner status as busy.
- **PASS** In Continuum, the GPU lease function runs over MCP.
  - The evidence shows the lease functions run over MCP.

**Missed**
- The `projection-embed` queue is behind `Workflow.Patched`.
- The reconcile and orphan sweeps start their repairs on the `projection` queue by name.
- The `continuum ops sweep` replaced the hand-run polls.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Spawning multiple workers with role arguments makes infrastructure visibility poor, as it looks like one app externally. — wrong kind (should be Behaviour)
  - The evidence is a quote from Tristan describing a consequence of an action, rather than a rule of the system.
- **PASS** The three roles built on 2026-09-27 and proved live are model, ingest and sessions.
  - The evidence explicitly names the three roles and the date they were built and proven live.
- **FAIL** The three roles after the restart are continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker. — unfaithful
  - The evidence provides the worker names in parentheses as identifiers for the roles, not as the names of the roles themselves.
- **PASS** Each queue showed exactly one poller after the restart.
  - The evidence explicitly confirms the poller count per queue after the restart.
- **FAIL** The model-chat workflow is coarser than the five below because its activities need model role registrations in the same process. — wrong kind (should be Design)
  - The evidence provides the reason why the model-chat workflow is coarser.
- **FAIL** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it. — wrong kind (should be Design)
  - The evidence describes the current allocation of the extraction and embedding workloads to the ingest role.
- **PASS** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
  - The evidence describes how the AppHost initiates the Swarm Worker.
- **PASS** The Swarm Worker has five resources: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence lists the specific five resources assigned to the Swarm Worker.
- **PASS** Today the dashboard, health tree and traces show each workload apart, its restarts and its load, but they all read as one app.
  - The evidence confirms that while workloads are shown separately, they appear as a single app in the mentioned tools.
- **PASS** Today the workloads read as one app.
  - The evidence states that the workloads read as one app.
- **FAIL** A role moves to another machine by starting it there. — wrong kind (should be Behaviour)
  - The evidence describes the mechanism for moving a role to another machine.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence explicitly states that the Swarm Worker runs every queue in a single process.
- **PASS** The process gives each workload its own failure, memory and scaling.
  - The evidence describes the benefits that processes provide to each workload.
- **FAIL** Each model worker polls only the queues its model serves. — wrong kind (should be Behaviour)
  - The evidence describes the specific polling behavior of model workers.
- **FAIL** The runtime is never offered more than it has slots for, wherever the work comes from. — wrong kind (should be Behaviour)
  - The evidence describes the resulting state of the runtime due to the polling behavior.

**Missed**
- Model workers are capped at their model's slots and run only model-calling queues.
- Adding a GPU is equivalent to adding a worker.
- The store worker is CPU and I/O bound and is uncapped.
- The Events Worker handles signals and deliveries without model code.
- Sessions consist of Claude Code turns that run for minutes and spawn processes.
- The current setup costs no new project.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity that makes a record or title jump ahead in one queue.
  - The evidence defines Task queue priority in parentheses.
- **FAIL** Task queue priority is available in newer Temporal servers and SDKs. — wrong kind (should be Status)
  - The evidence states that Task queue priority is present in newer versions of servers and SDKs.
- **FAIL** Whether the dev server supports Task queue priority is unchecked, so separate queues work today either way. — unfaithful
  - The evidence presents two separate facts, but the claim uses 'so' to incorrectly imply a causal relationship between the unverified support status and the functionality of separate queues.
- **FAIL** Whether `Temporalio` supports Task queue priority is unchecked, so separate queues work today either way. — unfaithful
  - The evidence presents two separate facts, but the claim uses 'so' to incorrectly imply a causal relationship between the unverified support status and the functionality of separate queues.
- **FAIL** Today separate queues work either way, because support is unchecked. — unfaithful
  - The evidence states that queues work regardless of support, but the claim uses 'because' to falsely attribute their functionality to the unverified support status.

**Missed**
- The support of Task queue priority in the dev server and `Temporalio` is unchecked.
- Separate queues work today regardless of whether the dev server or `Temporalio` support Task queue priority.

