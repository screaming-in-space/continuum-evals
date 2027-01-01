# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** TASK_QUEUES.md was written on 2026-09-27.
  - The evidence gives the writing date and the claim asserts only that date for TASK_QUEUES.md.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The quoted request asks for analysis of task queues getting blocked by slow activities, matching the claim.
- **FAIL** The user says that task queues getting blocked by slow activities is a common recurrence. — wrong kind (should be Status)
  - The quote says the user calls that blocking problem a common recurrence, which is the same assertion the claim reports.
- **FAIL** The user wishes for proactive behavior about the common recurrence, matching the user's own. — wrong kind (should be Intent)
  - The quote says the user wants proactive behavior about that recurrence, matching the user's own, so the intent reading is sound.
- **FAIL** The user said that not everything needs to be a single worker. — wrong kind (should be Rule)
  - The quote directly contains the user's statement that not everything needs to be a single worker.
- **PASS** The Task queues section is an analysis from the code and one live run.
  - The Status line says the section is an analysis from the code and one live run, which the claim repeats.
- **PASS** In Task queues, extraction and projection are fixed (below).
  - The Status line says extraction and projection are fixed below, and the claim repeats that with the Task queues qualifier.
- **FAIL** In Task queues, the rest are proposals. — not standalone
  - The Status line says the rest are proposals, but the claim's "the rest" lacks an antecedent for standalone reading.

**Missed**
- TASK_QUEUES.md was written after the fact-extraction dogfood run hit the task-queue blocking issue twice in one morning.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **FAIL** In the task queues doc, the first of the three ways a queue blocks is that the runtime is oversubscribed. — wrong kind (should be Definition)
  - The evidence names the first listed way as The runtime is oversubscribed, so the claim's identification of the first way is sound.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence states a worker runs up to 100 activities at once and identifies that as the SDK's default, so the claim is sound.
- **PASS** A model has a few slots.
  - The evidence states a model has a few slots, so the claim is sound.
- **PASS** The excess activities queue inside LM Studio.
  - The evidence says the excess queues inside LM Studio, and the surrounding context makes that excess activities, so the claim is sound.
- **FAIL** Each activity's StartToClose is already running while the excess queues inside LM Studio. — not standalone
  - The evidence gives that each activity's StartToClose is already running where the excess queues, so the assertion is sound, but the subject 'the excess' is not named in full.
- **FAIL** A burst times out and retries into the same queue. — not standalone
  - The evidence says a burst times out and retries into the same queue, so the assertion is sound, but 'a burst' and 'same queue' lack explicit antecedents.
- **PASS** In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.
  - The evidence states that waiting belongs at Temporal where no StartToClose runs, so the rule and its reason are sound.
- **PASS** No StartToClose runs at Temporal.
  - The evidence says Temporal is where no StartToClose runs, so the claim is sound.
- **FAIL** In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog. — wrong kind (should be Definition)
  - The evidence names the second listed way as FIFO backlog, so the claim's identification is sound.
- **PASS** A task queue serves in order.
  - The evidence says a task queue serves in order, so the claim is sound.
- **PASS** A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.
  - The evidence gives in-order serving as the reason a later fast task waits for slow ones, so the claim is sound.
- **PASS** Today 760 fact records were found queued behind 760 extractions.
  - The evidence reports that today 760 fact records were queued behind 760 extractions, so the claim is sound.
- **PASS** Today no fact landed for 13 minutes.
  - The evidence reports that today no fact landed for 13 minutes, so the claim is sound.
- **FAIL** In the task queues doc, the third of the three ways a queue blocks is slot starvation. — wrong kind (should be Definition)
  - The evidence names the third listed way as slot starvation, so the claim's identification is sound.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence says a slow activity holds one of the worker's slots for its whole run, so the claim is sound.
- **FAIL** When enough slow activities hold slots, the fast activities on the same queue can't get one of the worker's slots. — not standalone
  - The evidence says enough slow activities make fast activities on the same queue unable to get a slot, so the assertion is sound, but 'the same queue' and 'the worker' lack an explicit antecedent.
