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
  - The section numbers runtime oversubscription as the first blocking way, and the claim restates that listing without adding detail.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence states the worker runs up to 100 activities at once and identifies that as the SDK default.
- **PASS** A model has a few slots.
  - The evidence directly states that a model has a few slots.
- **PASS** The excess activities queue inside LM Studio.
  - The evidence states that the excess queues inside LM Studio, with the excess understood as activities from context.
- **PASS** Each activity's StartToClose is already running while the excess queues inside LM Studio.
  - The evidence states each activity's StartToClose is already running where the excess queues inside LM Studio.
- **PASS** A burst times out and retries into the same queue.
  - The evidence directly states that a burst times out and retries into the same queue.
- **PASS** In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.
  - The evidence directly prescribes that waiting belongs at Temporal, where no StartToClose runs, and the claim keeps that rule and qualifier.
- **PASS** No StartToClose runs at Temporal.
  - The evidence locates waiting at Temporal where no StartToClose runs, which supports the claim's restatement of that property.
- **PASS** In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog.
  - The section numbers FIFO backlog as the second blocking way, and the claim restates that listing.
- **PASS** A task queue serves in order.
  - The evidence directly states that a task queue serves in order.
- **PASS** A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.
  - The evidence states the in-order service causes a later fast task to wait for all preceding slow tasks.
- **PASS** Today 760 fact records were found queued behind 760 extractions.
  - The evidence reports found today 760 fact records queued behind 760 extractions, matching the claim and its today qualifier.
- **PASS** Today no fact landed for 13 minutes.
  - The evidence reports found today that no fact landed for 13 minutes, matching the claim and its today qualifier.
- **PASS** In the task queues doc, the third of the three ways a queue blocks is slot starvation.
  - The section numbers slot starvation as the third blocking way, and the claim restates that listing.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence directly states a slow activity holds one of the worker's slots for its whole run.
- **PASS** When enough slow activities hold slots, the fast activities on the same queue can't get one of the worker's slots.
  - The evidence's 'enough of them' resolves from context to enough slow activities, after which fast activities on the same queue cannot get a slot.
- **PASS** In the task queues doc, a queue's blocking is found first by schedule-to-start latency per queue and the queue's backlog.
  - The evidence states blocking is found first by schedule-to-start latency per queue and the queue's backlog, and the claim restates both signals.
- **PASS** Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.
  - The evidence says nothing in Continuum reports either of the two preceding signals yet, which the claim expands without changing the not-yet status.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand.
  - The evidence directly states the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the task queues, the `context` (extraction) queue runs on the Swarm worker.
  - The row lists the `context` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `context` (extraction) queue's slow activity is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
  - The row gives `ExtractFacts` as the slow activity with the stated Lightning call and durations.
- **PASS** Today the `context` (extraction) queue has no fast activities.
  - The row lists the fast column as none now and the claim restates that as no fast activities today.
- **PASS** The `context` (extraction) queue runs at a concurrency of 2, fixed today.
  - The row states concurrency 2 and marks it fixed today, matching the claim.
- **PASS** Before it was fixed, the `context` (extraction) queue had a concurrency of 100 against 1 slot.
  - The row states it was 100 against 1 slot before the current setting, matching the claim.
- **FAIL** The `context` (extraction) queue's risk is rated fixed. — wrong kind (should be Status)
  - The row rates the risk as fixed, and the claim reports that current rating.
- **PASS** In the task queues, the `context-record` queue runs on the Swarm worker.
  - The row lists the `context-record` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `context-record` queue has no slow activities.
  - The row lists the slow column as none and the claim states there are no slow activities.
- **PASS** The `context-record` queue's fast activity is `RecordFacts`.
  - The row lists `RecordFacts` as the fast activity and the claim asserts exactly that.
- **PASS** The `context-record` queue runs at a concurrency of 100.
  - The row gives concurrency 100 and the claim asserts exactly that.
- **PASS** The `context-record` queue's risk is fixed today, because records had queued behind extractions.
  - The row says fixed today and explains records had queued behind extractions, matching the claim.
- **PASS** In the task queues, the `projection` / `projection-embed` queue runs on the Swarm worker.
  - The row lists the `projection` / `projection-embed` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `projection` / `projection-embed` queue's slow activities are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
  - The row lists `Embed` for entries and facts and the orphan sweep with the stated duration as slow activities.
