# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `swift-qwen4-35b-a3b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The row gives concurrency **2** '(fixed today; was 100 against 1 slot)', which is exactly what the claim states, as one answer about the setting's history.
- **FAIL** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions. — not atomic
  - Both halves are in the row (concurrency 100; risk '**fixed today** (records had queued behind extractions)'), but a configuration number and a separate risk-status answer were merged into one claim.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The row states '**2 for embedding** (fixed today), 100 for the rest', and the claim restates that setting without adding or strengthening anything.
- **FAIL** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests. — not atomic
  - Every element — 761 entry and 77 fact projections started while the embedder was unloaded, 761 failed, and retries and sweeps arriving uncapped against an embedder that gains nothing from parallel requests — is in the risk cell, though the incident's size and the forecast about when it loads are two different answers.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The text says 'Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog', giving both the figure and its reason, which the claim keeps.
- **FAIL** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio. — not atomic
  - Concurrency 100, chat-perf's 4 slots and 'a burst beyond 4 queues in LM Studio' are all in the row, but they answer two questions (the setting and the hazard it creates).
- **FAIL** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply. — not atomic, not standalone
  - The numbers are present, but 'the same 4 slots' is a dangling reference to chat-perf's slots that a reader of this claim alone cannot resolve, and the concurrency and the hazard are two answers.
- **FAIL** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in. — not atomic
  - The row gives 100 and '**1** for the model; tool calls are mixed', so nothing is added, but the setting and the hazard are bundled.
- **FAIL** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card. — unsupported, unfaithful, not atomic
  - The row calls the risk 'low today' and separately notes the preflight can load models while a benchmark holds the card; the claim converts 'low risk' into 'low usage' and adds a 'because' the text never gives.
- **PASS** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
  - The row states '**4**, sized to the embedder' and 'built with the capacity set (2026-09-27)', matching the claim exactly.
- **PASS** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
  - The row states '**2**, sized to the embedder' and 'built 2026-09-28'; the claim asserts less than the evidence by omitting the model-chat detail.
- **FAIL** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue. — not atomic
  - The shared-cap architecture, the uncapped chat recall, 'measured nowhere' and the chosen fix (one embedding queue or an embedder lease, not a cap per queue) are all in the cell, but they are architecture, status and a decision rolled into one claim.
- **PASS** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
  - The row gives '**4**' and 'built with the capacity set (2026-09-27); no model call on it', which the claim restates.
- **FAIL** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them. — not atomic
  - Concurrency 100, the slot-holding mechanism and the conditional 'would take every slot, and agents' messages and catch-up would wait behind them' are all in the row and the condition is preserved, but the setting and the hazard are two answers.

**Missed**
- Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.
- Worker per queue: Swarm for context, context-record, projection, inference, chat, agent and sessions; Events for messaging; 'Swarm (model)' for recall and evaluation; 'Swarm (ingest)' for ingest.
- The slow activities and their bounds: ExtractFacts is a Lightning call of 5-20 s up to 5 min; ExecuteInference is a streamed chat-model call up to 5 min; RunTurn is a Claude Code CLI turn up to 20 min; AwaitChatReply polls Postgres every 500 ms up to 15 min; the projection orphan sweep runs up to 10 min.
- The fast-activity split per queue: context has none now; inference's other activities are local; chat's fast work is purge activities; messaging's fast work is deliveries, catch-up and SendSessionReply; ingest's fast work is RememberCommand, a few Postgres writes.
- In evaluation, each trial's answer runs on `model-chat`, one at a time per experiment.
- Decision: the trace retention sweep sits on `evaluation` rather than `maintenance`, because maintenance's worker is built inside `Continuum.Workflows.Projection`.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2. — unsupported, unfaithful
  - The evidence says only that projection embeddings are on their own queue capped at the embedder's capacity; the claim adds the queue name projection-embed and the setting Continuum:Projection:MaxConcurrentEmbeddings=2, which the quote never states.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The quoted sentence mentions no setting name, no value of 2, and no 'entries and facts' scope, all of which the claim asserts.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful
  - The evidence says nothing about Workflow.Patched, schedule-to-close, or waiting behind a bulk, so none of the claim's content is supported by it.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The evidence states the context sweep's batch size is 2,000, which is exactly what the claim asserts.
