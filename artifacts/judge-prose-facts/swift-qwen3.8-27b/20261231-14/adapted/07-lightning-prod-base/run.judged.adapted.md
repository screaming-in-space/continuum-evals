# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The evidence states the context queue concurrency is 2, fixed today, and previously 100 against 1 slot, which is exactly what the claim asserts.
- **FAIL** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions. — unfaithful
  - The evidence gives the context-record concurrency as 100 and says the risk was fixed today because records had queued behind extractions, but it does not say the concurrency itself was fixed.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The evidence states embedding concurrency is 2, fixed today, and the rest of the projection queue is 100, matching the claim.
- **FAIL** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests. — not atomic
  - The evidence states the observed projection backlog, failures, uncapped retries/sweeps, and the embedder's lack of parallel benefit, so the claim is supported but combines several distinct assertions.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The evidence says the context sweep processes 100 per 15 minutes, so the backlog takes about 2 hours, which the claim accurately summarizes.
- **FAIL** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio. — not atomic
  - The evidence gives the inference concurrency as 100, says chat-perf has 4 slots, and says a burst beyond 4 queues in LM Studio, so the claim is supported but bundles separate assertions.
- **FAIL** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply. — not atomic
  - The evidence says the chat queue has concurrency 100, uses the same 4 slots for model calls, and a title waits behind a person's reply, but the claim combines concurrency and behavior.
- **FAIL** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in. — unsupported, unfaithful, not atomic
  - The evidence's '1' is a risk label, not a statement that there is 1 slot for the model, so the claim's slot assertion is not supported by the quoted text.
- **FAIL** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card. — unsupported, unfaithful, not atomic
  - The evidence says the sessions risk is low today and explains the preflight/benchmark condition, but it does not say the low state is 'low usage'.
- **FAIL** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27. — not atomic
  - The evidence gives the recall concurrency as 4, sized to the embedder, and built with the capacity set on 2026-09-27, so the claim is supported but combines separate details.
- **FAIL** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28. — not atomic
  - The evidence gives the evaluation concurrency as 2, sized to the embedder, and built on 2026-09-28, so the claim is supported but combines separate details.
- **FAIL** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue. — unfaithful, not atomic
  - The evidence says the embedder cap is shared among projection-embed, recall, and evaluation, with chat-turn recall having no cap of its own, and the claim extends the shared-cap assertion to that uncapped recall.
- **FAIL** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it. — not atomic
  - The evidence gives the ingest concurrency as 4, built with the capacity set on 2026-09-27, and says there is no model call on it, so the claim is supported but combines separate details.
- **FAIL** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them. — not atomic
  - The evidence gives the messaging concurrency as 100 and explains that chat replies hold slots and can block agents' messages and catch-up, so the claim is supported but bundles multiple assertions.

**Missed**
- Workflow tasks are not the problem anywhere because they are short and each worker has its own pool.
- The messaging queue's AwaitChatReply polls Postgres every 500 ms for up to 15 minutes.
- The sessions queue's slow work is a Claude Code CLI turn that can last up to 20 minutes, while Preflight is the fast work.
- The projection queue's orphan sweep can take up to 10 minutes and the embedder is compute-bound.
- The evaluation queue's retention sweep sits there rather than on maintenance, whose worker is built inside Continuum.Workflows.Projection.
- The ingest queue's slow work is a download and split, while its fast work is a few Postgres writes.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2. — unsupported, unfaithful
  - The evidence only says projections are on their own queue and capped at the embedder's capacity, so it does not support the queue name, config key, or numeric cap.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The evidence mentions only a separate queue and embedder-capacity cap, not the specific config key, value, or scope to entries and facts.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful, not atomic
  - The evidence does not mention Workflow.Patched, absence of schedule-to-close, or the reason that it may wait behind a bulk.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The quoted evidence states the context sweep's batch size is 2,000, and the claim asserts only that part.
