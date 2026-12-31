# Judgement — 2-fable

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **FAIL** docs/performance/TASK_QUEUES.md was written on 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. — not standalone
  - The evidence gives the 2026-09-27 date and the twice-in-one-morning trigger matching the claim, but the claim leaves the pronoun 'it' unspecified when read alone.
- **PASS** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
  - The evidence quotes the user asking for analysis of other improvement areas for task queues blocked by slow activities, exactly as the claim states.
- **FAIL** The user says task queues getting blocked by slow activities is a common recurrence and wishes the assistant were proactive about the recurrence as the user is. — not atomic
  - The evidence supports both the common-recurrence statement and the wish for proactive action, but the claim combines two distinct assertions into one.
- **PASS** The user says that not everything needs to be a single worker.
  - The evidence includes the quoted statement that not everything needs to be a single worker, which the claim faithfully reports as the user's statement.
- **PASS** The status of docs/performance/TASK_QUEUES.md is an analysis from the code and one live run.
  - The evidence labels the status as an analysis from the code and one live run, exactly as the claim states.

**Missed**
- Extraction and projection are fixed, while the rest of the document is proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

- **PASS** In the three ways a queue blocks, the first is that the runtime is oversubscribed.
  - The heading 'The three ways a queue blocks' and numbered first item support calling runtime oversubscription the first way, with no added detail.
- **PASS** A worker runs up to 100 activities at once, which is the SDK's default.
  - The evidence directly states a worker runs up to 100 activities at once as the SDK's default.
- **PASS** A model has a few slots.
  - The evidence directly states that a model has a few slots.
- **PASS** When the runtime is oversubscribed, the excess activities queue inside LM Studio.
  - In the oversubscribed paragraph the evidence directly states that the excess queues inside LM Studio.
- **PASS** While the excess activities queue inside LM Studio, each activity's StartToClose is already running.
  - The evidence directly states that, where the excess queues in LM Studio, each activity's StartToClose is already running.
- **PASS** A burst times out while the excess activities queue inside LM Studio, and the burst retries into the same queue.
  - The evidence directly states that a burst times out and retries into the same queue after the excess queues in LM Studio.
- **PASS** When the runtime is oversubscribed, waiting belongs at Temporal.
  - The oversubscribed paragraph's evidence directly prescribes that waiting belongs at Temporal.
- **PASS** At Temporal, where waiting belongs, no StartToClose runs.
  - The evidence directly states that at Temporal no StartToClose runs.
- **PASS** In the three ways a queue blocks, the second is the FIFO backlog.
  - The heading and numbered second item support calling FIFO backlog the second way, with no added detail.
- **PASS** A task queue serves in order.
  - The evidence directly states that a task queue serves in order.
- **PASS** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
  - The evidence directly gives the in-order serving as the reason a later fast task waits for all the slow ones.
- **PASS** Today a FIFO backlog of 760 fact records queued behind 760 extractions was found, and no fact landed for 13 minutes.
  - The 'Found today' evidence directly gives 760 fact records behind 760 extractions and no fact landed for 13 minutes.
- **PASS** In the three ways a queue blocks, the third is slot starvation.
  - The heading and numbered third item support calling slot starvation the third way, with no added detail.
- **PASS** A slow activity holds one of the worker's slots for its whole run.
  - The evidence directly states that a slow activity holds one worker slot for its whole run.
- **PASS** With enough slow activities holding slots, the fast activities on the same queue can't get one.
  - The preceding sentence and evidence support resolving 'enough of them' to enough slow activities holding slots leaving fast activities without one on the same queue.
- **PASS** Queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
  - The 'Where it's found first' evidence directly lists schedule-to-start latency per queue and the queue's backlog.
- **PASS** Nothing in Continuum reports either schedule-to-start latency per queue or the queue's backlog yet.
  - Expanding 'either' from the preceding sentence, the evidence directly states nothing in Continuum reports those two measures yet.
- **PASS** The dogfood run was watched by hand through Temporal's HTTP API.
  - The evidence directly states the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because externally it all looks like one app. — wrong kind (should be Behaviour)
  - The evidence quote states that spinning up multiple workers with role arguments makes for poor visibility because it all looks like one app externally, which the claim reproduces.
- **PASS** On 2026-09-27 the Workers, not one worker change was built and proven live with three roles: `model`, `ingest` and `sessions`, run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence gives the 2026-09-27 build, proven-live status, three roles, and their worker names, and the claim repeats that configuration.
- **PASS** The `model`, `ingest` and `sessions` roles run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
  - The evidence maps the three roles to continuum-swarm-worker, continuum-ingest-worker, and continuum-sessions-worker, exactly as claimed.