- **PASS** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
  - The evidence states the scheduler now updates an existing schedule to the current definition so a changed sweep reaches it, matching the claim.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unsupported, unfaithful, not atomic
  - The evidence only says the reconcile and orphan sweeps run on a maintenance queue; the claim adds that repairs start on projection by name, which the quote does not state.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unsupported, unfaithful
  - The evidence supports only that the poll was replaced with a signal; the target (ChatReplyReady to the conversation workflow named in the prompt) is not in the quote.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful
  - The quoted sentence gives no signal name, no durable-timer/typing-activity detail and no patch gate, all of which the claim asserts.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unsupported, unfaithful
  - The evidence gives the 4-slot cap but never names chat-perf or the setting Continuum:Workers:ModelChatConcurrency, which the claim asserts.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unsupported, unfaithful
  - The evidence says one worker serves all activities but says nothing about the Swarm Worker's host composing it or the registration rule offered as the reason.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful
  - The quote is only about the queue cap and one worker; it says nothing about titles being scheduled after replies and waiting behind them.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful
  - The evidence mentions only ops queues, ops_sweep and replacing hand-run polls; DescribeTaskQueue, the fields read, the exit-1 condition and the MCP scopes are all additions.
- **PASS** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility.
  - The evidence states visibility comes through ops queues and ops_sweep, replacing hand-run polls, which is what the claim says.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence says GPU lease commands exist over MCP with ownership enforcement, but never names the take|release|list commands or the lease_* MCP tools.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful, not atomic
  - 'Ownership enforcement' does not state that loads, unloads and restarts refuse, nor that the session preflight reports the lease busy, both of which the claim asserts.
- **PASS** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.
  - The quote states the queue name, the cap setting and value, the patch gate, the absence of schedule-to-close and its reason, all as the claim asserts.
- **PASS** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
  - The claim reproduces the quoted sentence's two assertions with no additions.
- **PASS** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name.
  - The quote gives the move to a maintenance queue, the read-back from the live schedule and repairs on projection by name, exactly as claimed.
- **FAIL** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter. — not atomic
  - Every element of the claim appears in the quote, but the quote also carries a separate decision (the turn staying in the chat workflow rather than a child, with its reason) that is bundled in.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic
  - The quote states the queue, cap and setting, the patch gate, the four activities, the worker composition and the title ordering, as the claim asserts, but these are several distinct facts bundled into one claim.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic
  - The claim matches the quote's content on ops queues, ops_sweep and the OpenTelemetry metrics, but combines three separate assertions into one.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic
  - The quote gives the lease commands, the refusal while another owner holds gpu and the preflight report, but they are three assertions rather than one.

**Missed**
- Status: the signal-based chat reply change was built 2026-09-27 but is not yet run live.
- Status: the projection-embed queue, maintenance-queue move, model-chat queue and queue visibility work are recorded as done/proven live on 2026-09-27, with the model-chat change proven live at 12:00 (four Gateway inferences, each history recording the patch and ExecuteInference on model-chat).
- Status: the live context schedule was checked and carries the 2,000 batch.
- Intent: long term, step 1's ingestion workflow will embed a source's sections in batches instead of one workflow per section.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states verbatim that agents are a new kind of workload, neither stateless microservices nor run-to-completion batch jobs, and the claim asserts exactly that classification with no addition.
- **PASS** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
  - The evidence lists the four traits of agent workloads (accumulate state, strict isolation, calling model APIs and tool servers, burning money in a loop) and the claim repeats them without adding cause or certainty.
- **FAIL** AX provides three small primitives that handle agent workloads declaratively. — wrong kind (should be Behaviour)
  - The evidence says AX gives you three small primitives that handle 'all of that' declaratively, i.e. what AX provides; the claim paraphrases 'all of that' as 'agent workloads', which is fair, but the assertion is a provision statement rather than a purpose.
- **PASS** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The quoted 'you want to' cell ('run untrusted agent code in an isolated sandbox with CPU/memory limits') is the row paired with **`Task`** in the table, so the claim correctly states what Task is for; the quoted fragment itself omits the primitive name.
- **PASS** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The quoted row ('pre-wire Git repos, MCP servers, and skill packages so every agent starts warm') is the row paired with **`Workspace`**, matching the claim's statement of that primitive's purpose.
- **PASS** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The quoted row ('configure which LLM the platform itself uses, with credentials from a Kubernetes secret') is the row paired with **`Model`**, and the claim repeats it including the 'platform itself' qualifier.
- **PASS** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them.
  - The quoted row ('decide which hosts an agent can reach, and inject credentials without the agent ever seeing them') is the row paired with **`Gateway`**, so the claim states that primitive's purpose as given.
- **PASS** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact.
  - The evidence gives the want 'pause an idle agent and resume it later with its /workspace intact' paired with `ax suspend` / `ax resume`; the claim's added word 'primitives' is loose (the text reserves 'three small primitives' for the manifests) but the substance matches.
