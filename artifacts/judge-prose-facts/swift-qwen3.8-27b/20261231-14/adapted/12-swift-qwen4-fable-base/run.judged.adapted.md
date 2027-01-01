# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** docs/performance/TASK_QUEUES.md was written on 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
  - The evidence states the document's writing date and the dogfood-run cause, which is exactly what the claim asserts.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The evidence records the user's quoted request to analyze improvements for task queues being blocked by slow activities.
- **FAIL** The user says task queues getting blocked by slow activities is a common recurrence and wishes the assistant were proactive about the recurrence as the user is. — unfaithful, not atomic
  - The evidence gives the user's statement that the problem is a common recurrence and that they want “you” to be proactive, but the claim adds the unresolved referent “assistant” and combines two assertions.
- **PASS** The user says that not everything needs to be a single worker.
  - The evidence contains the user's quoted sentence “Not everything needs to be a single worker,” which the claim reports.
- **PASS** The status of docs/performance/TASK_QUEUES.md is an analysis from the code and one live run.
  - The evidence explicitly labels the status as an analysis from the code and one live run, matching the claim.

**Missed**
- The title frames task queues as places where slow work blocks fast work.
- The section says extraction and projection are fixed, with details below.
- The section says the remaining items are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the three ways a queue blocks, the first is that the runtime is oversubscribed.
  - The numbered item under “The three ways a queue blocks” identifies the first way as the runtime being oversubscribed, so the claim is sound.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states that a worker runs up to 100 activities at once and that this is the SDK’s default.
- **PASS** A model has a few slots.
  - The evidence directly states that a model has a few slots, so the claim repeats it without adding anything.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio.
  - The oversubscription passage says the excess queues inside LM Studio, so the conditional behaviour is supported.
- **PASS** While the excess activities queue inside LM Studio, each activity's StartToClose is already running.
  - The evidence says the excess queues inside LM Studio, where each activity’s StartToClose is already running, so the claim is a faithful restatement.
- **PASS** A burst times out while the excess activities queue inside LM Studio, and the burst retries into the same queue.
  - The evidence states that a burst times out and retries into the same queue, so the claim asserts only the stated consequence.
- **FAIL** When the runtime is oversubscribed, waiting belongs at Temporal. — wrong kind (should be Design)
  - The passage says waiting belongs at Temporal, and the surrounding oversubscription item supplies the condition, so the claim is supported but it is a design guideline rather than a must-rule.
- **PASS** At Temporal, where waiting belongs, no StartToClose runs.
  - The evidence says waiting belongs at Temporal, where no StartToClose runs, so the claim faithfully combines the location and reason.
- **PASS** In the three ways a queue blocks, the second is the FIFO backlog.
  - The numbered item under “The three ways a queue blocks” identifies the second way as FIFO backlog, so the claim is sound.
- **PASS** A task queue serves in order.
  - The evidence directly states that a task queue serves in order, so the claim is a direct restatement.
- **PASS** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence gives the reason and consequence in one sentence: orderliness makes a later fast task wait for earlier slow tasks.
- **PASS** Today a FIFO backlog of 760 fact records queued behind 760 extractions was found, and no fact landed for 13 minutes.
  - The evidence reports today’s finding of 760 fact records behind 760 extractions and no fact landing for 13 minutes, so the status claim is faithful.
- **PASS** In the three ways a queue blocks, the third is slot starvation.
  - The numbered item under “The three ways a queue blocks” identifies the third way as slot starvation, so the claim is sound.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence directly states that a slow activity holds one of the worker’s slots for its whole run.
- **PASS** With enough slow activities holding slots, the fast activities on the same queue can't get one.
  - The evidence says enough of the slow activities holding slots means fast activities on the same queue cannot get one, so the claim is faithful.
- **PASS** Queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
  - The passage identifies schedule-to-start latency per queue and the queue’s backlog as where the problem is found first, so the claim is supported.
- **PASS** Nothing in Continuum reports either schedule-to-start latency per queue or the queue's backlog yet.
  - The evidence says nothing in Continuum reports either yet, and the previous sentence identifies the two reported metrics, so the status claim is faithful.