- **PASS** After the restart of the Workers, not one worker change, every queue showed exactly one poller.
  - The evidence says that after the restart every queue showed exactly one poller, matching the claim.
- **PASS** Under the Workers, not one worker change, the three `model`, `ingest` and `sessions` roles are coarser than the five workers described below.
  - The evidence explicitly calls the three-role arrangement coarser than the five below, matching the claim.
- **PASS** `model-chat`'s activities need the model role's registrations in the same process, so the roles are coarser than the five workers below.
  - The evidence presents model-chat's need for the model role's registrations in the same process as the reason the roles are coarser, which the claim states.
- **PASS** Extraction, with its records and embedding, shares the `ingest` role.
  - The evidence says extraction with its records and embedding shares the ingest role, matching the claim.
- **FAIL** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it. — wrong kind (should be Intent)
  - The evidence gives the present sharing of the ingest role only until a second model host makes the split worth it, implying a future split that does not yet exist rather than a must-rule.
- **PASS** The AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
  - The evidence says the AppHost starts the Swarm Worker several times, each with a queue-naming role and each its own resource, matching the claim.
- **PASS** The Swarm Worker's role naming the queues it serves is set by `Continuum__Worker__Roles`.
  - The evidence attaches Continuum__Worker__Roles to the role naming the queues it serves, supporting the claim about the setting.
- **PASS** The several Swarm Worker runs of the AppHost are the resources `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store` and `continuum-worker-sessions`.
  - The evidence lists the five continuum-worker resources for the separate Swarm Worker runs, matching the claim.
- **PASS** The dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
  - The evidence says the dashboard, health tree, and traces then show each workload apart with its restarts and load, matching the claim.
- **PASS** Today the dashboard, the health tree and the traces read as one app.
  - The evidence contrasts the new separation with today, when they all read as one app, matching the claim and retaining the today qualifier.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence says it costs no new project for the one-binary, many-roles approach, matching the claim.
- **PASS** A role moves to another machine by starting it there.
  - The evidence says a role moves to another machine by starting it there, matching the claim.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states directly that the Swarm Worker runs every queue in one process.
- **PASS** In the task queue design, queues already give each workload its own slots.
  - The evidence says queues already give each workload its own slots, matching the claim.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence contrasts queues with processes, saying processes give each workload its own failure, memory, and scaling, matching the claim.
- **PASS** Under the Workers, not one worker change, there are model workers, one per model host, running only the model-calling queues.
  - The evidence defines model workers as one per model host running only the model-calling queues, matching the claim.
- **PASS** Today the 5090 is the model host running a model worker.
  - The evidence says model workers are one per model host and identifies the 5090 as today's host, supporting the claim with the today qualifier retained.
- **PASS** The laptop's GPU is the model host expected to run a model worker later.
  - The evidence identifies the laptop's GPU as the later model host, supporting the claim that it will run a model worker later.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence says each model worker is capped at its model's slots, matching the claim as a cap constraint.
- **PASS** Under the model workers, adding a GPU is adding a worker.
  - The evidence states directly that adding a GPU is adding a worker, matching the claim.
- **PASS** The store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists records, projections' writes, purges, and sweeps under the store worker, matching the claim.
- **PASS** The store worker is CPU and I/O bound and uncapped.
  - The evidence describes the store worker as CPU and I/O bound and uncapped, matching both properties in the claim.
- **PASS** The Events Worker handles signals and deliveries, with no model code.
  - The evidence says the Events Worker handles signals and deliveries with no model code, matching the claim.
- **PASS** The Events Worker already exists.
  - The evidence marks the Events Worker as existing, matching the claim.
- **PASS** Sessions handles Claude Code turns, which run for minutes and spawn processes.
  - The evidence says Sessions handles Claude Code turns, which run for minutes and spawn processes, matching the claim.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence says each model worker polls only the queues its model serves, and the claim asserts only that first part.
- **PASS** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence gives the polling-only rule together with the reason that the runtime is never offered more than it has slots for, which the claim combines as one rule with its reason.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Under the task queues guidance's 'To verify before relying on it' list, task queue priority means a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence defines task queue priority parenthetically as a priority key on an activity that lets a record or title jump ahead in one queue and the claim repeats that definition without addition, so it is sound as a Definition.
- **FAIL** Task queue priority is in newer Temporal servers and SDKs. — wrong kind (should be Status)
  - The evidence states task queue priority is in newer Temporal servers and SDKs and the claim repeats that availability statement faithfully, but availability in newer versions is a Status rather than a Design description.
