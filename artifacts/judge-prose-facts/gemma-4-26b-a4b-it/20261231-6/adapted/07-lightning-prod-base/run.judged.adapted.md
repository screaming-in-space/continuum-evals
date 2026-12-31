# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The claim accurately reflects the current concurrency and its previous state as described in the evidence.
- **PASS** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.
  - The claim matches the evidence regarding the current concurrency and the reason for the fix.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The claim accurately captures the concurrency split between embedding and other tasks in the projection queue.
- **PASS** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests.
  - The claim provides a faithful summary of the failure and upcoming backlog issues described in the evidence.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The claim accurately states the repair time and the reasoning provided in the evidence.
- **PASS** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio.
  - The claim correctly identifies the concurrency and the specific limitation regarding chat-perf.
- **PASS** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply.
  - The claim accurately describes the concurrency and the shared slot constraint for the chat queue.
- **PASS** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in.
  - The claim accurately reflects the concurrency and the mixing of model and tool calls.
- **PASS** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card.
  - The claim matches the concurrency and the explanation for low usage provided in the evidence.
- **PASS** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
  - The claim accurately captures the concurrency, the sizing reason, and the build date.
- **PASS** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
  - The claim accurately states the concurrency, sizing, and build date for the evaluation queue.
- **PASS** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue.
  - The claim correctly summarizes the shared design of the embedder capacity and the proposed fix.
- **PASS** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
  - The claim accurately reflects the concurrency, build date, and lack of model calls for the ingest queue.
- **PASS** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
  - The claim accurately describes the concurrency and the consequences of the chat turn holding slots.

**Missed**
- Workflow tasks are not a problem because they are short and each worker has its own pool.
- In the evaluation queue, each trial's answer runs on model-chat one at a time per experiment.
- The trace retention sweep is located in the evaluation queue rather than on maintenance.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2. — unsupported, unfaithful
  - The evidence mentions projection embeddings are on their own queue, but does not provide the name or the specific configuration settings mentioned in the claim.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The evidence states the queue is capped at the embedder's capacity, but does not name the specific configuration setting or the types of entries.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful
  - The evidence does not mention Workflow.Patched, schedule-to-close, or the reason for it.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The evidence directly states the context sweep's batch size is 2,000.
- **FAIL** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — unfaithful
  - The evidence states the scheduler updates the schedule, but does not include the reason provided in the claim.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unfaithful
  - The evidence confirms the queue for sweeps, but does not mention that they start repairs on projection by name.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unfaithful
  - The evidence confirms the replacement of the poll with a signal, but does not mention the signal name or the destination.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful
  - The evidence only mentions the replacement of the poll with a signal and lacks all details regarding timers, typing activity, or the specific workflow.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unfaithful
  - The evidence mentions the queue and capacity, but does not include the specific configuration constant name.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unfaithful
  - The evidence mentions one worker serves all activities, but does not specify the worker's composition or the reason why.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful
  - The evidence does not mention title scheduling or the relative order of titles and replies.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful
  - The evidence is too general and does not mention the specific API calls or the exit code behavior.
- **PASS** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility.
  - The evidence directly supports that the new tools replaced hand-run polls.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unfaithful
  - The evidence confirms the availability of GPU lease commands via MCP, but does not list the specific command names.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful
  - The evidence mentions ownership enforcement but does not specify which actions are refused or the preflight report.
- **PASS** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.
  - The evidence matches the claim exactly.
- **PASS** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
  - The evidence matches the claim exactly.
- **PASS** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name.
  - The evidence matches the claim exactly.
- **PASS** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
  - The evidence matches the claim exactly.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic
  - The evidence matches all details in the claim, but the claim combines multiple distinct design aspects into one assertion.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic
  - The evidence matches all details in the claim, but the claim combines several different components of queue visibility into one assertion.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic
  - The evidence matches all details in the claim, but the claim combines the command set with the enforcement behavior into one assertion.

**Missed**
- The ingestion workflow in step 1 embeds a source's sections in batches rather than using one workflow for each section.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence directly defines agents as a new kind of workload and specifies what they are not.
- **PASS** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
  - The evidence explicitly lists the functional characteristics and requirements of agents.
- **PASS** AX provides three small primitives that handle agent workloads declaratively.
  - The claim accurately reflects the text's assertion that AX provides three primitives to handle agent issues declaratively, even though the text's own count is contradictory.
- **PASS** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table in the text maps the description of running untrusted code to the Task primitive.
- **PASS** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table in the text maps the description of pre-wiring Git and other assets to the Workspace primitive.
- **PASS** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The table in the text maps the description of LLM configuration to the Model primitive.
- **PASS** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them.
  - The table in the text maps the description of host/credential control to the Gateway primitive.
- **FAIL** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact. — unfaithful
  - The evidence supports the action described, but the claim incorrectly classifies the commands as 'primitives', a label the text reserves for the bolded items.
- **FAIL** AX provides the ax ssh primitive to shell into a running agent to see what it is doing. — unfaithful
  - The evidence supports the action described, but the claim incorrectly classifies the command as a 'primitive', a label the text reserves for the bolded items.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not standalone
  - The evidence matches the claim, but the use of 'Everything' makes the subject an indefinite pronoun rather than a full name.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence directly provides the purpose of the Quickstart guide, which matches the claim.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence directly provides the purpose of the Local Installer guide, which matches the claim.
