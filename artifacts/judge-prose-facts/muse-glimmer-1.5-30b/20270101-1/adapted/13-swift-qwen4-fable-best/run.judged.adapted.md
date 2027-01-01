# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** TASK_QUEUES.md was written on 2026-09-27.
  - The evidence states the writing date as 2026-09-27 and the claim asserts only that date for TASK_QUEUES.md.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The quoted user request explicitly asks for analysis of other improvement opportunities for task queues blocked by slow activities and the claim repeats only that request.
- **PASS** The user says that task queues getting blocked by slow activities is a common recurrence.
  - The quoted user statement calls the task-queue blocking issue a common recurrence and the claim attributes only that characterization to the user.
- **FAIL** The user wishes for proactive behavior about the common recurrence, matching the user's own. — not standalone
  - The evidence supports the wish for proactive behavior, but the claim refers only to 'the common recurrence' without naming the task-queue blocking problem, so it cannot be read alone.
- **PASS** The user said that not everything needs to be a single worker.
  - The second quoted user statement says not everything needs to be a single worker and the claim repeats only that statement.
- **PASS** The Task queues section is an analysis from the code and one live run.
  - The Status evidence describes the section as an analysis from the code and one live run and the claim asserts only that source basis.
- **PASS** In Task queues, extraction and projection are fixed (below).
  - The evidence states extraction and projection are fixed below and the claim repeats only that status with its qualifier.
- **FAIL** In Task queues, the rest are proposals. — not standalone
  - The evidence supports that the rest are proposals, but the claim uses 'the rest' without identifying what remains after extraction and projection, so it cannot be read alone.

**Missed**
- The fact-extraction dogfood run hit the task-queue blocking problem twice in one morning before the document was written.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the task queues doc, the first of the three ways a queue blocks is that the runtime is oversubscribed.
  - The evidence lists 'The runtime is oversubscribed' as the first numbered blocking way in the section, and the claim restates that position and subject without adding detail.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence states a worker runs up to 100 activities at once and identifies 100 as the SDK default, which the claim restates exactly.
- **PASS** A model has a few slots.
  - The evidence states that a model has a few slots, which the claim repeats without change.
- **PASS** The excess activities queue inside LM Studio.
  - The evidence states that the excess queues inside LM Studio, and the surrounding sentence identifies that excess as activities, which the claim states.
- **PASS** Each activity's StartToClose is already running while the excess queues inside LM Studio.
  - The evidence places each activity's StartToClose as already running where the excess queues inside LM Studio, which the claim restates as a timing relation.
- **PASS** A burst times out and retries into the same queue.
  - The evidence states that a burst times out and retries into the same queue, which the claim repeats exactly.
- **PASS** In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.
  - The evidence prescribes that waiting belongs at Temporal where no StartToClose runs, and the claim preserves that rule and its qualifying reason.
- **PASS** No StartToClose runs at Temporal.
  - The evidence locates the no-StartToClose condition at Temporal, which the claim states as a property of Temporal without adding a new condition.
- **PASS** In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog.
  - The evidence lists 'FIFO backlog' as the second numbered blocking way in the section, and the claim restates that position and subject.
- **PASS** A task queue serves in order.
  - The evidence states that a task queue serves in order, which the claim repeats exactly.
- **PASS** A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.
  - The evidence gives both the in-order service and the consequence that a later fast task waits for all slow ones, which the claim joins as cause and effect.
- **PASS** Today 760 fact records were found queued behind 760 extractions.
  - The evidence reports today that 760 fact records were queued behind 760 extractions, which the claim repeats with the today qualifier preserved.
- **PASS** Today no fact landed for 13 minutes.
  - The evidence reports today that no fact landed for 13 minutes, which the claim repeats with the duration and today qualifier preserved.