- **PASS** In the task queues doc, a queue's blocking is found first by schedule-to-start latency per queue and the queue's backlog.
  - The evidence gives schedule-to-start latency per queue and the queue's backlog as where queue blocking is found first, so the claim is sound.
- **PASS** Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.
  - The evidence says nothing in Continuum reports either metric yet, so the claim is sound.
- **FAIL** The dogfood run was watched through Temporal's HTTP API by hand. — wrong kind (should be Status)
  - The evidence says the dogfood run was watched through Temporal's HTTP API by hand, so the claim is sound.

**Missed**
- Task queues are described as the place where slow work blocks fast work.
- A burst times out and retries into the same queue because each activity's StartToClose is already running.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the task queues, the `context` (extraction) queue runs on the Swarm worker.
  - The row's Worker cell states Swarm, which directly supports the claim that this queue runs on the Swarm worker.
- **PASS** The `context` (extraction) queue's slow activity is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
  - The Slow cell identifies ExtractFacts and gives the exact durations, so the claim is fully supported.
- **PASS** Today the `context` (extraction) queue has no fast activities.
  - The Fast cell says “none now,” which settles the claim that there are no fast activities today.
- **PASS** The `context` (extraction) queue runs at a concurrency of 2, fixed today.
  - The Concurrency cell gives 2 and says it was fixed today, supporting both the current value and the status.
- **PASS** Before it was fixed, the `context` (extraction) queue had a concurrency of 100 against 1 slot.
  - The parenthetical “was 100 against 1 slot” supports the prior state before the fix.
- **FAIL** The `context` (extraction) queue's risk is rated fixed. — wrong kind (should be Status)
  - The Risk cell says “fixed,” so the risk status is supported, though this is a status rather than design.
- **PASS** In the task queues, the `context-record` queue runs on the Swarm worker.
  - The Worker cell for context-record says Swarm, directly supporting the claim.
- **PASS** The `context-record` queue has no slow activities.
  - The Slow cell says “none,” which supports the absence of slow activities.
- **PASS** The `context-record` queue's fast activity is `RecordFacts`.
  - The Fast cell names RecordFacts, supporting the claim exactly.
- **PASS** The `context-record` queue runs at a concurrency of 100.
  - The Concurrency cell gives 100, supporting the claim.
- **PASS** The `context-record` queue's risk is fixed today, because records had queued behind extractions.
  - The Risk cell says fixed today and gives the reason that records had queued behind extractions.
- **PASS** In the task queues, the `projection` / `projection-embed` queue runs on the Swarm worker.
  - The Worker cell for the projection row says Swarm, supporting the claim.
- **PASS** The `projection` / `projection-embed` queue's slow activities are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
  - The Slow cell lists both Embed and the orphan sweep with the stated details.
- **PASS** The `projection` / `projection-embed` queue's fast activities are Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The Fast cell lists the Qdrant and FalkorDB writes, marking projected, and the drift query.
- **PASS** The `projection` / `projection-embed` queue runs at a concurrency of 2 for embedding, fixed today, and 100 for the rest.
  - The Concurrency cell states 2 for embedding, fixed today, and 100 for the rest.
- **PASS** Today the `projection` / `projection-embed` queue's risk is fixed after a live finding: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.
  - The Risk cell says fixed today, found live, and gives the 761/77 projection counts and embedder condition.
- **PASS** Of the 761 entry projections and 77 fact projections started by the ingest while the embedder was unloaded, 761 have failed.
  - The Risk cell states that 761 have failed out of the projections started while the embedder was unloaded.
- **PASS** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
  - The Risk cell describes what happens when the embedder loads, matching the claim.
- **PASS** The embedder gains nothing from parallel requests.
  - The evidence explicitly says the embedder gains nothing from parallel requests.
- **PASS** On the `projection` / `projection-embed` queue, the sweeps wait behind the bulk.
  - The Risk cell says the sweeps wait behind the bulk, supporting the claim.
