# Judgement — 2-fable

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.
  - The evidence states the writing date and that the fact-extraction dogfood run hit the issue twice in one morning, exactly as the claim says.
- **FAIL** The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities. — wrong kind (should be Status)
  - The user quote is a request to analyze any other room for improvement on task queues getting blocked by slow activities, which the claim summarizes.
- **FAIL** The user calls task queues getting blocked by slow activities a common recurrence. — wrong kind (should be Status)
  - The quote says the issue is a common recurrence, and the claim attributes that label to the user without adding anything.
- **FAIL** The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is. — not standalone, wrong kind (should be Status)
  - The quote directly states the user's wish for the addressed person to be proactive like the user, though the claim's 'the person' is not fully named.
- **PASS** The user says that not everything needs to be a single worker.
  - The quote contains the user's exact statement that not everything needs to be a single worker.
- **PASS** The document is an analysis from the code and one live run.
  - The status line says the document is an analysis from the code and one live run.
- **PASS** In this document, extraction and projection are fixed.
  - The status line says extraction and projection are fixed, and the claim limits that to this document.
- **FAIL** In this document, the rest are proposals. — not standalone
  - The status line says the rest are proposals, but the claim's 'the rest' does not identify its referent in isolation.

**Missed**
- Task queues are the context where slow work blocks fast work.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **FAIL** Under the rule for what to change in task queues, a bounded resource sets its worker's concurrency. — wrong kind (should be Rule)
  - The evidence gives the rule that a bounded resource sets its worker's concurrency, and the claim restates only that assertion.
- **PASS** Under the rule for what to change in task queues, fast work never shares a queue with slow work.
  - The evidence explicitly says fast work never shares a queue with slow work, and the claim restates that exact prohibition.
- **PASS** Under the rule for what to change in task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence states that model-calling activities run on queues with MaxConcurrentActivities equal to model slots, and the claim omits only the parenthetical values.
- **PASS** Under the rule for what to change in task queues, the runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence gives the runtime table's known slot values, and the claim restates those values as the models' slots without adding anything.
- **PASS** Under the rule for what to change in task queues, writes, notifications, deliveries and sweeps must get queues of their own.
  - The evidence, in the section's rule, says these work types get their own queues, and the claim asserts the same as a required queue-ownership rule.
- **PASS** The queues for writes, notifications, deliveries and sweeps are uncapped or capped by their store.
  - The evidence says the queues for those work types are uncapped or capped by their store, and the claim restates that design detail.
- **PASS** Under the rule for what to change in task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
  - The evidence says waiting work waits by signal and never by holding a slot, and the claim restates that with examples made explicit.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** Tristan proposes spinning up multiple workers with arguments for role etc.
  - The quote records Tristan suggesting that option, and the claim asserts only that suggestion without adding a chosen outcome.
- **PASS** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
  - The quote says the proposal creates poor infrastructure visibility and gives the “looks like one app externally” explanation, matching the claim.
- **PASS** Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.
  - The quote states the built-and-live date, the three role names, and the “Workers, not one worker” context is supplied by the section header.
- **PASS** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.
  - The quote pairs the three role names with the corresponding worker names, allowing the stated serving mapping.
- **PASS** After the restart, every queue showed exactly one poller.
  - The quote directly states that after the restart every queue showed exactly one poller.
- **FAIL** The built roles are coarser than the five roles below because model-chat's activities need the model role's registrations in the same process. — not standalone
  - The quote says the built arrangement is coarser than the five below and gives the model-chat same-process registration requirement as a reason, but “the built roles” is not a full subject.
- **PASS** Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
  - The quote directly states that extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
- **PASS** Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.
  - The quote states that the AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
- **PASS** Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.
  - The quote ties each AppHost-started Swarm Worker to a role naming its queues and names the configuration as Continuum__Worker__Roles.
- **PASS** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The quote says each started worker/role is its own resource and lists the five resource names.
- **PASS** With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.
  - The quote says the dashboard, health tree, and traces show each workload apart, its restarts, and its load under the described arrangement.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The quote contrasts the described view with today, where the observability surfaces read as one app.
- **PASS** The one binary, many roles approach costs no new project.
  - The quote directly states that the arrangement costs no new project.
- **PASS** A role moves to another machine by starting that role on that machine.
  - The quote states that a role moves to another machine by starting it there, which the claim expands with the same referents.
- **PASS** The Swarm Worker runs every queue in one process.
  - The quote directly states that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The quote directly states that queues already give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The quote says processes give each workload its own failure, memory, and scaling.
- **PASS** Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop's GPU later.
  - The quote states that model workers are one per model host, naming the 5090 today and the laptop’s GPU later.
