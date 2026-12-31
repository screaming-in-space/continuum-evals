# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The evidence gives concurrency 2, fixed today, having been 100 against 1 slot, exactly as claimed.
- **PASS** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.
  - The evidence gives concurrency 100 and fixed today because records had queued behind extractions, as claimed.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The evidence gives 2 for embedding, fixed today, and 100 for the rest, as claimed.
- **FAIL** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests. — not atomic
  - The evidence supports the counts, failures and uncapped arrivals, but the claim bundles started counts, failures and future behaviour into separate assertions.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The evidence gives the context sweep taking 100 per 15 minutes and about 2 hours for the backlog, as claimed.
- **PASS** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio.
  - The evidence gives concurrency 100, 4 chat-perf slots, and a burst beyond 4 queueing in LM Studio, as claimed.
- **PASS** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply.
  - The evidence gives concurrency 100, the same 4 slots, and a title waiting in the same line as a person's reply, as claimed.
- **FAIL** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in. — unsupported, unfaithful
  - The evidence's bold 1 is the risk number for the model, not a statement of 1 slot, so the claim invents a slot count.
- **FAIL** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card. — unsupported, unfaithful
  - The evidence says risk is low today and separately that preflight can load models during a benchmark, not that low usage is caused by that preflight behaviour.
- **PASS** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
  - The evidence gives concurrency 4, sized to the embedder, built with the capacity set on 2026-09-27, as claimed.
- **PASS** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
  - The evidence gives concurrency 2, sized to the embedder, built on 2026-09-28, as claimed.
- **FAIL** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue. — not atomic
  - The evidence supports the shared cap, uncapped chat recall, no measurement and proposed fix, but the claim bundles the cap distribution, measurement status and fix into separate assertions.
- **PASS** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
  - The evidence gives concurrency 4, built with the capacity set on 2026-09-27, and no model call, as claimed.
- **PASS** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
  - The evidence gives concurrency 100 and that every chat turn holds a slot for its whole reply, with a hundred chats taking every slot and other messages waiting, as claimed.

**Missed**
- The `context` queue's slow work is `ExtractFacts`, a Lightning call taking 5-20 s and up to 5 minutes, with no fast work now.
- The `context-record` queue has no slow work and its fast work is `RecordFacts`.
- Projection's slow work is `Embed` for entries and facts (compute-bound) and the orphan sweep (up to 10 minutes), while its fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.
- In the projection backlog, the sweeps wait behind the bulk.
- The `inference` queue's slow work is `ExecuteInference`, a streamed chat-model call up to 5 minutes, with no fast work because the rest are local activities.
- The `chat` queue's fast work is purge activities.
- The `agent` queue's slow work is `CallLlm` and tools that ingest documents, while other tools are fast.
- The `sessions` queue's slow work is `RunTurn`, a Claude Code CLI turn up to 20 minutes, and its fast work is `Preflight`, whose model-loading risk is tied to the GPU lease.
- The `recall` queue's slow work is `RecallCommand` (the bot's `/recall`), one embedding call then the stores, with no fast work.
- The `evaluation` queue's slow work is per-trial retrieval (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity), while the experiment workflow itself is fast.
- Each evaluation trial's answer runs on `model-chat`, one at a time per experiment.
- The retention sweep sits on `evaluation` rather than `maintenance` because the `maintenance` worker is built inside `Continuum.Workflows.Projection`.
- The `ingest` queue's slow work is `IngestCommand` (the bot's `/ingest`), a download and a split, while `RememberCommand` is fast, doing a few Postgres writes.
- The `messaging` queue runs on Events, its slow work is `AwaitChatReply` (polling Postgres every 500 ms, up to 15 minutes), and its fast work is deliveries, catch-up and `SendSessionReply`.
- Most queues run on Swarm, with `recall` and `evaluation` on Swarm (model) and `ingest` on Swarm (ingest).
- Workflow tasks are not a problem anywhere: they are short, and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2. — unsupported, unfaithful
  - The quoted evidence says only that embeddings are on their own queue capped at embedder capacity, while the claim adds the queue name, configuration key and value 2.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The quoted evidence gives no configuration key, value or entries-and-facts scope, all of which the claim asserts.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful, not atomic
  - The quoted evidence does not mention Workflow.Patched, the absence of schedule-to-close, or the bulk-waiting reason asserted by the claim.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The quoted evidence directly states the context sweep batch size is 2,000 and the claim asserts only that.