- **FAIL** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — wrong kind (should be Behaviour)
  - The evidence states the scheduler updates an existing schedule to the current definition and gives the reason that a changed sweep reaches it.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unsupported, unfaithful, not atomic
  - The evidence only says the sweeps run on a maintenance queue and does not state that both schedules start there or that repairs start on projection by name.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unsupported, unfaithful, not standalone, wrong kind (should be Decision)
  - The evidence says polling was replaced with a signal, but not that the signal sends ChatReplyReady to the conversation workflow named in the prompt.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful, not atomic, not standalone
  - The evidence only states that polling was replaced with a signal and does not support the signal target, timer behavior, typing activity, short activity, or patch guard.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unsupported, unfaithful, not atomic
  - The evidence supports a model-chat queue capped at 4 slots, but not the chat-perf label, ModelQueues reference, or the specific concurrency setting name and value.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unsupported, unfaithful
  - The evidence says one worker serves all activities, but not that it is composed by the Swarm Worker's host or why queue activities must be registered on the polling worker.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful
  - The evidence does not mention titles, their scheduling order, or the consequence that titles wait behind replies.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The evidence only says queue visibility is provided through ops queues and ops_sweep, not what fields are read, from where, exit behavior, or that ops_sweep runs reconcile sweeps.
- **FAIL** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility. — wrong kind (should be Status)
  - The evidence states queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls, which supports the claim.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unsupported, unfaithful, wrong kind (should be Status)
  - The evidence says GPU lease commands are available via MCP, but it does not name the specific commands or MCP method names in the claim.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful, not atomic, not standalone
  - The evidence mentions ownership enforcement generally, but not that load, unload, or restart refuses while another owner holds gpu, nor that session preflight reports busy.
- **FAIL** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — not atomic, not standalone
  - The evidence contains the full projection-embed queue, concurrency setting, scope, patch guard, absence of schedule-to-close, and reason.
- **FAIL** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — not atomic, not standalone
  - The evidence states both the batch increase and the scheduler behavior with its reason.
- **FAIL** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name. — not atomic, not standalone
  - The evidence states the move to maintenance, that both schedules start there, and that repairs start on projection by name.
- **FAIL** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter. — not atomic, not standalone
  - The evidence contains the full messaging-signal design, including the signal target, timers, typing activity, patch guard, no slot held, and child-workflow decision.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic, not standalone
  - The evidence contains the model-chat queue configuration, activities, patch guard, single-worker composition with reason, and title scheduling order.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic, not standalone
  - The evidence contains the queue visibility commands, DescribeTaskQueue fields, exit behavior, ops_sweep replacement of hand-run polls, and OpenTelemetry metric routing.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic, not standalone
  - The evidence contains the GPU lease commands and the refusal/preflight behavior stated in the claim.

**Missed**
- The long-term plan is for the step 1 ingestion workflow to embed a source's sections in batches, not one workflow each.
- The messaging signal change was built on 2026-09-27 but not yet run live.
- The model-chat queue change was proven live at 12:00 on 2026-09-27, with four Gateway inferences and histories recording the patch and ExecuteInference on model-chat.
- The visibility change was done and proven live on 2026-09-27.
- The GPU lease was done and proven live on 2026-09-27.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence directly defines agents as a new workload kind and explicitly excludes stateless microservices and run-to-completion batch jobs, so the claim is sound.
- **FAIL** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence lists four separate agent properties, and the claim repeats them, so it is supported and faithful but bundles multiple independent assertions.
- **PASS** AX provides three small primitives that handle agent workloads declaratively.
  - The evidence says AX gives three small declarative primitives that handle the described agent needs, and the claim paraphrases those needs as agent workloads, so it is sound.
- **PASS** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table row maps the desired isolated sandbox execution of untrusted agent code to AX's Task primitive, so the claim is supported and faithful.
- **PASS** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table row maps pre-wiring Git repos, MCP servers, and skill packages for warm agent starts to Workspace, so the claim is supported and faithful.
- **PASS** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The table row maps configuring the platform LLM with Kubernetes-secret credentials to Model, so the claim is supported and faithful.
- **FAIL** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them. — not atomic
  - The table row gives two distinct Gateway capabilities—deciding reachable hosts and injecting credentials invisibly—so the claim is supported and faithful but not atomic.