- **PASS** Under the task queues guidance's 'To verify before relying on it' list, whether the dev server and `Temporalio` here support task queue priority is unchecked.
  - The evidence says whether the dev server and Temporalio here support it is unchecked and the claim names that referent as task queue priority while preserving the unchecked status, so it is sound.
- **PASS** Separate queues work today either way, whether the dev server and `Temporalio` here support task queue priority or not.
  - The evidence says separate queues work today either way after noting local support is unchecked and the claim spells out either way as support or not without adding beyond that reading, so it is sound.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** In AX, agents are a new kind of workload.
  - The evidence states directly that agents are a new kind of workload and the claim repeats that characterization without addition.
- **PASS** In AX, agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states directly that agents are neither stateless microservices nor run-to-completion batch jobs and the claim preserves that exclusion.
- **FAIL** In AX, agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence lists four distinct agent properties, and the claim bundles state accumulation, isolation need, external calls, and cost risk into one assertion instead of separating them.
- **PASS** In AX, an agent can burn money in a loop if nobody is watching it.
  - The evidence includes the ability to burn money in a loop if nobody is watching, and the claim extracts only that single property with its condition intact.
- **PASS** AX gives you three small primitives that handle agent workloads declaratively.
  - The evidence states that AX gives three small primitives handling the preceding agent traits declaratively, and the claim paraphrases that provision without adding a new fact.
- **PASS** In AX, you get `Task` to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table pairs Task with running untrusted agent code in an isolated sandbox with CPU and memory limits, and the claim states that same single provision.
- **PASS** In AX, you get `Workspace` to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table pairs Workspace with pre-wiring Git repos, MCP servers, and skill packages so agents start warm, and the claim reproduces that single provision.
- **PASS** In AX, you get `Model` to configure which LLM the platform itself uses, with credentials taken from a Kubernetes secret.
  - The table pairs Model with configuring the platform LLM using credentials from a Kubernetes secret, and the claim states that same configuration provision.
- **PASS** In AX, you get `Gateway` to decide which hosts an agent can reach.
  - The table pairs Gateway with deciding which hosts an agent can reach, and the claim extracts only that host-decision function.
- **PASS** In AX, `Gateway` injects credentials for an agent without the agent ever seeing them.
  - The table pairs Gateway with injecting credentials without the agent ever seeing them, and the claim states only that credential-injection function with its qualifier intact.
- **FAIL** In AX, `ax suspend` and `ax resume` pause an idle agent and resume it later with its `/workspace` intact. — not atomic
  - The evidence gives two distinct commands and actions, suspending an idle agent and later resuming it with its workspace intact, and the claim combines both actions into one assertion.
- **PASS** In AX, `ax ssh` shells into a running agent so you can see what it is doing.
  - The table pairs ax ssh with shelling into a running agent to see what it is doing, and the claim reproduces that single behaviour.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
  - The evidence states that everything is expressed as ax.io/v1alpha1 manifests, and the claim states only that expression format.
- **PASS** In AX, everything is created with a single command.
  - The evidence states that everything is created with a single command, and the claim states only that creation method.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for running an Antigravity coding agent on a local cluster.
  - The evidence states the Quickstart can be read to run an Antigravity coding agent on a local cluster, and the claim asserts exactly that single purpose.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for keeping the coding agent's Gemini API key outside the sandbox.
  - The evidence states the Quickstart covers keeping its Gemini API key outside the sandbox, and the claim restates that purpose with 'its' resolved to the coding agent.
- **PASS** The Quickstart guide in _ref/ax/README.md is to be read for checking what the sandbox can see.
  - The evidence states the Quickstart covers checking what the sandbox can see, and the claim asserts exactly that single purpose.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read to walk through `ax local`, `ax ctx`, and `ax install`.
  - The evidence lists walking through `ax local`, `ax ctx`, and `ax install` under one 'Walk through' purpose, and the claim asserts only that portion.
