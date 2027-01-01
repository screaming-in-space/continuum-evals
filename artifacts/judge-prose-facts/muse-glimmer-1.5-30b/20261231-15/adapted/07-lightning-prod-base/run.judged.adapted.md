# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The evidence states concurrency 2 fixed today after 100 against 1 slot, and the claim repeats that status exactly.
- **PASS** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.
  - The evidence gives concurrency 100 and fixed today because records had queued behind extractions, which the claim preserves.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The evidence gives 2 for embedding fixed today and 100 for the rest, matching the claim's concurrency split.
- **FAIL** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests. — not atomic
  - The evidence gives the started counts, 761 failures, uncapped arrival on loading, and no parallel gain, but the claim bundles several distinct assertions into one.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The evidence states the context sweep takes 100 per 15 minutes and repair takes about 2 hours for this backlog, as claimed.
- **FAIL** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio. — not atomic
  - The evidence gives concurrency 100, chat-perf's 4 slots, and bursts beyond 4 queuing in LM Studio, but these are separate assertions bundled together.
- **FAIL** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply. — not atomic
  - The evidence gives concurrency 100, the same 4 slots, and a title waiting in the same line as a reply, but the claim bundles separate concurrency, shared-capacity, and waiting assertions.
- **FAIL** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in. — unsupported, unfaithful, not atomic
  - The evidence marks risk 1 for the model rather than stating 1 slot, so the claim misreads the risk label as a slot count.
- **FAIL** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card. — unsupported, unfaithful, not atomic
  - The evidence separates low risk today from the preflight loading models during a benchmark, so the claim's causal low-usage explanation is not stated.
- **PASS** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
  - The evidence gives concurrency 4 sized to the embedder and built with the capacity set on 2026-09-27, matching the claim.
- **PASS** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
  - The evidence gives concurrency 2 sized to the embedder and built on 2026-09-28, matching the claim.
- **FAIL** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue. — not atomic
  - The evidence gives the shared embedder caps, uncapped chat-turn recall, no measurement, and the proposed queue-or-lease fix, but the claim bundles current design, measurement status, and a future fix.
- **PASS** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
  - The evidence gives concurrency 4, built with the capacity set on 2026-09-27, and no model call, matching the claim.
- **FAIL** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them. — not atomic
  - The evidence gives concurrency 100, each chat turn holding a slot for its whole reply, and the stated hundred-chat consequence, but the claim bundles several separate assertions.

**Missed**
- The workers are Swarm for most queues, Swarm (model) for recall and evaluation, Swarm (ingest) for ingest, and Events for messaging.
- In the context queue, the slow work is ExtractFacts, a Lightning call taking 5 to 20 seconds and up to 5 minutes, with no fast work now.
- In the context-record queue, RecordFacts is the fast work and there is no slow work.
- In the projection queues, Embed for entries and facts is compute-bound and the orphan sweep runs up to 10 minutes, while Qdrant and FalkorDB writes, marking projected, and the drift query are the fast work.
- In the projection backlog, the sweeps wait behind the bulk.
- In the inference queue, ExecuteInference is a streamed chat-model call of up to 5 minutes and the rest are local activities.
- In the chat queue, GenerateResponse and the title are model calls while purge activities are the fast work.
- In the agent queue, CallLlm and tools that ingest documents are the slow work, while other tools are the fast work.
- In the sessions queue, RunTurn is a Claude Code CLI turn of up to 20 minutes and Preflight is the fast work, with the GPU lease noted as the context for model loading.
- In the recall queue, RecallCommand is the bot's /recall, one embedding call then the stores, with no fast work.
- In the evaluation queue, an experiment's retrieval per trial is one query embedding then the stores, each trial's answer runs on model-chat one at a time per experiment, the trace retention sweep is one DELETE batch per activity, and the sweep sits on evaluation rather than maintenance because maintenance's worker is built inside Continuum.Workflows.Projection.
- In the ingest queue, IngestCommand is the bot's /ingest download and split while RememberCommand is a few Postgres writes.
- In the messaging queue, AwaitChatReply polls Postgres every 500 ms for up to 15 minutes, while deliveries, catch-up, and SendSessionReply are the fast work.
- Workflow tasks are not the problem anywhere because they are short and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2. — unsupported, unfaithful
  - The evidence says only that embeddings are on their own queue capped at embedder capacity, while the claim adds the queue name projection-embed and the config value 2.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The evidence does not mention Continuum:Projection:MaxConcurrentEmbeddings, the value 2, or entries and facts.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful, not atomic
  - The evidence does not mention Workflow.Patched, absence of schedule-to-close, or waiting behind a bulk.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The evidence states the context sweep batch size is 2,000, which is exactly what the claim asserts.