- **PASS** In the task queues doc, the third of the three ways a queue blocks is slot starvation.
  - The evidence lists 'Slot starvation' as the third numbered blocking way in the section, and the claim restates that position and subject.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence states that a slow activity holds one of the worker's slots for its whole run, which the claim repeats exactly.
- **PASS** When enough slow activities hold slots, the fast activities on the same queue can't get one of the worker's slots.
  - The evidence says enough slow activities holding slots leave fast activities on the same queue unable to get one, which the claim restates with the worker's slot made explicit from the preceding sentence.
- **PASS** In the task queues doc, a queue's blocking is found first by schedule-to-start latency per queue and the queue's backlog.
  - The evidence identifies schedule-to-start latency per queue and the queue's backlog as where blocking is found first, which the claim restates as the detection signals.
- **PASS** Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.
  - The evidence states that nothing in Continuum reports either of the two preceding signals yet, which the claim expands into both signals while preserving yet.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand.
  - The evidence states that the dogfood run was watched through Temporal's HTTP API by hand, which the claim repeats exactly.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the task queues, the `context` (extraction) queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the context (extraction) queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `context` (extraction) queue's slow activity is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
  - The evidence row lists ExtractFacts as the slow activity with the stated Lightning duration and the claim restates those details, so it is sound.
- **PASS** Today the `context` (extraction) queue has no fast activities.
  - The evidence row gives none now in the fast column for the context (extraction) queue and the claim restates that as no fast activities today, so it is sound.
- **PASS** The `context` (extraction) queue runs at a concurrency of 2, fixed today.
  - The evidence row gives concurrency 2 and marks it fixed today for the context (extraction) queue and the claim restates both points, so it is sound.
- **PASS** Before it was fixed, the `context` (extraction) queue had a concurrency of 100 against 1 slot.
  - The evidence row states the context (extraction) queue was 100 against 1 slot before the fix and the claim restates that prior state, so it is sound.
- **PASS** The `context` (extraction) queue's risk is rated fixed.
  - The evidence row gives fixed as the risk for the context (extraction) queue and the claim restates that risk rating, so it is sound.
- **PASS** In the task queues, the `context-record` queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the context-record queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `context-record` queue has no slow activities.
  - The evidence row gives none in the slow column for the context-record queue and the claim restates that there are no slow activities, so it is sound.
- **PASS** The `context-record` queue's fast activity is `RecordFacts`.
  - The evidence row lists RecordFacts as the fast activity for the context-record queue and the claim restates it, so it is sound.
- **PASS** The `context-record` queue runs at a concurrency of 100.
  - The evidence row gives concurrency 100 for the context-record queue and the claim restates that value, so it is sound.
- **PASS** The `context-record` queue's risk is fixed today, because records had queued behind extractions.
  - The evidence row gives fixed today and explains that records had queued behind extractions and the claim restates that status and reason, so it is sound.
- **PASS** In the task queues, the `projection` / `projection-embed` queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the projection and projection-embed queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `projection` / `projection-embed` queue's slow activities are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
  - The evidence row lists Embed for entries and facts and the orphan sweep up to 10 min as the slow activities and the claim restates them, so it is sound.
- **PASS** The `projection` / `projection-embed` queue's fast activities are Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The evidence row lists Qdrant and FalkorDB writes, marking projected and the drift query as fast activities and the claim restates them, so it is sound.
- **PASS** The `projection` / `projection-embed` queue runs at a concurrency of 2 for embedding, fixed today, and 100 for the rest.
  - The evidence row gives concurrency 2 for embedding fixed today and 100 for the rest and the claim restates both values, so it is sound.
- **PASS** Today the `projection` / `projection-embed` queue's risk is fixed after a live finding: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.
  - The evidence row gives fixed today found live and states the ingest started 761 entry and 77 fact projections while the embedder was unloaded and the claim restates that status and finding, so it is sound.