- **PASS** The Local Installer guide in _ref/ax/README.md is to be read for promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence states the Local Installer covers promoting tasks unchanged from local Kind to a remote GKE cluster, and the claim asserts exactly that purpose.
- **PASS** The AX Studio guide in _ref/ax/README.md, hosted at https://github.com/agentexecutor/studio, is to be read to set up AX on your computer.
  - The evidence gives AX Studio's URL and states it covers setting up AX on your computer, and the claim asserts exactly that purpose with its location.
- **PASS** The AX Studio guide in _ref/ax/README.md is to be read for starting, watching, and shelling into tasks from a local web app.
  - The evidence states AX Studio covers starting, watching, and shelling into tasks from a local web app, and the claim asserts exactly that single purpose.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn what a `Task`, a `Workspace`, and a `Model` each do.
  - The evidence states Concepts covers learning what a `Task`, `Workspace`, and `Model` each do, and the claim asserts exactly that learning purpose.
- **PASS** The Concepts guide in _ref/ax/README.md is to be read to learn how a task moves through phases and conditions.
  - The evidence states Concepts covers learning how a task moves through phases and conditions, and the claim asserts exactly that purpose.
- **FAIL** The Manifests guide in _ref/ax/README.md is to be read for writing your own YAML, and it carries an annotated example of every kind. — not atomic
  - The evidence gives both a writing purpose and an annotated-example feature, but the claim combines the purpose question with a separate content question, so it is not atomic despite being supported and faithful.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what the runner does on boot.
  - The evidence states the Sandbox guide covers seeing what the runner does on boot, and the claim asserts exactly that purpose.
- **PASS** The Sandbox guide in _ref/ax/README.md is to be read to see what your command can rely on: the metadata server, guest services, and environment.
  - The evidence states the Sandbox guide covers seeing what a command can rely on, namely the metadata server, guest services, and environment, and the claim asserts exactly that purpose.
- **PASS** The Runners guide in _ref/ax/README.md is to be read to understand the contract between the control plane and the task container.
  - The evidence states the Runners guide covers understanding the contract between the control plane and the task container, and the claim asserts exactly that purpose.
- **PASS** The Runners guide in _ref/ax/README.md is to be read for building your own runner image to replace the default.
  - The evidence states the Runners guide covers building your own runner image to replace the default, and the claim asserts exactly that purpose.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read to associate multi-turn tasks with one `sessionId`.
  - The evidence states the Sessions guide covers associating multi-turn tasks with one `sessionId`, and the claim asserts exactly that purpose.
- **PASS** The Sessions guide in _ref/ax/README.md is to be read for bringing your own session storage.
  - The evidence states the Sessions guide covers bringing your own session storage, and the claim asserts exactly that purpose.
- **PASS** The Networking guide in _ref/ax/README.md is to be read for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence states the Networking guide covers reaching a running task through the atenet router from the cluster, laptop, or gRPC client, and the claim asserts exactly that purpose.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for collecting ax-server's logs, metrics, traces, and events.
  - The evidence states the Observability guide covers collecting ax-server's logs, metrics, traces, and events, and the claim asserts exactly that purpose.
- **PASS** The Observability guide in _ref/ax/README.md is to be read for configuring where ax-server's logs, metrics, traces, and events go.
  - The evidence states the Observability guide covers configuring where those collected logs, metrics, traces, and events go, and the claim restates that purpose with the antecedent spelled out.
- **PASS** The Architecture guide in _ref/ax/README.md is to be read to understand how the control plane fits together.
  - The evidence states the Architecture guide covers understanding how the control plane fits together, and the claim asserts exactly that purpose.
- **PASS** The Architecture guide in _ref/ax/README.md, at DESIGN.md, is paired with the API reference at DESIGN.md#api-reference.
  - The evidence adds an API reference link alongside the Architecture description, and the claim asserts that pairing as a provided feature rather than as a reading purpose.
- **FAIL** The Development guide in _ref/ax/README.md is to be read for building and running AX from source, running the end-to-end tour, and testing changes. — not atomic
  - The evidence lists building and running from source, running the end-to-end tour, and testing changes as distinct activities, and the claim combines those three purposes into one assertion.
- **PASS** The Roadmap guide in _ref/ax/README.md is to be read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence states the Roadmap covers seeing planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim asserts exactly that purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** In CLI usage, `ax` follows your active Kubernetes context.
  - The evidence states that `ax` follows your active Kubernetes context, and the claim restates that behaviour without adding a condition, number, or stronger certainty.
- **PASS** In CLI usage, after clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters makes `ax` resolve and tunnel to that cluster's control plane in the background, and the claim restates that single behaviour without adding facts.

