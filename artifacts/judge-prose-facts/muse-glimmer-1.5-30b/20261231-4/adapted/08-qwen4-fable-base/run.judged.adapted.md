# Judgement — 2-fable

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.
  - The evidence states the writing date and that the fact-extraction dogfood run hit it twice in one morning, and the claim repeats exactly that date and context.
- **PASS** The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities.
  - The evidence quotes the user asking to analyze any other room for improvement on task queues blocked by slow activities, and the claim faithfully restates that request as an imperative.
- **FAIL** The user calls task queues getting blocked by slow activities a common recurrence. — wrong kind (should be Status)
  - The evidence calls the task-queue blocking issue a common recurrence, so the claim is supported, but that frequency characterization is a present-tense status rather than a definition of a term.
- **FAIL** The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is. — wrong kind (should be Intent)
  - The evidence expresses a wish that the addressee be proactive like the user, and the claim restates that wish about task-queue blocking, but a wish about desired future behavior is intent rather than a must-rule.
- **FAIL** The user says that not everything needs to be a single worker. — wrong kind (should be Decision)
  - The evidence quotes the user saying not everything needs to be a single worker, and the claim restates that choice faithfully, but it records a design choice against single-worker-only rather than a must-or-may-only rule.
- **PASS** The document is an analysis from the code and one live run.
  - The evidence states the document is an analysis from the code and one live run, and the claim repeats that basis without adding or strengthening anything.
- **PASS** In this document, extraction and projection are fixed.
  - The evidence states extraction and projection are fixed, and the claim restates that completion in document scope without adding a condition or certainty.
- **FAIL** In this document, the rest are proposals. — not standalone
  - The evidence states the rest are proposals after naming the fixed items, and the claim repeats that status, but its subject the rest does not name the set being referred to and so cannot be read alone.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** Under the rule for what to change in task queues, a bounded resource sets its worker's concurrency.
  - The evidence states the first headline clause that a bounded resource sets its worker's concurrency, and the claim restates that clause without adding detail.
- **PASS** Under the rule for what to change in task queues, fast work never shares a queue with slow work.
  - The evidence states the second headline clause that fast work never shares a queue with slow work, and the claim restates that prohibition without added detail.
- **PASS** Under the rule for what to change in task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence states that every model-calling activity runs on a queue whose MaxConcurrentActivities equals that model's slots, and the claim restates that assignment while omitting the parenthetical values.
- **PASS** Under the rule for what to change in task queues, the runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence parenthetical gives the runtime table's slot values as chat-perf 4, extraction 1, plus one to keep the next request ready, and the claim reproduces those values without interpretation.
- **PASS** Under the rule for what to change in task queues, writes, notifications, deliveries and sweeps must get queues of their own.
  - The evidence under 'The rule' says writes, notifications, deliveries and sweeps get queues of their own, and the claim expresses that prescription as a must while omitting the cap detail.
- **PASS** The queues for writes, notifications, deliveries and sweeps are uncapped or capped by their store.
  - The evidence says those separate queues are uncapped or capped by their store, and the claim restates that cap alternative without specifying which applies to which type.
- **PASS** Under the rule for what to change in task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
  - The evidence says anything waiting for something else, exemplified by a chat reply or a person, waits by signal and never by holding a slot, and the claim restates both parts of that single waiting rule.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** Tristan proposes spinning up multiple workers with arguments for role etc.
  - The quote directly gives Tristan's proposal to spin up multiple workers with role arguments, and the claim adds nothing beyond it.
- **PASS** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
  - The quote states the proposal makes for poor visibility and that it all looks like one app externally, supporting the claim and its stated reason.
- **PASS** Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.
  - The evidence states the three roles were built on 2026-09-27 and proven live, matching the claim.
- **PASS** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.
  - The evidence lists the three roles and then the three worker names in corresponding order, supporting the respectively mapping.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence explicitly says that after the restart every queue showed exactly one poller.
- **FAIL** The built roles are coarser than the five roles below because model-chat's activities need the model role's registrations in the same process. — not standalone
  - The evidence gives the coarseness and the model-chat same-process reason, but the claim's subjects 'the built roles' and 'the five roles below' cannot be identified from the claim alone.
- **PASS** Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
  - The evidence explicitly says extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
- **PASS** Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.
  - The evidence states the AppHost starts the Swarm Worker several times, each with a role naming the queues it serves.
- **PASS** Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.
  - The evidence attaches the Continuum__Worker__Roles setting to each started worker's role naming its queues.
- **PASS** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence lists all five named resources as each worker's own resource.
- **PASS** With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.
  - The evidence states the dashboard, health tree and traces then show each workload apart, with its restarts and load.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence contrasts the new separation with today, when they all read as one app.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence explicitly says the approach costs no new project.