- **FAIL** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact. — unsupported, unfaithful
  - The row shows ax suspend and ax resume pause/resume an idle agent with /workspace intact, but the evidence does not call them primitives, so the added term makes the claim unsupported and unfaithful.
- **FAIL** AX provides the ax ssh primitive to shell into a running agent to see what it is doing. — unsupported, unfaithful
  - The row shows ax ssh shells into a running agent to observe it, but the evidence does not call ax ssh a primitive, so the added term makes the claim unsupported and unfaithful.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not standalone
  - The final sentence directly states that everything is expressed as ax.io/v1alpha1 manifests and created with a single command, so the claim is supported and faithful but not standalone because 'Everything' is not a full subject.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence gives the Quickstart row's purpose, and the claim restates those same Quickstart purposes without adding conditions.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence gives the Local Installer row's purpose, and the claim restates it as what the guide walks a user through.
- **PASS** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence gives the AX Studio row's purpose of setting up AX and using a local web app for tasks, and the claim states that as AX Studio's use.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence gives the Concepts row's learning purpose, and the claim restates it as what the Concepts guide teaches.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The evidence gives the Manifests row's purpose, and the claim restates it as helping a user write YAML with annotated examples.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence gives the Sandbox row's purpose, and the claim restates it as helping a user see boot-time behavior and command dependencies.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence gives the Runners row's purpose, and the claim restates it as helping a user understand the contract and build a replacement runner image.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence gives the Sessions row's purpose, and the claim restates it as helping a user associate tasks with a session ID and provide storage.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence gives the Networking row's purpose, and the claim restates it as helping a user reach tasks through the atenet router.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence gives the Observability row's purpose, and the claim restates it as collecting and configuring ax-server observability data.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The evidence gives the Architecture row's purpose, and the claim restates it as helping a user understand the control plane and API reference.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence gives the Development row's purpose, and the claim restates it as building, running, testing, and touring AX from source.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence gives the Roadmap row's purpose, and the claim restates it as showing planned milestones across the listed areas.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The quoted comment states that create accepts multi-document YAML, file, URL, or stdin, so the claim is supported but describes behaviour rather than purpose.
- **FAIL** ax get tasks lists all tasks. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that ax get tasks lists all tasks.
- **FAIL** ax get tasks -a my-atespace lists tasks in another atespace. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that the -a option lists tasks in another atespace.
- **FAIL** ax get task task123 shows the full spec and live status of the task as YAML. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that ax get task shows the full spec and live status as YAML.
- **FAIL** ax describe task task123 shows human-readable detail of the task. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that ax describe task shows human-readable detail.
- **FAIL** ax suspend task task123 checkpoints actor state and pauses the task. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that suspend checkpoints actor state and pauses the task.
- **FAIL** ax resume task task123 resumes a suspended task. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that resume restores a suspended task.
- **FAIL** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that promote copies the task and its bindings to another cluster and resumes it there.
- **FAIL** ax delete task task123 deletes the task. — unsupported, unfaithful
  - The quoted evidence is only the Tasks header and does not state that delete removes the task.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported, unfaithful
  - The quoted header says shell into the running sandbox but does not state that the task needs spec.debug: true.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported, unfaithful
  - The quoted header says shell into the running sandbox but does not state that this form runs a one-off command instead of an interactive shell.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported, unfaithful
  - The quoted header says shell into the running sandbox but does not state that this form runs a one-off Python script.
- **FAIL** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks. — unsupported, unfaithful
  - The quoted evidence says these subjects follow the same pattern, but it does not identify the pattern as get/describe/delete or tie it explicitly to tasks.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported, unfaithful
  - The quoted evidence names the command but does not list the workspace table columns.
- **PASS** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
  - The quoted evidence is the workspace table header and directly states the columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
- **PASS** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
  - The quoted evidence is the exact describe command for that workspace, which supports describing that workspace as showing its detail.