- **FAIL** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence states the scheduler update behaviour but not the added consequence that a changed sweep therefore reaches it.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unsupported, unfaithful, not atomic
  - The quoted evidence only places the sweeps on a maintenance queue, while the claim adds that repairs start on projection by name.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unsupported, unfaithful, not standalone
  - The quoted evidence only says the poll was replaced with a signal, while the claim adds ChatReplyReady and the conversation workflow named in the prompt.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful, not atomic, not standalone
  - The quoted evidence only says the poll was replaced with a signal, while the claim adds durable timers, the 10-second typing activity, one short recording activity and the patch name.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unsupported, unfaithful
  - The quoted evidence gives the model-chat queue and 4 slots but not chat-perf as the source, ModelQueues or the Continuum:Workers:ModelChatConcurrency key.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unsupported, unfaithful
  - The quoted evidence says one worker serves all activities but not composition by the Swarm Worker's host or the registration reason.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence only gives the queue and slot cap, while the claim adds title scheduling after its reply and waiting behind replies.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The quoted evidence only says visibility is provided through ops queues and ops_sweep, while the claim adds DescribeTaskQueue fields, exit code 1 and the reconcile-sweep function.
- **FAIL** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility. — wrong kind (should be Decision)
  - The quoted evidence directly says queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls, and the claim asserts only that.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence only says GPU lease commands are available via MCP with ownership enforcement, while the claim adds the take, release and list command names.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful, not atomic
  - The quoted evidence mentions ownership enforcement only generally, while the claim adds the load, unload and restart refusal and the preflight busy report.
- **FAIL** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — not atomic
  - The quoted evidence directly gives the projection-embed queue, cap, configuration, entries and facts, patch, no schedule-to-close and bulk reason.
- **FAIL** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — not atomic
  - The quoted evidence directly gives both the raised 2,000 batch and the scheduler update behaviour with its consequence.
- **FAIL** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name. — not atomic
  - The quoted evidence directly gives the maintenance move, both schedules starting there, live read-back and repairs on projection by name.
- **FAIL** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter. — not atomic, not standalone
  - The quoted evidence directly gives the signal, timers, typing activity, recording activity, patch, no held slot and staying in the chat workflow rather than a child.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic
  - The quoted evidence directly gives the model-chat cap and configuration, listed activities, patch, single worker, host composition, registration reason and title ordering.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic, wrong kind (should be Behaviour)
  - The quoted evidence directly gives the ops queues data and exit behaviour, ops_sweep function, replacement of hand-run polls and OpenTelemetry metrics route.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic
  - The quoted evidence directly gives the lease commands, MCP forms, load/unload/restart refusal and preflight busy report.

**Missed**
- Projection was done on 2026-09-27 and the live schedule was checked to carry the context sweep batch of 2,000.
- Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
- The messaging change was built on 2026-09-27 but not yet run live.
- The model-chat change was proven live at 12:00 with four Gateway inferences, each history recording the patch and ExecuteInference on model-chat.
- Visibility was done on 2026-09-27 and proven live.
- The GPU lease was done on 2026-09-27 and proven live.
- Titles share the model-chat queue.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence directly defines agents as a new workload kind neither stateless microservices nor run-to-completion batch jobs, and the claim repeats only that.
- **FAIL** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence supports the traits, but the claim bundles four distinct characteristics—accumulating state, needing isolation, calling out, and burning money—into one claim.
- **PASS** AX provides three small primitives that handle agent workloads declaratively.
  - The quoted sentence states that AX gives three small primitives handling all of that declaratively, and the claim repeats that purpose without adding a number or condition.
- **PASS** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table row pairs Task with running untrusted agent code in an isolated sandbox with CPU/memory limits, and the claim asserts only that pairing and purpose.
- **PASS** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table row pairs Workspace with pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm, and the claim asserts only that.
- **PASS** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The table row pairs Model with configuring which LLM the platform itself uses with credentials from a Kubernetes secret, and the claim asserts only that.
- **PASS** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them.
  - The table row pairs Gateway with deciding reachable hosts and injecting credentials without the agent seeing them, and the claim asserts only that.