- **FAIL** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — unsupported, unfaithful
  - The evidence states the scheduler update behaviour but not the added consequence that a changed sweep reaches it.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unsupported, unfaithful, not atomic
  - The evidence mentions only a maintenance queue for the sweeps, not repairs starting on projection by name.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unsupported, unfaithful
  - The evidence mentions replacing the poll with a signal but not ChatReplyReady or the conversation workflow named in the prompt.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful, not atomic
  - The evidence mentions only the poll-to-signal replacement, not durable timers, the 10-second typing activity, short recording activity, or the patch name.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unsupported, unfaithful
  - The evidence mentions a 4-slot model-chat queue but not chat-perf as the source or ModelQueues.Continuum:Workers:ModelChatConcurrency.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unsupported, unfaithful
  - The evidence mentions one worker serving activities but not composition by the Swarm Worker's host or the registration reason.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful
  - The evidence does not mention titles being scheduled after replies or waiting behind them.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The evidence mentions only ops queues and ops_sweep replacing hand-run polls, not DescribeTaskQueue fields, exit 1, or reconcile sweep execution.
- **FAIL** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility. — wrong kind (should be Behaviour)
  - The evidence states queue visibility is provided through ops queues and ops_sweep replacing hand-run polls, matching the claim.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence says GPU lease commands are available via MCP but does not give the specific continuum lease subcommands or lease_* names.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful, not atomic
  - The evidence mentions only ownership enforcement in general, not load/unload/restart refusal or the preflight busy report.
- **FAIL** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — not atomic
  - The evidence gives the full projection-embed queue, cap, scope, patch, no schedule-to-close, and bulk reason stated in the claim.
- **FAIL** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — not atomic
  - The evidence gives both the raised 2,000 batch and the scheduler update behaviour with its consequence.
- **FAIL** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name. — not atomic
  - The evidence gives the maintenance queue move, both schedules starting there, live read-back, and repairs on projection by name.
- **FAIL** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter. — not atomic
  - The evidence gives the signal, destination, timers, typing activity, short activity, patch, no held slot, and staying in the chat workflow.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic
  - The evidence gives the model-chat cap and config, activities, patch, single worker, host composition, reason, and title ordering.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic, wrong kind (should be Behaviour)
  - The evidence gives the ops queues data source and exit behaviour, ops sweep execution, replacement of hand-run polls, and SDK metrics path.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic
  - The evidence gives the lease commands, MCP names, refusal while another owner holds gpu, and preflight busy report stated in the claim.

**Missed**
- Projection was already live, and the context sweep's live schedule was checked to carry 2,000.
- Step 1's ingestion workflow is intended long-term to embed a source's sections in batches rather than one workflow each.
- Messaging was built 2026-09-27 but not yet run live, and no slot is held while a model writes.
- Chat-model calls were done 2026-09-27 and proven live at 12:00 with four Gateway inferences recording the patch and ExecuteInference on model-chat.
- Visibility and the GPU lease were done 2026-09-27 and proven live.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states agents are a new workload kind that is neither stateless microservices nor run-to-completion batch jobs, and the claim reproduces that definition without addition.
- **FAIL** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence lists agents accumulating state, needing isolation, calling APIs and tool servers, and risking runaway cost, but the claim bundles those four distinct characteristics into one assertion.
- **FAIL** AX provides three small primitives that handle agent workloads declaratively. — wrong kind (should be Behaviour)
  - The evidence says AX gives three small primitives handling all of that declaratively, and the claim restates that provision for agent workloads without adding a condition.
- **PASS** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table evidence pairs running untrusted agent code in an isolated sandbox with CPU/memory limits with the Task primitive, and the claim states only that purpose.
- **PASS** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table evidence pairs pre-wiring Git repos, MCP servers, and skill packages so agents start warm with the Workspace primitive, and the claim states only that purpose.
- **PASS** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The table evidence pairs configuring the platform LLM with credentials from a Kubernetes secret with the Model primitive, and the claim states only that purpose.
- **FAIL** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them. — not atomic
  - The evidence gives host-reach control and credential injection without the agent seeing credentials, but the claim bundles those two distinct Gateway capabilities into one assertion.
- **FAIL** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact. — unsupported, unfaithful
  - The evidence gives only the pause and resume purpose without naming the commands as primitives, while the claim adds that they are AX-provided primitives.
- **FAIL** AX provides the ax ssh primitive to shell into a running agent to see what it is doing. — unsupported, unfaithful
  - The evidence gives only the shell-into-agent purpose without naming ax ssh as a primitive, while the claim adds that it is an AX-provided primitive.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not atomic, not standalone
  - The evidence joins expression as ax.io/v1alpha1 manifests with creation by a single command into one sentence, but the claim bundles two distinct design facts under the vague subject Everything.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence gives the Quickstart reading purpose as running an Antigravity coding agent locally, keeping its Gemini API key outside the sandbox, and checking sandbox visibility, and the claim restates exactly that purpose.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence gives the Local Installer reading purpose as walking through ax local, ax ctx, ax install, and promoting tasks unchanged from local Kind to remote GKE, and the claim restates exactly that purpose.