- **PASS** ax delete workspace default-workspace deletes the workspace named default-workspace.
  - The quoted evidence is the exact delete command for that workspace, which supports deleting that named workspace.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported, unfaithful
  - The quoted evidence names the command but does not state the gateway table columns.
- **PASS** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES.
  - The quoted evidence is the gateway table header and directly states the columns NAME, ATESPACE, and EGRESS-RULES.
- **PASS** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
  - The quoted evidence is the exact describe command for that gateway, which supports describing that gateway as showing its detail.
- **PASS** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
  - The quoted evidence is the exact delete command for that gateway, which supports deleting that named gateway.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported, unfaithful
  - The quoted evidence names the command but does not state the model table columns.
- **PASS** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL.
  - The quoted evidence is the model table header and directly states the columns NAME, ATESPACE, PROVIDER, and MODEL.
- **PASS** ax describe model default-model shows the detail of the model named default-model.
  - The quoted evidence is the exact describe command for that model, which supports describing that model as showing its detail.
- **PASS** ax delete model default-model deletes the model named default-model.
  - The quoted evidence is the exact delete command for that model, which supports deleting that named model.
- **FAIL** The following commands handle environment and connection plumbing for AX. — not standalone
  - The quoted heading labels the following commands as environment and connection plumbing, so it supports the claim as a purpose, but the claim is not standalone because it says “the following commands.”
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported, unfaithful
  - The quoted evidence only shows the command and flag, not that it creates or resumes a local Kind, Substrate, and AX cluster.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported, unfaithful
  - The quoted evidence only shows the command, not that it checks the local environment, Substrate, and AX health.
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported, unfaithful
  - The quoted evidence only shows the command, not that it stops the local environment while keeping state.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported, unfaithful
  - The quoted evidence only shows the command, not that it destroys the local environment and cleans up owned context.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The quoted evidence only names the install and uninstall commands, not that they operate on the active Kubernetes cluster, and the claim combines two command behaviours in one fact.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The quoted evidence only names the install and uninstall commands, not that they operate on the active Kubernetes cluster, and the claim combines two command behaviours in one fact.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported, unfaithful
  - The quoted evidence only shows the bare ax ctx command, not that it lists kube contexts and active AX tunnel status.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported, unfaithful
  - The quoted evidence only shows the ax ctx <name> command, not that it switches the active Kubernetes context in kubeconfig.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported, unfaithful, not atomic
  - The quoted evidence only shows the ax tunnel list command, not that it shows background tunnels or that their state lives in ~/.ax/tunnels.
- **FAIL** ax tunnel stop stops background tunnels. — unsupported, unfaithful
  - The quoted evidence only shows the ax tunnel stop command, not that it stops background tunnels specifically.
- **PASS** ax version shows the AX version.
  - The quoted evidence shows the ax version command, which supports that the command reports the AX version.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence states exactly that ax follows the active Kubernetes context, so the claim is a direct restatement.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence says switching clusters makes ax resolve and tunnel to that cluster's control plane in the background, matching the claim.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The quoted evidence is only the kubectx command and does not state that it sets the active Kubernetes context.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The quoted evidence is only the ax command and does not state that it retrieves tasks from the currently targeted cluster.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - The quoted evidence is only the kubectx command and does not state that it sets the active Kubernetes context.
- **FAIL** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context. — unsupported, unfaithful
  - The quoted evidence shows only the command with --context and does not state that it avoids switching the active context.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The table gives the --atespace flag's purpose and default, and the claim restates exactly that.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The table gives the --namespace flag's purpose and default, and the claim restates exactly that.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The table gives the --context flag's purpose and default, and the claim restates exactly that.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The table gives the --server flag's purpose, bypass behaviour, and default, and the claim restates exactly that.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - The evidence gives the same trace behaviours, but the claim packs several distinct actions, including both enabled and disabled behaviour, into one fact.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The evidence states the no-flag fallback, and the claim restates it without adding, though it is a behaviour rather than a rule.

**Missed**
- The short flag -a is an alias for --atespace.
- The short flag -n is an alias for --namespace.
- The --trace flag is off by default.

