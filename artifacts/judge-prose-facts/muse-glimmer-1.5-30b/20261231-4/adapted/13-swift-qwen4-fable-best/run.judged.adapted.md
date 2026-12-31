# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** TASK_QUEUES.md was written on 2026-09-27.
  - The evidence gives the writing date 2026-09-27 and the claim asserts only that TASK_QUEUES.md was written on that date, which is sound.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The evidence quotes the user asking to analyze any other room for improvement on task queues getting blocked by slow activities and the claim asserts only that request, which is sound.
- **PASS** The user says that task queues getting blocked by slow activities is a common recurrence.
  - The evidence quotes the user calling task queues getting blocked by slow activities a common recurrence and the claim asserts only that statement, which is sound.
- **PASS** The user wishes for proactive behavior about the common recurrence, matching the user's own.
  - The evidence quotes the user wishing for proactive behavior like the user's own and the claim asserts only that wish, which is sound.
- **PASS** The user said that not everything needs to be a single worker.
  - The evidence quotes the user saying not everything needs to be a single worker and the claim asserts only that statement, which is sound.
- **PASS** The Task queues section is an analysis from the code and one live run.
  - The evidence states the section is an analysis from the code and one live run and the claim asserts only that provenance, which is sound.
- **PASS** In Task queues, extraction and projection are fixed (below).
  - The evidence states extraction and projection are fixed below and the claim asserts only that, keeping the below qualifier, which is sound.
- **FAIL** In Task queues, the rest are proposals. — not standalone
  - The evidence states the rest are proposals, but the claim uses the unspecified subject the rest without saying what the rest excludes, so it is not standalone.

**Missed**
- The fact-extraction dogfood run hit the task-queue blocking problem twice in one morning.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the task queues doc, the first of the three ways a queue blocks is that the runtime is oversubscribed.
  - The evidence heads the first numbered item with 'The runtime is oversubscribed', matching the claim that this is the first blocking way.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence states a worker runs up to 100 activities at once and identifies that as the SDK default, matching the claim exactly.
- **PASS** A model has a few slots.
  - The evidence states that a model has a few slots, which is the capacity the claim asserts.
- **PASS** The excess activities queue inside LM Studio.
  - The evidence states that the excess queues inside LM Studio, matching the claim about excess activities.
- **PASS** Each activity's StartToClose is already running while the excess queues inside LM Studio.
  - The evidence states each activity's StartToClose is already running where the excess queues inside LM Studio, matching the claim's timing.
- **PASS** A burst times out and retries into the same queue.
  - The evidence states a burst times out and retries into the same queue, matching the claim exactly.
- **PASS** In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.
  - The evidence prescribes that waiting belongs at Temporal where no StartToClose runs, matching the rule and qualifier in the claim.
- **PASS** No StartToClose runs at Temporal.
  - The evidence locates waiting at Temporal where no StartToClose runs, supporting the claim that no StartToClose runs at Temporal.
- **PASS** In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog.
  - The evidence heads the second numbered item with 'FIFO backlog', matching the claim that this is the second blocking way.
- **PASS** A task queue serves in order.
  - The evidence states a task queue serves in order, matching the claim exactly.
- **PASS** A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.
  - The evidence states a task queue serves in order so a fast task scheduled after slow ones waits for all of them, matching the claim and its cause.
- **PASS** Today 760 fact records were found queued behind 760 extractions.
  - The evidence reports found today that 760 fact records were queued behind 760 extractions, matching the claim including its today qualifier.
- **PASS** Today no fact landed for 13 minutes.
  - The evidence reports found today that no fact landed for 13 minutes, matching the claim including its today qualifier.
- **PASS** In the task queues doc, the third of the three ways a queue blocks is slot starvation.
  - The evidence heads the third numbered item with 'Slot starvation', matching the claim that this is the third blocking way.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence states a slow activity holds one of the worker's slots for its whole run, matching the claim exactly.
- **PASS** When enough slow activities hold slots, the fast activities on the same queue can't get one of the worker's slots.
  - The evidence states enough slow activities leave fast activities on the same queue unable to get one, matching the claim's expanded wording.
- **PASS** In the task queues doc, a queue's blocking is found first by schedule-to-start latency per queue and the queue's backlog.
  - The evidence lists schedule-to-start latency per queue and the queue's backlog as where blocking is found first, matching the claim.
- **PASS** Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.
  - The evidence states nothing in Continuum reports either metric yet, matching the claim that both latency and backlog are unreported.