- **PASS** The `projection` / `projection-embed` queue's fast activities are Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The row lists Qdrant and FalkorDB writes, marking projected, and the drift query as fast activities.
- **PASS** The `projection` / `projection-embed` queue runs at a concurrency of 2 for embedding, fixed today, and 100 for the rest.
  - The row states 2 for embedding fixed today and 100 for the rest, matching the claim.
- **PASS** Today the `projection` / `projection-embed` queue's risk is fixed after a live finding: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.
  - The row says fixed today, found live, with the ingest starting the stated numbers while the embedder was unloaded.
- **PASS** Of the 761 entry projections and 77 fact projections started by the ingest while the embedder was unloaded, 761 have failed.
  - The row states the stated numbers were started while the embedder was unloaded and that 761 have failed.
- **FAIL** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. — not atomic
  - The evidence bundles arrival at once, uncapped arrival, and no gain from parallel requests into one claim answering several questions.
- **PASS** The embedder gains nothing from parallel requests.
  - The row explicitly says the embedder gains nothing from parallel requests.
- **PASS** On the `projection` / `projection-embed` queue, the sweeps wait behind the bulk.
  - The row states the sweeps wait behind the bulk and the claim reports that behaviour.
- **PASS** The context sweep takes 100 per 15 minutes.
  - The row states the context sweep takes 100 per 15 minutes and the claim asserts exactly that rate.
- **PASS** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
  - The row derives about 2 hours from the sweep taking 100 per 15 minutes and calls repair slow.
- **PASS** In the task queues, the `inference` queue runs on the Swarm worker.
  - The row lists the `inference` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `inference` queue's slow activity is `ExecuteInference`, the chat model, streamed and up to 5 min.
  - The row gives `ExecuteInference` as the slow activity with the stated model, streaming, and duration.
- **PASS** The `inference` queue has no fast activities, because the rest of its activities are local activities.
  - The row lists the fast column as none and notes the rest are local activities, matching the claim.
- **PASS** The `inference` queue runs at a concurrency of 100.
  - The row gives concurrency 100 and the claim asserts exactly that.
- **FAIL** The `inference` queue's risk is rated 1, because `chat-perf` has 4 slots. — wrong kind (should be Status)
  - The row rates the risk as 1 and attributes it to `chat-perf` having 4 slots.
- **FAIL** On the `inference` queue, a burst beyond 4 queues in LM Studio, which has 4 slots. — unsupported, unfaithful, not standalone
  - The evidence attributes the 4 slots to `chat-perf`, not to LM Studio, and the claim misattributes them while remaining a fragment.
- **PASS** In the task queues, the `chat` queue runs on the Swarm worker.
  - The row lists the `chat` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `chat` queue's slow activities are `GenerateResponse` and the title, both model calls.
  - The row lists `GenerateResponse` and the title, both model calls, as slow activities.
- **PASS** The `chat` queue's fast activities are purge activities.
  - The row lists purge activities as fast activities and the claim asserts exactly that.
- **PASS** The `chat` queue runs at a concurrency of 100.
  - The row gives concurrency 100 and the claim asserts exactly that.
- **FAIL** The `chat` queue's risk is rated 1 and 2, because it uses the same 4 slots. — wrong kind (should be Status)
  - The row rates the risk as 1 and 2 and cites the same 4 slots, matching the claim.
- **PASS** On the `chat` queue, a title waits in the same line as a person's reply.
  - The row states a title waits in the same line as a person's reply and the claim reports that behaviour.
- **PASS** In the task queues, the `agent` queue runs on the Swarm worker.
  - The row lists the `agent` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `agent` queue's slow activities are `CallLlm` and tools that ingest documents.
  - The row lists `CallLlm` and tools that ingest documents as slow activities.
- **PASS** The `agent` queue's fast activities are other tools.
  - The row lists other tools as fast activities and the claim asserts exactly that.
- **PASS** The `agent` queue runs at a concurrency of 100.
  - The row gives concurrency 100 and the claim asserts exactly that.
- **FAIL** The `agent` queue's risk is rated 1 for the model, while tool calls are mixed. — wrong kind (should be Status)
  - The row rates the risk as 1 for the model and notes tool calls are mixed, matching the claim.
- **PASS** In the task queues, the `sessions` queue runs on the Swarm worker.
  - The row lists the `sessions` queue on the Swarm worker and the claim asserts exactly that.
- **PASS** The `sessions` queue's slow activity is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
  - The row gives `RunTurn` as the slow activity with the stated Claude Code CLI turn and duration.