- **FAIL** The dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Status)
  - The evidence directly states that the dogfood run was watched by hand through Temporal’s HTTP API, so it is a factual status rather than a design claim.

**Missed**
- Task queues are where slow work blocks fast work.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because externally it all looks like one app. — wrong kind (should be Behaviour)
  - The quoted Tristan comment states that multiple workers with role arguments look like one app externally and give poor infrastructure visibility, which is what the claim asserts.
- **PASS** On 2026-09-27 the Workers, not one worker change was built and proven live with three roles: `model`, `ingest` and `sessions`, run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence says the work was built and proven live on 2026-09-27 with the three named roles and worker identifiers, matching the claim's status.
- **PASS** The `model`, `ingest` and `sessions` roles run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence lists the three roles alongside their worker identifiers, supporting the claim's mapping.
- **PASS** After the restart of the Workers, not one worker change, every queue showed exactly one poller.
  - The evidence explicitly says that after the restart every queue showed exactly one poller.
- **PASS** Under the Workers, not one worker change, the three `model`, `ingest` and `sessions` roles are coarser than the five workers described below.
  - The evidence says the current three-role arrangement is coarser than the five workers described below, which is the claim's assertion.
- **PASS** `model-chat`'s activities need the model role's registrations in the same process, so the roles are coarser than the five workers below.
  - The evidence gives the same-process registration requirement for model-chat activities as part of why the roles are coarser, which the claim states.
- **FAIL** Extraction, with its records and embedding, shares the `ingest` role. — unfaithful
  - The evidence supports that extraction shares the ingest role, but the claim omits the condition that this lasts until a second model host makes the split worth it.
- **FAIL** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it. — wrong kind (should be Design)
  - The evidence says extraction with records and embedding shares the ingest role until a second model host makes the split worth it, exactly as claimed.
- **PASS** The AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The evidence states that the AppHost starts the Swarm Worker several times with a role naming queues and its own resource, which the claim summarizes.
- **PASS** The Swarm Worker's role naming the queues it serves is set by `Continuum__Worker__Roles`.
  - The evidence ties the role that names the queues served to `Continuum__Worker__Roles`, supporting the claim.
- **PASS** The several Swarm Worker runs of the AppHost are the resources `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store` and `continuum-worker-sessions`.
  - The evidence lists the five worker resources that correspond to the several Swarm Worker runs, matching the claim.
- **PASS** The dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence says the dashboard, health tree, and traces show each workload apart with its restarts and load, which is what the claim states.
- **PASS** Today the dashboard, the health tree and the traces read as one app.
  - The evidence says that today the dashboard, health tree, and traces all read as one app, which is the claim's status assertion.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence says the one-binary, many-roles approach costs no new project, which is the claim's assertion.
- **PASS** A role moves to another machine by starting it there.
  - The evidence states that a role moves to another machine by starting it there, which is exactly what the claim asserts.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence directly states that the Swarm Worker runs every queue in one process.
- **PASS** In the task queue design, queues already give each workload its own slots.
  - The evidence says queues already give each workload its own slots, which is the claim's assertion.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence says processes give a workload its own failure, memory, and scaling, which the claim states for each workload.
- **PASS** Under the Workers, not one worker change, there are model workers, one per model host, running only the model-calling queues.
  - The evidence describes model workers as one per model host and running only model-calling queues, which the claim states.
- **PASS** Today the 5090 is the model host running a model worker.
  - The evidence identifies the 5090 as today's model host in the model-worker design, supporting the claim's current status.
- **PASS** The laptop's GPU is the model host expected to run a model worker later.
  - The evidence identifies the laptop's GPU as a later model host, which supports the claim's intended future role.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence says each model worker is capped at its model's slots, which is the claim's assertion.
- **PASS** Under the model workers, adding a GPU is adding a worker.
  - The evidence says adding a GPU is adding a worker, which the claim states in the model-worker context.
- **FAIL** The store worker handles records, projections' writes, purges and sweeps. — wrong kind (should be Behaviour)
  - The evidence lists records, projections' writes, purges, and sweeps as the store worker's responsibilities, supporting the claim.