- **PASS** A role moves to another machine by starting that role on that machine.
  - The evidence says a role moves to another machine by starting it there, which the claim paraphrases without addition.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states verbatim that the Swarm Worker runs every queue in one process.
- **PASS** Queues already give each workload its own slots.
  - The evidence states queues already give each workload its own slots.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence states processes give each workload its own failure, memory and scaling.
- **PASS** Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop's GPU later.
  - The evidence states model workers are one per model host, the 5090 today and the laptop's GPU later, keeping both qualifiers.
- **PASS** Each model worker runs only the model-calling queues.
  - The evidence states model workers run only the model-calling queues, a may-only restriction.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence states each model worker is capped at its model's slots.
- **PASS** Adding a GPU means adding a model worker.
  - In the model-workers bullet the evidence says adding a GPU is adding a worker, supporting the model-worker reading.
- **PASS** Under the Workers, not one worker split, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists records, projections' writes, purges and sweeps as the store worker's responsibilities.
- **PASS** The store worker is uncapped and is CPU and I/O bound.
  - The evidence describes the store worker as CPU and I/O bound and uncapped.
- **FAIL** The Events Worker, which already exists, handles signals and deliveries and contains no model code. — not atomic
  - The evidence supports existence, handling and no model code, but those answer three different questions in one claim.
- **FAIL** The sessions queue carries Claude Code turns, which run for minutes and spawn processes. — unfaithful
  - The evidence gives Claude Code turns running for minutes and spawning processes under Sessions, but it does not call Sessions a queue.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states each model worker then polls only the queues its model serves.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence gives both the only-queues polling restriction and its reason that the runtime is never offered more than its slots, wherever the work comes from.

---

## _ref/ax/README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence states exactly that AX and several of its features are in heavy development, with no added detail.
- **PASS** The AX developers are actively refining AX's core concepts, protocols, and specifications.
  - The evidence states the authors are actively refining the core concepts, protocols, and specifications, and the claim keeps that action without adding the breaking-change part.
- **PASS** Prior to a stable release, AX will likely introduce major breaking changes.
  - The evidence states major breaking changes are likely prior to a stable release, and the claim preserves both the likelihood and the timing.
- **PASS** In AX, the declaration covers declaring an agentic task with workspaces and model specifications.
  - The evidence gives the declaration of an agentic task with workspaces and model specifications, and the claim restates that scope without adding a condition or reason.
- **FAIL** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale. — not atomic
  - The evidence gives all three actions, but the claim bundles sandboxing, wiring up the workspace, and running at scale into one claim although they answer different questions.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The evidence defines AX verbatim as a highly efficient, declarative orchestrator for millions of autonomous agent workloads in a cluster.
- **PASS** AX is an orchestrator for running millions of autonomous agent workloads in a cluster.
  - The evidence states AX is an orchestrator for running millions of autonomous agent workloads in a cluster, and the claim keeps only that purpose, omitting the efficiency and declarative attributes.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence states AX runs on top of Agent Substrate for sandboxed execution, which is a dependency and design statement.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states AX is built to run millions of tasks per cluster, and the claim states only that design capacity.
- **PASS** To someone who has used Kubernetes, the ax command-line tool will feel similar.
  - The evidence states ax will feel similar to someone who has used Kubernetes, and the section's ax command examples support calling ax a command-line tool.
- **FAIL** After declaring a task, one creates it, resumes it, and looks over the agent's shoulder. — not atomic, wrong kind (should be Behaviour)
  - The evidence gives the sequence of creating, resuming, and looking over the agent's shoulder, but the claim bundles three distinct workflow steps into one claim and presents an example sequence as a rule.

**Missed**
- Tasks that bind a Workspace and omit spec.profile use the Workspace's profile.
- A Workspace's setup can reach only the hosts that its Gateway allows.
- Setting debug: true on a Task enables ax ssh.
- Gateway, Workspace, and Task resources use apiVersion ax.io/v1alpha1.
- A Workspace setup can include git repositories with a ref and files with a path and content.
- A Task declares a goal and references a Workspace by name.
- The ax CLI includes describe and ssh commands in addition to create and resume.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation's guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence gives the Quickstart row's description of running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking sandbox visibility, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
  - The evidence gives the Local Installer row's walkthrough of `ax local`, `ax ctx`, `ax install`, and unchanged promotion from local Kind to remote GKE, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence gives the AX Studio row's description of setting up AX and starting, watching, and shelling into tasks from a local web app, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Concepts guide teaches what a `Task`, a `Workspace`, and a `Model` each do, and how a task moves through phases and conditions.
  - The evidence gives the Concepts row's description of learning what `Task`, `Workspace`, and `Model` do and how a task moves through phases and conditions, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.
  - The evidence gives the Manifests row's description of writing YAML with an annotated example of every kind, and the claim asserts exactly that purpose and example.