- **PASS** The `sessions` queue's fast activity is `Preflight`.
  - The row lists `Preflight` as the fast activity and the claim asserts exactly that.
- **PASS** The `sessions` queue runs at a concurrency of 100.
  - The row gives concurrency 100 and the claim asserts exactly that.
- **PASS** Today the `sessions` queue's risk is low.
  - The row rates the risk as low today and the claim reports that current assessment.
- **PASS** On the `sessions` queue, the preflight can load models while a benchmark holds the card, which is the GPU lease described below.
  - The row states the preflight can load models while a benchmark holds the card, identified as the GPU lease below.
- **PASS** In the task queues, the `recall` queue runs on the Swarm (model) worker.
  - The row lists the `recall` queue on the Swarm (model) worker and the claim asserts exactly that.
- **PASS** The `recall` queue's slow activity is `RecallCommand`, the bot's `/recall`: one embedding call then the stores.
  - The row gives `RecallCommand` as the slow activity with the stated embedding call then the stores.
- **PASS** The `recall` queue has no fast activities.
  - The row lists the fast column as none and the claim states there are no fast activities.
- **PASS** The `recall` queue runs at a concurrency of 4, sized to the embedder.
  - The row gives concurrency 4 sized to the embedder and the claim asserts exactly that.
- **PASS** The `recall` queue was built with the capacity set on 2026-09-27.
  - The row states it was built with the capacity set on 2026-09-27 and the claim asserts exactly that.
- **PASS** In the task queues, the `evaluation` queue runs on the Swarm (model) worker.
  - The row lists the `evaluation` queue on the Swarm (model) worker and the claim asserts exactly that.
- **PASS** The `evaluation` queue's slow activities are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
  - The row lists retrieval per trial and the trace retention sweep with the stated details as slow activities.
- **PASS** The `evaluation` queue's fast activity is the experiment workflow itself.
  - The row lists the experiment workflow itself as the fast activity and the claim asserts exactly that.
- **PASS** The `evaluation` queue runs at a concurrency of 2, sized to the embedder.
  - The row gives concurrency 2 sized to the embedder and the claim asserts exactly that.
- **PASS** Each trial's answer in the `evaluation` queue runs on `model-chat`, one at a time per experiment.
  - The row states each trial's answer runs on `model-chat`, one at a time per experiment.
- **PASS** The `evaluation` queue was built on 2026-09-28.
  - The row states the queue was built on 2026-09-28 and the claim asserts exactly that.
- **PASS** The embedder's cap is shared, not set once.
  - The row explicitly says the embedder's cap is shared, not set once.
- **FAIL** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own. — not atomic
  - The claim combines three separate queue capacities, their joint reach, and uncapped chat-turn recall into one assertion answering several questions.
- **FAIL** The embedder's shared cap is measured nowhere. — wrong kind (should be Status)
  - The row states the shared embedder cap is measured nowhere, a current absence the claim reports.
- **PASS** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
  - The row prescribes the fix as one embedding queue or an embedder lease, not a cap per queue.
