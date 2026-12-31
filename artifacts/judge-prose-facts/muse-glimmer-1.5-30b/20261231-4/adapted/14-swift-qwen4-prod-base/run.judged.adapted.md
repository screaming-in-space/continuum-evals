# Judgement — 1

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The TASK_QUEUES.md document was written on 2026-09-27, after the fact-extraction dogfood run hit task queues getting blocked by slow activities twice in one morning.
  - The evidence gives the 2026-09-27 date and the twice-in-one-morning dogfood incident, and the claim faithfully identifies that incident with the section's task-queue blocking topic without adding anything.
- **PASS** The user asked that any other room be analyzed for improvement on task queues getting blocked by slow activities.
  - The evidence quotes the user asking for analysis of other rooms for improvement on slow activities blocking task queues, and the claim restates that single request faithfully.
- **FAIL** The user said that task queues getting blocked by slow activities is a common recurrence and wished the assistant would be proactive about it, and said that not everything needs to be a single worker. — not atomic
  - The evidence gives both the common-recurrence and proactive wish and the separate not-a-single-worker statement, but the claim bundles those distinct assertions into one, so it is not atomic even though it is supported and faithful.
- **PASS** The TASK_QUEUES.md analysis is based on an analysis from the code and one live run.
  - The evidence states the analysis came from code and one live run, and the claim restates that basis for the TASK_QUEUES.md analysis without overstatement.
- **PASS** Extraction and projection are fixed, as documented below in TASK_QUEUES.md.
  - The evidence states extraction and projection are fixed below, and the claim restates that fixed status and its below location faithfully.
- **PASS** The remaining items in TASK_QUEUES.md are proposals.
  - The evidence states the rest are proposals after noting extraction and projection are fixed, and the claim restates that remaining items are proposals faithfully.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** A bounded resource sets its worker's concurrency.
  - The evidence states the first clause verbatim and the claim asserts only that clause, so it is sound.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence states the second clause verbatim and the claim asserts only that clause, so it is sound.
- **PASS** Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence gives the model-activity queue rule with an added parenthetical and the claim asserts only the main rule, so it is sound.
- **PASS** The runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence gives the runtime table values in its parenthetical and the claim asserts only those values, so it is sound.
- **PASS** Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
  - The evidence states the separate-queue rule for writes, notifications, deliveries and sweeps verbatim and the claim asserts only that, so it is sound.
- **PASS** Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.
  - The evidence states the wait-by-signal rule verbatim and the claim asserts only that, so it is sound.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In the Projection work, `Embed` runs on its own queue named `projection-embed`, capped at the embedder's capacity.
  - The evidence states Embed was put on its own queue named projection-embed, capped at the embedder's capacity, and the claim restates exactly that design.
- **PASS** Putting `Embed` on its own queue, capped at the embedder's capacity, was done on 2026-09-27.
  - The evidence marks the Embed queue change as done on 2026-09-27, matching the status claim.
- **PASS** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, and covers entries and facts.
  - The evidence gives Continuum:Projection:MaxConcurrentEmbeddings as 2 and says the queue is for entries and facts.
- **PASS** The `projection-embed` queue sits behind `Workflow.Patched` and has no schedule-to-close, since embedding may wait behind a bulk.
  - The evidence says the work is behind Workflow.Patched, has no schedule-to-close, and gives waiting behind a bulk as the reason.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence says the batch was done at 2,000 and notes the live schedule was checked to carry 2,000.
- **PASS** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence states the scheduler now updates existing schedules to the current definition so a changed sweep reaches it.
- **PASS** Both the reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule, as of 2026-09-27.
  - The evidence marks the maintenance move done on 2026-09-27 and says both schedules were read back from the live schedule starting there.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection`, named by that queue.
  - The evidence says the sweeps start their repairs on projection by name, which the claim paraphrases.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not with one workflow per section.
  - The evidence phrases this as a long-term plan to embed sections in batches rather than one workflow each, preserving the intent qualifier.
- **PASS** In Messaging, `AwaitChatReply`'s poll is replaced by a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence says the chat turn signals ChatReplyReady to the conversation workflow named in its prompt in place of the poll.
- **PASS** Replacing `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and is not yet run live.
  - The evidence explicitly says the signal change was built on 2026-09-27 and is not yet run live.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence describes durable timers, a 10-second typing activity between ticks, and recording the reply in one short activity.
