# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The evidence states 2 fixed today after 100 against 1 slot and the claim repeats exactly that status.
- **PASS** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.
  - The evidence gives concurrency 100 and fixed today because records had queued behind extractions, which the claim preserves.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The evidence gives 2 for embedding fixed today and 100 for the rest, matching the claim's split.
- **FAIL** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests. — not atomic
  - The evidence gives the started counts, the 761 failures, the uncapped arrival on loading, and the embedder's lack of parallel gain, but the claim bundles several distinct assertions into one.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The evidence states the sweep takes 100 per 15 minutes and repair takes about 2 hours for this backlog, as claimed.
- **FAIL** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio. — not atomic
  - The evidence gives concurrency 100, chat-perf's 4 slots, and bursts beyond 4 queuing in LM Studio, but those are separate assertions bundled together.
- **FAIL** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply. — not atomic
  - The evidence gives concurrency 100, the same 4 slots, and a title waiting in the same line as a reply, but the claim bundles separate concurrency, shared-capacity, and waiting assertions.
- **FAIL** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in. — unsupported, unfaithful, not atomic
  - The evidence marks risk 1 for the model and mixed tool calls, not a 1-slot limit, so the claim invents a slot count from the risk label and bundles separate assertions.
- **FAIL** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card. — unsupported, unfaithful, not atomic
  - The evidence lists low risk today separately from the preflight loading models during a benchmark, so the claim wrongly makes low usage the result of that preflight behaviour and bundles separate assertions.
- **PASS** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
  - The evidence gives recall concurrency 4 sized to the embedder and built with capacity set on 2026-09-27, exactly as claimed.
- **PASS** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
  - The evidence gives evaluation concurrency 2 sized to the embedder and built on 2026-09-28, exactly as claimed.
- **FAIL** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue. — not atomic
  - The evidence gives the shared caps, the uncapped chat-turn recall, the absence of measurement, and the proposed single queue or lease, but the claim bundles current design, measurement status, and a future fix.
- **PASS** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
  - The evidence gives ingest concurrency 4, built with capacity set on 2026-09-27, and no model call, exactly as claimed.
- **FAIL** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them. — not atomic
  - The evidence gives messaging concurrency 100 and the slot-holding, exhaustion, and waiting consequences, but the claim bundles several distinct assertions into one.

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
  - The evidence only says projection embeddings are on their own queue capped at the embedder's capacity, while the claim adds the queue name projection-embed, the config key and the value 2 that are not in the quote.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The evidence only says projection embeddings are on their own queue capped at the embedder's capacity, while the claim adds the config key, the value 2 and coverage for entries and facts not in the quote.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful
  - The evidence only says projection embeddings are on their own queue capped at the embedder's capacity, while the claim adds Workflow.Patched, no schedule-to-close and the bulk reason not in the quote.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The evidence states the context sweep's batch size is 2,000, and the claim asserts only that subset.
- **FAIL** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence states the scheduler updates an existing schedule to the current definition, but it does not include the claim's added consequence that a changed sweep reaches it.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unsupported, unfaithful, not atomic
  - The evidence only says reconcile and orphan sweeps run on a maintenance queue, while the claim adds that sweeps start their repairs on projection by name and bundles two different queue assignments.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unsupported, unfaithful
  - The evidence only says AwaitChatReply's poll has been replaced with a signal, while the claim adds ChatReplyReady, the conversation workflow and naming it in its prompt not in the quote.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The evidence only says AwaitChatReply's poll has been replaced with a signal, while the claim adds durable timers, the 10-second typing activity, the short recording activity and the named patch not in the quote.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unsupported, unfaithful
  - The evidence states a model-chat queue capped at 4 slots with one worker, but not chat-perf as the source, ModelQueues or the Continuum:Workers:ModelChatConcurrency key added by the claim.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unsupported, unfaithful
  - The evidence only says one worker serves all activities, while the claim adds composition by the Swarm Worker's host and the registration reason not in the quote.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence only says chat-model calls are on a model-chat queue capped at 4 slots with one worker, while the claim adds title scheduling after its reply not in the quote.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The evidence only says visibility is provided through ops queues and ops_sweep replacing hand-run polls, while the claim adds DescribeTaskQueue fields, exit 1 behaviour and reconcile-sweep running not in the quote.