- **PASS** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence gives the AX Studio purpose as setting up AX locally and starting, watching, and shelling into tasks from a local web app, and the claim restates exactly that purpose.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence gives the Concepts reading purpose as learning what Task, Workspace, and Model do and how tasks move through phases and conditions, and the claim restates exactly that purpose.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The evidence gives the Manifests reading purpose as writing YAML with an annotated example of every kind, and the claim restates exactly that purpose.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence gives the Sandbox reading purpose as seeing runner boot behavior and command-reliable metadata server, guest services, and environment, and the claim restates exactly that purpose.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence gives the Runners reading purpose as understanding the control-plane and task-container contract and building a replacement runner image, and the claim restates exactly that purpose.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence gives the Sessions reading purpose as associating multi-turn tasks with one sessionId and bringing custom session storage, and the claim restates exactly that purpose.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence gives the Networking reading purpose as reaching a running task through the atenet router from the cluster, laptop, or gRPC client, and the claim restates exactly that purpose.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence gives the Observability reading purpose as collecting ax-server logs, metrics, traces, and events and configuring destinations, and the claim restates exactly that purpose.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The evidence gives the Architecture reading purpose as understanding how the control plane fits together plus the API reference, and the claim restates exactly that purpose.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence gives the Development reading purpose as building and running AX from source, running the end-to-end tour, and testing changes, and the claim restates exactly that purpose.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence gives the Roadmap reading purpose as seeing planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim restates exactly that purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The evidence comment lists multi-document YAML, file, URL, or stdin for create, matching the claim's input types, and this is what the command does rather than why it exists.
- **FAIL** ax get tasks lists all tasks. — unsupported, unfaithful
  - The quoted evidence is only the '# Tasks' header and does not state listing, while the claim adds 'all tasks' beyond the section's bare '# list' comment.
- **FAIL** ax get tasks -a my-atespace lists tasks in another atespace. — unsupported
  - The quoted evidence is only the '# Tasks' header, but the section line itself states listing in another atespace with -a my-atespace, matching the claim.
- **FAIL** ax get task task123 shows the full spec and live status of the task as YAML. — unsupported
  - The quoted evidence is only the '# Tasks' header, but the section comment states full spec plus live status as YAML, matching the claim.
- **FAIL** ax describe task task123 shows human-readable detail of the task. — unsupported
  - The quoted evidence is only the '# Tasks' header, but the section comment states human-readable detail, matching the claim.
- **FAIL** ax suspend task task123 checkpoints actor state and pauses the task. — unsupported
  - The quoted evidence is only the '# Tasks' header, but the section comment states checkpoint actor state and pause, matching the claim.
- **FAIL** ax resume task task123 resumes a suspended task. — unsupported
  - The quoted evidence is only the '# Tasks' header, but the section comment states resume a suspended task, matching the claim.
- **FAIL** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there. — unsupported
  - The quoted evidence is only the '# Tasks' header, but the section comment states copying the task and what it binds to the prod kube context cluster and resuming there, matching the claim.
- **FAIL** ax delete task task123 deletes the task. — unsupported
  - The quoted evidence is only the '# Tasks' header and does not name the delete command, although the section's delete verb supports the deletion claim.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported
  - The quoted evidence is only the shell heading and does not state interactive shell or spec.debug, but the section comment states both, matching the claim.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported
  - The quoted evidence is only the shell heading, but the section comment and -- pattern support a one-off command in the sandbox rather than an interactive shell.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported
  - The quoted evidence is only the shell heading, but the section's -- python3 main.py example supports running that one-off command in the sandbox.
- **PASS** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks.
  - The quoted evidence directly states workspaces, gateways, and models follow the same pattern, and the following section shows the same get/describe/delete pattern as tasks.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported
  - The quoted evidence is only the command and does not show the columns, but the section header lists exactly NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
- **FAIL** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — wrong kind (should be Design)
  - The quoted header directly lists NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS, matching the claim about the table's parts.
- **PASS** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
  - The quoted command itself names describe for the named workspace, supporting that it shows its detail, and the claim adds nothing beyond that.
- **PASS** ax delete workspace default-workspace deletes the workspace named default-workspace.
  - The quoted command itself names delete for the named workspace, supporting deletion, and the claim adds nothing beyond that.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported, unfaithful
  - The quoted evidence is only the command and does not show columns, and the claim omits ATESPACE from the section header, implying only NAME and EGRESS-RULES.