- **PASS** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence directly provides the purpose of AX Studio, which matches the claim.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence directly provides the purpose of the Concepts guide, which matches the claim.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The evidence directly provides the purpose of the Manifests guide, which matches the claim.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence directly provides the purpose of the Sandbox guide, which matches the claim.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence directly provides the purpose of the Runners guide, which matches the claim.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence directly provides the purpose of the Sessions guide, which matches the claim.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence directly provides the purpose of the Networking guide, which matches the claim.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence directly provides the purpose of the Observability guide, which matches the claim.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The evidence directly provides the purpose of the Architecture guide, which matches the claim.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence directly provides the purpose of the Development guide, which matches the claim.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence directly provides the purpose of the Roadmap guide, which matches the claim.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The evidence comment explicitly lists the supported input formats for the command.
- **PASS** ax get tasks lists all tasks.
  - The evidence includes both the section header and the command with its purpose comment.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The evidence includes the command and the comment explaining the flag's purpose.
- **PASS** ax get task task123 shows the full spec and live status of the task as YAML.
  - The evidence provides the command and a comment detailing the output content and format.
- **PASS** ax describe task task123 shows human-readable detail of the task.
  - The evidence includes the command and the comment describing the output type.
- **PASS** ax suspend task task123 checkpoints actor state and pauses the task.
  - The evidence includes the command and the comment describing the action.
- **PASS** ax resume task task123 resumes a suspended task.
  - The evidence includes the command and its described effect.
- **PASS** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there.
  - The evidence provides the command and a comment describing exactly what it does.
- **PASS** ax delete task task123 deletes the task.
  - The evidence shows a delete command under the 'Tasks' section.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported
  - The evidence is only a section header and does not contain the specific command or the debug requirement.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported
  - The evidence provided is only a section header, not the command or its comment.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported
  - The evidence provided is only a section header, not the command or its comment.
- **PASS** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks.
  - The evidence is a comment that directly states the pattern similarity.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported
  - The evidence is just the command and does not mention the specific columns.
- **PASS** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
  - The evidence is the header line containing the column names.
- **FAIL** ax describe workspace default-workspace shows the detail of the workspace named default-workspace. — unsupported
  - The evidence is just the command and lacks descriptive context.
- **FAIL** ax delete workspace default-workspace deletes the workspace named default-workspace. — unsupported
  - The evidence is just the command and lacks descriptive context.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported
  - The evidence is just the command and does not include the column names.
- **PASS** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES.
  - The evidence is the header line containing the column names.
- **FAIL** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw. — unsupported
  - The evidence is just the command and lacks descriptive context.
- **FAIL** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw. — unsupported
  - The evidence is just the command and lacks descriptive context.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported
  - The evidence is just the command and does not include the column names.
- **PASS** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL.
  - The evidence is the header line containing the column names.
- **FAIL** ax describe model default-model shows the detail of the model named default-model. — unsupported
  - The evidence is just the command and lacks descriptive context.
- **FAIL** ax delete model default-model deletes the model named default-model. — unsupported
  - The evidence is just the command and lacks descriptive context.
- **PASS** The following commands handle environment and connection plumbing for AX.
  - The evidence is the section header identifying the purpose of the following commands.
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported
  - The evidence is just the command string and does not contain the descriptive text about what it creates.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported
  - The evidence is just the command and does not include the description of what it checks.
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported
  - The evidence is just the command and does not mention keeping state.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported
  - The evidence is just the command and does not describe its cleanup effect.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported
  - The evidence is just the command strings and does not describe their installation/removal actions.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported
  - This is a duplicate of claim 30.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported
  - The evidence is just the command and does not include the description of what it lists.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported
  - The evidence is just the command and does not explain how it interacts with kubeconfig.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported
  - The evidence is just the command and does not mention where the state is stored.
- **FAIL** ax tunnel stop stops background tunnels. — unsupported
  - The evidence is just the command and does not describe what it stops.
- **FAIL** ax version shows the AX version. — unsupported
  - The evidence is just the command and does not state that it shows the version.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence directly states that the tool follows the active Kubernetes context.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters triggers resolution and background tunneling.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The evidence is only a command snippet and does not state the effect of that command.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The evidence is only a command snippet and does not define what the command does.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - The evidence is only a command snippet and does not state the effect of that command.
- **FAIL** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context. — unsupported, unfaithful
  - The evidence is just the command and does not include the comment describing its specific behavior.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The evidence defines the --atespace flag, its purpose, and its default value, which the claim correctly identifies.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The evidence defines the --namespace flag, its purpose, and its default value, which the claim correctly identifies.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The evidence defines the --context flag, its purpose, and its default value, which the claim correctly identifies.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The evidence defines the --server flag, its purpose, and its default value, which the claim correctly identifies.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - The claim combines multiple aspects of the --trace flag's functionality and its fallback behavior into a single statement.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The evidence specifies the behavior when the --trace flag is not used, which the claim accurately conveys.

**Missed**
- The --trace flag defaults to off.

