# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **FAIL** docs/performance/TASK_QUEUES.md was written on 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. — not standalone
  - The evidence supports the 2026-09-27 date and the twice-in-one-morning hit, but the claim's unresolved pronoun 'it' prevents it from standing alone.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The quoted user request supports the claim that the user asked for analysis of other improvement opportunities for task queues blocked by slow activities, with no added detail.
- **PASS** The user says task queues getting blocked by slow activities is a common recurrence and wishes the assistant were proactive about the recurrence as the user is.
  - The quoted sentence supports the claim as a single characterization of the user's concern about recurrence and proactivity, with no added detail.
- **PASS** The user says that not everything needs to be a single worker.
  - The second quoted sentence supports the claim that the user said not everything needs to be a single worker, with no added detail.
- **PASS** The status of docs/performance/TASK_QUEUES.md is an analysis from the code and one live run.
  - The Status line supports the claim that the document is an analysis from code and one live run, and the claim asserts only that basis.

**Missed**
- Extraction and projection are fixed.
- The rest of the analysis consists of proposals rather than fixes.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the three ways a queue blocks, the first is that the runtime is oversubscribed.
  - The heading lists runtime oversubscription as the first numbered blocking mode, and the claim states exactly that enumeration.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence states the worker runs up to 100 activities at once and identifies that as the SDK default, matching the claim.
- **PASS** A model has a few slots.
  - The evidence contrasts the worker capacity with a model having a few slots, and the claim repeats only that capacity statement.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio.
  - In the oversubscription paragraph the evidence says the excess queues inside LM Studio, supporting the claim's queuing behavior.
- **PASS** While the excess activities queue inside LM Studio, each activity's StartToClose is already running.
  - The evidence explicitly says each activity's StartToClose is already running while the excess queues inside LM Studio.
- **PASS** A burst times out while the excess activities queue inside LM Studio, and the burst retries into the same queue.
  - The evidence states a burst times out and retries into the same queue, and the claim preserves both linked consequences without adding detail.
- **PASS** When the runtime is oversubscribed, waiting belongs at Temporal.
  - The evidence prescribes that waiting belongs at Temporal in the oversubscription discussion, supporting the claim as a rule.
- **PASS** At Temporal, where waiting belongs, no StartToClose runs.
  - The evidence states waiting belongs at Temporal where no StartToClose runs, matching both parts of the claim.
- **PASS** In the three ways a queue blocks, the second is the FIFO backlog.
  - The heading lists FIFO backlog as the second numbered blocking mode, and the claim states exactly that enumeration.
- **PASS** A task queue serves in order.
  - The evidence states a task queue serves in order, which is the ordering mechanism asserted by the claim.
- **PASS** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence directly states that in-order service makes a later fast task wait for all preceding slow ones, matching the claim.
- **PASS** Today a FIFO backlog of 760 fact records queued behind 760 extractions was found, and no fact landed for 13 minutes.
  - The evidence reports the 760 fact records behind 760 extractions and 13 minutes with no fact landed as found today, matching the claim.
- **PASS** In the three ways a queue blocks, the third is slot starvation.
  - The heading lists slot starvation as the third numbered blocking mode, and the claim states exactly that enumeration.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence states a slow activity holds one of the worker's slots for its whole run, exactly as claimed.
- **PASS** With enough slow activities holding slots, the fast activities on the same queue can't get one.
  - The evidence states that with enough such activities the fast activities on the same queue cannot get a slot, matching the claim.
- **PASS** Queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
  - The evidence identifies schedule-to-start latency per queue and the queue's backlog as where blocking is found first, matching the claim.
- **PASS** Nothing in Continuum reports either schedule-to-start latency per queue or the queue's backlog yet.
  - The evidence states nothing in Continuum reports either of the two preceding metrics yet, and the claim expands 'either' to those metrics.
- **FAIL** The dogfood run was watched by hand through Temporal's HTTP API. — wrong kind (should be Status)
  - The evidence states the dogfood run was watched by hand through Temporal's HTTP API, which is a reported monitoring fact rather than a system design claim.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because externally it all looks like one app.
  - The quoted Tristan remark directly states that multiple workers with role arguments make for poor visibility because externally it all looks like one app.