- **FAIL** The context sweep takes 100 per 15 minutes. — wrong kind (should be Behaviour)
  - The Risk cell states the context sweep takes 100 per 15 minutes.
- **PASS** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
  - The Risk cell says repair is slow and gives the 100 per 15 minutes rate and about 2 hours estimate.
- **PASS** In the task queues, the `inference` queue runs on the Swarm worker.
  - The Worker cell for inference says Swarm, supporting the claim.
- **PASS** The `inference` queue's slow activity is `ExecuteInference`, the chat model, streamed and up to 5 min.
  - The Slow cell names ExecuteInference and gives its chat model, streamed, up to 5 min details.
- **PASS** The `inference` queue has no fast activities, because the rest of its activities are local activities.
  - The Fast cell says none and explains that the rest are local activities, supporting the claim and its reason.
- **PASS** The `inference` queue runs at a concurrency of 100.
  - The Concurrency cell gives 100, supporting the claim.
- **FAIL** The `inference` queue's risk is rated 1, because `chat-perf` has 4 slots. — wrong kind (should be Status)
  - The Risk cell gives the rating 1 and states chat-perf has 4 slots, supporting the claim as a current risk state.
- **FAIL** On the `inference` queue, a burst beyond 4 queues in LM Studio, which has 4 slots. — unsupported, unfaithful, not atomic, not standalone
  - The evidence says chat-perf has 4 slots and that a burst beyond 4 queues in LM Studio occurs, but it does not state that LM Studio itself has 4 slots.
- **PASS** In the task queues, the `chat` queue runs on the Swarm worker.
  - The Worker cell for chat says Swarm, supporting the claim.
- **PASS** The `chat` queue's slow activities are `GenerateResponse` and the title, both model calls.
  - The Slow cell names GenerateResponse and the title and says both are model calls.
- **PASS** The `chat` queue's fast activities are purge activities.
  - The Fast cell names purge activities, supporting the claim.
- **PASS** The `chat` queue runs at a concurrency of 100.
  - The Concurrency cell gives 100, supporting the claim.
- **FAIL** The `chat` queue's risk is rated 1 and 2, because it uses the same 4 slots. — wrong kind (should be Status)
  - The Risk cell gives ratings 1 and 2 and says the same 4 slots are involved, supporting the claim as a current risk state.
- **PASS** On the `chat` queue, a title waits in the same line as a person's reply.
  - The Risk cell says a title waits in the same line as a person's reply.
- **PASS** In the task queues, the `agent` queue runs on the Swarm worker.
  - The Worker cell for agent says Swarm, supporting the claim.
- **PASS** The `agent` queue's slow activities are `CallLlm` and tools that ingest documents.
  - The Slow cell names CallLlm and tools that ingest documents.
- **PASS** The `agent` queue's fast activities are other tools.
  - The Fast cell names other tools, supporting the claim.
- **PASS** The `agent` queue runs at a concurrency of 100.
  - The Concurrency cell gives 100, supporting the claim.
- **FAIL** The `agent` queue's risk is rated 1 for the model, while tool calls are mixed. — wrong kind (should be Status)
  - The Risk cell gives the rating 1 for the model and says tool calls are mixed.
- **PASS** In the task queues, the `sessions` queue runs on the Swarm worker.
  - The Worker cell for sessions says Swarm, supporting the claim.
- **PASS** The `sessions` queue's slow activity is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
  - The Slow cell names RunTurn and gives the Claude Code CLI turn and up to 20 min details.
- **PASS** The `sessions` queue's fast activity is `Preflight`.
  - The Fast cell names Preflight, supporting the claim.
- **PASS** The `sessions` queue runs at a concurrency of 100.
  - The Concurrency cell gives 100, supporting the claim.
- **PASS** Today the `sessions` queue's risk is low.
  - The Risk cell says low today, directly supporting the claim.
- **FAIL** On the `sessions` queue, the preflight can load models while a benchmark holds the card, which is the GPU lease described below. — not standalone
  - The Risk cell says the preflight can load models while a benchmark holds the card and identifies that as the GPU lease below, but the “described below” pointer makes it less self-contained.