- **PASS** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the change behind Workflow.Patched("chat-reply-by-signal").
- **FAIL** No slot is held while a model writes under the Messaging change. — wrong kind (should be Behaviour)
  - The evidence states no slot is held while a model writes, describing the Messaging change's behaviour rather than a dated status.
- **PASS** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
  - The evidence states the turn stays in the chat workflow rather than a child because it only had to tell its waiter.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue.
  - The evidence lists ExecuteInference, GenerateResponse, the title, and CallLlm on model-chat.
- **PASS** The `model-chat` queue is capped at `chat-perf`'s 4 slots, by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` set to 4.
  - The evidence caps model-chat at chat-perf's 4 slots and cites ModelQueues and Continuum:Workers:ModelChatConcurrency at 4.
- **PASS** Moving chat-model calls onto `model-chat` was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
  - The evidence marks the move done on 2026-09-27 and proven live at 12:00 with four Gateway inferences recording the patch and ExecuteInference on model-chat.
- **PASS** The chat-model calls on `model-chat` are behind `Workflow.Patched`.
  - The evidence says the model-chat calls are behind Workflow.Patched.
- **PASS** One worker serves the `model-chat` queue, composed by the Swarm Worker's host.
  - The evidence says one worker serves the queue, composed by the Swarm Worker's host.
- **PASS** A queue's activities must all be registered on the worker that polls that queue, which is why one worker serves the `model-chat` queue.
  - The evidence states the registration requirement with 'since', giving the rule and its reason for using one worker.
- **PASS** Titles share the `model-chat` queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them.
  - The evidence says titles share the queue, are scheduled after their reply, and so wait behind replies and never ahead.
- **PASS** The Visibility work was done on 2026-09-27 and proven live.
  - The evidence marks Visibility done on 2026-09-27 and proven live.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence says continuum ops queues and the ops_status queues scope read pollers, backlog, oldest wait and rates from DescribeTaskQueue.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence says the command exits 1 when work waits with nobody polling.
- **PASS** `continuum ops sweep`, exposed over MCP as `ops_sweep`, runs the reconcile sweeps.
  - The evidence gives continuum ops sweep with the ops_sweep counterpart running the reconcile sweeps.
- **PASS** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
  - The evidence says 'They replaced the hand-run polls', referring to the two preceding ops commands named in the claim.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest of the metrics.
  - The evidence says the SDK's metrics, including temporal_activity_schedule_to_start_latency, go through OpenTelemetry to the same place as the rest.
- **PASS** The GPU lease is managed by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence gives continuum lease take|release|list with lease_* over MCP.
- **PASS** The GPU lease was done on 2026-09-27 and proven live.
  - The evidence marks the GPU lease done on 2026-09-27 and proven live.
- **PASS** A load, unload or restart refuses while another owner holds `gpu`.
  - The evidence states a load, unload or restart refuses while another owner holds gpu.
- **PASS** The session preflight reports the GPU busy when another owner holds `gpu`.
  - The evidence states the session preflight reports it busy when another owner holds gpu.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence parenthetically defines task queue priority as a priority key on an activity letting a record or title jump ahead in one queue, and the claim restates only that definition.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The evidence states task queue priority is in newer Temporal servers and SDKs, and the claim asserts exactly that availability.
- **PASS** In this project, whether the dev server and Temporalio support task queue priority is unchecked.
  - The evidence states whether the dev server and Temporalio here support it is unchecked, and the claim restates that unchecked status for this project.
