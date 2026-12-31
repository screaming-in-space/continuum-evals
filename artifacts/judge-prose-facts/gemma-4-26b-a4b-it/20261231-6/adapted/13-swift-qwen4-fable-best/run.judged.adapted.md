# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** TASK_QUEUES.md was written on 2026-09-27.
  - The evidence directly states the date the document was written.
- **FAIL** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities. — wrong kind (should be Intent)
  - The evidence shows the user's quoted request to analyze room for improvement.
- **FAIL** The user says that task queues getting blocked by slow activities is a common recurrence. — wrong kind (should be Status)
  - The evidence contains the user's statement that this is a common recurrence.
- **FAIL** The user wishes for proactive behavior about the common recurrence, matching the user's own. — wrong kind (should be Intent)
  - The evidence explicitly captures the user's wish to have proactive behavior similar to their own.
- **FAIL** The user said that not everything needs to be a single worker. — wrong kind (should be Status)
  - The evidence includes the user's quote regarding single workers.
- **PASS** The Task queues section is an analysis from the code and one live run.
  - The evidence explicitly defines the status of the section as an analysis of code and a live run.
- **PASS** In Task queues, extraction and projection are fixed (below).
  - The evidence states that extraction and projection are fixed.
- **PASS** In Task queues, the rest are proposals.
  - The evidence states that the remaining items are proposals.

**Missed**
- The document was written after a fact-extraction dogfood run hit it twice in one morning.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **FAIL** In the task queues doc, the first of the three ways a queue blocks is that the runtime is oversubscribed. — wrong kind (should be Definition)
  - The evidence explicitly states that the first way a queue blocks is that the runtime is oversubscribed.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states the worker's activity limit and that it is the SDK's default.
- **PASS** A model has a few slots.
  - The evidence states that a model has a few slots.
- **FAIL** The excess activities queue inside LM Studio. — wrong kind (should be Behaviour)
  - The evidence states that the excess (activities) queue inside LM Studio.
- **FAIL** Each activity's StartToClose is already running while the excess queues inside LM Studio. — wrong kind (should be Behaviour)
  - The evidence states that each activity's StartToClose is running while the excess activities queue.
- **PASS** A burst times out and retries into the same queue.
  - The evidence explicitly mentions a burst timing out and retrying into the same queue.
- **PASS** In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.
  - The evidence states that waiting belongs at Temporal and provides the reason.
- **PASS** No StartToClose runs at Temporal.
  - The evidence states that no StartToClose runs at Temporal.
- **FAIL** In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog. — wrong kind (should be Definition)
  - The evidence identifies FIFO backlog as the second way a queue blocks.
- **FAIL** A task queue serves in order. — wrong kind (should be Behaviour)
  - The evidence states that a task queue serves in order.
- **PASS** A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.
  - The evidence states the consequence of the queue serving in order.
- **PASS** Today 760 fact records were found queued behind 760 extractions.
  - The evidence provides the count of fact records and extractions.
- **PASS** Today no fact landed for 13 minutes.
  - The evidence states that no fact landed for 13 minutes.
- **FAIL** In the task queues doc, the third of the three ways a queue blocks is slot starvation. — wrong kind (should be Definition)
  - The evidence identifies slot starvation as the third way a queue blocks.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence describes the behavior of a slow activity in this context.
- **PASS** When enough slow activities hold slots, the fast activities on the same queue can't get one of the worker's slots.
  - The evidence describes the consequence of enough slow activities holding slots.
- **FAIL** In the task queues doc, a queue's blocking is found first by schedule-to-start latency per queue and the queue's backlog. — wrong kind (should be Behaviour)
  - The evidence lists these two metrics as the primary ways to find queue blocking.
- **PASS** Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.
  - The evidence states that Continuum does not report those two metrics yet.
- **FAIL** The dogfood run was watched through Temporal's HTTP API by hand. — wrong kind (should be Status)
  - The evidence states how the dogfood run was monitored.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the task queues, the `context` (extraction) queue runs on the Swarm worker.
  - The evidence directly states the worker for the context queue is Swarm.