- **PASS** The store worker is CPU and I/O bound and uncapped.
  - The evidence describes the store worker as CPU and I/O bound and uncapped, which the claim asserts.
- **FAIL** The Events Worker handles signals and deliveries, with no model code. — wrong kind (should be Behaviour)
  - The evidence says the Events Worker handles signals and deliveries with no model code, which is what the claim states.
- **PASS** The Events Worker already exists.
  - The evidence explicitly marks the Events Worker as existing, which is the claim's status assertion.
- **FAIL** Sessions handles Claude Code turns, which run for minutes and spawn processes. — wrong kind (should be Behaviour)
  - The evidence says Sessions handles Claude Code turns that run for minutes and spawn processes, which the claim states.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states that each model worker polls only the queues its model serves, which is the claim's assertion.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence states both the polling restriction and its consequence that the runtime is never offered more than its slots, which the claim asserts.

**Missed**
- The proposed worker split follows the resources.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Under the task queues guidance's 'To verify before relying on it' list, task queue priority means a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The parenthetical in the evidence defines task queue priority as a priority key that lets a record or title jump ahead in one queue, which is exactly what the claim asserts.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The evidence states that task queue priority is in newer Temporal servers and SDKs, and the claim asserts that same availability without adding anything.
- **PASS** Under the task queues guidance's 'To verify before relying on it' list, whether the dev server and `Temporalio` here support task queue priority is unchecked.
  - The evidence says that support for the dev server and Temporalio here is unchecked, which is precisely the status claimed.
- **PASS** Separate queues work today either way, whether the dev server and `Temporalio` here support task queue priority or not.
  - The evidence says separate queues work today either way, and the claim makes explicit that the two ways are whether the dev server and Temporalio here support task queue priority or not.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** In AX, agents are a new kind of workload.
  - The evidence states directly that agents are a new kind of workload, and the claim only makes that statement AX-specific.
- **PASS** In AX, agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence says agents are neither stateless microservices nor run-to-completion batch jobs, which is exactly what the claim asserts.
- **FAIL** In AX, agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence gives the same list of agent properties, but the claim bundles four separate assertions into one fact.
- **PASS** In AX, an agent can burn money in a loop if nobody is watching it.
  - The evidence says agents can burn money in a loop if unwatched, and the claim preserves that condition.
- **PASS** AX gives you three small primitives that handle agent workloads declaratively.
  - The evidence says AX gives three small primitives that handle the previously described agent-workload concerns declaratively.
- **PASS** In AX, you get `Task` to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table row assigns Task to running untrusted agent code in an isolated sandbox with CPU/memory limits.
- **PASS** In AX, you get `Workspace` to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table row assigns Workspace to pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm.
- **PASS** In AX, you get `Model` to configure which LLM the platform itself uses, with credentials taken from a Kubernetes secret.
  - The table row assigns Model to configuring which LLM the platform uses, with credentials from a Kubernetes secret.
- **PASS** In AX, you get `Gateway` to decide which hosts an agent can reach.
  - The table row says Gateway decides which hosts an agent can reach, and the claim asserts only that part.
- **PASS** In AX, `Gateway` injects credentials for an agent without the agent ever seeing them.
  - The table row says Gateway injects credentials without the agent ever seeing them.
- **PASS** In AX, `ax suspend` and `ax resume` pause an idle agent and resume it later with its `/workspace` intact.
  - The table row pairs `ax suspend` / `ax resume` with pausing an idle agent and resuming it later with its `/workspace` intact.
- **PASS** In AX, `ax ssh` shells into a running agent so you can see what it is doing.
  - The table row says `ax ssh` shells into a running agent to see what it is doing.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
  - The evidence says everything is expressed as `ax.io/v1alpha1` manifests, and the claim states only that part.
- **PASS** In AX, everything is created with a single command.
  - The evidence says everything is created with a single command, and the claim states only that part.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for running an Antigravity coding agent on a local cluster.
  - The evidence lists running an Antigravity coding agent on a local cluster as a Quickstart purpose, and the claim asserts exactly that single purpose.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for keeping the coding agent's Gemini API key outside the sandbox.
  - The evidence says to keep the agent's Gemini API key outside the sandbox, and the claim states that same purpose without adding anything.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for checking what the sandbox can see.
  - The evidence lists checking what the sandbox can see as a Quickstart purpose, and the claim states only that purpose.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read to walk through `ax local`, `ax ctx`, and `ax install`.
  - The evidence includes walking through those three commands as a Local Installer purpose, and the claim states a supported subset of the stated purposes.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read for promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence explicitly includes promoting tasks unchanged from local Kind to a remote GKE cluster as a Local Installer purpose.