- **PASS** Of the 761 entry projections and 77 fact projections started by the ingest while the embedder was unloaded, 761 have failed.
  - The evidence states 761 entry and 77 fact projections were started while the embedder was unloaded and that 761 have failed and the claim restates those counts and failures, so it is sound.
- **FAIL** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. — not atomic
  - The evidence gives the arrival, the uncapped arrival and the embedder gaining nothing from parallel requests, but the claim bundles those separate points into one assertion so it is not atomic.
- **PASS** The embedder gains nothing from parallel requests.
  - The evidence states the embedder gains nothing from parallel requests and the claim restates that property, so it is sound.
- **PASS** On the `projection` / `projection-embed` queue, the sweeps wait behind the bulk.
  - The evidence states the sweeps wait behind the bulk and the claim restates that behaviour for the projection queue, so it is sound.
- **PASS** The context sweep takes 100 per 15 minutes.
  - The evidence states the context sweep takes 100 per 15 minutes and the claim restates that rate, so it is sound.
- **PASS** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
  - The evidence states repair is slow because the context sweep takes 100 per 15 minutes, about 2 hours for this backlog, and the claim restates that calculation, so it is sound.
- **PASS** In the task queues, the `inference` queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the inference queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `inference` queue's slow activity is `ExecuteInference`, the chat model, streamed and up to 5 min.
  - The evidence row lists ExecuteInference as the slow activity with the stated chat model, streamed and up to 5 min details and the claim restates them, so it is sound.
- **PASS** The `inference` queue has no fast activities, because the rest of its activities are local activities.
  - The evidence row gives none and notes the rest are local activities for the inference queue and the claim restates that there are no fast activities for that reason, so it is sound.
- **PASS** The `inference` queue runs at a concurrency of 100.
  - The evidence row gives concurrency 100 for the inference queue and the claim restates that value, so it is sound.
- **PASS** The `inference` queue's risk is rated 1, because `chat-perf` has 4 slots.
  - The evidence row gives risk 1 and states chat-perf has 4 slots and the claim restates that risk and its slot dependency, so it is sound.
- **FAIL** On the `inference` queue, a burst beyond 4 queues in LM Studio, which has 4 slots. — unsupported, unfaithful, not standalone
  - The evidence attributes the 4 slots to chat-perf and only says a burst beyond 4 queues in LM Studio, so the claim misattributes the slots to LM Studio and is also a fragment without a complete standalone assertion.
- **PASS** In the task queues, the `chat` queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the chat queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `chat` queue's slow activities are `GenerateResponse` and the title, both model calls.
  - The evidence row lists GenerateResponse and the title as slow activities and notes both are model calls and the claim restates them, so it is sound.
- **PASS** The `chat` queue's fast activities are purge activities.
  - The evidence row lists purge activities as the fast activities for the chat queue and the claim restates them, so it is sound.
- **PASS** The `chat` queue runs at a concurrency of 100.
  - The evidence row gives concurrency 100 for the chat queue and the claim restates that value, so it is sound.
- **PASS** The `chat` queue's risk is rated 1 and 2, because it uses the same 4 slots.
  - The evidence row gives risk 1 and 2 and states the same 4 slots and the claim restates that rating and shared slot basis, so it is sound.
- **PASS** On the `chat` queue, a title waits in the same line as a person's reply.
  - The evidence states a title waits in the same line as a person's reply and the claim restates that behaviour, so it is sound.
- **PASS** In the task queues, the `agent` queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the agent queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `agent` queue's slow activities are `CallLlm` and tools that ingest documents.
  - The evidence row lists CallLlm and tools that ingest documents as the slow activities for the agent queue and the claim restates them, so it is sound.
- **PASS** The `agent` queue's fast activities are other tools.
  - The evidence row lists other tools as the fast activities for the agent queue and the claim restates them, so it is sound.
- **PASS** The `agent` queue runs at a concurrency of 100.
  - The evidence row gives concurrency 100 for the agent queue and the claim restates that value, so it is sound.