- **FAIL** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact. — unsupported, unfaithful
  - The evidence gives the pause-and-resume function but presents ax suspend and ax resume as ax commands, not as primitives, so the claim adds an unsupported classification.
- **FAIL** AX provides the ax ssh primitive to shell into a running agent to see what it is doing. — unsupported, unfaithful
  - The evidence gives shelling into a running agent but presents ax ssh as an ax command, not as a primitive, so the claim adds an unsupported classification.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not atomic, not standalone
  - The quote supports both parts, but the claim bundles manifest expression and single-command creation and uses the context-dependent subject 'Everything' instead of naming the subject in full.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence lists Quickstart's purpose as running an Antigravity agent locally, keeping its Gemini key outside the sandbox, and checking sandbox visibility, and the claim restates exactly those purposes as one guide purpose.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to remote GKE, and the claim restates that walkthrough exactly.
- **PASS** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence describes AX Studio for setting up AX locally and starting, watching, and shelling into tasks from a local web app, and the claim states the same uses without adding detail.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence says Concepts teaches what a `Task`, `Workspace`, and `Model` each do and how a task moves through phases and conditions, and the claim restates that teaching purpose.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The evidence says Manifests covers writing your own YAML with an annotated example of every kind, and the claim restates that purpose faithfully.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence says Sandbox shows what the runner does on boot and what a command can rely on, namely metadata server, guest services, and environment, and the claim preserves those items.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence says Runners explains the control-plane and task-container contract and building a replacement runner image, and the claim restates both parts of that purpose.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence says Sessions covers associating multi-turn tasks with one `sessionId` and bringing your own session storage, and the claim states the same purpose.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence says Networking covers reaching a running task through the atenet router from the cluster, laptop, or a gRPC client, and the claim restates those access routes.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence says Observability covers collecting ax-server logs, metrics, traces, and events and configuring where they go, and the claim states the same purpose.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The evidence says Architecture explains how the control plane fits together plus the API reference, and the claim restates that purpose.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence lists building and running AX from source, running the end-to-end tour, and testing changes, and the claim restates those development purposes.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence says Roadmap shows planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim restates that showing purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The comment lists multi-document YAML, file, URL and stdin, matching the claim, but accepting inputs is behaviour rather than purpose.
- **FAIL** ax get tasks lists all tasks. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither the ax get tasks command nor listing, and the claim adds 'all'.
- **FAIL** ax get tasks -a my-atespace lists tasks in another atespace. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither the -a flag nor listing in another atespace.
- **FAIL** ax get task task123 shows the full spec and live status of the task as YAML. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither the command nor full spec, live status or YAML output.
- **FAIL** ax describe task task123 shows human-readable detail of the task. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither the describe command nor human-readable detail.
- **FAIL** ax suspend task task123 checkpoints actor state and pauses the task. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither suspension nor checkpointing actor state.
- **FAIL** ax resume task task123 resumes a suspended task. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither the resume command nor resuming a suspended task.
- **FAIL** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither promotion, copying bindings, the prod context nor resuming there.
- **FAIL** ax delete task task123 deletes the task. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' heading, which states neither the delete command nor deletion of the task.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported, unfaithful
  - The heading supports shelling into a running sandbox but not the interactive form or the spec.debug: true requirement, which the claim adds.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported, unfaithful
  - The heading supports shelling into a running sandbox but not the -- ls -la /workspace one-off form or its contrast with an interactive shell.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported, unfaithful
  - The heading supports shelling into a running sandbox but not the -- python3 main.py one-off form, which the claim adds.
- **FAIL** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence says the three resource types follow the same pattern but does not itself specify get/describe/delete, though the examples in the section do.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported, unfaithful
  - The quoted command alone does not show the NAME, ATESPACE, GIT-REPOS and MCP-SERVERS columns, which appear only in the following header lines.
- **FAIL** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — wrong kind (should be Behaviour)
  - The quoted header exactly lists those columns, but reporting output columns is behaviour of the listing, not a definition of a term.
- **PASS** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
  - The command itself names the describe action and workspace, supporting that it shows detail for that named workspace in context.
- **PASS** ax delete workspace default-workspace deletes the workspace named default-workspace.
  - The command itself names the delete action and workspace, supporting that it deletes that named workspace.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported, unfaithful
  - The quoted command alone does not show columns, and the claim omits ATESPACE while presenting NAME and EGRESS-RULES as the column set.