- **PASS** The AX Studio guide in _ref/ax/README.md, hosted at https://github.com/agentexecutor/studio, is to be read to set up AX on your computer.
  - The evidence links AX Studio to the stated URL and lists setting up AX on a computer as its purpose.
- **PASS** The AX Studio guide in _ref/ax/README.md is to be read for starting, watching, and shelling into tasks from a local web app.
  - The evidence explicitly lists starting, watching, and shelling into tasks from a local web app as an AX Studio purpose.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn what a `Task`, a `Workspace`, and a `Model` each do.
  - The evidence lists learning what Task, Workspace, and Model each do as a Concepts purpose.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn how a task moves through phases and conditions.
  - The evidence lists learning how a task moves through phases and conditions as a Concepts purpose.
- **FAIL** The Manifests guide in _ref/ax/README.md is to be read for writing your own YAML, and it carries an annotated example of every kind. — not atomic
  - The evidence supports both the YAML purpose and the annotated example, but the claim combines a purpose with a separate content fact, so it is not atomic.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what the runner does on boot.
  - The evidence explicitly lists seeing what the runner does on boot as a Sandbox purpose.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what your command can rely on: the metadata server, guest services, and environment.
  - The evidence explicitly lists the metadata server, guest services, and environment as things the command can rely on in the Sandbox guide.
- **PASS** The Runners guide in _ref/ax/README.md is to be read to understand the contract between the control plane and the task container.
  - The evidence explicitly lists understanding the contract between the control plane and the task container as a Runners purpose.
- **PASS** The Runners guide in _ref/ax/README.md is to be read for building your own runner image to replace the default.
  - The evidence explicitly lists building your own runner image to replace the default as a Runners purpose.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read to associate multi-turn tasks with one `sessionId`.
  - The evidence explicitly lists associating multi-turn tasks with one sessionId as a Sessions purpose.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read for bringing your own session storage.
  - The evidence explicitly lists bringing your own session storage as a Sessions purpose.
- **PASS** The Networking guide in _ref/ax/README.md is to be read for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence explicitly lists reaching a running task through the atenet router from the cluster, laptop, or gRPC client as a Networking purpose.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for collecting ax-server's logs, metrics, traces, and events.
  - The evidence explicitly lists collecting ax-server's logs, metrics, traces, and events as an Observability purpose.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for configuring where ax-server's logs, metrics, traces, and events go.
  - The evidence explicitly lists configuring where ax-server's logs, metrics, traces, and events go as an Observability purpose.
- **PASS** The Architecture guide in _ref/ax/README.md is to be read to understand how the control plane fits together.
  - The evidence explicitly lists understanding how the control plane fits together as an Architecture purpose.
- **FAIL** The Architecture guide in _ref/ax/README.md, at DESIGN.md, is paired with the API reference at DESIGN.md#api-reference. — unfaithful, wrong kind (should be Design)
  - The evidence mentions the Architecture guide together with an API reference, but the claim's word 'paired' asserts a stronger relationship than the table states.
- **PASS** The Development guide in _ref/ax/README.md is to be read for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence explicitly lists building and running from source, running the end-to-end tour, and testing changes as Development purposes.
- **PASS** The Roadmap guide in _ref/ax/README.md is to be read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence explicitly lists seeing planned milestones across those areas as a Roadmap purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** In CLI usage, `ax` follows your active Kubernetes context.
  - The quoted evidence directly states that `ax` follows the active Kubernetes context, and the claim adds only the CLI usage context from the section.
- **PASS** In CLI usage, after clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters makes `ax` resolve and tunnel to the switched cluster's control plane in the background, and the claim paraphrases that same relationship.