- **PASS** Separate queues work today either way, whether or not the dev server and Temporalio support task queue priority.
  - The evidence states separate queues work today either way in the context of the unchecked support, and the claim restates that today-status with the either-way condition spelled out.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation, the Quickstart guide (docs/quickstart.md) covers running an Antigravity coding agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence for the Quickstart row lists running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see, matching the claim exactly.
- **PASS** In the AX documentation, the Local Installer guide (docs/local_installer.md) walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence for the Local Installer row lists walking through ax local, ax ctx, and ax install and promoting tasks unchanged from local Kind to a remote GKE cluster, matching the claim exactly.
- **PASS** In the AX documentation, the AX Studio guide (github.com/agentexecutor/studio) covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence for the AX Studio row lists setting up AX on your computer and starting, watching, and shelling into tasks from a local web app, matching the claim exactly.
- **PASS** In the AX documentation, the Concepts guide (docs/concepts.md) covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence for the Concepts row lists learning what Task, Workspace, and Model each do and how a task moves through phases and conditions, matching the claim exactly.
- **PASS** In the AX documentation, the Manifests guide (docs/manifests.md) is for writing your own YAML and includes an annotated example of every kind.
  - The evidence for the Manifests row lists writing your own YAML with an annotated example of every kind, matching the claim exactly.
- **PASS** In the AX documentation, the Sandbox guide (docs/sandbox.md) covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
  - The evidence for the Sandbox row lists seeing what the runner does on boot and what your command can rely on, namely the metadata server, guest services, and environment, matching the claim exactly.
- **PASS** In the AX documentation, the Runners guide (docs/runner.md) covers understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
  - The evidence for the Runners row lists understanding the contract between the control plane and the task container and building your own runner image to replace the default, matching the claim exactly.
- **PASS** In the AX documentation, the Sessions guide (docs/session.md) covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence for the Sessions row lists associating multi-turn tasks with one sessionId and bringing your own session storage, matching the claim exactly.
- **PASS** In the AX documentation, the Networking guide (docs/networking.md) covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence for the Networking row lists reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client, matching the claim exactly.
- **PASS** In the AX documentation, the Observability guide (docs/observability.md) covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The evidence for the Observability row lists collecting ax-server logs, metrics, traces, and events and configuring where they go, matching the claim exactly.
- **PASS** In the AX documentation, the Architecture guide (DESIGN.md) is for understanding how the control plane fits together, plus the API reference.
  - The evidence for the Architecture row lists understanding how the control plane fits together plus the API reference, matching the claim exactly.
- **PASS** In the AX documentation, the API reference is in DESIGN.md#api-reference, linked from the Architecture guide.
  - The evidence shows the API reference linked to the api-reference anchor in DESIGN.md within the Architecture row, supporting the claim about its location and linkage.
- **PASS** In the AX documentation, the Development guide (docs/development.md) covers building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence for the Development row lists building and running AX from source, running the end-to-end tour, and testing changes, matching the claim exactly.
- **PASS** In the AX documentation, the Roadmap guide (docs/roadmap.md) shows planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence for the Roadmap row lists seeing planned milestones across core specs, actor architecture, agentic environments, and governance, matching the claim exactly.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **PASS** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
  - The evidence comment lists multi-document YAML, file, URL, and stdin as inputs for creating anything, matching the claim's statement about ax create.
- **PASS** ax get tasks lists tasks.
  - The evidence shows ax get tasks with a list comment, directly supporting the claim that it lists tasks.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The evidence shows ax get tasks with -a my-atespace and a comment about listing in another atespace, matching the claim.
- **PASS** ax get task task123 shows the task's full spec plus live status as YAML.
  - The evidence comment for ax get task task123 states full spec plus live status as YAML, exactly as the claim asserts.
- **PASS** ax describe task task123 shows human-readable detail for the task.
  - The evidence comment for ax describe task task123 states human-readable detail, matching the claim.