- **PASS** AX provides the ax ssh primitive to shell into a running agent to see what it is doing.
  - The evidence gives the want 'shell into a running agent to see what it is doing' paired with `ax ssh`, which is what the claim asserts, again with 'primitives' as the claim's own loose wording.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not atomic
  - The evidence says everything is expressed as `ax.io/v1alpha1` manifests and created with a single command; the wording is right but it bundles two different assertions (how things are represented vs. how they are created).

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The table row gives the Quickstart's stated purpose verbatim and the claim restates it as the guide's purpose without adding anything.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists exactly `ax local`, `ax ctx`, `ax install` and promoting tasks from local Kind to remote GKE, which the claim reproduces.
- **PASS** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The row's purpose text matches, and the claim's framing ('AX Studio is used to…') asserts no more than the listed setup, start, watch and shell-into uses.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence states the Concepts guide covers `Task`, `Workspace`, `Model` and task phases and conditions, exactly as the claim says.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The evidence says the Manifests guide is for writing your own YAML with an annotated example of every kind, which the claim repeats.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence gives the Sandbox guide's purpose as showing boot behaviour and what a command can rely on (metadata server, guest services, environment), matching the claim.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence states the Runners guide covers the control plane/task container contract and building a replacement runner image, as the claim asserts.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence says the Sessions guide is about associating multi-turn tasks with one `sessionId` and bringing your own session storage, which the claim mirrors.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence lists reaching a running task via the atenet router from the cluster, laptop, or a gRPC client, exactly as claimed.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence states the Observability guide covers collecting ax-server's logs, metrics, traces and events and configuring where they go, as the claim says.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The evidence gives the Architecture guide's purpose as understanding how the control plane fits together plus the API reference, and the claim adds nothing further.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence states the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes, matching the claim.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence gives the Roadmap guide's purpose as seeing planned milestones across core specs, actor architecture, agentic environments and governance, as the claim states.

**Missed**
- The AX Studio entry is an external link to the agentexecutor/studio GitHub repository, not a document inside this repo's docs folder.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The comment lists multi-document YAML, file, URL, or stdin as accepted input, which is what ax create does, so the content is right but it describes behaviour rather than purpose.
- **FAIL** ax get tasks lists all tasks. — unsupported, unfaithful
  - The quoted evidence is only the section comment '# Tasks', which says nothing about what ax get tasks does or that it lists all tasks.
- **FAIL** ax get tasks -a my-atespace lists tasks in another atespace. — unsupported, unfaithful
  - The evidence '# Tasks' contains neither the -a flag nor any statement about listing tasks in another atespace.
- **FAIL** ax get task task123 shows the full spec and live status of the task as YAML. — unsupported, unfaithful
  - The evidence '# Tasks' is a bare heading and does not mention full spec plus live status as YAML.
- **FAIL** ax describe task task123 shows human-readable detail of the task. — unsupported, unfaithful
  - The evidence '# Tasks' does not mention ax describe or human-readable detail.
- **FAIL** ax suspend task task123 checkpoints actor state and pauses the task. — unsupported, unfaithful
  - The evidence '# Tasks' says nothing about suspending or checkpointing actor state.
- **FAIL** ax resume task task123 resumes a suspended task. — unsupported, unfaithful
  - The evidence '# Tasks' does not mention resuming suspended tasks.
- **FAIL** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there. — unsupported, unfaithful
  - The evidence '# Tasks' contains nothing about promoting, copying bindings, or the kube context cluster.
- **FAIL** ax delete task task123 deletes the task. — unsupported, unfaithful
  - The evidence '# Tasks' does not mention ax delete task at all.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported, unfaithful
  - The evidence '# Shell into the running sandbox' supports shelling into a sandbox but says nothing about interactivity or the spec.debug: true requirement the claim adds.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported, unfaithful
  - The evidence '# Shell into the running sandbox' does not mention the '--' one-off command form or contrast with an interactive shell.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported, unfaithful
  - The evidence is only the sandbox comment and neither covers the '--' form nor identifies the command as a Python script.
- **FAIL** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks. — unfaithful
  - The evidence states that workspaces, gateways, and models follow 'the same pattern' but does not identify which pattern (get/describe/delete) or that it is the tasks' pattern.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported, unfaithful, not atomic
  - The quoted evidence is just the command 'ax get workspaces'; the column names come from an unquoted sample-output line, and the claim bundles listing with the column set.
- **FAIL** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — wrong kind (should be Behaviour)
  - The quoted header line does show NAME, ATESPACE, GIT-REPOS, MCP-SERVERS, so the claim matches, though it reports output shape rather than defining a term.
- **PASS** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
  - The command 'ax describe workspace default-workspace' plainly denotes describing a named workspace, which is what the claim asserts.
- **PASS** ax delete workspace default-workspace deletes the workspace named default-workspace.
  - The command 'ax delete workspace default-workspace' plainly denotes deleting that workspace.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported, unfaithful, not atomic
  - The evidence is only 'ax get gateways', and the claim also drops the ATESPACE column that the sample header shows.