- **PASS** In the task queues, the `recall` queue runs on the Swarm (model) worker.
  - The Worker cell for recall says Swarm (model), supporting the claim.
- **PASS** The `recall` queue's slow activity is `RecallCommand`, the bot's `/recall`: one embedding call then the stores.
  - The Slow cell names RecallCommand and describes it as one embedding call then the stores.
- **PASS** The `recall` queue has no fast activities.
  - The Fast cell says none, supporting the claim.
- **PASS** The `recall` queue runs at a concurrency of 4, sized to the embedder.
  - The Concurrency cell gives 4 and says it is sized to the embedder.
- **PASS** The `recall` queue was built with the capacity set on 2026-09-27.
  - The Risk cell says built with the capacity set (2026-09-27), supporting the claim.
- **PASS** In the task queues, the `evaluation` queue runs on the Swarm (model) worker.
  - The Worker cell for evaluation says Swarm (model), supporting the claim.
- **PASS** The `evaluation` queue's slow activities are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
  - The Slow cell lists the experiment's retrieval per trial and the trace retention sweep with their details.
- **PASS** The `evaluation` queue's fast activity is the experiment workflow itself.
  - The Fast cell names the experiment workflow itself, supporting the claim.
- **PASS** The `evaluation` queue runs at a concurrency of 2, sized to the embedder.
  - The Concurrency cell gives 2 and says it is sized to the embedder.
- **PASS** Each trial's answer in the `evaluation` queue runs on `model-chat`, one at a time per experiment.
  - The Concurrency cell says each trial's answer runs on model-chat, one at a time per experiment.
- **PASS** The `evaluation` queue was built on 2026-09-28.
  - The Risk cell says built 2026-09-28, supporting the claim.
- **PASS** The embedder's cap is shared, not set once.
  - The Risk cell explicitly says the embedder's cap is shared, not set once.
- **PASS** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own.
  - The Risk cell lists the named queues and chat-turn recall as able to reach the shared cap together.
- **FAIL** The embedder's shared cap is measured nowhere. — wrong kind (should be Status)
  - The Risk cell says “Measured nowhere,” supporting the claim that the shared cap is not measured.
- **PASS** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
  - The Risk cell states the intended fix is one embedding queue or an embedder lease, not a cap per queue.