**Missed**
- `ax --context=<context> get tasks` can target a specific context without switching the active Kubernetes context.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag provides the Atespace scope for the command.
  - The evidence gives the -a / --atespace description as the Atespace scope for the command, and the claim asserts exactly that behaviour.
- **PASS** In the CLI usage global flags, the `-a` / `--atespace` flag defaults to `default`.
  - The evidence gives `default` in the Default column for -a / --atespace, and the claim asserts that same default.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag refers to the Kubernetes namespace where AX is installed.
  - The evidence gives the -n / --namespace description as the Kubernetes namespace where AX is installed, and the claim asserts exactly that.
- **PASS** In the CLI usage global flags, the `-n` / `--namespace` flag defaults to `ax-system`.
  - The evidence gives `ax-system` in the Default column for -n / --namespace, and the claim asserts that same default.
- **PASS** In the CLI usage global flags, the `--context` flag targets a Kubernetes context.
  - The evidence gives the --context description as a Kubernetes context to target, and the claim asserts that same targeting behaviour.
- **PASS** In the CLI usage global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence gives the active `kubectx` / `current-context` in the Default column for --context, and the claim asserts that same default.
- **PASS** In the CLI usage global flags, the `--server` flag sets the control plane address and thereby bypasses auto-detection.
  - The evidence describes --server as the control plane address bypassing auto-detection, and the claim asserts that same effect without adding a condition.
- **PASS** In the CLI usage global flags, the `--server` flag defaults to a value derived from the kube context, or to `$AX_SERVER`.
  - The evidence gives the --server default as derived from the kube context or `$AX_SERVER`, and the claim asserts that same alternative default.
- **PASS** In the CLI usage global flags, the `--trace` flag traces the command and prints the command's trace ID to stderr.
  - The evidence states that --trace traces the command and prints its trace ID to stderr, and the claim asserts both parts of that description.
- **PASS** In the CLI usage global flags, with `--trace` the RPCs send a sampled W3C `traceparent`.
  - The evidence states that with --trace the RPCs send a sampled W3C `traceparent`, and the claim preserves that qualifier and content.
- **FAIL** In the CLI usage global flags, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unfaithful, not standalone
  - The evidence places the OTLP span-export statement in the --trace description, but the claim omits the --trace condition and generalises it to whenever the environment variable is set.
- **PASS** In the CLI usage global flags, without `--trace` the CLI sends no trace context and ax-server samples on its own.
  - The evidence states that without --trace the CLI sends no trace context and ax-server samples on its own, and the claim preserves that contrast.
- **PASS** In the CLI usage global flags, the `--trace` flag is off by default.
  - The evidence gives `off` in the Default column for --trace, and the claim asserts that the flag is off by default.

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

- **PASS** AX relies on Agent Substrate as its compute runtime layer.
  - The evidence states Agent Substrate is the compute runtime layer AX relies on and the claim asserts the same dependency without addition, so it is sound.
- **FAIL** Agent Substrate schedules actors onto workers and isolates them. — wrong kind (should be Behaviour)
  - The evidence lists scheduling actors onto workers and isolating them and the claim asserts only those actions, so the content is sound although it describes behaviour rather than design.
- **FAIL** Agent Substrate suspends, resumes and snapshots actors. — wrong kind (should be Behaviour)
  - The evidence lists suspending, resuming and snapshotting actors and the claim asserts exactly those lifecycle actions, so the content is sound although it describes behaviour rather than design.
- **FAIL** Agent Substrate also handles actors' networking, egress policies and credential injection. — wrong kind (should be Behaviour)
  - The evidence says Agent Substrate also handles their networking, egress policies and credential injection and the claim asserts the same handling for actors, so the content is sound although it describes behaviour rather than design.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence states Agent Substrate is a low-opinion system in terms of agentic abstractions and the claim repeats that characterization without addition, so it is sound.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence states AX and Agent Substrate are orthogonal besides task execution and the claim asserts the same qualified relationship, so it is sound.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence states AX is aiming to grow into an agentic platform covering the listed areas and the claim asserts the same aim and coverage, so it is sound.
- **PASS** AX is being built at Google as Google's portable agentic platform.
  - The evidence says the authors are building AX at Google as their portable agentic platform and the claim asserts the same Google-built portable-platform identity, so it is sound.
- **PASS** AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the portable platform as running the same way inside Google, on customer clusters and on-prem and the claim asserts that same intended parity, so it is sound.