- **FAIL** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility. — wrong kind (should be Behaviour)
  - The evidence states queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls, which supports the claim as stated.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence only says GPU lease commands are available via MCP, while the claim adds the specific continuum lease take|release|list commands not in the quote.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful, not atomic
  - The evidence only mentions ownership enforcement vaguely, while the claim adds refusal for load, unload or restart and the preflight busy report not in the quote, bundling two assertions.
- **FAIL** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — not atomic
  - The evidence gives the projection-embed queue, cap, config value, entries and facts, Workflow.Patched, no schedule-to-close and the bulk reason exactly as the claim states.
- **FAIL** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — not atomic
  - The evidence gives both the raised 2,000 batch and the scheduler updating existing schedules so a changed sweep reaches it, but the claim bundles two distinct changes.
- **FAIL** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name. — not atomic
  - The evidence gives the maintenance move, both schedules starting there, the live-schedule read-back and repairs on projection, but the claim bundles several distinct assertions.
- **FAIL** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter. — not atomic, wrong kind (should be Behaviour)
  - The evidence gives the signal, ChatReplyReady, durable timers, 10-second typing, short recording activity, named patch, no held slot and staying in the chat workflow, but the claim bundles many distinct assertions.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic
  - The evidence gives the model-chat cap and config, listed activities, Workflow.Patched, single worker with host composition and reason, and title ordering, but the claim bundles many distinct assertions.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic, wrong kind (should be Behaviour)
  - The evidence gives ops queues reading DescribeTaskQueue data, exit 1, ops_sweep running reconcile sweeps, replacing hand-run polls and SDK metrics via OpenTelemetry, but the claim bundles many distinct assertions.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic
  - The evidence gives the lease commands, MCP lease_* interface, refusal while another owner holds gpu and the preflight busy report, but the claim bundles implementation and rule assertions.

**Missed**
- Long term, step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
- The AwaitChatReply signal replacement was built on 2026-09-27 but was not yet run live.
- Projection-embed, visibility and the GPU lease were marked done on 2026-09-27, with visibility and the GPU lease proven live.
- The chat-model queue change was done on 2026-09-27 and proven live at 12:00 with four Gateway inferences whose histories record the patch and ExecuteInference on model-chat.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states that agents are a new kind of workload neither stateless microservices nor run-to-completion batch jobs, exactly as the claim asserts.
- **FAIL** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence lists state accumulation, isolation need, external API calls, and runaway cost risk, but the claim bundles four distinct characteristics into one assertion.
- **PASS** AX provides three small primitives that handle agent workloads declaratively.
  - The evidence says AX gives three small primitives handling all of that declaratively and the claim restates that as handling agent workloads declaratively.
- **FAIL** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits. — unsupported, unfaithful
  - The quoted evidence gives only the desired isolated execution with limits and never names Task or the AX mapping, so the claim adds that association.
- **FAIL** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm. — unsupported, unfaithful
  - The quoted evidence gives only pre-wiring Git repos, MCP servers, and skill packages and never names Workspace or the AX mapping, so the claim adds that association.
- **FAIL** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret. — unsupported, unfaithful
  - The quoted evidence gives only configuring the platform LLM from a Kubernetes secret and never names Model or the AX mapping, so the claim adds that association.
- **FAIL** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them. — unsupported, unfaithful, not atomic
  - The quoted evidence gives only host decisions and credential injection without naming Gateway, and the claim adds that mapping while bundling two distinct capabilities.
- **FAIL** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact. — unsupported, unfaithful
  - The quoted evidence gives only pausing and resuming with /workspace intact and never names ax suspend or ax resume or calls them primitives, so the claim adds the command mapping and primitive status.
- **FAIL** AX provides the ax ssh primitive to shell into a running agent to see what it is doing. — unsupported, unfaithful
  - The quoted evidence gives only shelling into a running agent and never names ax ssh or calls it a primitive, so the claim adds the command mapping and primitive status.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not atomic
  - The evidence states everything is expressed as v1alpha1 manifests and created with a single command, but the claim bundles the format and the creation method into one assertion.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence lists running an Antigravity coding agent locally, keeping its Gemini API key outside the sandbox, and checking sandbox visibility, and the claim restates exactly those Quickstart purposes.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from Kind to GKE, and the claim restates exactly those Local Installer purposes.
