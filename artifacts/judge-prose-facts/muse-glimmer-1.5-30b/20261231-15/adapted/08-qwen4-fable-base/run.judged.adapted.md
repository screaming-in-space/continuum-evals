# Judgement — 2-fable

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.
  - The evidence directly states the 2026-09-27 date and that the fact-extraction dogfood run hit it twice in one morning, matching the claim.
- **FAIL** The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities. — wrong kind (should be Intent)
  - The evidence shows the user requesting analysis of another room for blocked task queues, but a request for future analysis is intent rather than a mandatory rule.
- **FAIL** The user calls task queues getting blocked by slow activities a common recurrence. — wrong kind (should be Status)
  - The evidence supports the user's 'common recurrence' characterization of blocked task queues, but characterizing frequency is a status claim, not a definition of a term.
- **FAIL** The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is. — wrong kind (should be Intent)
  - The evidence supports the user's wish for proactive behavior like the user's own, but a wish about future behavior is intent rather than a mandatory rule.
- **PASS** The user says that not everything needs to be a single worker.
  - The evidence directly quotes the user saying not everything needs to be a single worker, a normative constraint on requiring a single worker.
- **PASS** The document is an analysis from the code and one live run.
  - The evidence directly states the document is an analysis from the code and one live run, matching the claim.
- **PASS** In this document, extraction and projection are fixed.
  - The evidence directly states extraction and projection are fixed, matching this first half of the sentence.
- **FAIL** In this document, the rest are proposals. — not standalone
  - The evidence directly states the rest are proposals, matching this second half of the sentence, though 'the rest' is elliptical without its preceding contrast.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** Under the rule for what to change in task queues, a bounded resource sets its worker's concurrency.
  - The evidence states the bounded-resource clause verbatim and the claim reproduces only that clause as a design principle, so it is sound.
- **PASS** Under the rule for what to change in task queues, fast work never shares a queue with slow work.
  - The evidence states the never-share clause verbatim and the claim reproduces only that prohibition, so it is sound.
- **PASS** Under the rule for what to change in task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence states every model-calling activity runs on a queue with MaxConcurrentActivities equal to that model's slots and the claim reproduces only that requirement, so it is sound.
- **PASS** Under the rule for what to change in task queues, the runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence gives the runtime table values chat-perf 4, extraction 1, plus one to keep the next request ready and the claim reproduces only those values, so it is sound.
- **PASS** Under the rule for what to change in task queues, writes, notifications, deliveries and sweeps must get queues of their own.
  - The evidence under the rule states writes, notifications, deliveries and sweeps get queues of their own and the claim states only that requirement, so it is sound.
- **PASS** The queues for writes, notifications, deliveries and sweeps are uncapped or capped by their store.
  - The evidence states those queues are uncapped or capped by their store and the claim reproduces only that cap design, so it is sound.
- **PASS** Under the rule for what to change in task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
  - The evidence states waiting things wait by signal and never by holding a slot, with a chat reply or a person as examples, and the claim reproduces only that rule, so it is sound.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **FAIL** Tristan proposes spinning up multiple workers with arguments for role etc. — wrong kind (should be Intent)
  - The evidence quotes Tristan saying 'Or spin up multiple workers with arguments for role etc.', so the proposal is supported, but the claim records a proposal rather than a choice already made.
- **PASS** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
  - The quoted 'This' refers to spinning up multiple workers and states the poor visibility and single-app appearance, supporting the claim's effect and its stated reason.
- **PASS** Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.
  - The evidence directly states 'Built 2026-09-27, proven live' with the three named roles, matching the claim.
- **PASS** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.
  - The evidence lists the roles and the three worker names in corresponding order, supporting the respectively mapping.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence directly states that after the restart every queue showed exactly one poller.
- **PASS** The built roles are coarser than the five roles below because model-chat's activities need the model role's registrations in the same process.
  - The evidence says the built roles are coarser than the five below and gives the model-chat registration requirement in the same process as the explanation.
- **PASS** Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
  - The evidence directly states extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
- **PASS** Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.
  - The evidence directly states the AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
- **PASS** Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.
  - The evidence places Continuum__Worker__Roles alongside each role naming the queues it serves, supporting the claim without adding a new mechanism.
- **PASS** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence directly lists each role as its own resource with the five named resources.
- **PASS** With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.
  - The evidence directly states the dashboard, health tree and traces then show each workload apart, its restarts and its load.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence directly states that today they all read as one app, matching the claim's today qualifier.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence directly states 'It costs no new project' for the one binary, many roles approach.
- **PASS** A role moves to another machine by starting that role on that machine.
  - The evidence directly states a role moves to another machine by starting it there, paraphrased faithfully in the claim.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence is the identical statement that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The evidence directly states queues already give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence directly states processes give each workload its own failure, memory and scaling.
- **PASS** Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop's GPU later.
  - The evidence directly states model workers are one per model host, with the 5090 today and the laptop's GPU later.
- **PASS** Each model worker runs only the model-calling queues.
  - The evidence directly states model workers run only the model-calling queues, matching the claim's restriction.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence directly states each model worker is capped at its model's slots.