- **PASS** On 2026-09-27 the Workers, not one worker change was built and proven live with three roles: `model`, `ingest` and `sessions`, run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence states it was built on 2026-09-27, proven live, with the three named roles and worker names.
- **PASS** The `model`, `ingest` and `sessions` roles run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence directly pairs the model, ingest and sessions roles with continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
- **PASS** After the restart of the Workers, not one worker change, every queue showed exactly one poller.
  - The evidence directly states that after the restart every queue showed exactly one poller.
- **PASS** Under the Workers, not one worker change, the three `model`, `ingest` and `sessions` roles are coarser than the five workers described below.
  - The evidence introduces the built arrangement as coarser than the five workers described below.
- **PASS** `model-chat`'s activities need the model role's registrations in the same process, so the roles are coarser than the five workers below.
  - The evidence gives both the same-process registration need and its connection to the coarser-than-five grouping.
- **PASS** Extraction, with its records and embedding, shares the `ingest` role.
  - The evidence directly states extraction with its records and embedding shares the ingest role.
- **FAIL** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it. — wrong kind (should be Design)
  - The evidence states the ingest sharing holds until a second model host makes the split worth it, describing a conditional arrangement rather than a must-rule.
- **PASS** The AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The evidence directly states the AppHost starts the Swarm Worker several times, each with a role naming its queues and each its own resource.
- **PASS** The Swarm Worker's role naming the queues it serves is set by `Continuum__Worker__Roles`.
  - The evidence identifies Continuum__Worker__Roles alongside the role naming the queues it serves.
- **PASS** The several Swarm Worker runs of the AppHost are the resources `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store` and `continuum-worker-sessions`.
  - The evidence directly lists the five resource names for the several Swarm Worker runs.
- **PASS** The dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence directly states the dashboard, health tree and traces show each workload apart with its restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read as one app.
  - The evidence directly states that today the dashboard, health tree and traces all read as one app.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence directly states the approach costs no new project.
- **PASS** A role moves to another machine by starting it there.
  - The evidence directly states a role moves to another machine by starting it there.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence directly states the Swarm Worker runs every queue in one process.
- **PASS** In the task queue design, queues already give each workload its own slots.
  - The evidence directly states queues already give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence directly states processes give each workload its own failure, memory and scaling.
- **PASS** Under the Workers, not one worker change, there are model workers, one per model host, running only the model-calling queues.
  - The evidence directly states model workers are one per model host and run only the model-calling queues.
- **PASS** Today the 5090 is the model host running a model worker.
  - The evidence identifies the 5090 as the current model host in the one-model-worker-per-model-host arrangement.
- **PASS** The laptop's GPU is the model host expected to run a model worker later.
  - The evidence identifies the laptop's GPU as the later model host in the one-model-worker-per-model-host arrangement.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence directly states each model worker is capped at its model's slots.
- **PASS** Under the model workers, adding a GPU is adding a worker.
  - The evidence directly states adding a GPU is adding a worker.
- **PASS** The store worker handles records, projections' writes, purges and sweeps.
  - The evidence directly lists records, projections' writes, purges and sweeps for the store worker.
- **PASS** The store worker is CPU and I/O bound and uncapped.
  - The evidence directly describes the store worker as CPU and I/O bound and uncapped.
- **PASS** The Events Worker handles signals and deliveries, with no model code.
  - The evidence directly states the Events Worker handles signals and deliveries with no model code.
- **PASS** The Events Worker already exists.
  - The evidence directly marks the Events Worker as existing.
- **PASS** Sessions handles Claude Code turns, which run for minutes and spawn processes.
  - The evidence directly states Sessions handles Claude Code turns that run for minutes and spawn processes.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence directly states each model worker polls only the queues its model serves.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence directly gives both the only-queues polling rule and its slot guarantee wherever the work comes from.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Under the task queues guidance's 'To verify before relying on it' list, task queue priority means a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence parenthetically defines task queue priority as a priority key on an activity that lets a record or title jump ahead in one queue, and the claim restates only that definition.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The evidence states that task queue priority is in newer Temporal servers and SDKs, and the claim repeats that platform availability without adding anything.
- **PASS** Under the task queues guidance's 'To verify before relying on it' list, whether the dev server and `Temporalio` here support task queue priority is unchecked.
  - The evidence states whether the dev server and Temporalio here support it is unchecked, and the claim restates that local unchecked status for task queue priority.