- **PASS** The dogfood run was watched through Temporal's HTTP API by hand.
  - The evidence states the dogfood run was watched through Temporal's HTTP API by hand, matching the claim exactly.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc.
  - The quoted Tristan text gives the suggestion to spin up multiple workers with role arguments, and the claim asserts exactly that suggestion.
- **PASS** From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.
  - The quote gives poor infrastructure visibility because it looks like one app externally, and the claim asserts that same consequence and reason.
- **PASS** The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.
  - The evidence states the build date, proven-live status and the three model, ingest and sessions roles, matching the claim.
- **PASS** The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
  - The evidence lists the three roles with the three worker names in corresponding order, supporting the claimed implementation mapping.
- **PASS** After the restart of the Workers, not one worker setup, every queue showed exactly one poller.
  - The evidence states that after the restart every queue showed exactly one poller, which is what the claim asserts.
- **PASS** Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat's activities need the model role's registrations in the same process.
  - The evidence states the built split is coarser than the five below because model-chat activities need the model role registrations in the same process.
- **PASS** Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
  - The evidence states extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
- **PASS** Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The evidence states the AppHost starts the Swarm Worker several times, each with a queue-naming role and each its own resource.
- **PASS** Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves.
  - The evidence associates Continuum__Worker__Roles with each run's role naming the queues it serves, supporting the definition as stated.
- **PASS** Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence lists each Swarm Worker run as its own resource with the five named resources, matching the claim.
- **PASS** Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence states the dashboard, health tree and traces show each workload apart with its restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence contrasts the new view with today, when they all read as one app, matching the status claim including today.
- **PASS** Under One binary, many roles, the arrangement costs no new project.
  - The evidence directly states that the arrangement costs no new project.
- **PASS** Under One binary, many roles, a role moves to another machine by starting that role there.
  - The evidence directly states a role moves to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence directly states the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The evidence directly states queues already give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence directly states processes give each workload its own failure, memory and scaling.
- **PASS** In the split that follows the resources, model workers are one per model host, each running only the model-calling queues.
  - The evidence states model workers are one per model host and run only the model-calling queues, which the claim asserts without adding the omitted cap.
- **PASS** In the split that follows the resources, the 5090 is a model host today and the laptop's GPU is one later.
  - The evidence gives the 5090 as a model host today and the laptop's GPU later, preserving both qualifiers in the claim.
- **PASS** In the split that follows the resources, each model worker is capped at its model's slots.
  - The evidence states each model worker is capped at its model's slots, a limiting constraint stated by the claim.
- **PASS** In the split that follows the resources, adding a GPU is adding a worker.
  - The evidence directly states adding a GPU is adding a worker.
- **PASS** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists records, projections' writes, purges and sweeps as the store worker's work, matching the claim.
- **PASS** In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.
  - The evidence directly describes the store worker as CPU and I/O bound and uncapped.
- **PASS** In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code.
  - The evidence states the existing Events Worker handles signals and deliveries with no model code, matching all parts of the claim.
- **PASS** In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.
  - The evidence states Sessions cover Claude Code turns that run for minutes and spawn processes, matching the claim.
- **PASS** Each model worker then polls only the queues its model serves.
  - The evidence states each model worker polls only the queues its model serves, and the claim asserts that only-polling restriction.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence gives the polling restriction with the reason that the runtime is never offered more than it has slots for wherever the work comes from.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

- **PASS** In the Run your first task quick start, the first resume waits for the workspace to initialize, cloning the workspace's git repos.
  - The evidence states the first resume waits for workspace initialization including cloning git repos, and the claim asserts exactly that waiting behaviour without adding detail.
- **FAIL** In the Run your first task quick start, the first resume can take a while because the first resume waits for the workspace to initialize, cloning the workspace's git repos. — wrong kind (should be Behaviour)
  - The evidence states the wait causes the first resume to take a while, and the claim asserts that duration and its cause as behaviour rather than a structural design fact.
- **PASS** During the first resume in Run your first task, if the CLI gives up first, the task keeps coming up in the background.
  - The evidence states that if the CLI gives up first the task keeps coming up in the background, and the claim asserts exactly that conditional behaviour.
- **PASS** If the CLI gives up first during the first resume in Run your first task, `ax get tasks` tells you where the task is.
  - The evidence states that after the CLI gives up, `ax get tasks` tells where the task is, and the claim asserts that same conditional provision.