- **PASS** Adding a GPU means adding a model worker.
  - In the model workers bullet the evidence states adding a GPU is adding a worker, so specifying a model worker is supported by context.
- **PASS** Under the Workers, not one worker split, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence directly lists records, projections' writes, purges and sweeps under the store worker.
- **FAIL** The store worker is uncapped and is CPU and I/O bound. — not atomic
  - The evidence directly gives the store worker's CPU and I/O bound, uncapped profile, and the claim bundles two distinct resource attributes into one assertion.
- **FAIL** The Events Worker, which already exists, handles signals and deliveries and contains no model code. — not atomic
  - The evidence marks the Events Worker as existing and gives its signals and deliveries role with no model code, but the claim bundles existence, handling, and composition into one assertion.
- **FAIL** The sessions queue carries Claude Code turns, which run for minutes and spawn processes. — unfaithful
  - The evidence directly gives Claude Code turns under Sessions running for minutes and spawning processes, though it does not explicitly call the subject a queue.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence directly states each model worker then polls only the queues its model serves.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence directly gives the polling restriction and its reason that the runtime is never offered more than it has slots for, wherever the work comes from.

---

## _ref/ax/README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence states verbatim that AX and several of its features are in heavy development, and the claim repeats that current status without addition.
- **PASS** The AX developers are actively refining AX's core concepts, protocols, and specifications.
  - The evidence says the authors are actively refining core concepts, protocols, and specifications, and the claim attributes that same activity to the AX developers without changing its scope.
- **PASS** Prior to a stable release, AX will likely introduce major breaking changes.
  - The evidence says major breaking changes will likely be introduced before a stable release, and the claim preserves both the likelihood and the timing.
- **FAIL** In AX, the declaration covers declaring an agentic task with workspaces and model specifications. — wrong kind (should be Purpose)
  - The evidence gives the imperative to declare an agentic task with workspaces and model specifications, and the claim restates that scope as the purpose of declaring in AX.
- **FAIL** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale. — not atomic
  - The evidence gives three AX actions in one sentence, sandboxing, wiring up a workspace, and helping at scale, and the claim combines them into answers to three different behaviour questions rather than one.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The evidence defines AX verbatim as a highly efficient declarative orchestrator for millions of autonomous agent workloads in a cluster, and the claim repeats it without addition.
- **PASS** AX is an orchestrator for running millions of autonomous agent workloads in a cluster.
  - The evidence states AX is an orchestrator to run millions of autonomous agent workloads in a cluster, and the claim drops only adjectives while preserving that purpose.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence states AX runs on top of Agent Substrate for sandboxed execution, and the claim repeats that dependency without addition.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states AX is built to run millions of tasks per cluster, and the claim repeats that build scope without addition.
- **FAIL** To someone who has used Kubernetes, the ax command-line tool will feel similar. — wrong kind (should be Behaviour)
  - The evidence says ax will feel similar to Kubernetes for users of Kubernetes, and the claim adds the contextually supported identification of ax as the command-line tool while preserving the analogy, but the analogy describes user-facing behaviour rather than a definition.
- **FAIL** After declaring a task, one creates it, resumes it, and looks over the agent's shoulder. — not atomic, not standalone, wrong kind (should be Behaviour)
  - The evidence introduces example steps to create, resume, and look over the agent's shoulder, but the claim uses pronouns one and it, combines three distinct steps, and states no must or may-only obligation.

**Missed**
- A task that binds a Workspace and omits spec.profile uses that Workspace's spec.profile.
- Workspace setup can reach only the hosts allowed by the Gateway specified in setup.gateway.
- Setting a Task's debug field to true enables ax ssh.
- The example uses apiVersion ax.io/v1alpha1 for Gateway, Workspace, and Task resources.
- A Gateway's egress can specify allowed HTTPS hostnames.
- A Workspace setup can include git repositories and files.
- A Task specifies a goal text and binds a Workspace by name.
- The example workflow uses the ax describe task test command.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation's guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence gives the Quickstart purpose as running an Antigravity agent on a local cluster, keeping its Gemini key outside the sandbox, and checking sandbox visibility, and the claim restates exactly that purpose.
- **PASS** In the AX documentation's guide table, the Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
  - The evidence gives the Local Installer purpose as walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster, and the claim restates that purpose.
- **PASS** In the AX documentation's guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence gives the AX Studio purpose as setting up AX and starting, watching, and shelling into tasks from a local web app, and the claim restates exactly that purpose.
- **PASS** In the AX documentation's guide table, the Concepts guide teaches what a `Task`, a `Workspace`, and a `Model` each do, and how a task moves through phases and conditions.
  - The evidence gives the Concepts purpose as learning what `Task`, `Workspace`, and `Model` do and how a task moves through phases and conditions, and the claim restates that purpose.
- **PASS** In the AX documentation's guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.
  - The evidence gives the Manifests purpose as writing YAML with an annotated example of every kind, and the claim restates both parts of that single purpose description.