- **PASS** In the AX documentation's guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader's command can rely on: metadata server, guest services, and environment.
  - The evidence gives the Sandbox row's description of seeing runner boot behaviour and what a command can rely on, namely the metadata server, guest services, and environment, and the claim asserts exactly that.
- **PASS** In the AX documentation's guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.
  - The evidence gives the Runners row's description of understanding the control-plane and task-container contract and building a replacement runner image, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence gives the Sessions row's description of associating multi-turn tasks with one `sessionId` and bringing your own session storage, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.
  - The evidence gives the Networking row's description of reaching a running task through the atenet router from the cluster, a laptop, or a gRPC client, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and for configuring where they go.
  - The evidence gives the Observability row's description of collecting ax-server logs, metrics, traces, and events and configuring where they go, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Architecture guide is for understanding how the control plane fits together.
  - The evidence gives the Architecture row's purpose of understanding how the control plane fits together, and the claim asserts only that purpose, omitting the additional API reference detail.
- **FAIL** In the AX documentation's guide table, the Architecture entry also leads to the API reference. — wrong kind (should be Behaviour)
  - The evidence gives an API reference link alongside the Architecture row, and the claim asserts only that the entry leads to it, which describes what the entry provides rather than how the subject is built or works.
- **PASS** In the AX documentation's guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence gives the Development row's description of building and running AX from source, running the end-to-end tour, and testing changes, and the claim asserts exactly that purpose.
- **PASS** In the AX documentation's guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence gives the Roadmap row's description of planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim asserts exactly that purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the AX CLI's global flags, `--atespace` (short form `-a`) sets the Atespace scope for the command.
  - The evidence lists `-a`, `--atespace` as the Atespace scope for the command, and the claim asserts exactly that behaviour.
- **PASS** In the AX CLI's global flags, the atespace scope flag is written as `-a` in its short form and `--atespace` in its long form.
  - The evidence gives `-a` and `--atespace` as the flag forms, and the claim defines those short and long forms without adding anything.
- **PASS** In the AX CLI's global flags, the `--atespace` flag has a default value of `default`.
  - The evidence lists `default` in the Default column for `--atespace`, and the claim asserts exactly that default value.
- **PASS** In the AX CLI's global flags, `--namespace` (short form `-n`) specifies the Kubernetes namespace where AX is installed.
  - The evidence lists `-n`, `--namespace` as the Kubernetes namespace where AX is installed, and the claim asserts exactly that behaviour.
- **PASS** In the AX CLI's global flags, the `--namespace` flag defaults to `ax-system`, the Kubernetes namespace where AX is installed.
  - The evidence gives `ax-system` as the default for `--namespace`, which is described as the namespace where AX is installed, and the claim asserts exactly that.
- **PASS** In the AX CLI's global flags, `--context` chooses the Kubernetes context to target.
  - The evidence describes `--context` as the Kubernetes context to target, and the claim asserts exactly that behaviour.
- **PASS** In the AX CLI's global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence lists active `kubectx` / `current-context` as the default for `--context`, and the claim asserts exactly that default.
- **PASS** In the AX CLI's global flags, `--server` provides the control plane address and bypasses auto-detection.
  - The evidence describes `--server` as the control plane address bypassing auto-detection, and the claim asserts exactly that behaviour.
- **PASS** In the AX CLI's global flags, the `--server` flag defaults to a control plane address derived from the kube context, or from `$AX_SERVER`.
  - The evidence lists the `--server` default as derived from kube context or `$AX_SERVER`, and the claim asserts exactly that default.
- **PASS** In the AX CLI's global flags, `--trace` traces the command and prints its trace ID to stderr.
  - The evidence states that `--trace` traces the command and prints its trace ID to stderr, and the claim asserts exactly that behaviour.
- **PASS** With the AX CLI's `--trace` flag, the command's RPCs send a sampled W3C `traceparent`.
  - The evidence states in the `--trace` description that its RPCs send a sampled W3C `traceparent`, and the claim asserts exactly that with the flag condition.
- **FAIL** The AX CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unfaithful, not standalone
  - The evidence describes CLI span OTLP export in the `--trace` row when `OTEL_EXPORTER_OTLP_ENDPOINT` is set, but the claim omits the `--trace` condition and thereby generalizes beyond the evidence.
- **PASS** Without the `--trace` flag, the AX CLI sends no trace context.
  - The evidence states that without `--trace` the CLI sends no trace context, and the claim asserts exactly that.
- **PASS** Without the `--trace` flag, ax-server samples on its own.
  - The evidence states that without `--trace` ax-server samples on its own, and the claim asserts exactly that.
- **PASS** In the AX CLI's global flags, the `--trace` flag has a default value of off.
  - The evidence lists `off` in the Default column for `--trace`, and the claim asserts exactly that default value.