- **PASS** The `agent` queue's risk is rated 1 for the model, while tool calls are mixed.
  - The evidence row gives risk 1 for the model and notes tool calls are mixed and the claim restates both parts of that risk assessment, so it is sound.
- **PASS** In the task queues, the `sessions` queue runs on the Swarm worker.
  - The evidence row gives Swarm as the worker for the sessions queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `sessions` queue's slow activity is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
  - The evidence row lists RunTurn as the slow activity and describes it as a Claude Code CLI turn up to 20 min and the claim restates those details, so it is sound.
- **PASS** The `sessions` queue's fast activity is `Preflight`.
  - The evidence row lists Preflight as the fast activity for the sessions queue and the claim restates it, so it is sound.
- **PASS** The `sessions` queue runs at a concurrency of 100.
  - The evidence row gives concurrency 100 for the sessions queue and the claim restates that value, so it is sound.
- **PASS** Today the `sessions` queue's risk is low.
  - The evidence row gives low today as the risk for the sessions queue and the claim restates that current risk, so it is sound.
- **PASS** On the `sessions` queue, the preflight can load models while a benchmark holds the card, which is the GPU lease described below.
  - The evidence states the preflight can load models while a benchmark holds the card and identifies that hold as the GPU lease and the claim restates that behaviour, so it is sound.
- **PASS** In the task queues, the `recall` queue runs on the Swarm (model) worker.
  - The evidence row gives Swarm model as the worker for the recall queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `recall` queue's slow activity is `RecallCommand`, the bot's `/recall`: one embedding call then the stores.
  - The evidence row lists RecallCommand as the slow activity and describes the bot recall as one embedding call then the stores and the claim restates those details, so it is sound.
- **PASS** The `recall` queue has no fast activities.
  - The evidence row gives none in the fast column for the recall queue and the claim restates that there are no fast activities, so it is sound.
- **PASS** The `recall` queue runs at a concurrency of 4, sized to the embedder.
  - The evidence row gives concurrency 4 sized to the embedder for the recall queue and the claim restates that value and sizing, so it is sound.
- **PASS** The `recall` queue was built with the capacity set on 2026-09-27.
  - The evidence row states the recall queue was built with the capacity set on 2026-09-27 and the claim restates that built status and date, so it is sound.
- **PASS** In the task queues, the `evaluation` queue runs on the Swarm (model) worker.
  - The evidence row gives Swarm model as the worker for the evaluation queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `evaluation` queue's slow activities are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
  - The evidence row lists an experiment's retrieval per trial and the trace retention sweep as the slow activities with their stated forms and the claim restates them, so it is sound.
- **PASS** The `evaluation` queue's fast activity is the experiment workflow itself.
  - The evidence row lists the experiment workflow itself as the fast activity for the evaluation queue and the claim restates it, so it is sound.
- **PASS** The `evaluation` queue runs at a concurrency of 2, sized to the embedder.
  - The evidence row gives concurrency 2 sized to the embedder for the evaluation queue and the claim restates that value and sizing, so it is sound.
- **PASS** Each trial's answer in the `evaluation` queue runs on `model-chat`, one at a time per experiment.
  - The evidence row states each trial's answer runs on model-chat one at a time per experiment and the claim restates that placement and limit, so it is sound.
- **PASS** The `evaluation` queue was built on 2026-09-28.
  - The evidence row states the evaluation queue was built on 2026-09-28 and the claim restates that built status and date, so it is sound.
- **PASS** The embedder's cap is shared, not set once.
  - The evidence states the embedder's cap is shared, not set once, and the claim restates that shared-cap character, so it is sound.
- **FAIL** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own. — not atomic
  - The evidence gives the three queue caps, their joint reach and the uncapped chat-turn recall, but the claim bundles those separate cap facts into one assertion so it is not atomic.