- **PASS** In ax, every Task runs an image pinned by digest.
  - The evidence states every Task runs an image pinned by digest, and the claim asserts only that part without adding the naming sources.
- **PASS** In ax, the image that every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence states the image is named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from the Workspace's `spec.profile`, and the claim asserts exactly those naming sources.

**Missed**
- New tasks start Suspended.
- Resume schedules the actor and starts it.
- The example `ax get tasks` output after resume shows simple-task in the default space in Running state with actor simple-task.
- `ax ssh simple-task -- ls -la /workspace` lets you poke around inside the sandbox.
- `ax suspend task simple-task` checkpoints and pauses the task.
- A later resume restarts the command on the saved `/workspace`.
- The quick start creates a task by piping `examples/simple.yaml` from GitHub to `ax create -f -`.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In AX's documentation guide list, the Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence states the Quickstart row's aims of running the agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking sandbox visibility, and the claim asserts exactly those aims, so it is sound.
- **PASS** In AX's documentation guide list, the Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence states the Local Installer row's aim of walking through the listed commands and promoting tasks unchanged from local Kind to remote GKE, and the claim repeats that aim without addition, so it is sound.
- **PASS** In AX's documentation guide list, the AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence states the AX Studio row's aim of setting up AX and starting, watching, and shelling into tasks from a local web app, and the claim asserts exactly that aim, so it is sound.
- **PASS** In AX's documentation guide list, the Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence states the Concepts row's aim of learning what Task, Workspace, and Model do and how a task moves through phases and conditions, and the claim repeats that aim without addition, so it is sound.
- **PASS** In AX's documentation guide list, the Manifests guide is read to write your own YAML, with an annotated example of every kind.
  - The evidence states the Manifests row's aim of writing your own YAML with an annotated example of every kind, and the claim asserts exactly that aim, so it is sound.
- **PASS** In AX's documentation guide list, the Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
  - The evidence states the Sandbox row's aim of seeing runner boot behaviour and what a command can rely on, including the metadata server, guest services, and environment, and the claim repeats that aim without addition, so it is sound.
- **PASS** In AX's documentation guide list, the Runners guide is read to understand the contract between the control plane and the task container, and to build your own runner image to replace the default.
  - The evidence states the Runners row's aim of understanding the control plane to task container contract and building a custom runner image to replace the default, and the claim asserts exactly that aim, so it is sound.
- **PASS** In AX's documentation guide list, the Sessions guide is read to associate multi-turn tasks with one `sessionId` and bring your own session storage.
  - The evidence states the Sessions row's aim of associating multi-turn tasks with one sessionId and bringing your own session storage, and the claim repeats that aim without addition, so it is sound.
- **PASS** In AX's documentation guide list, the Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence states the Networking row's aim of reaching a running task through the atenet router from the cluster, a laptop, or a gRPC client, and the claim asserts exactly that aim, so it is sound.
- **PASS** In AX's documentation guide list, the Observability guide is read to collect ax-server's logs, metrics, traces, and events, and to configure where they go.
  - The evidence states the Observability row's aim of collecting ax-server logs, metrics, traces, and events and configuring where they go, and the claim repeats that aim without addition, so it is sound.
- **PASS** In AX's documentation guide list, the Architecture guide is read to understand how the control plane fits together, plus the API reference.
  - The evidence states the Architecture row's aim of understanding how the control plane fits together plus the API reference, and the claim asserts exactly that aim, so it is sound.
- **PASS** In AX's documentation guide list, the Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence states the Development row's aim of building and running AX from source, running the end-to-end tour, and testing changes, and the claim repeats that aim without addition, so it is sound.
- **PASS** In AX's documentation guide list, the Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence states the Roadmap row's aim of seeing planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim asserts exactly that aim, so it is sound.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the user's active Kubernetes context.
  - The evidence states that `ax` follows your active Kubernetes context, and the claim restates that as following the user's active Kubernetes context without adding detail.
- **PASS** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence says switching clusters causes `ax` to resolve and tunnel to that cluster's control plane in the background, and the claim restates that same conditional behaviour faithfully.
- **FAIL** `ax` resolves and tunnels to the active cluster's control plane in the background. — wrong kind (should be Behaviour)
  - The evidence describes `ax` resolving and tunnelling to the switched-to cluster's control plane in the background, and the claim restates that action as behaviour rather than a design property.

**Missed**
- `ax --context=<name>` targets a specific context without switching the active context.