- **FAIL** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES. — wrong kind (should be Design)
  - The quoted header directly lists NAME, ATESPACE, and EGRESS-RULES, matching the claim about the table's parts.
- **PASS** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
  - The quoted command itself names describe for the named gateway, supporting that it shows its detail, and the claim adds nothing beyond that.
- **PASS** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
  - The quoted command itself names delete for the named gateway, supporting deletion, and the claim adds nothing beyond that.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported
  - The quoted evidence is only the command and does not show the columns, but the section header lists exactly NAME, ATESPACE, PROVIDER, and MODEL.
- **FAIL** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL. — wrong kind (should be Design)
  - The quoted header directly lists NAME, ATESPACE, PROVIDER, and MODEL, matching the claim about the table's parts.
- **PASS** ax describe model default-model shows the detail of the model named default-model.
  - The quoted command itself names describe for the named model, supporting that it shows its detail, and the claim adds nothing beyond that.
- **PASS** ax delete model default-model deletes the model named default-model.
  - The quoted command itself names delete for the named model, supporting deletion, and the claim adds nothing beyond that.
- **FAIL** The following commands handle environment and connection plumbing for AX. — not standalone
  - The quoted heading directly gives environment and connection plumbing as the grouping's purpose, but 'the following commands' is deictic and cannot be read alone without the list.
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported
  - The quoted evidence is only the command with its flag and does not state Kind, Substrate, or AX creation/resumption, but the section comment states all of that, matching the claim.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported
  - The quoted evidence is only the command and does not state what is checked, but the section comment states local environment, Substrate, and AX health, matching the claim.
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported
  - The quoted evidence is only the command and does not state keeping state, but the section comment states stopping while keeping state, matching the claim.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported
  - The quoted evidence is only the command and does not state destruction or context cleanup, but the section comment states both, matching the claim.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, not atomic
  - The quoted evidence is only the combined command names without the explanatory comment, and the claim makes two separate install and uninstall assertions rather than one.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, not atomic
  - The quoted evidence is only the combined command names without the explanatory comment, and the claim makes two separate install and uninstall assertions rather than one.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported
  - The quoted evidence is only the bare command and does not state listing contexts or tunnel status, but the section comment states both, matching the claim.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported
  - The quoted evidence is only the command with placeholder and does not state switching the active context in kubeconfig, but the section comment states that, matching the claim.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported
  - The quoted evidence is only the command and does not state background tunnels or the ~/.ax/tunnels state location, but the section comment states both, matching the claim.
- **PASS** ax tunnel stop stops background tunnels.
  - The quoted command itself names stop for tunnels, supporting stopping background tunnels, and the claim adds nothing beyond that implication.
- **PASS** ax version shows the AX version.
  - The quoted command itself names version, supporting showing the AX version, and the claim adds nothing beyond that implication.

**Missed**
- ax create is shown with -f examples/simple.yaml as an example file input.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence states that `ax` follows your active Kubernetes context, and the claim asserts exactly that behaviour.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters causes `ax` to resolve and tunnel to that cluster's control plane in the background, and the claim restates that same behaviour.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The evidence gives only the bare command `kubectx staging-cluster` with no statement of its effect, while the claim asserts that it sets the active Kubernetes context to staging-cluster.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The evidence gives only the bare command `ax get tasks` with no statement about retrieval or cluster targeting, while the claim asserts that it retrieves tasks from the currently targeted cluster.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - The evidence gives only the bare command `kubectx prod-cluster` with no statement of its effect, while the claim asserts that it sets the active Kubernetes context to prod-cluster.
- **FAIL** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context. — unsupported, unfaithful
  - The evidence gives only the bare command `ax --context=dev-cluster get tasks` without any statement about switching, while the claim asserts both targeting dev-cluster and not switching the active context.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The evidence gives --atespace as Atespace scope with default `default` and the claim asserts only that setting and default, so it is sound in content despite using Rule for a behavioural description.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The evidence gives --namespace as the Kubernetes namespace where AX is installed with default `ax-system` and the claim asserts only that setting and default, so it is sound in content despite using Rule for a behavioural description.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The evidence gives --context as the Kubernetes context to target with default active `kubectx` / `current-context` and the claim asserts only that setting and default, so it is sound in content despite using Rule for a behavioural description.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The evidence gives --server as control plane address bypassing auto-detection with default derived from kube context or `$AX_SERVER` and the claim asserts only that, so it is sound in content despite using Rule for a behavioural description.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - The evidence gives multiple distinct --trace behaviours plus the without-it behaviour and the claim bundles all of them into one assertion, so it is supported and faithful but not atomic.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The evidence states that without --trace the CLI sends no trace context and ax-server samples on its own and the claim asserts only that behaviour, so it is sound in content despite using Rule for a behavioural description.