- **FAIL** The embedder's shared cap is measured nowhere. — wrong kind (should be Status)
  - The evidence states the shared embedder cap is measured nowhere and the claim restates that absence as a current status, so it is sound.
- **PASS** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
  - The evidence states the fix is one embedding queue or an embedder lease, not a cap per queue, and the claim restates that intended fix, so it is sound.
- **FAIL** The retention sweep sits on `evaluation` rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`. — wrong kind (should be Decision)
  - The evidence places the retention sweep on evaluation rather than maintenance and states where the maintenance worker is built, so the claim reports that choice and is sound.
- **PASS** In the task queues, the `ingest` queue runs on the Swarm (ingest) worker.
  - The evidence row gives Swarm ingest as the worker for the ingest queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `ingest` queue's slow activity is `IngestCommand`, the bot's `/ingest`: a download and a split.
  - The evidence row lists IngestCommand as the slow activity and describes the bot ingest as a download and a split and the claim restates those details, so it is sound.
- **PASS** The `ingest` queue's fast activity is `RememberCommand`: a few Postgres writes.
  - The evidence row lists RememberCommand as the fast activity and describes it as a few Postgres writes and the claim restates those details, so it is sound.
- **PASS** The `ingest` queue runs at a concurrency of 4.
  - The evidence row gives concurrency 4 for the ingest queue and the claim restates that value, so it is sound.
- **PASS** The `ingest` queue was built with the capacity set on 2026-09-27.
  - The evidence row states the ingest queue was built with the capacity set on 2026-09-27 and the claim restates that built status and date, so it is sound.
- **PASS** The `ingest` queue has no model call on it.
  - The evidence row states there is no model call on the ingest queue and the claim restates that absence, so it is sound.
- **PASS** In the task queues, the `messaging` queue runs on the Events worker.
  - The evidence row gives Events as the worker for the messaging queue and the claim restates that worker assignment, so it is sound.
- **PASS** The `messaging` queue's slow activity is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
  - The evidence row lists AwaitChatReply as the slow activity and states it polls Postgres every 500 ms up to 15 min and the claim restates those details, so it is sound.
- **PASS** The `messaging` queue's fast activities are deliveries, catch-up and `SendSessionReply`.
  - The evidence row lists deliveries, catch-up and SendSessionReply as fast activities for the messaging queue and the claim restates them, so it is sound.
- **PASS** The `messaging` queue runs at a concurrency of 100.
  - The evidence row gives concurrency 100 for the messaging queue and the claim restates that value, so it is sound.
- **PASS** The `messaging` queue's risk is rated 3, because every chat turn on a channel holds a slot for its whole reply.
  - The evidence row gives risk 3 and states every chat turn on a channel holds a slot for its whole reply and the claim restates that risk and reason, so it is sound.
- **PASS** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
  - The evidence states a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them and the claim restates that scenario, so it is sound.
- **PASS** Workflow tasks aren't the problem anywhere, because workflow tasks are short and each worker has its own pool.
  - The evidence states workflow tasks aren't the problem anywhere because they are short and each worker has its own pool and the claim restates that assessment and both reasons, so it is sound.
- **PASS** Each worker has its own pool.
  - The evidence states each worker has its own pool and the claim restates that design point, so it is sound.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc.
  - The evidence quotes Tristan proposing multiple workers with role arguments, matching the claim's report of his suggestion.
- **PASS** From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.
  - The evidence says the approach makes poor visibility and that everything looks like one app externally, supporting the claim's stated effect and explanation.
- **PASS** The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.
  - The evidence states Built 2026-09-27, proven live with the three named roles, exactly as the claim reports.
- **PASS** The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The evidence lists the three roles followed in order by the three worker names, supporting the claimed correspondence.
- **PASS** After the restart of the Workers, not one worker setup, every queue showed exactly one poller.
  - The evidence states that after the restart every queue showed exactly one poller, matching the claim.
- **PASS** Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat's activities need the model role's registrations in the same process.
  - The evidence states the built split is coarser than the five below because model-chat needs the model role's registrations in the same process, supporting the claim.
- **PASS** Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The evidence states extraction with its records and embedding shares the ingest role until a second model host makes the split worth it, matching the claim.
- **PASS** Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The evidence states the AppHost starts the Swarm Worker several times with a role naming the queues it serves and each its own resource, supporting the claim.
- **FAIL** Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves. — unsupported, unfaithful
  - The evidence links the setting parenthetically to a role naming the queues, but does not state the setting itself names the queues, so the claim conflates the role with the setting.
- **PASS** Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence lists each Swarm Worker run as its own resource with the five names given in the claim, supporting it.
- **PASS** Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence states the dashboard, health tree and traces show each workload apart with its restarts and load, matching the claim.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence states that today they all read as one app, directly supporting the claim about current presentation.
- **PASS** Under One binary, many roles, the arrangement costs no new project.
  - The evidence states 'It costs no new project' in the One binary, many roles arrangement, supporting the claim.
- **PASS** Under One binary, many roles, a role moves to another machine by starting that role there.
  - The evidence states a role moves to another machine by starting it there, matching the claim.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states verbatim that the Swarm Worker runs every queue in one process, supporting the claim.
- **PASS** Queues already give each workload its own slots.
  - The evidence states queues already give each workload its own slots, matching the claim.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence states processes give each workload its own failure, memory and scaling, matching the claim.
- **PASS** In the split that follows the resources, model workers are one per model host, each running only the model-calling queues.
  - The evidence describes model workers as one per model host running only the model-calling queues, supporting the claim.
- **PASS** In the split that follows the resources, the 5090 is a model host today and the laptop's GPU is one later.
  - The evidence parenthetically identifies the 5090 as a host today and the laptop's GPU as one later, supporting the claim.
- **PASS** In the split that follows the resources, each model worker is capped at its model's slots.
  - The evidence states each model worker is capped at its model's slots, supporting the claim as a limit.
- **PASS** In the split that follows the resources, adding a GPU is adding a worker.
  - The evidence states adding a GPU is adding a worker, matching the claim.
- **PASS** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists the store worker's work as records, projections' writes, purges and sweeps, supporting the claim.
- **PASS** In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.
  - The evidence describes the store worker as CPU and I/O bound and uncapped, supporting the claim.
- **PASS** In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code.
  - The evidence describes the existing Events Worker as handling signals and deliveries with no model code, supporting the claim.
- **PASS** In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.
  - The evidence describes Sessions as Claude Code turns running for minutes and spawning processes, supporting the claim.
- **PASS** Each model worker then polls only the queues its model serves.
  - The evidence states each model worker polls only the queues its model serves, supporting the claim.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence gives the polling-only behaviour with the stated purpose that the runtime is never offered more than it has slots for wherever work comes from, supporting the claim.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** In the Run your first task quick start, the first resume waits for the workspace to initialize, cloning the workspace's git repos.
  - The evidence says the first resume waits for workspace initialization by cloning its git repos, and the claim states exactly that behaviour for the quick start.
- **FAIL** In the Run your first task quick start, the first resume can take a while because the first resume waits for the workspace to initialize, cloning the workspace's git repos. — wrong kind (should be Behaviour)
  - The evidence links waiting for workspace initialization and git cloning to the first resume taking a while, but that timing and waiting are behaviour rather than design, so the claim is supported and faithful despite its kind.
- **PASS** During the first resume in Run your first task, if the CLI gives up first, the task keeps coming up in the background.
  - The evidence says that if the CLI gives up first the task keeps coming up in the background, and the claim asserts that same conditional behaviour.
- **PASS** If the CLI gives up first during the first resume in Run your first task, `ax get tasks` tells you where the task is.
  - The evidence in the same conditional sentence says `ax get tasks` tells you where it is, and the claim preserves that conditional and subject.
- **FAIL** In ax, every Task runs an image pinned by digest. — wrong kind (should be Design)
  - The evidence says every Task runs an image pinned by digest, and the claim states only that part, although that runtime image property is design rather than behaviour.
- **PASS** In ax, the image that every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence says the image is named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from the Workspace's `spec.profile`, and the claim restates those three sources exactly.

**Missed**
- New tasks start Suspended, and `ax resume` schedules the actor and starts it.
- `ax ssh simple-task -- ls -la /workspace` pokes around inside the sandbox.
- `ax suspend task simple-task` checkpoints and pauses the task.
- Resuming after a suspend restarts the command on the saved `/workspace`.
- The quick start creates the task by piping the remote `examples/simple.yaml` into `ax create -f -`.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In AX's documentation guide list, the Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence states the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking sandbox visibility, matching the claim without addition.
- **PASS** In AX's documentation guide list, the Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists the Local Installer guide for walking through ax local, ax ctx, and ax install and promoting tasks unchanged from local Kind to remote GKE, matching the claim.
- **PASS** In AX's documentation guide list, the AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence gives the AX Studio purpose as setting up AX and starting, watching, and shelling into tasks from a local web app, matching the claim.
- **PASS** In AX's documentation guide list, the Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence states the Concepts guide covers what Task, Workspace, and Model each do and how a task moves through phases and conditions, matching the claim.
- **PASS** In AX's documentation guide list, the Manifests guide is read to write your own YAML, with an annotated example of every kind.
  - The evidence states the Manifests guide is for writing YAML with an annotated example of every kind, matching the claim.
- **PASS** In AX's documentation guide list, the Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
  - The evidence states the Sandbox guide shows runner boot behaviour and what a command can rely on including metadata server, guest services, and environment, matching the claim.
- **PASS** In AX's documentation guide list, the Runners guide is read to understand the contract between the control plane and the task container, and to build your own runner image to replace the default.
  - The evidence gives the Runners guide purpose as understanding the control plane to task container contract and building a replacement runner image, matching the claim.
- **PASS** In AX's documentation guide list, the Sessions guide is read to associate multi-turn tasks with one `sessionId` and bring your own session storage.
  - The evidence states the Sessions guide is for associating multi-turn tasks with one sessionId and bringing your own session storage, matching the claim.
- **PASS** In AX's documentation guide list, the Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence states the Networking guide is for reaching a running task through the atenet router from the cluster, a laptop, or a gRPC client, matching the claim.
- **PASS** In AX's documentation guide list, the Observability guide is read to collect ax-server's logs, metrics, traces, and events, and to configure where they go.
  - The evidence states the Observability guide is for collecting ax-server logs, metrics, traces, and events and configuring where they go, matching the claim.
- **PASS** In AX's documentation guide list, the Architecture guide is read to understand how the control plane fits together, plus the API reference.
  - The evidence states the Architecture guide covers how the control plane fits together plus the API reference, matching the claim.
- **PASS** In AX's documentation guide list, the Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence states the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes, matching the claim.
- **PASS** In AX's documentation guide list, the Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence states the Roadmap guide shows planned milestones across core specs, actor architecture, agentic environments, and governance, matching the claim.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the user's active Kubernetes context.
  - The evidence states `ax` follows your active Kubernetes context and the claim restates that behaviour with 'the user's' for 'your' without adding anything.
- **PASS** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states switching clusters causes `ax` to resolve and tunnel to that cluster's control plane in the background and the claim preserves that condition and action exactly.
- **FAIL** `ax` resolves and tunnels to the active cluster's control plane in the background. — unfaithful, wrong kind (should be Behaviour)
  - The evidence only describes resolving and tunnelling to that cluster after switching clusters, whereas the claim drops the switching condition and generalises it to the active cluster unconditionally.

**Missed**
- `ax --context=<context>` targets a context without switching the active context.

