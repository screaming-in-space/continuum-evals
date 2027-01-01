# Judgement — 2-fable

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.
  - The evidence states the 2026-09-27 writing date and that the fact-extraction dogfood run hit it twice in one morning, matching the claim's provenance statement.
- **FAIL** The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities. — wrong kind (should be Intent)
  - The evidence quotes a request to analyze another room for improvement on blocked task queues, which expresses a desired future analysis rather than a standing must-rule, so the claim is supported but mis-kinded as Rule.
- **FAIL** The user calls task queues getting blocked by slow activities a common recurrence. — wrong kind (should be Status)
  - The evidence calls the blocked-queue issue a common recurrence, which is a factual frequency characterization rather than a definition of a term, so the claim is supported but mis-kinded as Definition.
- **FAIL** The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is. — wrong kind (should be Intent)
  - The evidence expresses a wish for proactive behavior like the user's, which is intended future behavior rather than a mandatory rule, and the claim otherwise matches the quote.
- **PASS** The user says that not everything needs to be a single worker.
  - The evidence directly quotes that not everything needs to be a single worker, matching the claim as a general normative constraint on worker design.
- **PASS** The document is an analysis from the code and one live run.
  - The evidence states the document is an analysis from the code and one live run, matching the claim exactly.
- **PASS** In this document, extraction and projection are fixed.
  - The evidence states extraction and projection are fixed, matching the claim's assertion about their current state.
- **PASS** In this document, the rest are proposals.
  - The evidence states the rest are proposals, matching the claim's assertion about the remaining items' current status.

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
  - The evidence quotes Tristan suggesting multiple workers with role arguments but does not record that choice as chosen, so the claim is sound as a proposal but is Intent rather than a Decision.
- **PASS** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
  - The evidence gives Tristan's statement that this approach makes visibility poor because it looks like one app externally, which the claim faithfully restates as behaviour.
- **PASS** Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.
  - The evidence states built 2026-09-27, proven live, with the three named roles, matching the claim's status assertion.
- **PASS** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.
  - The evidence lists model, ingest and sessions followed by the three worker names in corresponding order, supporting the claim's respective mapping.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence states that after the restart every queue showed exactly one poller, exactly as the claim asserts.
- **PASS** The built roles are coarser than the five roles below because model-chat's activities need the model role's registrations in the same process.
  - The evidence gives the built roles as coarser than the five below and states model-chat's activities need the model role's registrations in the same process, supporting the claim with its reason.
- **PASS** Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
  - The evidence states extraction with its records and embedding shares the ingest role until a second model host makes the split worth it, matching the claim.
- **PASS** Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.
  - The evidence states the AppHost starts the Swarm Worker several times with a role naming the queues it serves, matching the claim.
- **PASS** Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.
  - The evidence gives each start a role naming its queues and names Continuum__Worker__Roles, supporting the claim that the role is supplied through that setting.
- **PASS** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence states each start is its own resource and lists the five named resources, matching the claim.
- **PASS** With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.
  - The evidence states the dashboard, health tree and traces then show each workload apart with its restarts and load, matching the claim.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence adds that today they all read as one app, supporting the claim while preserving its today qualifier.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence states it costs no new project, matching the claim about the one-binary approach.
- **PASS** A role moves to another machine by starting that role on that machine.
  - The evidence states a role moves to another machine by starting it there, which the claim restates in full.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence states the Swarm Worker runs every queue in one process, exactly as the claim asserts.
- **PASS** Queues already give each workload its own slots.
  - The evidence states queues already give each workload its own slots, matching the claim.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence states processes give each workload its own failure, memory and scaling, matching the claim.
- **PASS** Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop's GPU later.
  - The evidence states model workers are one per model host, with the 5090 today and the laptop's GPU later, matching the claim including its temporal qualifiers.
- **PASS** Each model worker runs only the model-calling queues.
  - The evidence states model workers run only the model-calling queues, matching the claim's restriction.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence states each model worker is capped at its model's slots, matching the claim.
- **PASS** Adding a GPU means adding a model worker.
  - The evidence in the model-worker bullet states adding a GPU is adding a worker, supporting the claim's model-worker restatement.
- **PASS** Under the Workers, not one worker split, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence lists records, projections' writes, purges and sweeps under the store worker, matching the claim.
- **PASS** The store worker is uncapped and is CPU and I/O bound.
  - The evidence describes the store worker as CPU and I/O bound and uncapped, matching both parts of the claim as one design description.