- **PASS** The `context` (extraction) queue's slow activity is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
  - The evidence explicitly describes the slow activity and its parameters.
- **PASS** Today the `context` (extraction) queue has no fast activities.
  - The evidence shows 'none now' in the fast activities column for the context queue.
- **PASS** The `context` (extraction) queue runs at a concurrency of 2, fixed today.
  - The evidence states the concurrency is 2 and mentions it was fixed today.
- **PASS** Before it was fixed, the `context` (extraction) queue had a concurrency of 100 against 1 slot.
  - The evidence explicitly mentions the previous concurrency of 100 against 1 slot.
- **FAIL** The `context` (extraction) queue's risk is rated fixed. — wrong kind (should be Status)
  - The evidence lists the risk as 'fixed'.
- **PASS** In the task queues, the `context-record` queue runs on the Swarm worker.
  - The evidence shows the worker for context-record is Swarm.
- **PASS** The `context-record` queue has no slow activities.
  - The evidence shows 'none' in the slow activities column for context-record.
- **PASS** The `context-record` queue's fast activity is `RecordFacts`.
  - The evidence lists RecordFacts in the fast activities column.
- **PASS** The `context-record` queue runs at a concurrency of 100.
  - The evidence explicitly states the concurrency is 100.
- **PASS** The `context-record` queue's risk is fixed today, because records had queued behind extractions.
  - The evidence states the risk was fixed today and provides the reason in parentheses.
- **PASS** In the task queues, the `projection` / `projection-embed` queue runs on the Swarm worker.
  - The evidence shows the worker for the projection queue is Swarm.
- **PASS** The `projection` / `projection-embed` queue's slow activities are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
  - The evidence lists both Embed and the orphan sweep in the slow activities column.
- **PASS** The `projection` / `projection-embed` queue's fast activities are Qdrant and FalkorDB writes, marking projected, and the drift query.
  - The evidence lists the specified activities in the fast activities column.
- **PASS** The `projection` / `projection-embed` queue runs at a concurrency of 2 for embedding, fixed today, and 100 for the rest.
  - The evidence explicitly details the concurrency levels for both embedding and other activities.
- **PASS** Today the `projection` / `projection-embed` queue's risk is fixed after a live finding: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.
  - The evidence confirms the risk was fixed following a live finding with specific numbers.
- **PASS** Of the 761 entry projections and 77 fact projections started by the ingest while the embedder was unloaded, 761 have failed.
  - The evidence specifies that 761 entry projections have failed.
- **PASS** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
  - The evidence describes the behavior of the embedder when it loads.
- **PASS** The embedder gains nothing from parallel requests.
  - The evidence states the embedder gains nothing from parallel requests.
- **PASS** On the `projection` / `projection-embed` queue, the sweeps wait behind the bulk.
  - The evidence explicitly states the sweeps wait behind the bulk.
- **PASS** The context sweep takes 100 per 15 minutes.
  - The evidence specifies the rate of the context sweep.
- **PASS** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
  - The evidence links the slow repair to the context sweep rate and the backlog.
- **PASS** In the task queues, the `inference` queue runs on the Swarm worker.
  - The evidence shows the worker for the inference queue is Swarm.
- **PASS** The `inference` queue's slow activity is `ExecuteInference`, the chat model, streamed and up to 5 min.
  - The evidence lists the slow activity and its details.
- **PASS** The `inference` queue has no fast activities, because the rest of its activities are local activities.
  - The evidence explains the lack of fast activities by stating other activities are local.
- **PASS** The `inference` queue runs at a concurrency of 100.
  - The evidence states the concurrency is 100.
- **FAIL** The `inference` queue's risk is rated 1, because `chat-perf` has 4 slots. — wrong kind (should be Status)
  - The evidence provides the risk rating and the reason involving chat-perf slots.
