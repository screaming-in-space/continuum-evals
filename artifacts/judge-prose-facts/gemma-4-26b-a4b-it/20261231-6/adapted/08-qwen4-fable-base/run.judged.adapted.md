# Judgement — 2-fable

Extractor `continuum/qwen4-35b-a3b-effort` (extract-facts/2-fable), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.
  - The evidence explicitly provides the date and context of the document's creation.
- **FAIL** The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities. — wrong kind (should be Purpose)
  - The evidence is a direct quote of the user's instruction which explains why the document was created.
- **FAIL** The user calls task queues getting blocked by slow activities a common recurrence. — wrong kind (should be Status)
  - The evidence contains the user's description of the situation as a 'common recurrence'.
- **FAIL** The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is. — wrong kind (should be Intent)
  - The evidence directly quotes the user's expressed wish.
- **PASS** The user says that not everything needs to be a single worker.
  - The evidence is a direct quote of the user's statement regarding worker configuration.
- **PASS** The document is an analysis from the code and one live run.
  - The evidence explicitly describes the nature of the document.
- **PASS** In this document, extraction and projection are fixed.
  - The evidence explicitly states that the extraction and projection parts are fixed.
- **PASS** In this document, the rest are proposals.
  - The evidence explicitly states that the remaining parts are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **FAIL** Under the rule for what to change in task queues, a bounded resource sets its worker's concurrency. — wrong kind (should be Rule)
  - The evidence states the resource sets its worker's concurrency, and the text identifies this as 'The rule', making it a Rule rather than a Design.
- **PASS** Under the rule for what to change in task queues, fast work never shares a queue with slow work.
  - The evidence explicitly states that fast work never shares a queue with slow work.
- **PASS** Under the rule for what to change in task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence specifies that activities calling a model use a queue with concurrency equal to the model's slots.
- **PASS** Under the rule for what to change in task queues, the runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence explains that the runtime table knows the slots and provides specific examples.
- **PASS** Under the rule for what to change in task queues, writes, notifications, deliveries and sweeps must get queues of their own.
  - The evidence states that writes, notifications, deliveries, and sweeps get their own queues.
- **PASS** The queues for writes, notifications, deliveries and sweeps are uncapped or capped by their store.
  - The evidence describes the capacity constraints (uncapped or capped) for specific types of queues.
- **PASS** Under the rule for what to change in task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
  - The evidence describes how the system handles waiting (by signal rather than holding a slot).

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

- **PASS** Tristan proposes spinning up multiple workers with arguments for role etc.
  - The evidence is a direct quote of Tristan's suggestion, which constitutes a proposal.
- **PASS** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
  - The claim correctly identifies the consequence mentioned in Tristan's quote, where 'this' refers to the preceding action.
- **PASS** Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.
  - The evidence explicitly confirms the date, status, and specific roles mentioned.
- **PASS** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.
  - The evidence provides a mapping of the three roles to their specific worker names.
- **PASS** After the restart, every queue showed exactly one poller.
  - The evidence explicitly states the observation regarding the number of pollers.
- **PASS** The built roles are coarser than the five roles below because model-chat's activities need the model role's registrations in the same process.
  - The claim correctly identifies one of the reasons provided in the text for why the roles are coarser.
- **PASS** Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
  - The claim accurately reflects the second reason for role coarseness provided in the text.
- **PASS** Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.
  - The evidence describes the AppHost's method of starting workers with specific roles.
- **PASS** Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.
  - The evidence specifies the mechanism used to name the queues for each worker.
- **PASS** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
  - The evidence lists the specific resource names associated with each role.
- **PASS** With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.
  - The evidence describes the visibility provided by the dashboard, health tree, and traces.
- **PASS** Today the dashboard, the health tree and the traces read all the workloads as one app.
  - The evidence states the current visibility status of the workloads.
- **PASS** The one binary, many roles approach costs no new project.
  - The evidence explicitly states the cost/benefit of the approach.