- **PASS** The Events Worker, which already exists, handles signals and deliveries and contains no model code.
  - The evidence gives the Events Worker as existing, handling signals and deliveries, and having no model code, matching the claim as one Events Worker description.
- **PASS** The sessions queue carries Claude Code turns, which run for minutes and spawn processes.
  - The evidence lists Claude Code turns under Sessions, running for minutes and spawning processes, matching the claim's behaviour.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states each model worker polls only the queues its model serves, matching the claim.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The evidence gives the polling restriction together with the reason that the runtime is never offered more than it has slots for wherever work comes from, matching the claim's rule and reason.

---

## _ref/ax/README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence states verbatim that AX and several of its features are in heavy development, which the claim repeats without addition.
- **PASS** The AX developers are actively refining AX's core concepts, protocols, and specifications.
  - The evidence states the developers are actively refining core concepts, protocols, and specifications, which the claim restates with the subjects named explicitly.
- **PASS** Prior to a stable release, AX will likely introduce major breaking changes.
  - The evidence states major breaking changes are likely prior to a stable release, and the claim preserves both the timing and the 'will likely' qualification.
- **PASS** In AX, the declaration covers declaring an agentic task with workspaces and model specifications.
  - The evidence gives the imperative to declare an agentic task with workspaces and model specifications, which the claim restates as the scope of declaration in AX.
- **FAIL** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale. — not atomic
  - The evidence lists sandboxing, wiring up the workspace, and helping run at scale as three distinct AX actions that the claim bundles into one statement.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The evidence defines AX word for word as a highly efficient, declarative orchestrator for millions of autonomous agent workloads in a cluster, and the claim repeats it exactly.
- **PASS** AX is an orchestrator for running millions of autonomous agent workloads in a cluster.
  - The evidence presents AX as an orchestrator for running millions of autonomous agent workloads in a cluster, and the claim states only that purpose without adding to it.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence states AX runs on top of Agent Substrate for sandboxed execution, which the claim states with AX named as the subject.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states AX is built to run millions of tasks per cluster, which the claim repeats without addition.
- **PASS** To someone who has used Kubernetes, the ax command-line tool will feel similar.
  - The evidence states `ax` will feel similar to Kubernetes for Kubernetes users, and the claim preserves that condition while naming `ax` as the tool.
- **FAIL** After declaring a task, one creates it, resumes it, and looks over the agent's shoulder. — not atomic, not standalone, wrong kind (should be Behaviour)
  - The evidence gives example imperative steps after the declaration rather than an obligation, and the claim bundles create, resume, and observing the agent into one pronoun-using statement.

**Missed**
- Tasks that bind a Workspace and omit spec.profile use the Workspace's profile.
- Workspace setup can reach only the hosts allowed by the Gateway it uses.
- Setting debug: true on a Task enables ax ssh.
- The example workflow uses ax create -f task.yaml, ax resume task test, ax describe task test, and ax ssh test -- ls -al /workspace.
- Declarations use apiVersion ax.io/v1alpha1 with Gateway, Workspace, and Task kinds.
- A Workspace setup can specify a gateway, git repositories with refs, and files, and a Task specifies goal text and binds a Workspace by name.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation's guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence lists the Quickstart purpose as running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
  - The evidence lists the Local Installer purpose as walking through ax local, ax ctx, ax install, and promoting tasks unchanged from local Kind to a remote GKE cluster, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence lists the AX Studio purpose as setting up AX on your computer and starting, watching, and shelling into tasks from a local web app, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Concepts guide teaches what a `Task`, a `Workspace`, and a `Model` each do, and how a task moves through phases and conditions.
  - The evidence lists the Concepts purpose as learning what Task, Workspace, and Model each do and how a task moves through phases and conditions, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.
  - The evidence lists the Manifests purpose as writing your own YAML with an annotated example of every kind, and the claim restates that purpose and included example faithfully.