- **PASS** Each model worker runs only the model-calling queues.
  - The quote says model workers run only the model-calling queues, which is a permitted-only constraint.
- **PASS** Each model worker is capped at its model's slots.
  - The quote says each model worker is capped at its model’s slots.
- **PASS** Adding a GPU means adding a model worker.
  - The quote in the model-worker item says adding a GPU is adding a worker, and the context identifies the worker as a model worker.
- **PASS** Under the Workers, not one worker split, the store worker handles records, projections' writes, purges and sweeps.
  - The quote lists the store worker’s workloads as records, projections’ writes, purges, and sweeps.
- **PASS** The store worker is uncapped and is CPU and I/O bound.
  - The quote directly says the store worker is CPU and I/O bound and uncapped.
- **FAIL** The Events Worker, which already exists, handles signals and deliveries and contains no model code. — not atomic
  - The quote supports existence, handled work, and absence of model code, but those answer separate questions about status, behaviour, and design.
- **PASS** The sessions queue carries Claude Code turns, which run for minutes and spawn processes.
  - The quote describes Sessions as Claude Code turns that run for minutes and spawn processes, and the section’s queue context makes “sessions queue” a reasonable subject.
- **PASS** Each model worker polls only the queues its model serves.
  - The quote states that each model worker polls only the queues its model serves; the claim says only that part and omits the reason.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The quote directly states the polling constraint and the reason that the runtime is never offered more than its slots.

**Missed**
- The proposed worker split is organized by the resources it serves.
- The “one binary, many roles” design is the chosen worker arrangement being described.

---

## _ref/ax/README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The quoted warning states exactly that AX and several of its features are in heavy development.
- **FAIL** The AX developers are actively refining AX's core concepts, protocols, and specifications. — wrong kind (should be Status)
  - The quoted warning says the AX team is actively refining core concepts, protocols, and specifications, which is a current development status.
- **PASS** Prior to a stable release, AX will likely introduce major breaking changes.
  - The quote explicitly says major breaking changes are likely before a stable release.
- **FAIL** In AX, the declaration covers declaring an agentic task with workspaces and model specifications. — unsupported, unfaithful
  - The evidence only instructs the reader to declare a task and does not say that a “declaration” covers that act.
- **PASS** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.
  - The quote says AX sandboxes the task, wires its workspace, and helps running it at scale, which the claim restates with the pronoun resolved.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The quote defines AX with the same efficiency, declarative nature, and workload-scale purpose.
- **PASS** AX is an orchestrator for running millions of autonomous agent workloads in a cluster.
  - The quote supports the purpose, and the claim omits “highly efficient” and “declarative” without asserting more.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The quote states that AX runs on top of Agent Substrate for sandboxed execution.
- **PASS** AX is built to run millions of tasks per cluster.
  - The quote states that AX is built to run millions of tasks per cluster.
- **FAIL** To someone who has used Kubernetes, the ax command-line tool will feel similar. — unfaithful
  - The quote says `ax` will feel similar to Kubernetes users, but it does not explicitly identify it as a command-line tool, so the claim adds a characterization.
- **FAIL** After declaring a task, one creates it, resumes it, and looks over the agent's shoulder. — wrong kind (should be Behaviour)
  - The quote gives a post-declaration workflow of create, resume, and inspect, which is a behavioural workflow statement rather than a mandatory rule.

**Missed**
- A Gateway can define egress by allowed https hostnames.
- A Workspace profile image is used by tasks that bind that workspace and omit spec.profile.
- A Workspace setup can reach only the hosts allowed by the Gateway referenced in setup.gateway.
- A Workspace setup can include git repositories with refs and files with content.
- A Task specifies a goal text and a workspace name.
- Setting Task debug to true enables `ax ssh`.
- The README shows `ax create -f task.yaml`, `ax resume task test`, `ax describe task test`, and `ax ssh test -- ls -al /workspace`.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation's guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The quoted row directly states the Quickstart guide is for running the agent locally, keeping its Gemini API key outside the sandbox, and checking sandbox visibility.
- **PASS** In the AX documentation's guide table, the Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
  - The quoted row directly states the Local Installer guide walks through those exact ax commands and the promotion path from local Kind to remote GKE.
- **PASS** In the AX documentation's guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The quoted row directly states the AX Studio guide is for setting up AX on a computer and interacting with tasks from a local web app.
- **PASS** In the AX documentation's guide table, the Concepts guide teaches what a `Task`, a `Workspace`, and a `Model` each do, and how a task moves through phases and conditions.
  - The quoted row directly states the Concepts guide teaches the roles of Task, Workspace, and Model and the task phases and conditions.