- **FAIL** The retention sweep sits on `evaluation` rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`. — wrong kind (should be Decision)
  - The row places the retention sweep on `evaluation` rather than `maintenance` and gives the worker location, a choice between alternatives.
- **PASS** In the task queues, the `ingest` queue runs on the Swarm (ingest) worker.
  - The row lists the `ingest` queue on the Swarm (ingest) worker and the claim asserts exactly that.
- **PASS** The `ingest` queue's slow activity is `IngestCommand`, the bot's `/ingest`: a download and a split.
  - The row gives `IngestCommand` as the slow activity with the stated download and split.
- **PASS** The `ingest` queue's fast activity is `RememberCommand`: a few Postgres writes.
  - The row gives `RememberCommand` with a few Postgres writes as the fast activity.
- **PASS** The `ingest` queue runs at a concurrency of 4.
  - The row gives concurrency 4 and the claim asserts exactly that.
- **PASS** The `ingest` queue was built with the capacity set on 2026-09-27.
  - The row states it was built with the capacity set on 2026-09-27 and the claim asserts exactly that.
- **PASS** The `ingest` queue has no model call on it.
  - The row states there is no model call on the `ingest` queue and the claim asserts exactly that.
- **PASS** In the task queues, the `messaging` queue runs on the Events worker.
  - The row lists the `messaging` queue on the Events worker and the claim asserts exactly that.
- **PASS** The `messaging` queue's slow activity is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
  - The row gives `AwaitChatReply` as the slow activity with the stated polling interval and duration.
- **PASS** The `messaging` queue's fast activities are deliveries, catch-up and `SendSessionReply`.
  - The row lists deliveries, catch-up, and `SendSessionReply` as fast activities.
- **PASS** The `messaging` queue runs at a concurrency of 100.
  - The row gives concurrency 100 and the claim asserts exactly that.
- **FAIL** The `messaging` queue's risk is rated 3, because every chat turn on a channel holds a slot for its whole reply. — wrong kind (should be Status)
  - The row rates the risk as 3 and explains every chat turn on a channel holds a slot for its whole reply.
- **PASS** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
  - The row states a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
- **PASS** Workflow tasks aren't the problem anywhere, because workflow tasks are short and each worker has its own pool.
  - The final sentence states workflow tasks aren't the problem anywhere because they are short and each worker has its own pool.
- **PASS** Each worker has its own pool.
  - The final sentence states each worker has its own pool and the claim asserts exactly that.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc.
  - The quoted evidence has Tristan proposing multiple workers with role arguments and the claim reports that suggestion without adding detail.
- **PASS** From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.
  - The quoted evidence says this approach makes for poor infrastructure visibility because it looks like one app externally and the claim states that effect and reason.
- **PASS** The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.
  - The quoted evidence states that three roles were built on 2026-09-27 and proven live, naming model, ingest and sessions.
- **PASS** The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The quoted evidence lists the three roles followed by the three worker names in corresponding order, supporting the stated implementation mapping.
- **PASS** After the restart of the Workers, not one worker setup, every queue showed exactly one poller.
  - The quoted evidence states that after the restart every queue showed exactly one poller, matching the claim.
- **PASS** Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat's activities need the model role's registrations in the same process.
  - The quoted evidence says the built split is coarser than the five below because model-chat activities need the model role registrations in the same process.
- **PASS** Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The quoted evidence states that extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
- **PASS** Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The quoted evidence states that the AppHost starts the Swarm Worker several times, each with a role naming its queues and each its own resource.
- **FAIL** Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves. — unsupported, unfaithful
  - The evidence attributes naming the queues to the role and only gives Continuum__Worker__Roles parenthetically, so the claim incorrectly makes the setting itself name the queues.
- **PASS** Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The quoted evidence lists each Swarm Worker run as its own resource with the five named resources given in the claim.
- **PASS** Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The quoted evidence states that the dashboard, health tree and traces show each workload apart with its restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The quoted evidence explicitly says that today they all read as one app, matching the claim.
- **PASS** Under One binary, many roles, the arrangement costs no new project.
  - The quoted evidence states that the arrangement costs no new project, matching the claim.
- **PASS** Under One binary, many roles, a role moves to another machine by starting that role there.
  - The quoted evidence states that a role moves to another machine by starting it there, matching the claim.
- **PASS** The Swarm Worker runs every queue in one process.
  - The quoted evidence states verbatim that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The quoted evidence states that queues already give each workload its own slots, matching the claim.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The quoted evidence states that processes give each workload its own failure, memory and scaling, matching the claim.
- **PASS** In the split that follows the resources, model workers are one per model host, each running only the model-calling queues.
  - The quoted evidence states that model workers are one per model host and run only the model-calling queues.
- **PASS** In the split that follows the resources, the 5090 is a model host today and the laptop's GPU is one later.
  - The quoted evidence parenthetically identifies the 5090 as today and the laptop GPU as later, matching the claim.
- **PASS** In the split that follows the resources, each model worker is capped at its model's slots.
  - The quoted evidence states that each model worker is capped at its model slots, matching the claim.
- **PASS** In the split that follows the resources, adding a GPU is adding a worker.
  - The quoted evidence states that adding a GPU is adding a worker, matching the claim.
- **PASS** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
  - The quoted evidence lists records, projections writes, purges and sweeps under the store worker, matching the claim.
- **PASS** In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.
  - The quoted evidence states that the store worker is CPU and I/O bound and uncapped, matching the claim.
- **PASS** In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code.
  - The quoted evidence identifies the existing Events Worker as handling signals and deliveries with no model code.
- **PASS** In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.
  - The quoted evidence states that Sessions cover Claude Code turns that run for minutes and spawn processes.
- **PASS** Each model worker then polls only the queues its model serves.
  - The quoted evidence states that each model worker then polls only the queues its model serves, matching the claim.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The quoted evidence gives polling only served queues as the means so the runtime is never offered more than it has slots for wherever work comes from.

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

