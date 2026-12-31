# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** docs/performance/TASK_QUEUES.md was written on 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
  - The evidence specifies the date and the circumstances of the document's writing, which the claim accurately reflects.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The claim accurately converts the user's quoted instruction into a description of their request.
- **FAIL** The user says task queues getting blocked by slow activities is a common recurrence and wishes the assistant were proactive about the recurrence as the user is. — not atomic
  - The claim correctly summarizes the user's comments but combines two separate observations into a single assertion.
- **PASS** The user says that not everything needs to be a single worker.
  - The claim accurately reports the content of the user's second quoted remark.
- **PASS** The status of docs/performance/TASK_QUEUES.md is an analysis from the code and one live run.
  - The evidence explicitly defines the status of the document in the way the claim asserts.

**Missed**
- Extraction and projection are fixed, while the rest of the content are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the three ways a queue blocks, the first is that the runtime is oversubscribed.
  - The evidence explicitly names the first of the three ways a queue blocks as the runtime being oversubscribed.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence states the worker's activity limit and that it is the SDK's default.
- **PASS** A model has a few slots.
  - The evidence explicitly mentions that a model has a few slots.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio.
  - The evidence describes that excess activities queue in LM Studio during runtime oversubscription.
- **PASS** While the excess activities queue inside LM Studio, each activity's StartToClose is already running.
  - The evidence states that each activity's StartToClose is already running while they queue in LM Studio.
- **PASS** A burst times out while the excess activities queue inside LM Studio, and the burst retries into the same queue.
  - The evidence describes the timeout and retry behavior that occurs when activities queue in LM Studio.
- **PASS** When the runtime is oversubscribed, waiting belongs at Temporal.
  - The evidence states that waiting belongs at Temporal when the runtime is oversubscribed.
- **PASS** At Temporal, where waiting belongs, no StartToClose runs.
  - The evidence describes the condition that no StartToClose runs at Temporal.
- **PASS** In the three ways a queue blocks, the second is the FIFO backlog.
  - The evidence identifies the second of the three ways a queue blocks as the FIFO backlog.
- **PASS** A task queue serves in order.
  - The evidence states that a task queue serves in order.
- **PASS** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence explains that a fast task waits behind slow ones because the queue serves in order.
- **PASS** Today a FIFO backlog of 760 fact records queued behind 760 extractions was found, and no fact landed for 13 minutes.
  - The evidence reports specific metrics and observations found today regarding fact records and extractions.
- **PASS** In the three ways a queue blocks, the third is slot starvation.
  - The evidence identifies the third of the three ways a queue blocks as slot starvation.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence describes how a slow activity utilizes a worker's slot.
- **PASS** With enough slow activities holding slots, the fast activities on the same queue can't get one.
  - The evidence explains the consequence of many slow activities holding slots.
- **PASS** Queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
  - The evidence states that queue blocking is first found via schedule-to-start latency and backlog.
- **PASS** Nothing in Continuum reports either schedule-to-start latency per queue or the queue's backlog yet.
  - The evidence states that Continuum does not yet report the specified metrics.
- **FAIL** The dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Status)
  - The evidence describes how the dogfood run was monitored.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because externally it all looks like one app. — wrong kind (should be Purpose)
  - The evidence is a quote explaining that spinning up multiple workers with role arguments results in poor visibility because they appear as a single app externally.
- **PASS** On 2026-09-27 the Workers, not one worker change was built and proven live with three roles: `model`, `ingest` and `sessions`, run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence explicitly confirms the build date, status, roles, and specific worker process names.
- **PASS** The `model`, `ingest` and `sessions` roles run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence identifies the specific process names associated with the roles.
- **PASS** After the restart of the Workers, not one worker change, every queue showed exactly one poller.
  - The evidence states that after the restart, every queue showed exactly one poller.
- **FAIL** Under the Workers, not one worker change, the three `model`, `ingest` and `sessions` roles are coarser than the five workers described below. — wrong kind (should be Status)
  - The evidence explicitly describes the three roles as being coarser than the five workers listed below.