- **FAIL** On the `inference` queue, a burst beyond 4 queues in LM Studio, which has 4 slots. — unfaithful
  - The claim attributes the 4 slots to LM Studio, while the evidence attributes them to chat-perf.
- **PASS** In the task queues, the `chat` queue runs on the Swarm worker.
  - The evidence shows the worker for the chat queue is Swarm.
- **PASS** The `chat` queue's slow activities are `GenerateResponse` and the title, both model calls.
  - The evidence lists the slow activities and that they are model calls.
- **PASS** The `chat` queue's fast activities are purge activities.
  - The evidence shows purge activities in the fast activities column.
- **PASS** The `chat` queue runs at a concurrency of 100.
  - The evidence states the concurrency is 100.
- **FAIL** The `chat` queue's risk is rated 1 and 2, because it uses the same 4 slots. — wrong kind (should be Status)
  - The evidence provides the risk rating and the reason about the 4 slots.
- **PASS** On the `chat` queue, a title waits in the same line as a person's reply.
  - The evidence describes the behavior regarding the title waiting in line.
- **PASS** In the task queues, the `agent` queue runs on the Swarm worker.
  - The evidence shows the worker for the agent queue is Swarm.
- **PASS** The `agent` queue's slow activities are `CallLlm` and tools that ingest documents.
  - The evidence lists the slow activities.
- **PASS** The `agent` queue's fast activities are other tools.
  - The evidence lists other tools in the fast activities column.
- **PASS** The `agent` queue runs at a concurrency of 100.
  - The evidence states the concurrency is 100.
- **FAIL** The `agent` queue's risk is rated 1 for the model, while tool calls are mixed. — wrong kind (should be Status)
  - The evidence provides the risk rating and details regarding model and tool calls.
- **PASS** In the task queues, the `sessions` queue runs on the Swarm worker.
  - The evidence shows the worker for the sessions queue is Swarm.
- **PASS** The `sessions` queue's slow activity is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
  - The evidence lists the slow activity and its details.
- **PASS** The `sessions` queue's fast activity is `Preflight`.
  - The evidence shows Preflight in the fast activities column.
- **PASS** The `sessions` queue runs at a concurrency of 100.
  - The evidence states the concurrency is 100.
- **PASS** Today the `sessions` queue's risk is low.
  - The evidence explicitly states the risk is low today.
- **PASS** On the `sessions` queue, the preflight can load models while a benchmark holds the card, which is the GPU lease described below.
  - The evidence describes the behavior of preflight loading models during a benchmark.
- **PASS** In the task queues, the `recall` queue runs on the Swarm (model) worker.
  - The evidence shows the worker for the recall queue is Swarm (model).
- **PASS** The `recall` queue's slow activity is `RecallCommand`, the bot's `/recall`: one embedding call then the stores.
  - The evidence lists the slow activity and its details.
- **PASS** The `recall` queue has no fast activities.
  - The evidence shows 'none' in the fast activities column.
- **PASS** The `recall` queue runs at a concurrency of 4, sized to the embedder.
  - The evidence explicitly states the concurrency is 4 and its relation to the embedder.
- **PASS** The `recall` queue was built with the capacity set on 2026-09-27.
  - The evidence shows the capacity set date.
- **PASS** In the task queues, the `evaluation` queue runs on the Swarm (model) worker.
  - The evidence shows the worker for the evaluation queue is Swarm (model).
- **PASS** The `evaluation` queue's slow activities are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
  - The evidence lists both slow activities.
- **PASS** The `evaluation` queue's fast activity is the experiment workflow itself.
  - The evidence lists the experiment workflow as the fast activity.
- **PASS** The `evaluation` queue runs at a concurrency of 2, sized to the embedder.
  - The evidence states the concurrency is 2 and its relation to the embedder.
- **PASS** Each trial's answer in the `evaluation` queue runs on `model-chat`, one at a time per experiment.
  - The evidence describes the execution of trial answers.
- **PASS** The `evaluation` queue was built on 2026-09-28.
  - The evidence provides the build date.