- **PASS** A role moves to another machine by starting that role on that machine.
  - The evidence describes how roles can be relocated to different machines.
- **PASS** The Swarm Worker runs every queue in one process.
  - The evidence is a direct statement of how the Swarm Worker operates.
- **PASS** Queues already give each workload its own slots.
  - The evidence states the function provided by queues.
- **PASS** Processes give each workload its own failure, memory and scaling.
  - The evidence states the function provided by processes.
- **PASS** Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop's GPU later.
  - The evidence defines model workers and their current/future hardware context.
- **PASS** Each model worker runs only the model-calling queues.
  - The evidence specifies the constraint on which queues model workers run.
- **PASS** Each model worker is capped at its model's slots.
  - The evidence specifies the capacity constraint for model workers.
- **PASS** Adding a GPU means adding a model worker.
  - The claim correctly interprets the text's context where adding a GPU to a model host adds a model worker.
- **PASS** Under the Workers, not one worker split, the store worker handles records, projections' writes, purges and sweeps.
  - The evidence describes the tasks performed by the store worker.
- **PASS** The store worker is uncapped and is CPU and I/O bound.
  - The evidence describes the resource characteristics of the store worker.
- **PASS** The Events Worker, which already exists, handles signals and deliveries and contains no model code.
  - The evidence confirms the existence, function, and contents of the Events Worker.
- **PASS** The sessions queue carries Claude Code turns, which run for minutes and spawn processes.
  - The evidence describes the characteristics of the sessions queue.
- **PASS** Each model worker polls only the queues its model serves.
  - The evidence states the polling rule for model workers.
- **PASS** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
  - The claim includes both the rule and the reason provided in the evidence.

---

## _ref/ax/README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The claim is a direct statement from the warning text about the current state of AX.
- **FAIL** The AX developers are actively refining AX's core concepts, protocols, and specifications. — wrong kind (should be Status)
  - The evidence states 'We are actively refining...', which the claim correctly attributes to the developers.
- **PASS** Prior to a stable release, AX will likely introduce major breaking changes.
  - The claim correctly identifies the potential for breaking changes before a stable release as described in the evidence.
- **FAIL** In AX, the declaration covers declaring an agentic task with workspaces and model specifications. — wrong kind (should be Purpose)
  - The claim accurately paraphrases the purpose of the declaration mentioned in the text.
- **PASS** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.
  - The claim accurately describes the capabilities of AX as stated in the text.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The claim is a direct quote defining AX.
- **PASS** AX is an orchestrator for running millions of autonomous agent workloads in a cluster.
  - The claim correctly identifies the core purpose of AX based on the text.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The claim correctly identifies a design dependency mentioned in the text.
- **PASS** AX is built to run millions of tasks per cluster.
  - The claim correctly identifies the design goal of AX based on the text.
- **FAIL** To someone who has used Kubernetes, the ax command-line tool will feel similar. — wrong kind (should be Behaviour)
  - The claim describes the user experience but is not a definition of the tool.
- **FAIL** After declaring a task, one creates it, resumes it, and looks over the agent's shoulder. — wrong kind (should be Behaviour)
  - The claim describes a workflow rather than a rule, and it is supported by the sequence of commands shown.

**Missed**
- The `ax` CLI includes a `describe` command to inspect tasks.
- The `ax ssh` command can be used for debugging if `debug: true` is set in the task specification.
- AX workspaces can be configured with images, gateways, git repositories, and files.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation's guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence explicitly states the purpose of the Quickstart guide as described in the claim.
- **PASS** In the AX documentation's guide table, the Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
  - The evidence describes the steps covered in the Local Installer guide, matching the claim.
- **PASS** In the AX documentation's guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence describes the content and purpose of the AX Studio guide.
- **PASS** In the AX documentation's guide table, the Concepts guide teaches what a `Task`, a `Workspace`, and a `Model` each do, and how a task moves through phases and conditions.
  - The evidence describes what the Concepts guide is for, matching the claim.