- **PASS** In the AX documentation's guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader's command can rely on: metadata server, guest services, and environment.
  - The evidence gives the Sandbox purpose as seeing what the runner does on boot and what a command can rely on, namely the metadata server, guest services, and environment, and the claim restates that purpose.
- **PASS** In the AX documentation's guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.
  - The evidence gives the Runners purpose as understanding the control-plane/task-container contract and building a replacement runner image, and the claim restates exactly that purpose.
- **PASS** In the AX documentation's guide table, the Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence gives the Sessions purpose as associating multi-turn tasks with one `sessionId` and bringing your own session storage, and the claim restates that purpose.
- **PASS** In the AX documentation's guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.
  - The evidence gives the Networking purpose as reaching a running task through the atenet router from the cluster, a laptop, or a gRPC client, and the claim restates that purpose.
- **PASS** In the AX documentation's guide table, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and for configuring where they go.
  - The evidence gives the Observability purpose as collecting ax-server logs, metrics, traces, and events and configuring where they go, and the claim restates exactly that purpose.
- **PASS** In the AX documentation's guide table, the Architecture guide is for understanding how the control plane fits together.
  - The evidence gives the Architecture purpose as understanding how the control plane fits together plus an API reference, and the claim asserts only the supported control-plane part.
- **FAIL** In the AX documentation's guide table, the Architecture entry also leads to the API reference. — wrong kind (should be Behaviour)
  - The evidence shows the Architecture row includes a link to the API reference alongside its control-plane purpose, and the claim accurately asserts that the entry also leads to that reference, describing what the entry provides rather than its design.
- **PASS** In the AX documentation's guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence gives the Development purpose as building and running AX from source, running the end-to-end tour, and testing changes, and the claim restates exactly that purpose.
- **PASS** In the AX documentation's guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence gives the Roadmap purpose as seeing planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim restates exactly that purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the AX CLI's global flags, `--atespace` (short form `-a`) sets the Atespace scope for the command.
  - The evidence gives `-a`/`--atespace` as 'Atespace scope for the command' and the claim asserts exactly that scope-setting behaviour, so it is sound.
- **PASS** In the AX CLI's global flags, the atespace scope flag is written as `-a` in its short form and `--atespace` in its long form.
  - The evidence lists `-a` as the short form and `--atespace` as the long form and the claim asserts only those two forms, so it is sound.
- **PASS** In the AX CLI's global flags, the `--atespace` flag has a default value of `default`.
  - The evidence shows `default` in the Default column for `--atespace` and the claim asserts only that default, so it is sound.
- **PASS** In the AX CLI's global flags, `--namespace` (short form `-n`) specifies the Kubernetes namespace where AX is installed.
  - The evidence gives `-n`/`--namespace` as the Kubernetes namespace where AX is installed and the claim asserts exactly that, so it is sound.
- **PASS** In the AX CLI's global flags, the `--namespace` flag defaults to `ax-system`, the Kubernetes namespace where AX is installed.
  - The evidence shows `ax-system` as the default for `--namespace` and the claim asserts that default with its namespace description, so it is sound.
- **PASS** In the AX CLI's global flags, `--context` chooses the Kubernetes context to target.
  - The evidence describes `--context` as the Kubernetes context to target and the claim asserts exactly that choice, so it is sound.
- **PASS** In the AX CLI's global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence shows the `--context` default as the active `kubectx` / `current-context` and the claim asserts exactly that default, so it is sound.
- **PASS** In the AX CLI's global flags, `--server` provides the control plane address and bypasses auto-detection.
  - The evidence describes `--server` as a control plane address bypassing auto-detection and the claim asserts exactly that behaviour, so it is sound.
- **PASS** In the AX CLI's global flags, the `--server` flag defaults to a control plane address derived from the kube context, or from `$AX_SERVER`.
  - The evidence shows the `--server` default as derived from kube context or `$AX_SERVER` and the claim asserts exactly those sources, so it is sound.
- **PASS** In the AX CLI's global flags, `--trace` traces the command and prints its trace ID to stderr.
  - The evidence states `--trace` traces the command and prints its trace ID to stderr and the claim asserts exactly those effects, so it is sound.
- **PASS** With the AX CLI's `--trace` flag, the command's RPCs send a sampled W3C `traceparent`.
  - The evidence states that under `--trace` its RPCs send a sampled W3C `traceparent` and the claim asserts exactly that, so it is sound.
- **FAIL** The AX CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unfaithful, not standalone
  - The evidence places OTLP span export in the `--trace` description but the claim drops the `--trace` condition and states export based only on the environment variable, so it overgeneralises and is not standalone.
- **PASS** Without the `--trace` flag, the AX CLI sends no trace context.
  - The evidence states that without `--trace` the CLI sends no trace context and the claim asserts exactly that, so it is sound.
- **PASS** Without the `--trace` flag, ax-server samples on its own.
  - The evidence states that without `--trace` ax-server samples on its own and the claim asserts exactly that, so it is sound.
- **PASS** In the AX CLI's global flags, the `--trace` flag has a default value of off.
  - The evidence shows `off` in the Default column for `--trace` and the claim asserts only that default, so it is sound.