**Missed**
- `ax` works with `kubectx`.
- `ax` can target a context without switching using a `--context` option, for example `ax --context=dev-cluster get tasks`.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag provides the Atespace scope for the command.
  - The evidence describes -a / --atespace as the Atespace scope for the command, and the claim asserts that same role.
- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag defaults to `default`.
  - The evidence gives the default for -a / --atespace as `default`, and the claim asserts that same default.
- **FAIL** In the CLI usage global flags, the `-n` / `--namespace` flag refers to the Kubernetes namespace where AX is installed. — wrong kind (should be Definition)
  - The evidence describes -n / --namespace as the Kubernetes namespace where AX is installed, and the claim asserts that it refers to that namespace.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag defaults to `ax-system`.
  - The evidence gives the default for -n / --namespace as `ax-system`, and the claim asserts that same default.
- **PASS** In the CLI usage global flags, the `--context` flag targets a Kubernetes context.
  - The evidence says --context is the Kubernetes context to target, and the claim asserts that it targets a Kubernetes context.
- **PASS** In the CLI usage global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence gives the default for --context as the active `kubectx` / `current-context`, and the claim asserts that same default.
- **PASS** In the CLI usage global flags, the `--server` flag sets the control plane address and thereby bypasses auto-detection.
  - The evidence describes --server as the control plane address, bypassing auto-detection, and the claim asserts both of those effects.
- **PASS** In the CLI usage global flags, the `--server` flag defaults to a value derived from the kube context, or to `$AX_SERVER`.
  - The evidence gives the default for --server as derived from the kube context or `$AX_SERVER`, and the claim asserts that same default.
- **PASS** In the CLI usage global flags, the `--trace` flag traces the command and prints the command's trace ID to stderr.
  - The evidence says --trace traces the command and prints its trace ID to stderr, and the claim asserts the same.
- **PASS** In the CLI usage global flags, with `--trace` the RPCs send a sampled W3C `traceparent`.
  - The evidence says that with --trace its RPCs send a sampled W3C `traceparent`, and the claim asserts the same.
- **FAIL** In the CLI usage global flags, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unsupported, unfaithful, not standalone
  - The evidence ties OTLP export to the --trace flag, while the claim omits that condition and asserts export whenever the endpoint is set.
- **PASS** In the CLI usage global flags, without `--trace` the CLI sends no trace context and ax-server samples on its own.
  - The evidence says that without --trace the CLI sends no trace context and ax-server samples on its own, and the claim asserts the same.
- **PASS** In the CLI usage global flags, the `--trace` flag is off by default.
  - The evidence gives the default for --trace as off, and the claim asserts that same default.

**Missed**
- With --trace, the CLI's spans are exported over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence directly states that Agent Substrate is the compute runtime layer AX relies on, which is exactly what the claim asserts.
- **FAIL** Agent Substrate schedules actors onto workers and isolates them. — wrong kind (should be Behaviour)
  - The quoted sentence explicitly says Agent Substrate schedules actors onto workers and isolates them, so the claim is supported and asserts only a part of that sentence.
- **FAIL** Agent Substrate suspends, resumes and snapshots actors. — wrong kind (should be Behaviour)
  - The quoted sentence explicitly says Agent Substrate suspends, resumes and snapshots actors, matching the claim.
- **FAIL** Agent Substrate also handles actors' networking, egress policies and credential injection. — wrong kind (should be Behaviour)
  - The quoted sentence says it handles their networking, egress policies and credential injection, and the antecedent of “their” in the section is actors.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence directly characterises Agent Substrate as a low-opinion system in terms of agentic abstractions.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence directly states that, besides task execution, AX and Agent Substrate are orthogonal to each other.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence directly states AX’s aim to grow into an agentic platform covering the listed areas.
- **PASS** AX is being built at Google as Google's portable agentic platform.
  - The evidence says Google is building it as its portable agentic platform, which supports the claim that AX is being built at Google as Google’s portable agentic platform.
- **FAIL** AX is meant to run the same way inside Google, on customer clusters, and on-prem. — unfaithful
  - The evidence supports same-way operation inside Google, on customer clusters, and on-prem, but it describes the platform as one that runs that way rather than explicitly stating that AX is meant to do so.