- **PASS** Separate queues work today either way, whether the dev server and `Temporalio` here support task queue priority or not.
  - The evidence states separate queues work today either way regarding support, and the claim restates that today-qualified availability without strengthening it.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** In AX, agents are a new kind of workload.
  - The evidence states verbatim that agents are a new kind of workload, and the claim adds only the section context.
- **PASS** In AX, agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states agents are neither stateless microservices nor run-to-completion batch jobs, and the claim reproduces that exclusion with the subject named.
- **FAIL** In AX, agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence supports the list, but the claim bundles four distinct agent properties into one assertion instead of separate facts.
- **PASS** In AX, an agent can burn money in a loop if nobody is watching it.
  - The evidence includes the burn-money condition, and the claim isolates that one behaviour while keeping the 'if nobody is watching' qualifier.
- **FAIL** AX gives you three small primitives that handle agent workloads declaratively. — unsupported, unfaithful, wrong kind (should be Purpose)
  - The quoted sentence says three primitives, but the section table actually lists four primitives — Task, Workspace, Model and Gateway — so the number is contradicted by the section.
- **FAIL** In AX, you get `Task` to run untrusted agent code in an isolated sandbox with CPU/memory limits. — wrong kind (should be Purpose)
  - The table row pairs Task with running untrusted agent code in an isolated sandbox with CPU/memory limits, matching the claim.
- **FAIL** In AX, you get `Workspace` to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm. — wrong kind (should be Purpose)
  - The table row pairs Workspace with pre-wiring Git repos, MCP servers and skill packages so agents start warm, matching the claim.
- **FAIL** In AX, you get `Model` to configure which LLM the platform itself uses, with credentials taken from a Kubernetes secret. — wrong kind (should be Purpose)
  - The table row pairs Model with configuring the platform LLM using credentials from a Kubernetes secret, matching the claim.
- **FAIL** In AX, you get `Gateway` to decide which hosts an agent can reach. — wrong kind (should be Purpose)
  - The table row includes deciding which hosts an agent can reach for Gateway, and the claim asserts only that supported part.
- **PASS** In AX, `Gateway` injects credentials for an agent without the agent ever seeing them.
  - The table row includes Gateway injecting credentials without the agent ever seeing them, and the claim preserves that qualifier.
- **PASS** In AX, `ax suspend` and `ax resume` pause an idle agent and resume it later with its `/workspace` intact.
  - The table row pairs ax suspend / ax resume with pausing an idle agent and resuming it with /workspace intact, matching the claim as one suspend-resume operation.
- **PASS** In AX, `ax ssh` shells into a running agent so you can see what it is doing.
  - The table row pairs ax ssh with shelling into a running agent to see what it is doing, matching the claim.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
  - The evidence states everything is expressed as ax.io/v1alpha1 manifests, and the claim asserts only that representation aspect.
- **PASS** In AX, everything is created with a single command.
  - The evidence states everything is created with a single command, and the claim reproduces only that aspect.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for running an Antigravity coding agent on a local cluster.
  - The evidence lists running an Antigravity coding agent on a local cluster as a Quickstart purpose and the claim asserts only that purpose, so it is sound.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for keeping the coding agent's Gemini API key outside the sandbox.
  - The evidence lists keeping the Gemini API key outside the sandbox as a Quickstart purpose and the claim asserts only that purpose, so it is sound.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for checking what the sandbox can see.
  - The evidence lists checking what the sandbox can see as a Quickstart purpose and the claim asserts only that purpose, so it is sound.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read to walk through `ax local`, `ax ctx`, and `ax install`.
  - The evidence lists walking through `ax local`, `ax ctx`, and `ax install` as Local Installer purposes and the claim asserts only that walk-through, so it is sound.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read for promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists promoting tasks unchanged from local Kind to a remote GKE cluster as a Local Installer purpose and the claim asserts only that purpose, so it is sound.
- **PASS** The AX Studio guide in _ref/ax/README.md, hosted at https://github.com/agentexecutor/studio, is to be read to set up AX on your computer.
  - The evidence links AX Studio at the quoted URL and lists setting up AX on your computer as a purpose and the claim asserts only that, so it is sound.