- **PASS** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence lists setting up AX locally and starting, watching, and shelling into tasks from a local web app, and the claim restates exactly that AX Studio purpose.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence lists learning what `Task`, `Workspace`, and `Model` do and how tasks move through phases and conditions, and the claim restates exactly those Concepts purposes.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The evidence lists writing YAML with an annotated example of every kind, and the claim restates exactly that Manifests purpose.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence lists seeing runner boot behavior and what a command can rely on, including metadata server, guest services, and environment, and the claim restates exactly that Sandbox purpose.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence lists understanding the control-plane and task-container contract and building a replacement runner image, and the claim restates exactly those Runners purposes.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence lists associating multi-turn tasks with one `sessionId` and bringing session storage, and the claim restates exactly those Sessions purposes.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence lists reaching a running task through the atenet router from the cluster, laptop, or gRPC client, and the claim restates exactly that Networking purpose.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence lists collecting ax-server logs, metrics, traces, and events and configuring where they go, and the claim restates exactly those Observability purposes.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The evidence lists understanding how the control plane fits together plus the API reference, and the claim restates exactly that Architecture purpose.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence lists building and running AX from source, running the end-to-end tour, and testing changes, and the claim restates exactly those Development purposes.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence lists seeing planned milestones across core specs, actor architecture, agentic environments, and governance, and the claim restates exactly that Roadmap purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The evidence lists multi-document YAML, file, URL, or stdin for create, matching the claim's input list.
- **FAIL** ax get tasks lists all tasks. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no command or listing behaviour, while the claim asserts ax get tasks lists all tasks.
- **FAIL** ax get tasks -a my-atespace lists tasks in another atespace. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no -a flag or atespace listing, while the claim asserts that specific behaviour.
- **FAIL** ax get task task123 shows the full spec and live status of the task as YAML. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no full spec, live status, or YAML detail, while the claim asserts all three.
- **FAIL** ax describe task task123 shows human-readable detail of the task. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no describe command or human-readable detail, while the claim asserts human-readable detail.
- **FAIL** ax suspend task task123 checkpoints actor state and pauses the task. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no checkpointing or pausing behaviour, while the claim asserts both.
- **FAIL** ax resume task task123 resumes a suspended task. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no resume behaviour, while the claim asserts resuming a suspended task.
- **FAIL** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no promote, copy, destination cluster, or resume detail, while the claim asserts all of them.
- **FAIL** ax delete task task123 deletes the task. — unsupported, unfaithful
  - The evidence is only the heading '# Tasks' and contains no delete command, while the claim asserts ax delete task deletes the task.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported, unfaithful, not atomic
  - The evidence only says shell into the running sandbox, without an interactive shell or the spec.debug requirement, while the claim adds both as separate assertions.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported, unfaithful
  - The evidence only says shell into the running sandbox, without a one-off command, the -- separator, or the ls example, while the claim asserts that specific behaviour.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported, unfaithful
  - The evidence only says shell into the running sandbox, without a one-off Python script example, while the claim asserts running python3 main.py.
- **FAIL** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks. — unsupported, unfaithful
  - The evidence says the types follow the same pattern but does not specify a get/describe/delete pattern or a comparison with tasks, while the claim adds that specification.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported, unfaithful
  - The evidence is only the 'ax get workspaces' command, without the four output columns, while the claim adds those columns.
- **FAIL** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — wrong kind (should be Behaviour)
  - The evidence is the exact workspace table header listing NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS, matching the claim.
- **PASS** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
  - The evidence is the exact 'ax describe workspace default-workspace' command, whose describe verb supports showing that workspace's detail.
- **PASS** ax delete workspace default-workspace deletes the workspace named default-workspace.
  - The evidence is the exact 'ax delete workspace default-workspace' command, whose delete verb supports deleting that workspace.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported, unfaithful
  - The evidence is only the 'ax get gateways' command, without any columns, while the claim asserts only NAME and EGRESS-RULES and omits ATESPACE.
- **FAIL** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES. — wrong kind (should be Behaviour)
  - The evidence is the exact gateway table header listing NAME, ATESPACE, and EGRESS-RULES, matching the claim.