- **PASS** In the AX documentation's guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.
  - The quoted row says the Manifests guide is for writing YAML with an annotated example of every kind, matching the claimed purpose and example content.
- **PASS** In the AX documentation's guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader's command can rely on: metadata server, guest services, and environment.
  - The quoted row directly states the Sandbox guide shows what the runner does on boot and what the reader's command can rely on, listing those three areas.
- **PASS** In the AX documentation's guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.
  - The quoted row directly states the Runners guide is for understanding the control-plane/task-container contract and building a replacement runner image.
- **PASS** In the AX documentation's guide table, the Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The quoted row directly states the Sessions guide is for associating multi-turn tasks with one sessionId and bringing one's own session storage.
- **PASS** In the AX documentation's guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.
  - The quoted row directly states the Networking guide is for reaching a running task through the atenet router from the listed sources.
- **PASS** In the AX documentation's guide table, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and for configuring where they go.
  - The quoted row directly states the Observability guide is for collecting ax-server's logs, metrics, traces, and events and configuring where they go.
- **PASS** In the AX documentation's guide table, the Architecture guide is for understanding how the control plane fits together.
  - The quoted row supports the claim because it says the Architecture guide is for understanding how the control plane fits together, and the claim safely omits the additional API-reference mention.
- **PASS** In the AX documentation's guide table, the Architecture entry also leads to the API reference.
  - The quoted row includes a linked API reference after the Architecture purpose, so the entry's lead to the API reference is supported.
- **PASS** In the AX documentation's guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The quoted row directly states the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
- **PASS** In the AX documentation's guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The quoted row directly states the Roadmap guide lets a reader see planned milestones across the listed areas.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the AX CLI's global flags, `--atespace` (short form `-a`) sets the Atespace scope for the command.
  - The table states that `-a`/`--atespace` is the Atespace scope for the command, so the claim accurately describes the flag's behavior.
- **PASS** In the AX CLI's global flags, the atespace scope flag is written as `-a` in its short form and `--atespace` in its long form.
  - The table lists `-a` and `--atespace` as the flag forms, which settles the claim's identification of the short and long forms.
- **PASS** In the AX CLI's global flags, the `--atespace` flag has a default value of `default`.
  - The table's Default column gives `default` for `--atespace`, matching the claim.
- **PASS** In the AX CLI's global flags, `--namespace` (short form `-n`) specifies the Kubernetes namespace where AX is installed.
  - The table states that `-n`/`--namespace` specifies the Kubernetes namespace where AX is installed, so the behavior claim is supported.
- **PASS** In the AX CLI's global flags, the `--namespace` flag defaults to `ax-system`, the Kubernetes namespace where AX is installed.
  - The table gives `ax-system` as the default for `--namespace` and describes that flag as targeting the Kubernetes namespace where AX is installed, so the combined claim is supported.
- **PASS** In the AX CLI's global flags, `--context` chooses the Kubernetes context to target.
  - The table states that `--context` targets the Kubernetes context, matching the claim.
- **PASS** In the AX CLI's global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The table's Default column gives the active `kubectx` / `current-context` for `--context`, matching the claim.
- **PASS** In the AX CLI's global flags, `--server` provides the control plane address and bypasses auto-detection.
  - The table states that `--server` provides the control plane address and bypasses auto-detection, matching the claim.
- **PASS** In the AX CLI's global flags, the `--server` flag defaults to a control plane address derived from the kube context, or from `$AX_SERVER`.
  - The table's Default column says the `--server` default is derived from the kube context or `$AX_SERVER`, matching the claim.
- **PASS** In the AX CLI's global flags, `--trace` traces the command and prints its trace ID to stderr.
  - The table states that `--trace` traces the command and prints its trace ID to stderr, matching the claim.
- **PASS** With the AX CLI's `--trace` flag, the command's RPCs send a sampled W3C `traceparent`.
  - The table states that with `--trace`, the command's RPCs send a sampled W3C `traceparent`, matching the claim.
- **FAIL** The AX CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unsupported, unfaithful
  - The evidence describes CLI span export inside the `--trace` flag description, so the claim omits the `--trace` context and overstates the condition.
- **PASS** Without the `--trace` flag, the AX CLI sends no trace context.
  - The table states that without `--trace`, the CLI sends no trace context, matching the claim.
- **PASS** Without the `--trace` flag, ax-server samples on its own.
  - The table states that without `--trace`, ax-server samples on its own, matching the claim.
- **PASS** In the AX CLI's global flags, the `--trace` flag has a default value of off.
  - The table's Default column gives `off` for `--trace`, matching the claim.

**Missed**
- With the AX CLI's `--trace` flag, CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.