- **FAIL** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES. — wrong kind (should be Behaviour)
  - The quoted header line does show NAME, ATESPACE, EGRESS-RULES, matching the claim, though this is output shape rather than a term definition.
- **PASS** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
  - The command 'ax describe gateway review-bot-gw' plainly denotes describing that gateway.
- **PASS** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
  - The command 'ax delete gateway review-bot-gw' plainly denotes deleting that gateway.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported, unfaithful, not atomic
  - The evidence is only 'ax get models', so the column set is not quoted, and it also omits the ATESPACE column shown in the sample output.
- **FAIL** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL. — wrong kind (should be Behaviour)
  - The quoted header line does show NAME, ATESPACE, PROVIDER, MODEL, matching the claim, though it is output shape rather than a definition.
- **PASS** ax describe model default-model shows the detail of the model named default-model.
  - The command 'ax describe model default-model' plainly denotes describing that model.
- **PASS** ax delete model default-model deletes the model named default-model.
  - The command 'ax delete model default-model' plainly denotes deleting that model.
- **FAIL** The following commands handle environment and connection plumbing for AX. — not standalone
  - The heading 'Environment & connection plumbing' matches the claim's content, but the claim is deictic ('the following commands') and not readable on its own.
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported, unfaithful
  - The quoted evidence is only the command line with --server-image; the create/resume of Kind, Substrate, and AX comes from an unquoted comment.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported, unfaithful
  - The quoted evidence 'ax local status' does not state what is checked (local environment, Substrate, AX health).
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported, unfaithful
  - The quoted evidence 'ax local stop' supports stopping a local environment but not the added 'while keeping its state'.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported, unfaithful
  - The quoted evidence 'ax local delete' does not state destruction of the environment or cleanup of an owned context.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The quoted evidence is just 'ax install / ax uninstall' without the comment, and the claim also bundles two separate commands into one fact.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - This is a verbatim duplicate of claim 30 and carries the same defects: the 'active Kubernetes cluster' is not in the quoted evidence and two commands are merged.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported, unfaithful
  - The quoted evidence 'ax ctx' does not mention kube contexts or active AX tunnel status.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported, unfaithful
  - The quoted evidence 'ax ctx <name>' does not state that it switches the active context in kubeconfig.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported, unfaithful, not atomic
  - The quoted evidence 'ax tunnel list' supports neither 'background' tunnels nor the ~/.ax/tunnels state location, and two assertions are bundled.
- **FAIL** ax tunnel stop stops background tunnels. — unsupported, unfaithful
  - The quoted evidence 'ax tunnel stop' supports stopping tunnels but not the qualifier 'background', which comes from an unquoted comment.
- **PASS** ax version shows the AX version.
  - The quoted evidence 'ax version' plainly denotes showing the version, which is all the claim asserts.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence is the section's opening sentence and the claim restates it exactly.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that after switching clusters `ax` resolves and tunnels to that cluster's control plane in the background, which is what the claim asserts.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The evidence is a bare shell line with no statement about what it does, so the claim's assertion that it sets the active Kubernetes context is imported, not quoted.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The evidence is only the command `ax get tasks`; nothing in the quote says it retrieves tasks from the currently targeted cluster.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - Again the evidence is a bare shell line, so the assertion that it sets the active context to prod-cluster is not stated by the quote.
- **FAIL** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context. — unsupported, unfaithful
  - The quoted evidence is just the command line; the 'without switching the active context' part of the claim comes from an adjacent comment that was not included in the evidence.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The table row states the flag's purpose (Atespace scope for the command) and its default (`default`), which is what the claim asserts, though this describes what the flag provides rather than anything that must or must not happen.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The row says the namespace flag targets the Kubernetes namespace where AX is installed with default `ax-system`, exactly what the claim states, but a default value is not a must/must-not obligation.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The row gives the flag's purpose (Kubernetes context to target) and its default (active `kubectx` / `current-context`), matching the claim, which is descriptive rather than prescriptive.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The row states --server sets the control plane address, bypassing auto-detection, with a default derived from the kube context or $AX_SERVER, all of which the claim reproduces without addition.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - Every element is in the quoted cell, but the claim bundles the flag's tracing/printing behaviour, the RPC header behaviour, the OTLP export condition and the off-flag behaviour (already claim 5) into a single fact.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The cell's 'Without it, the CLI sends no trace context and ax-server samples on its own' supports the claim verbatim, but it describes what happens rather than what must or may only happen.

**Missed**
- The --trace flag is off by default (the table's Default column).
- The Atespace flag has a short form `-a`.
- The namespace flag has a short form `-n`.