- **PASS** The embedder's cap is shared, not set once.
  - The evidence explicitly states the embedder's cap is shared and not set once.
- **PASS** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own.
  - The evidence lists the specific queues and the behavior of chat turn recall.
- **PASS** The embedder's shared cap is measured nowhere.
  - The evidence states the shared cap is measured nowhere.
- **PASS** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
  - The evidence provides the suggested fix for the shared cap.
- **PASS** The retention sweep sits on `evaluation` rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`.
  - The evidence states the location of the retention sweep and describes the maintenance worker's construction.
- **PASS** In the task queues, the `ingest` queue runs on the Swarm (ingest) worker.
  - The evidence shows the worker for the ingest queue is Swarm (ingest).
- **PASS** The `ingest` queue's slow activity is `IngestCommand`, the bot's `/ingest`: a download and a split.
  - The evidence lists the slow activity and its details.
- **PASS** The `ingest` queue's fast activity is `RememberCommand`: a few Postgres writes.
  - The evidence lists the fast activity and its details.
- **PASS** The `ingest` queue runs at a concurrency of 4.
  - The evidence states the concurrency is 4.
- **PASS** The `ingest` queue was built with the capacity set on 2026-09-27.
  - The evidence provides the capacity set date.
- **PASS** The `ingest` queue has no model call on it.
  - The evidence explicitly states there is no model call on the ingest queue.
- **PASS** In the task queues, the `messaging` queue runs on the Events worker.
  - The evidence shows the worker for the messaging queue is Events.
- **PASS** The `messaging` queue's slow activity is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
  - The evidence lists the slow activity and its details.
- **PASS** The `messaging` queue's fast activities are deliveries, catch-up and `SendSessionReply`.
  - The evidence lists the fast activities.
- **PASS** The `messaging` queue runs at a concurrency of 100.
  - The evidence states the concurrency is 100.
- **FAIL** The `messaging` queue's risk is rated 3, because every chat turn on a channel holds a slot for its whole reply. — wrong kind (should be Status)
  - The evidence provides the risk rating and the reason.
- **PASS** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
  - The evidence describes the consequence of having 100 concurrent chats on the messaging queue.
- **PASS** Workflow tasks aren't the problem anywhere, because workflow tasks are short and each worker has its own pool.
  - The evidence directly supports the assertion about workflow tasks.
- **PASS** Each worker has its own pool.
  - The evidence directly supports that each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc. — wrong kind (should be Intent)
  - The evidence directly quotes Tristan's suggestion, which the claim accurately reflects.
- **PASS** From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.
  - The claim correctly identifies the consequence of Tristan's suggestion as described in the text.
- **PASS** The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.
  - The evidence confirms the build date and the specific roles that were implemented.
- **PASS** The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The evidence explicitly links the three roles to their respective worker names.
- **PASS** After the restart of the Workers, not one worker setup, every queue showed exactly one poller.
  - The evidence confirms that every queue showed exactly one poller after the restart.
- **PASS** Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat's activities need the model role's registrations in the same process.
  - The evidence explains why the split is coarser, using the reason provided in the text.
- **PASS** Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The evidence states that extraction and embedding share the ingest role under the current circumstances.
- **PASS** Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The evidence describes how the AppHost starts the Swarm Worker with roles and resources.
- **PASS** Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves.
  - The evidence defines the purpose of the Continuum__Worker__Roles setting.
- **PASS** Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence lists the specific resources assigned to the Swarm Worker runs.
- **PASS** Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence confirms that the dashboard, health tree, and traces show workloads, restarts, and load separately.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence states that today, these monitoring tools still read everything as one app.
- **PASS** Under One binary, many roles, the arrangement costs no new project.
  - The evidence explicitly mentions that the arrangement costs no new project.
- **PASS** Under One binary, many roles, a role moves to another machine by starting that role there.
  - The evidence states that a role can move to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence directly states that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The evidence confirms that queues provide each workload with its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence confirms that processes provide workloads with failure, memory, and scaling.
- **PASS** In the split that follows the resources, model workers are one per model host, each running only the model-calling queues.
  - The evidence describes the design of model workers in the described split.
- **PASS** In the split that follows the resources, the 5090 is a model host today and the laptop's GPU is one later.
  - The evidence confirms the current and future status of model hosts.
- **PASS** In the split that follows the resources, each model worker is capped at its model's slots.
  - The evidence states that each model worker is capped at its model's slots.
- **PASS** In the split that follows the resources, adding a GPU is adding a worker.
  - The evidence explicitly states that adding a GPU is equivalent to adding a worker.
- **PASS** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence describes the tasks handled by the store worker.
- **PASS** In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.
  - The evidence describes the performance characteristics and limits of the store worker.
- **PASS** In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code.
  - The evidence confirms the existence and function of the Events Worker.
- **PASS** In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.
  - The evidence describes what the Sessions workload covers and its characteristics.
- **PASS** Each model worker then polls only the queues its model serves.
  - The evidence describes the restriction on which queues a model worker polls.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence provides the reason why model workers poll only their specific queues.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** In the Run your first task quick start, the first resume waits for the workspace to initialize, cloning the workspace's git repos.
  - The evidence directly states that the first resume waits for the workspace to initialize by cloning git repos.
- **FAIL** In the Run your first task quick start, the first resume can take a while because the first resume waits for the workspace to initialize, cloning the workspace's git repos. — wrong kind (should be Behaviour)
  - The evidence explains that the initialization process is the reason the first resume can take a while.
- **PASS** During the first resume in Run your first task, if the CLI gives up first, the task keeps coming up in the background.
  - The evidence confirms that the task continues in the background if the CLI gives up.
- **PASS** If the CLI gives up first during the first resume in Run your first task, `ax get tasks` tells you where the task is.
  - The evidence states that `ax get tasks` provides the location/status if the CLI gives up.
- **FAIL** In ax, every Task runs an image pinned by digest. — wrong kind (should be Design)
  - The evidence confirms that every task runs an image pinned by digest.
- **PASS** In ax, the image that every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence lists the three ways the task image is named.

**Missed**
- New tasks start in a Suspended state.
- The `ax resume task` command schedules the actor and starts it.
- The `ax suspend task` command checkpoints and pauses the task.
- The `ax resume task` command restarts the command on the saved /workspace.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In AX's documentation guide list, the Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence directly states the purpose of the Quickstart guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence directly states the purpose of the Local Installer guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence directly states the purpose of the AX Studio guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence directly states the purpose of the Concepts guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Manifests guide is read to write your own YAML, with an annotated example of every kind.
  - The evidence directly states the purpose of the Manifests guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
  - The evidence directly states the purpose of the Sandbox guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Runners guide is read to understand the contract between the control plane and the task container, and to build your own runner image to replace the default.
  - The evidence directly states the purpose of the Runners guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Sessions guide is read to associate multi-turn tasks with one `sessionId` and bring your own session storage.
  - The evidence directly states the purpose of the Sessions guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence directly states the purpose of the Networking guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Observability guide is read to collect ax-server's logs, metrics, traces, and events, and to configure where they go.
  - The evidence directly states the purpose of the Observability guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Architecture guide is read to understand how the control plane fits together, plus the API reference.
  - The evidence directly states the purpose of the Architecture guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence directly states the purpose of the Development guide, which the claim accurately reflects.
- **PASS** In AX's documentation guide list, the Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence directly states the purpose of the Roadmap guide, which the claim accurately reflects.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the user's active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context.
- **PASS** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence describes the automated process of resolving and tunneling that occurs when clusters are switched.
- **PASS** `ax` resolves and tunnels to the active cluster's control plane in the background.
  - The claim describes the background mechanism of how `ax` handles cluster connections, which describes how it works.

**Missed**
- Users can target a specific Kubernetes context without switching using the `--context` flag.