- **PASS** In the AX documentation's guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader's command can rely on: metadata server, guest services, and environment.
  - The evidence lists the Sandbox purpose as seeing what the runner does on boot and what the command can rely on, namely the metadata server, guest services, and environment, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.
  - The evidence lists the Runners purpose as understanding the control-plane and task-container contract and building a custom runner image to replace the default, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence lists the Sessions purpose as associating multi-turn tasks with one sessionId and bringing your own session storage, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.
  - The evidence lists the Networking purpose as reaching a running task through the atenet router from the cluster, laptop, or a gRPC client, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and for configuring where they go.
  - The evidence lists the Observability purpose as collecting ax-server logs, metrics, traces, and events and configuring where they go, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Architecture guide is for understanding how the control plane fits together.
  - The evidence gives the Architecture purpose as understanding how the control plane fits together plus an API reference, and the claim faithfully states the main understanding purpose while omitting only the additional part.
- **FAIL** In the AX documentation's guide table, the Architecture entry also leads to the API reference. — wrong kind (should be Behaviour)
  - The evidence shows the Architecture entry includes a plus API reference link, and the claim faithfully restates that provided linkage though it describes what the entry provides rather than how AX is built.
- **PASS** In the AX documentation's guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence lists the Development purpose as building and running AX from source, running the end-to-end tour, and testing changes, and the claim restates that purpose faithfully.
- **PASS** In the AX documentation's guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence lists the Roadmap purpose as seeing planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim restates that purpose faithfully.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the AX CLI's global flags, `--atespace` (short form `-a`) sets the Atespace scope for the command.
  - The evidence gives `-a`/`--atespace` as the Atespace scope for the command, and the claim states exactly that behaviour.
- **PASS** In the AX CLI's global flags, the atespace scope flag is written as `-a` in its short form and `--atespace` in its long form.
  - The evidence lists `-a` as the short form and `--atespace` as the long form, and the claim states only that naming.
- **PASS** In the AX CLI's global flags, the `--atespace` flag has a default value of `default`.
  - The evidence places `default` in the Default column for `--atespace`, and the claim states only that default.
- **PASS** In the AX CLI's global flags, `--namespace` (short form `-n`) specifies the Kubernetes namespace where AX is installed.
  - The evidence gives `-n`/`--namespace` as the Kubernetes namespace where AX is installed, and the claim states exactly that.
- **PASS** In the AX CLI's global flags, the `--namespace` flag defaults to `ax-system`, the Kubernetes namespace where AX is installed.
  - The evidence gives `ax-system` as the default and describes it as the Kubernetes namespace where AX is installed, and the claim states that without adding anything.
- **PASS** In the AX CLI's global flags, `--context` chooses the Kubernetes context to target.
  - The evidence describes `--context` as the Kubernetes context to target, and the claim states that behaviour.
- **PASS** In the AX CLI's global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence places active `kubectx` / `current-context` in the Default column for `--context`, and the claim states only that default.
- **PASS** In the AX CLI's global flags, `--server` provides the control plane address and bypasses auto-detection.
  - The evidence describes `--server` as the control plane address bypassing auto-detection, and the claim states exactly that behaviour.
- **PASS** In the AX CLI's global flags, the `--server` flag defaults to a control plane address derived from the kube context, or from `$AX_SERVER`.
  - The evidence gives derived from kube context or `$AX_SERVER` as the `--server` default, and the claim states only that default.
- **PASS** In the AX CLI's global flags, `--trace` traces the command and prints its trace ID to stderr.
  - The evidence describes `--trace` as tracing the command and printing its trace ID to stderr, and the claim states exactly that behaviour.
- **PASS** With the AX CLI's `--trace` flag, the command's RPCs send a sampled W3C `traceparent`.
  - The evidence states that with `--trace` its RPCs send a sampled W3C `traceparent`, and the claim states exactly that behaviour.
- **FAIL** The AX CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unsupported, unfaithful, not standalone
  - The evidence places OTLP span export in the `--trace` description, but the claim omits the `--trace` precondition and presents export as following from the environment variable alone.
- **PASS** Without the `--trace` flag, the AX CLI sends no trace context.
  - The evidence states that without `--trace` the CLI sends no trace context, and the claim states exactly that.
- **PASS** Without the `--trace` flag, ax-server samples on its own.
  - The evidence states that without `--trace` ax-server samples on its own, and the claim states exactly that.
- **PASS** In the AX CLI's global flags, the `--trace` flag has a default value of off.
  - The evidence places `off` in the Default column for `--trace`, and the claim states only that default.