- **FAIL** `model-chat`'s activities need the model role's registrations in the same process, so the roles are coarser than the five workers below. — wrong kind (should be Design)
  - The evidence provides the reason (model-chat's activities needing registrations in the same process) for the coarseness of the roles.
- **PASS** Extraction, with its records and embedding, shares the `ingest` role.
  - The evidence explicitly states that extraction (with records/embeddings) shares the ingest role.
- **FAIL** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it. — wrong kind (should be Design)
  - The evidence specifies the condition (until a second model host makes it worth it) under which extraction shares the ingest role.
- **FAIL** The AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource. — wrong kind (should be Behaviour)
  - The evidence states the AppHost starts the Swarm Worker multiple times, each with a role and its own resource.
- **PASS** The Swarm Worker's role naming the queues it serves is set by `Continuum__Worker__Roles`.
  - The evidence shows that the role naming the queues is associated with `Continuum__Worker__Roles`.
- **PASS** The several Swarm Worker runs of the AppHost are the resources `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store` and `continuum-worker-sessions`.
  - The evidence lists the specific resource names for the multiple Swarm Worker runs.
- **PASS** The dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence confirms that the dashboard, health tree, and traces show each workload's restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read as one app.
  - The evidence explicitly states that today these tools read as one app.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence states that the approach costs no new project.
- **PASS** A role moves to another machine by starting it there.
  - The evidence explicitly describes how a role moves to another machine.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence directly states that the Swarm Worker runs every queue in one process.
- **PASS** In the task queue design, queues already give each workload its own slots.
  - The evidence states that queues already provide each workload with its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence explicitly states that processes provide failure, memory, and scaling isolation.
- **PASS** Under the Workers, not one worker change, there are model workers, one per model host, running only the model-calling queues.
  - The evidence describes model workers as being one per host and running only model-calling queues.
- **PASS** Today the 5090 is the model host running a model worker.
  - The evidence mentions the 5090 as the current model host.
- **PASS** The laptop's GPU is the model host expected to run a model worker later.
  - The evidence indicates that the laptop's GPU will be used later.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence states that each model worker is capped at its model's slots.
- **PASS** Under the model workers, adding a GPU is adding a worker.
  - The evidence explicitly states that adding a GPU is equivalent to adding a worker.
- **PASS** The store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists the specific tasks handled by the store worker.
- **PASS** The store worker is CPU and I/O bound and uncapped.
  - The evidence explicitly states the store worker is CPU and I/O bound and uncapped.
- **PASS** The Events Worker handles signals and deliveries, with no model code.
  - The evidence describes the Events Worker's purpose and notes it has no model code.
- **PASS** The Events Worker already exists.
  - The evidence explicitly notes that the Events Worker exists.
- **PASS** Sessions handles Claude Code turns, which run for minutes and spawn processes.
  - The evidence describes the Sessions workload as handling Claude Code turns and spawning processes.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states that each model worker polls only its model's queues.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence provides both the rule and the reasoning behind it.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Under the task queues guidance's 'To verify before relying on it' list, task queue priority means a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence provides a parenthetical definition for task queue priority, which the claim accurately reflects.
- **FAIL** Task queue priority is in newer Temporal servers and SDKs. — wrong kind (should be Status)
  - The evidence states that task queue priority is present in newer versions of Temporal servers and SDKs.
- **PASS** Under the task queues guidance's 'To verify before relying on it' list, whether the dev server and `Temporalio` here support task queue priority is unchecked.
  - The evidence explicitly states that support for task queue priority in the dev server and Temporalio is unchecked.
- **PASS** Separate queues work today either way, whether the dev server and `Temporalio` here support task queue priority or not.
  - The evidence indicates that separate queues function correctly regardless of the support status for task queue priority.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** In AX, agents are a new kind of workload.
  - The evidence directly supports the claim that agents are a new kind of workload.
- **PASS** In AX, agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence explicitly states that agents are neither stateless microservices nor run-to-completion batch jobs.
- **FAIL** In AX, agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence lists several distinct characteristics of agents, but the claim combines them into a single assertion.
- **PASS** In AX, an agent can burn money in a loop if nobody is watching it.
  - The evidence specifically mentions that agents can burn money in a loop if not watched.
- **PASS** AX gives you three small primitives that handle agent workloads declaratively.
  - The evidence states AX provides three primitives to handle the described workloads declaratively.
- **PASS** In AX, you get `Task` to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The evidence links the Task primitive to running untrusted code in an isolated sandbox with resource limits.
- **PASS** In AX, you get `Workspace` to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The evidence links the Workspace primitive to pre-wiring resources so agents start warm.
- **PASS** In AX, you get `Model` to configure which LLM the platform itself uses, with credentials taken from a Kubernetes secret.
  - The evidence links the Model primitive to configuring the platform's LLM using Kubernetes secrets.
- **PASS** In AX, you get `Gateway` to decide which hosts an agent can reach.
  - The evidence links the Gateway primitive to deciding which hosts an agent can reach.
- **PASS** In AX, `Gateway` injects credentials for an agent without the agent ever seeing them.
  - The evidence states that the Gateway primitive injects credentials without the agent seeing them.
- **PASS** In AX, `ax suspend` and `ax resume` pause an idle agent and resume it later with its `/workspace` intact.
  - The evidence links the ax suspend/resume commands to pausing and resuming agents with their workspace intact.
- **PASS** In AX, `ax ssh` shells into a running agent so you can see what it is doing.
  - The evidence links the ax ssh command to shelling into a running agent.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
  - The evidence explicitly states that everything is expressed as ax.io/v1alpha1 manifests.
- **PASS** In AX, everything is created with a single command.
  - The evidence explicitly states that everything is created with a single command.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for running an Antigravity coding agent on a local cluster.
  - The evidence explicitly states that the Quickstart guide is for running an Antigravity coding agent on a local cluster.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for keeping the coding agent's Gemini API key outside the sandbox.
  - The evidence explicitly states that the Quickstart guide is for keeping the Gemini API key outside the sandbox.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for checking what the sandbox can see.
  - The evidence explicitly states that the Quickstart guide is for checking what the sandbox can see.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read to walk through `ax local`, `ax ctx`, and `ax install`.
  - The evidence states that the Local Installer guide is used to walk through the listed commands.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read for promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence explicitly states that the Local Installer guide covers promoting tasks from local Kind to remote GKE.
- **PASS** The AX Studio guide in _ref/ax/README.md, hosted at https://github.com/agentexecutor/studio, is to be read to set up AX on your computer.
  - The evidence states the AX Studio guide is for setting up AX on a computer.
- **PASS** The AX Studio guide in _ref/ax/README.md is to be read for starting, watching, and shelling into tasks from a local web app.
  - The evidence states the AX Studio guide is for starting, watching, and shelling into tasks from a local web app.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn what a `Task`, a `Workspace`, and a `Model` each do.
  - The evidence states the Concepts guide is for learning what Task, Workspace, and Model do.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn how a task moves through phases and conditions.
  - The evidence states the Concepts guide is for learning how a task moves through phases and conditions.
- **PASS** The Manifests guide in _ref/ax/README.md is to be read for writing your own YAML, and it carries an annotated example of every kind.
  - The evidence states the Manifests guide is for writing YAML and includes an annotated example.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what the runner does on boot.
  - The evidence states the Sandbox guide is for seeing what the runner does on boot.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what your command can rely on: the metadata server, guest services, and environment.
  - The evidence states the Sandbox guide is for seeing what a command can rely on (metadata server, guest services, environment).
- **PASS** The Runners guide in _ref/ax/README.md is to be read to understand the contract between the control plane and the task container.
  - The evidence states the Runners guide is for understanding the contract between the control plane and task container.
- **PASS** The Runners guide in _ref/ax/README.md is to be read for building your own runner image to replace the default.
  - The evidence states the Runners guide is for building a custom runner image to replace the default.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read to associate multi-turn tasks with one `sessionId`.
  - The evidence states the Sessions guide is for associating multi-turn tasks with a sessionId.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read for bringing your own session storage.
  - The evidence states the Sessions guide is for bringing your own session storage.
- **PASS** The Networking guide in _ref/ax/README.md is to be read for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence states the Networking guide is for reaching tasks via the atenet router from various sources.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for collecting ax-server's logs, metrics, traces, and events.
  - The evidence states the Observability guide is for collecting logs, metrics, traces, and events.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for configuring where ax-server's logs, metrics, traces, and events go.
  - The evidence states the Observability guide is for configuring the destination of logs, metrics, traces, and events.
- **PASS** The Architecture guide in _ref/ax/README.md is to be read to understand how the control plane fits together.
  - The evidence states the Architecture guide is for understanding how the control plane fits together.
- **FAIL** The Architecture guide in _ref/ax/README.md, at DESIGN.md, is paired with the API reference at DESIGN.md#api-reference. — wrong kind (should be Design)
  - The claim describes the structural relationship between the Architecture guide and the API reference, which is a matter of design/structure rather than behavior.
- **PASS** The Development guide in _ref/ax/README.md is to be read for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence states the Development guide covers building/running AX, the end-to-end tour, and testing.
- **PASS** The Roadmap guide in _ref/ax/README.md is to be read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence states the Roadmap guide covers planned milestones across various areas.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** In CLI usage, `ax` follows your active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context.
- **PASS** In CLI usage, after clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence directly states that switching clusters triggers `ax` to resolve and tunnel to the control plane in the background.

**Missed**
- ax can target a specific context without switching the active cluster using the --context flag.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag provides the Atespace scope for the command.
  - The evidence describes the purpose of the -a / --atespace flag, which matches the claim.
- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag defaults to `default`.
  - The evidence explicitly states that the default value for the -a / --atespace flag is 'default'.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag refers to the Kubernetes namespace where AX is installed.
  - The evidence describes the purpose of the -n / --namespace flag, which matches the claim.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag defaults to `ax-system`.
  - The evidence lists 'ax-system' as the default value for the -n / --namespace flag.
- **PASS** In the CLI usage global flags, the `--context` flag targets a Kubernetes context.
  - The evidence states the purpose of the --context flag is to target a Kubernetes context.
- **PASS** In the CLI usage global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence provides 'active kubectx / current-context' as the default value for the --context flag.
- **PASS** In the CLI usage global flags, the `--server` flag sets the control plane address and thereby bypasses auto-detection.
  - The evidence describes the --server flag as being the control plane address and mentions bypassing auto-detection.
- **PASS** In the CLI usage global flags, the `--server` flag defaults to a value derived from the kube context, or to `$AX_SERVER`.
  - The evidence provides the default values for the --server flag.
- **PASS** In the CLI usage global flags, the `--trace` flag traces the command and prints the command's trace ID to stderr.
  - The evidence states that the --trace flag traces the command and prints its trace ID to stderr.
- **PASS** In the CLI usage global flags, with `--trace` the RPCs send a sampled W3C `traceparent`.
  - The evidence describes the behavior of RPCs when the --trace flag is used.
- **PASS** In the CLI usage global flags, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
  - The evidence specifies the condition and behavior for exporting CLI spans via OTLP.
- **PASS** In the CLI usage global flags, without `--trace` the CLI sends no trace context and ax-server samples on its own.
  - The evidence describes the behavior of the CLI and server when the --trace flag is not used.
- **PASS** In the CLI usage global flags, the `--trace` flag is off by default.
  - The evidence lists 'off' as the default value for the --trace flag.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence explicitly states that Agent Substrate is the compute runtime layer AX relies on.
- **FAIL** Agent Substrate schedules actors onto workers and isolates them. — wrong kind (should be Behaviour)
  - The evidence describes Agent Substrate's actions of scheduling and isolating actors, which are functional behaviors.
- **FAIL** Agent Substrate suspends, resumes and snapshots actors. — wrong kind (should be Behaviour)
  - The evidence describes Agent Substrate's functions of suspending, resuming, and snapshotting actors.
- **FAIL** Agent Substrate also handles actors' networking, egress policies and credential injection. — wrong kind (should be Behaviour)
  - The evidence confirms that Agent Substrate handles networking, egress policies, and credential injection.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence describes the architectural nature of Agent Substrate as a low-opinion system.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence describes the architectural relationship between AX and Agent Substrate.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence outlines AX's goal to expand its scope into various agentic functionalities.
- **FAIL** AX is being built at Google as Google's portable agentic platform. — wrong kind (should be Status)
  - The evidence describes the current state of AX's development at Google.
- **PASS** AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the intended deployment capabilities of the platform being built.