- **PASS** The AX Studio guide in _ref/ax/README.md is to be read for starting, watching, and shelling into tasks from a local web app.
  - The evidence lists starting, watching, and shelling into tasks from a local web app as an AX Studio purpose and the claim asserts only that, so it is sound.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn what a `Task`, a `Workspace`, and a `Model` each do.
  - The evidence lists learning what a `Task`, `Workspace`, and `Model` each do as a Concepts purpose and the claim asserts only that, so it is sound.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn how a task moves through phases and conditions.
  - The evidence lists learning how a task moves through phases and conditions as a Concepts purpose and the claim asserts only that, so it is sound.
- **FAIL** The Manifests guide in _ref/ax/README.md is to be read for writing your own YAML, and it carries an annotated example of every kind. — not atomic
  - The evidence gives both the purpose of writing YAML and the additional content assertion about an annotated example of every kind and the claim bundles those two distinct assertions together, so it is non-atomic despite being supported and faithful.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what the runner does on boot.
  - The evidence lists seeing what the runner does on boot as a Sandbox purpose and the claim asserts only that purpose, so it is sound.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what your command can rely on: the metadata server, guest services, and environment.
  - The evidence lists the metadata server, guest services, and environment as what a command can rely on and the claim asserts only that, so it is sound.
- **PASS** The Runners guide in _ref/ax/README.md is to be read to understand the contract between the control plane and the task container.
  - The evidence lists understanding the contract between the control plane and the task container as a Runners purpose and the claim asserts only that, so it is sound.
- **PASS** The Runners guide in _ref/ax/README.md is to be read for building your own runner image to replace the default.
  - The evidence lists building your own runner image to replace the default as a Runners purpose and the claim asserts only that, so it is sound.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read to associate multi-turn tasks with one `sessionId`.
  - The evidence lists associating multi-turn tasks with one `sessionId` as a Sessions purpose and the claim asserts only that, so it is sound.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read for bringing your own session storage.
  - The evidence lists bringing your own session storage as a Sessions purpose and the claim asserts only that, so it is sound.
- **PASS** The Networking guide in _ref/ax/README.md is to be read for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence lists reaching a running task through the atenet router from the cluster, laptop, or gRPC client and the claim asserts only that single reaching purpose, so it is sound.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for collecting ax-server's logs, metrics, traces, and events.
  - The evidence lists collecting ax-server's logs, metrics, traces, and events as an Observability purpose and the claim asserts only that collection, so it is sound.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for configuring where ax-server's logs, metrics, traces, and events go.
  - The evidence lists configuring where the collected logs, metrics, traces, and events go and the claim asserts only that configuration purpose, so it is sound.
- **PASS** The Architecture guide in _ref/ax/README.md is to be read to understand how the control plane fits together.
  - The evidence lists understanding how the control plane fits together as an Architecture purpose and the claim asserts only that, so it is sound.
- **PASS** The Architecture guide in _ref/ax/README.md, at DESIGN.md, is paired with the API reference at DESIGN.md#api-reference.
  - The evidence presents the Architecture guide in DESIGN.md plus the API reference at DESIGN.md#api-reference and the claim asserts only that pairing, so it is sound as a Behaviour claim.
- **FAIL** The Development guide in _ref/ax/README.md is to be read for building and running AX from source, running the end-to-end tour, and testing changes. — not atomic
  - The evidence lists building and running AX from source, running the end-to-end tour, and testing changes as separate Development activities and the claim bundles all three into one assertion, so it is non-atomic despite being supported and faithful.
- **PASS** The Roadmap guide in _ref/ax/README.md is to be read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence lists seeing planned milestones across core specs, actor architecture, agentic environments, and governance as a Roadmap purpose and the claim asserts only that, so it is sound.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** In CLI usage, `ax` follows your active Kubernetes context.
  - The evidence states verbatim that `ax` follows your active Kubernetes context, and the claim asserts exactly that behaviour with no addition.
- **PASS** In CLI usage, after clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters causes `ax` to resolve and tunnel to that cluster's control plane in the background, and the claim restates that same behaviour without strengthening it.

**Missed**
- `ax` can target a specific context without switching the active context using `--context=<name>`, as in `ax --context=dev-cluster get tasks`.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag provides the Atespace scope for the command.
  - The evidence describes `-a`/`--atespace` as the Atespace scope for the command and the claim states exactly that, so it is sound.
- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag defaults to `default`.
  - The evidence lists `default` in the Default column for `-a`/`--atespace` and the claim asserts that same default, so it is sound.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag refers to the Kubernetes namespace where AX is installed.
  - The evidence describes `-n`/`--namespace` as the Kubernetes namespace where AX is installed and the claim states exactly that, so it is sound.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag defaults to `ax-system`.
  - The evidence lists `ax-system` as the Default for `-n`/`--namespace` and the claim asserts that same default, so it is sound.
- **PASS** In the CLI usage global flags, the `--context` flag targets a Kubernetes context.
  - The evidence describes `--context` as the Kubernetes context to target and the claim states that targeting behaviour, so it is sound.
- **PASS** In the CLI usage global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence lists active `kubectx` / `current-context` as the Default for `--context` and the claim asserts that same default, so it is sound.
- **PASS** In the CLI usage global flags, the `--server` flag sets the control plane address and thereby bypasses auto-detection.
  - The evidence describes `--server` as the control plane address bypassing auto-detection and the claim states that same behaviour, so it is sound.
- **PASS** In the CLI usage global flags, the `--server` flag defaults to a value derived from the kube context, or to `$AX_SERVER`.
  - The evidence lists the Default for `--server` as derived from kube context or `$AX_SERVER` and the claim asserts that same default, so it is sound.
- **PASS** In the CLI usage global flags, the `--trace` flag traces the command and prints the command's trace ID to stderr.
  - The evidence states `--trace` traces the command and prints its trace ID to stderr and the claim asserts exactly those actions, so it is sound.
- **PASS** In the CLI usage global flags, with `--trace` the RPCs send a sampled W3C `traceparent`.
  - The evidence states that with `--trace` its RPCs send a sampled W3C `traceparent` and the claim asserts that same behaviour, so it is sound.
- **FAIL** In the CLI usage global flags, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unfaithful, not standalone
  - The evidence places OTLP span export under the `--trace` description conditional on `OTEL_EXPORTER_OTLP_ENDPOINT` being set, but the claim omits the with-`--trace` qualifier and generalises the export, so it is not faithful or standalone.
- **PASS** In the CLI usage global flags, without `--trace` the CLI sends no trace context and ax-server samples on its own.
  - The evidence states that without `--trace` the CLI sends no trace context and ax-server samples on its own and the claim asserts both parts, so it is sound.
- **PASS** In the CLI usage global flags, the `--trace` flag is off by default.
  - The evidence lists `off` as the Default for `--trace` and the claim asserts that it is off by default, so it is sound.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence states Agent Substrate is the compute runtime layer AX relies on, and the claim restates that dependency without addition.
- **FAIL** Agent Substrate schedules actors onto workers and isolates them. — wrong kind (should be Behaviour)
  - The evidence includes scheduling actors onto workers and isolating them, and the claim preserves those actions as a single actor-management behaviour.
- **FAIL** Agent Substrate suspends, resumes and snapshots actors. — wrong kind (should be Behaviour)
  - The evidence includes suspending, resuming and snapshotting actors, and the claim asserts exactly that lifecycle behaviour.
- **FAIL** Agent Substrate also handles actors' networking, egress policies and credential injection. — wrong kind (should be Behaviour)
  - The evidence states Agent Substrate handles networking, egress policies and credential injection for actors, and the claim preserves those three responsibilities.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence directly calls Agent Substrate a low-opinion system in terms of agentic abstractions, and the claim repeats that characterisation.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence states AX and Agent Substrate are orthogonal besides task execution, and the claim preserves that relationship and its qualifier.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence states AX is aiming to grow into an agentic platform covering the listed areas, and the claim preserves the aim and the full list.
- **FAIL** AX is being built at Google as Google's portable agentic platform. — wrong kind (should be Purpose)
  - The evidence states the builders at Google are building AX as their portable agentic platform, and the claim preserves the builder, location and portable-platform role.
- **FAIL** AX is meant to run the same way inside Google, on customer clusters, and on-prem. — wrong kind (should be Design)
  - The evidence describes the platform as running the same way inside Google, on customer clusters and on-prem, and the claim preserves those three places and the same-way property.