- **PASS** The retention sweep sits on `evaluation` rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`.
  - The Risk cell says the retention sweep sits here rather than on maintenance and gives the maintenance worker's location.
- **PASS** In the task queues, the `ingest` queue runs on the Swarm (ingest) worker.
  - The Worker cell for ingest says Swarm (ingest), supporting the claim.
- **PASS** The `ingest` queue's slow activity is `IngestCommand`, the bot's `/ingest`: a download and a split.
  - The Slow cell names IngestCommand and describes it as a download and a split.
- **PASS** The `ingest` queue's fast activity is `RememberCommand`: a few Postgres writes.
  - The Fast cell names RememberCommand and describes it as a few Postgres writes.
- **PASS** The `ingest` queue runs at a concurrency of 4.
  - The Concurrency cell gives 4, supporting the claim.
- **PASS** The `ingest` queue was built with the capacity set on 2026-09-27.
  - The Risk cell says built with the capacity set (2026-09-27), supporting the claim.
- **PASS** The `ingest` queue has no model call on it.
  - The Risk cell says no model call on it, supporting the claim.
- **PASS** In the task queues, the `messaging` queue runs on the Events worker.
  - The Worker cell for messaging says Events, supporting the claim.
- **PASS** The `messaging` queue's slow activity is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
  - The Slow cell names AwaitChatReply and gives the 500 ms polling and up to 15 min duration.
- **PASS** The `messaging` queue's fast activities are deliveries, catch-up and `SendSessionReply`.
  - The Fast cell lists deliveries, catch-up, and SendSessionReply.
- **PASS** The `messaging` queue runs at a concurrency of 100.
  - The Concurrency cell gives 100, supporting the claim.
- **FAIL** The `messaging` queue's risk is rated 3, because every chat turn on a channel holds a slot for its whole reply. — wrong kind (should be Status)
  - The Risk cell gives rating 3 and says every chat turn on a channel holds a slot for its whole reply.
- **PASS** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
  - The Risk cell states the consequence of a hundred concurrent chats, matching the claim.
- **PASS** Workflow tasks aren't the problem anywhere, because workflow tasks are short and each worker has its own pool.
  - The final sentence says workflow tasks aren't the problem anywhere because they're short and each worker has its own pool.
- **FAIL** Each worker has its own pool. — not standalone
  - The final sentence says each worker has its own pool, but the claim does not name which workers are meant.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc.
  - The quote records Tristan's proposal to spin up multiple workers with role arguments, which is exactly what the claim asserts.
- **PASS** From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.
  - The quote says that this makes poor infrastructure visibility because externally it all looks like one app, matching the claim's cause-and-effect assertion.
- **PASS** The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.
  - The quote states that three roles were built on 2026-09-27 and proven live, with the role names given.
- **PASS** The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The quote pairs the three roles with the three worker names in the order implied by the claim.
- **FAIL** After the restart of the Workers, not one worker setup, every queue showed exactly one poller. — wrong kind (should be Status)
  - The quote says that after the restart every queue showed exactly one poller.
- **PASS** Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat's activities need the model role's registrations in the same process.
  - The quote says the split is coarser and gives the model-chat registration reason, which the claim uses as a non-exhaustive explanation.
- **PASS** Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The quote explicitly says extraction with records and embedding shares the ingest role until a second model host makes the split worth it.
- **FAIL** Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource. — wrong kind (should be Design)
  - The quote says the AppHost starts the Swarm Worker several times, each with a role naming its queues and each with its own resource.
- **FAIL** Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves. — unsupported, unfaithful
  - The quote associates Continuum__Worker__Roles with the role that names queues, but it does not define the token as a setting that itself names the queues.
- **PASS** Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The quote lists the named resources corresponding to the separately started Swarm Worker runs.
- **PASS** Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The quote says the dashboard, health tree and traces then show each workload apart, including its restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The quote says that today they all read as one app, referring to the dashboard, health tree and traces.
- **PASS** Under One binary, many roles, the arrangement costs no new project.
  - The quote says the arrangement costs no new project.
- **PASS** Under One binary, many roles, a role moves to another machine by starting that role there.
  - The quote says a role moves to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The quote states exactly that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The quote says queues already give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The quote says processes give it its own failure, memory and scaling, where it refers to each workload.
- **FAIL** In the split that follows the resources, model workers are one per model host, each running only the model-calling queues. — not atomic
  - The quote says model workers are one per model host and running only the model-calling queues, but those are two separate attributes of the model workers.
- **PASS** In the split that follows the resources, the 5090 is a model host today and the laptop's GPU is one later.
  - The quote identifies the 5090 as today's model host and the laptop's GPU as a later one.
- **PASS** In the split that follows the resources, each model worker is capped at its model's slots.
  - The quote says each model worker is capped at its model's slots.
- **PASS** In the split that follows the resources, adding a GPU is adding a worker.
  - The quote states that adding a GPU is adding a worker.
- **PASS** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
  - The quote lists the store worker's workloads: records, projections' writes, purges and sweeps.
- **PASS** In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.
  - The quote says the store worker is CPU and I/O bound and uncapped.
- **FAIL** In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code. — not atomic
  - The quote combines a current existence statement with the worker's responsibilities and model-code property, so it answers more than one question.
- **PASS** In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.
  - The quote says Sessions cover Claude Code turns and characterizes those turns as running for minutes and spawning processes.
- **PASS** Each model worker then polls only the queues its model serves.
  - The quote states that each model worker polls only the queues its model serves.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The quote gives the reason for the limited polling: the runtime is never offered more than it has slots for.

**Missed**
- The 2026-09-27 built roles use the exact worker names continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** In the Run your first task quick start, the first resume waits for the workspace to initialize, cloning the workspace's git repos.
  - The evidence states that the first resume waits for workspace initialization and cloning its git repos, which is exactly what the claim asserts.
- **FAIL** In the Run your first task quick start, the first resume can take a while because the first resume waits for the workspace to initialize, cloning the workspace's git repos. — wrong kind (should be Behaviour)
  - The evidence says the first resume can take a while because it waits for workspace initialization, and the claim restates that cause and effect without adding anything.
- **PASS** During the first resume in Run your first task, if the CLI gives up first, the task keeps coming up in the background.
  - The evidence explicitly says that if the CLI gives up first, the task keeps coming up in the background.
- **PASS** If the CLI gives up first during the first resume in Run your first task, `ax get tasks` tells you where the task is.
  - The evidence explicitly says that `ax get tasks` tells you where the task is if the CLI gives up first.
- **FAIL** In ax, every Task runs an image pinned by digest. — wrong kind (should be Design)
  - The evidence states that every Task runs an image pinned by digest, which is the design property the claim asserts.
- **PASS** In ax, the image that every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence gives exactly the three naming sources for the image that every Task runs.

**Missed**
- New tasks start Suspended.
- `ax resume` schedules the actor and starts the task.
- `ax ssh` is used to poke around inside the sandbox.
- `ax suspend task` checkpoints and pauses a task.
- `ax resume task` restarts the command on the saved /workspace.
- The quick start creates the first task from `examples/simple.yaml` with `ax create -f -`.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In AX's documentation guide list, the Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The quoted row states the Quickstart guide is read to run the agent, keep the key outside the sandbox, and inspect sandbox visibility, and the claim restates that purpose without adding anything.
- **PASS** In AX's documentation guide list, the Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The quoted row states the Local Installer guide is read to walk through those commands and promotion steps, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The quoted row states the AX Studio guide is read to set up AX and interact with tasks from a local web app, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The quoted row states the Concepts guide is read to learn what those terms do and how task phases and conditions work, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Manifests guide is read to write your own YAML, with an annotated example of every kind.
  - The quoted row states the Manifests guide is read to write YAML using annotated examples, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
  - The quoted row states the Sandbox guide is read to learn runner boot behavior and reliable boot-time features, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Runners guide is read to understand the contract between the control plane and the task container, and to build your own runner image to replace the default.
  - The quoted row states the Runners guide is read to understand the control-plane contract and build a replacement runner image, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Sessions guide is read to associate multi-turn tasks with one `sessionId` and bring your own session storage.
  - The quoted row states the Sessions guide is read to associate multi-turn tasks with one sessionId and bring session storage, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The quoted row states the Networking guide is read to reach a running task through the atenet router from listed origins, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Observability guide is read to collect ax-server's logs, metrics, traces, and events, and to configure where they go.
  - The quoted row states the Observability guide is read to collect ax-server telemetry and configure its destination, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Architecture guide is read to understand how the control plane fits together, plus the API reference.
  - The quoted row states the Architecture guide is read to understand the control plane and its API reference, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
  - The quoted row states the Development guide is read to build and run AX from source, run the tour, and test changes, and the claim restates that purpose accurately.
- **PASS** In AX's documentation guide list, the Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The quoted row states the Roadmap guide is read to see planned milestones across the listed areas, and the claim restates that purpose accurately.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the user's active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context, and the claim repeats that without adding conditions.
- **PASS** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence says that after switching clusters, `ax` resolves and tunnels to that cluster's control plane in the background, which is what the claim asserts.
- **FAIL** `ax` resolves and tunnels to the active cluster's control plane in the background. — wrong kind (should be Behaviour)
  - The evidence supports background resolution and tunneling to the switched cluster, and the section's first sentence ties that to the active context, but the statement is a behavioral description rather than an internal design description.

**Missed**
- `ax` works with `kubectx` and follows the context selected by `kubectx`.
- `ax --context=<context>` can target a context without switching.