- **PASS** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
  - The evidence is the exact 'ax describe gateway review-bot-gw' command, whose describe verb supports showing that gateway's detail.
- **PASS** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
  - The evidence is the exact 'ax delete gateway review-bot-gw' command, whose delete verb supports deleting that gateway.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported, unfaithful
  - The evidence is only the 'ax get models' command, without the four output columns, while the claim adds those columns.
- **FAIL** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL. — wrong kind (should be Behaviour)
  - The evidence is the exact model table header listing NAME, ATESPACE, PROVIDER, and MODEL, matching the claim.
- **PASS** ax describe model default-model shows the detail of the model named default-model.
  - The evidence is the exact 'ax describe model default-model' command, whose describe verb supports showing that model's detail.
- **PASS** ax delete model default-model deletes the model named default-model.
  - The evidence is the exact 'ax delete model default-model' command, whose delete verb supports deleting that model.
- **FAIL** The following commands handle environment and connection plumbing for AX. — not standalone
  - The evidence header names environment and connection plumbing, matching the grouping claim, but the claim's reference to the following commands depends on surrounding context.
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported, unfaithful
  - The evidence only shows 'ax local start --server-image <img>', without Kind, Substrate, AX cluster, or create/resume detail, while the claim adds all of them.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported, unfaithful
  - The evidence is only 'ax local status', without checking the local environment, Substrate, or AX health, while the claim adds those checks.
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported, unfaithful
  - The evidence is only 'ax local stop', without a local environment or keeping state, while the claim adds both.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported, unfaithful
  - The evidence is only 'ax local delete', without destroying the local environment or cleaning up owned context, while the claim adds both.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The evidence only shows 'ax install / ax uninstall', without the active Kubernetes cluster detail, and the claim combines two distinct commands into one assertion.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The evidence only shows 'ax install / ax uninstall', without the active Kubernetes cluster detail, and the claim combines two distinct commands into one assertion.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported, unfaithful
  - The evidence is only 'ax ctx', without kube contexts or active AX tunnel status, while the claim adds both.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported, unfaithful
  - The evidence is only 'ax ctx <name>', without switching, an active Kubernetes context, or kubeconfig detail, while the claim adds those details.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported, unfaithful, not atomic
  - The evidence is only 'ax tunnel list', without background tunnels or the state location ~/.ax/tunnels, and the claim combines listing with state storage.
- **FAIL** ax tunnel stop stops background tunnels. — unsupported, unfaithful
  - The evidence is only 'ax tunnel stop', without the background qualifier, while the claim asserts stopping background tunnels.
- **PASS** ax version shows the AX version.
  - The evidence 'ax version' names the version command, supporting the claim that it shows the version.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context, matching the claim without addition.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence directly states that switching clusters leads `ax` to resolve and tunnel to that cluster's control plane in the background, matching the claim.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The quoted evidence is only the command `kubectx staging-cluster` and does not state that it sets the active Kubernetes context, so the claim adds an unstated effect.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The quoted evidence is only the command `ax get tasks` and does not state that it retrieves tasks from the currently targeted cluster, so the claim adds that source and effect.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - The quoted evidence is only the command `kubectx prod-cluster` and does not state that it sets the active Kubernetes context, so the claim adds an unstated effect.
- **FAIL** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context. — unsupported, unfaithful
  - The quoted evidence is only the command with `--context=dev-cluster` and does not state that it targets without switching the active context, so the claim adds the no-switching condition.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The evidence gives --atespace as the Atespace scope for the command with default `default`, and the claim restates exactly that single flag description.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The evidence gives --namespace as the Kubernetes namespace where AX is installed with default `ax-system`, and the claim restates exactly that single flag description.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The evidence gives --context as the Kubernetes context to target with default active `kubectx` / `current-context`, and the claim restates exactly that single flag description.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The evidence gives --server as the control plane address bypassing auto-detection with default derived from kube context or `$AX_SERVER`, and the claim restates exactly that single flag description.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - The evidence contains all the tracing, stderr, RPC, OTLP, and no-flag behaviours, but the claim bundles those distinct behaviours into one assertion rather than answering one question.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The evidence states that without --trace the CLI sends no trace context and ax-server samples on its own, and the claim restates exactly that fallback behaviour.