- **PASS** In the AX documentation's guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.
  - The evidence confirms both the YAML writing and the annotated examples provided in the Manifests guide.
- **PASS** In the AX documentation's guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader's command can rely on: metadata server, guest services, and environment.
  - The evidence outlines what the Sandbox guide allows a user to see, which matches the claim.
- **PASS** In the AX documentation's guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.
  - The evidence describes the purpose and learning objectives of the Runners guide.
- **PASS** In the AX documentation's guide table, the Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence describes the topics covered in the Sessions guide.
- **PASS** In the AX documentation's guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.
  - The evidence explains how the Networking guide describes accessing a running task.
- **PASS** In the AX documentation's guide table, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and for configuring where they go.
  - The evidence describes the collection and configuration capabilities covered in the Observability guide.
- **PASS** In the AX documentation's guide table, the Architecture guide is for understanding how the control plane fits together.
  - The evidence states that the Architecture guide is for understanding the control plane, which is the subject of the claim.
- **PASS** In the AX documentation's guide table, the Architecture entry also leads to the API reference.
  - The evidence shows that the Architecture entry includes a link to the API reference.
- **PASS** In the AX documentation's guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence lists the activities covered in the Development guide.
- **PASS** In the AX documentation's guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence specifies the content of the Roadmap guide, matching the claim.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **PASS** In the AX CLI's global flags, `--atespace` (short form `-a`) sets the Atespace scope for the command.
  - The evidence describes the purpose of the flag, which matches the claim's assertion about its behavior.
- **PASS** In the AX CLI's global flags, the atespace scope flag is written as `-a` in its short form and `--atespace` in its long form.
  - The evidence shows the flag's short and long forms, which the claim correctly describes.
- **PASS** In the AX CLI's global flags, the `--atespace` flag has a default value of `default`.
  - The evidence explicitly states the default value for the --atespace flag.
- **PASS** In the AX CLI's global flags, `--namespace` (short form `-n`) specifies the Kubernetes namespace where AX is installed.
  - The evidence describes the purpose of the flag, which matches the claim's assertion.
- **PASS** In the AX CLI's global flags, the `--namespace` flag defaults to `ax-system`, the Kubernetes namespace where AX is installed.
  - The evidence explicitly states the default value and purpose of the --namespace flag.
- **PASS** In the AX CLI's global flags, `--context` chooses the Kubernetes context to target.
  - The evidence describes the purpose of the flag, which matches the claim's assertion.
- **PASS** In the AX CLI's global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence explicitly states the default value for the --context flag.
- **PASS** In the AX CLI's global flags, `--server` provides the control plane address and bypasses auto-detection.
  - The evidence describes the purpose of the flag, which matches the claim's assertion.
- **PASS** In the AX CLI's global flags, the `--server` flag defaults to a control plane address derived from the kube context, or from `$AX_SERVER`.
  - The evidence explicitly states the default value for the --server flag.
- **PASS** In the AX CLI's global flags, `--trace` traces the command and prints its trace ID to stderr.
  - The evidence describes the core functionality of the --trace flag, matching the claim.
- **PASS** With the AX CLI's `--trace` flag, the command's RPCs send a sampled W3C `traceparent`.
  - The evidence describes the specific RPC behavior associated with the --trace flag.
- **FAIL** The AX CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — unsupported, unfaithful
  - The evidence describes the OTLP export behavior specifically in the context of using the --trace flag, whereas the claim asserts this as a general property of the AX CLI's spans.
- **PASS** Without the `--trace` flag, the AX CLI sends no trace context.
  - The evidence describes what happens when the --trace flag is not used, which matches the claim.
- **PASS** Without the `--trace` flag, ax-server samples on its own.
  - The evidence describes the sampling behavior of ax-server when the --trace flag is absent, matching the claim.
- **PASS** In the AX CLI's global flags, the `--trace` flag has a default value of off.
  - The evidence explicitly states the default value for the --trace flag.