- **FAIL** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES. — wrong kind (should be Behaviour)
  - The quoted header exactly lists NAME, ATESPACE and EGRESS-RULES, but reporting output columns is behaviour, not a definition of a term.
- **PASS** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
  - The command itself names the describe action and gateway, supporting that it shows detail for that named gateway in context.
- **PASS** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
  - The command itself names the delete action and gateway, supporting that it deletes that named gateway.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported, unfaithful
  - The quoted command alone does not show the NAME, ATESPACE, PROVIDER and MODEL columns, which appear only in the following header lines.
- **FAIL** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL. — wrong kind (should be Behaviour)
  - The quoted header exactly lists those columns, but reporting output columns is behaviour, not a definition of a term.
- **PASS** ax describe model default-model shows the detail of the model named default-model.
  - The command itself names the describe action and model, supporting that it shows detail for that named model in context.
- **PASS** ax delete model default-model deletes the model named default-model.
  - The command itself names the delete action and model, supporting that it deletes that named model.
- **FAIL** The following commands handle environment and connection plumbing for AX. — wrong kind (should be Behaviour)
  - The quoted heading labels the following commands as environment and connection plumbing, but it is a grouping label rather than a purpose statement.
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported, unfaithful
  - The quoted command shows the --server-image flag but not creation or resumption of a local Kind, Substrate and AX cluster.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported, unfaithful
  - The quoted command alone does not state checking local environment, Substrate and AX health.
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported, unfaithful
  - The quoted command alone does not state that stopping keeps state.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported, unfaithful
  - The quoted command alone does not state destruction of the environment or cleanup of owned context.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The quoted commands alone do not state the active Kubernetes cluster scope, and the claim combines two distinct install and uninstall behaviours.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The quoted commands alone do not state the active Kubernetes cluster scope, and the claim combines two distinct install and uninstall behaviours.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported, unfaithful
  - The quoted bare ax ctx command alone does not state listing kube contexts or active AX tunnel status.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported, unfaithful
  - The quoted ax ctx <name> command alone does not state switching the active Kubernetes context in kubeconfig.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported, unfaithful
  - The quoted command alone does not state background tunnels or that state lives in ~/.ax/tunnels.
- **FAIL** ax tunnel stop stops background tunnels. — unsupported, unfaithful
  - The command name and object support stopping tunnels, but the section gives no comment and the claim adds the background-tunnel qualifier.
- **PASS** ax version shows the AX version.
  - The ax version command name supports showing the version, with no extra detail added beyond the command itself.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context, which is exactly what the claim asserts.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters causes `ax` to resolve and tunnel to that cluster's control plane in the background, matching the claim.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The quoted evidence is only the bare `kubectx staging-cluster` invocation and does not state that it sets the active Kubernetes context, which the claim adds.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The quoted evidence is only the bare `ax get tasks` invocation and does not state that it retrieves tasks from the currently targeted cluster, which the claim adds.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - The quoted evidence is only the bare `kubectx prod-cluster` invocation and does not state that it sets the active Kubernetes context, which the claim adds.
- **FAIL** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context. — unsupported, unfaithful
  - The quoted evidence is only the `ax --context=dev-cluster get tasks` invocation and does not state that it targets dev-cluster without switching the active context, which the claim adds.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The evidence lists --atespace as the Atespace scope for the command with default `default`, and the claim restates only that scope and default.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The evidence lists --namespace as the Kubernetes namespace where AX is installed with default `ax-system`, and the claim restates only that namespace and default.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The evidence lists --context as the Kubernetes context to target with default active `kubectx` / `current-context`, and the claim restates only that target and default.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The evidence lists --server as the control plane address bypassing auto-detection with default derived from kube context or `$AX_SERVER`, and the claim restates only that address, bypass, and default.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - The evidence gives several distinct trace behaviours including printing, RPC traceparent, OTLP export, and the without-it behaviour, and the claim bundles all of them into one assertion, so it is not atomic although each part is supported and faithful.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The evidence states that without --trace the CLI sends no trace context and ax-server samples on its own, and the claim restates only that conditional behaviour.

**Missed**
- -a is the short form of --atespace.
- -n is the short form of --namespace.
- The --trace flag defaults to off.