- **PASS** ax suspend task checkpoints the task's actor state and pauses it.
  - The evidence comment for ax suspend task task123 states checkpoint actor state and pause, matching the claim's description of suspending.
- **PASS** ax resume task resumes a suspended task.
  - The evidence comment for ax resume task task123 states resume a suspended task, directly supporting the claim.
- **PASS** ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.
  - The evidence comment for ax promote task task123 --to prod states copying the task and its bindings to the prod kube context cluster and resuming it there, matching the claim.
- **PASS** ax delete task deletes the named task.
  - The evidence command ax delete task task123 itself shows deletion of a named task, supporting the claim without adding detail.
- **PASS** ax ssh shells into the task's running sandbox, giving an interactive shell.
  - The evidence heading and comment show ax ssh task123 entering the running sandbox for an interactive shell, matching the claim while omitting only the separate debug prerequisite.
- **PASS** A task needs spec.debug: true before ax ssh can shell into it.
  - The evidence parenthetical states a task needs spec.debug: true for the ax ssh interactive shell, supporting the claim as a prerequisite rule.
- **PASS** ax ssh task123 -- ls -la /workspace runs a one-off command in the task's sandbox.
  - The evidence shows ax ssh task123 followed by -- ls -la /workspace marked as a one-off command in the sandbox context, matching the claim.
- **PASS** In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks.
  - The evidence heading states workspaces, gateways, and models follow the same pattern, and the following examples use the same get, describe, and delete forms as tasks, supporting the claim.
- **PASS** ax local start creates or resumes a local Kind + Substrate + AX cluster, taking a server image with --server-image.
  - The evidence shows ax local start with --server-image and a comment about creating or resuming a local Kind, Substrate, and AX cluster, matching the claim.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The evidence comment for ax local status states checking the local environment, Substrate, and AX health, matching the claim.
- **PASS** ax local stop stops the local environment while keeping its state.
  - The evidence comment for ax local stop states stopping the local environment while keeping state, matching the claim.
- **PASS** ax local delete destroys the local environment and cleans up the context it owns.
  - The evidence comment for ax local delete states destroying the local environment and cleaning up the owned context, matching the claim.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it. — not atomic
  - The evidence pairs ax install and ax uninstall in one line about installing or removing AX, so the claim is supported and faithful but combines two distinct commands into one claim.
- **PASS** ax ctx lists kube contexts and the active AX tunnel status.
  - The evidence comment for ax ctx states listing kube contexts and active AX tunnel status, matching the claim.
- **PASS** ax ctx <name> switches the active Kubernetes context in kubeconfig.
  - The evidence comment for ax ctx <name> states switching the active Kubernetes context in kubeconfig, matching the claim.
- **PASS** ax tunnel list shows background tunnels.
  - The evidence shows ax tunnel list with a comment identifying background tunnels, supporting the claim that it shows them.
- **PASS** ax tunnel state lives in ~/.ax/tunnels.
  - The evidence parenthetical states tunnel state lives in ~/.ax/tunnels, directly supporting the claim about where state is stored.

**Missed**
- ax get workspaces displays NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS columns.
- ax get gateways displays NAME, ATESPACE, and EGRESS-RULES columns.
- ax get models displays NAME, ATESPACE, PROVIDER, and MODEL columns.
- ax tunnel stop stops background tunnels.
- ax version reports the AX version.

---

## _ref/ax/README.md > README.md > License

- **FAIL** ax is released under the Apache License 2.0. — wrong kind (should be Decision)
  - The License section for ax states the Apache licence, which supports the claim that ax is released under it as a chosen licensing arrangement rather than a rule stating what must or may only happen.
- **PASS** For ax, the details of the Apache License 2.0 are in the LICENSE file.
  - The evidence directs readers to the LICENSE file for details, which supports the claim that those details are in that file and describes a structural part of the project documentation.

