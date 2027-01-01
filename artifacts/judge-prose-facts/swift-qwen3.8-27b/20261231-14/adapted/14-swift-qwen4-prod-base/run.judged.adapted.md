# Judgement — 1

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The TASK_QUEUES.md document was written on 2026-09-27, after the fact-extraction dogfood run hit task queues getting blocked by slow activities twice in one morning.
  - The evidence gives the writing date and the dogfood-run incident, and the claim accurately names the incident using the section title.
- **FAIL** The user asked that any other room be analyzed for improvement on task queues getting blocked by slow activities. — wrong kind (should be Status)
  - The quoted user request directly supports that the user asked for analysis of other room for improvement on task queues getting blocked by slow activities.
- **FAIL** The user said that task queues getting blocked by slow activities is a common recurrence and wished the assistant would be proactive about it, and said that not everything needs to be a single worker. — not atomic, wrong kind (should be Status)
  - The evidence supports both user statements, but the claim combines a common-recurrence/proactivity wish with a separate single-worker remark.
- **PASS** The TASK_QUEUES.md analysis is based on an analysis from the code and one live run.
  - The status line says the analysis comes from the code and one live run, and the claim restates that as the analysis's basis.
- **PASS** Extraction and projection are fixed, as documented below in TASK_QUEUES.md.
  - The evidence says extraction and projection are fixed and that the relevant detail is below, which the claim restates.
- **PASS** The remaining items in TASK_QUEUES.md are proposals.
  - The evidence says the rest are proposals, and the claim identifies that remainder as the remaining items in the document.

**Missed**
- Task queues are described as the place where slow work blocks fast work.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** A bounded resource sets its worker's concurrency.
  - The bold rule explicitly states that a bounded resource sets its worker's concurrency, and the claim restates that exact rule without adding anything.
- **PASS** Fast work never shares a queue with slow work.
  - The bold rule explicitly states that fast work never shares a queue with slow work, so the claim is a direct restatement.
- **PASS** Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The bullet says model-calling activities run on queues whose MaxConcurrentActivities is that model's slots, which is exactly what the claim asserts.
- **PASS** The runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The parenthetical in the bullet identifies the runtime table as knowing those slot values, including chat-perf 4, extraction 1, and the plus-one readiness slot.
- **PASS** Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
  - The bullet explicitly assigns separate queues to writes, notifications, deliveries, and sweeps with the stated cap options.
- **PASS** Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.
  - The bullet explicitly says waiting work waits by signal and never by holding a slot, so the claim is a direct restatement.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In the Projection work, `Embed` runs on its own queue named `projection-embed`, capped at the embedder's capacity.
  - The evidence states the completed Projection change puts Embed on projection-embed capped at the embedder's capacity, and the claim asserts that design fact.
- **PASS** Putting `Embed` on its own queue, capped at the embedder's capacity, was done on 2026-09-27.
  - The evidence marks the Embed queue change as done on 2026-09-27, and the claim asserts that completion date.
- **FAIL** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, and covers entries and facts. — not atomic
  - The evidence gives the projection-embed setting, its value of 2, and its scope for entries and facts, so the quoted details are supported, but the claim combines two separate design facts.
- **FAIL** The `projection-embed` queue sits behind `Workflow.Patched` and has no schedule-to-close, since embedding may wait behind a bulk. — not atomic
  - The evidence says projection-embed is behind Workflow.Patched and has no schedule-to-close because it may wait behind a bulk, but the claim bundles two separate configuration assertions.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence says the context sweep batch was raised to 2,000 and that the live schedule was checked to carry 2,000, so the status claim is supported.
- **PASS** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence says the scheduler now updates an existing schedule to the current definition so a changed sweep reaches it, and the claim asserts that behaviour with its reason.
- **PASS** Both the reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule, as of 2026-09-27.
  - The evidence says both schedules start their sweeps on maintenance, read back from the live schedule, as of the done date, and the claim asserts that status.
- **FAIL** The reconcile and orphan sweeps start their repairs on `projection`, named by that queue. — unsupported, unfaithful, not standalone
  - The evidence says the sweeps start repairs on projection by name, but the claim adds the unclear phrase “named by that queue,” which is not stated.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not with one workflow per section.
  - The evidence marks batched embedding in step 1's ingestion workflow as long term, and the claim states that intended future behaviour.
- **PASS** In Messaging, `AwaitChatReply`'s poll is replaced by a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence describes the Messaging change replacing the poll with a ChatReplyReady signal to the named conversation workflow, and the claim summarizes that design.
- **PASS** Replacing `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and is not yet run live.
  - The evidence says the Messaging signal change was built on 2026-09-27 and not yet run live, and the claim states exactly that status.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence says the conversation workflow waits on durable timers with a 10-second typing activity between ticks and then records the reply in one short activity.
- **PASS** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the chat-reply-by-signal change behind Workflow.Patched("chat-reply-by-signal"), and the claim states that dependency.
- **FAIL** No slot is held while a model writes under the Messaging change. — wrong kind (should be Behaviour)
  - The evidence under the Messaging change says no slot is held while a model writes, and the claim correctly attributes that behaviour to the Messaging change.
- **PASS** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
  - The evidence says the turn stays in the chat workflow rather than a child because it only had to tell its waiter, and the claim states that decision and reason.
- **FAIL** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue. — not standalone
  - The evidence lists ExecuteInference, GenerateResponse, the title, and CallLlm on model-chat, so the claim is supported, though “the title” is not named in full for a standalone reader.
- **PASS** The `model-chat` queue is capped at `chat-perf`'s 4 slots, by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` set to 4.
  - The evidence says model-chat is capped at chat-perf's 4 slots with ModelQueues and Continuum:Workers:ModelChatConcurrency set to 4, and the claim asserts that design.
- **PASS** Moving chat-model calls onto `model-chat` was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
  - The evidence says the model-chat move was done on 2026-09-27, proven live at 12:00, with four Gateway inferences whose histories record the patch and ExecuteInference on model-chat.
- **PASS** The chat-model calls on `model-chat` are behind `Workflow.Patched`.
  - The evidence places the model-chat chat-model calls behind Workflow.Patched, and the claim states that dependency.
- **PASS** One worker serves the `model-chat` queue, composed by the Swarm Worker's host.
  - The evidence says one worker serves the model-chat queue, composed by the Swarm Worker's host, and the claim states that design.
- **PASS** A queue's activities must all be registered on the worker that polls that queue, which is why one worker serves the `model-chat` queue.
  - The evidence gives the rule that a queue's activities must all be registered on the polling worker and uses that as the reason one worker serves model-chat.
- **FAIL** Titles share the `model-chat` queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them. — not standalone
  - The evidence says titles share model-chat and are scheduled after replies so they wait behind replies, but the claim uses the bare subject “Titles” without naming what titles are.
- **PASS** The Visibility work was done on 2026-09-27 and proven live.
  - The evidence says the Visibility work was done on 2026-09-27 and proven live, and the claim states that status.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence says continuum ops queues and the MCP ops_status queues scope read each queue's pollers, backlog, oldest wait, and rates from DescribeTaskQueue.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence says continuum ops queues exits 1 when work waits with nobody polling, and the claim states that behaviour.
- **PASS** `continuum ops sweep`, exposed over MCP as `ops_sweep`, runs the reconcile sweeps.
  - The evidence says continuum ops sweep, exposed as ops_sweep over MCP, runs the reconcile sweeps, and the claim states that behaviour.
- **FAIL** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls. — wrong kind (should be Status)
  - The evidence says the ops commands replaced the hand-run polls, so the assertion is supported, but it is a current replacement status rather than a stated choice between alternatives.
- **FAIL** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest of the metrics. — wrong kind (should be Behaviour)
  - The evidence says the SDK's metrics, including temporal_activity_schedule_to_start_latency, go through OpenTelemetry to the same place as the rest, and the claim states that routing behaviour.
- **PASS** The GPU lease is managed by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence gives continuum lease take|release|list and lease_* over MCP for the GPU lease, and the claim summarizes that management design.
- **PASS** The GPU lease was done on 2026-09-27 and proven live.
  - The evidence says the GPU lease was done on 2026-09-27 and proven live, and the claim states that status.
- **PASS** A load, unload or restart refuses while another owner holds `gpu`.
  - The evidence says a load, unload, or restart refuses while another owner holds gpu, and the claim states that behaviour.
- **PASS** The session preflight reports the GPU busy when another owner holds `gpu`.
  - The evidence says the session preflight reports the GPU busy while another owner holds gpu, and the claim states that behaviour.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The parenthetical defines task queue priority as a priority key on an activity with the stated queue-ahead effect, so the claim is sound.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The sentence states that task queue priority is in newer Temporal servers and SDKs, matching the claim.
- **PASS** In this project, whether the dev server and Temporalio support task queue priority is unchecked.
  - The evidence says that support in the project's dev server and Temporalio is unchecked, which is exactly what the claim asserts.
- **FAIL** Separate queues work today either way, whether or not the dev server and Temporalio support task queue priority. — unfaithful, not standalone
  - The evidence gives the project-local fact that separate queues work today either way, while the claim omits the project scope and so overgeneralizes the scope.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation, the Quickstart guide (docs/quickstart.md) covers running an Antigravity coding agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence gives the Quickstart guide's purpose as running the agent, keeping the API key outside the sandbox, and checking sandbox visibility, which is exactly what the claim asserts.
- **PASS** In the AX documentation, the Local Installer guide (docs/local_installer.md) walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence says the Local Installer guide is read to walk through those commands and promotion flow, matching the claim's asserted purpose.
- **PASS** In the AX documentation, the AX Studio guide (github.com/agentexecutor/studio) covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence gives the AX Studio entry's purpose as setting up AX locally and starting, watching, and shelling into tasks from a local web app, which the claim states.
- **PASS** In the AX documentation, the Concepts guide (docs/concepts.md) covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence says the Concepts guide is read to learn what the named objects do and how tasks move through phases and conditions, which is what the claim asserts.
- **PASS** In the AX documentation, the Manifests guide (docs/manifests.md) is for writing your own YAML and includes an annotated example of every kind.
  - The evidence states the Manifests guide is for writing YAML with an annotated example of every kind, and the claim asserts that same purpose and content.
- **PASS** In the AX documentation, the Sandbox guide (docs/sandbox.md) covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
  - The evidence gives the Sandbox guide's purpose as seeing what the runner does on boot and what the command can rely on, matching the claim.
- **PASS** In the AX documentation, the Runners guide (docs/runner.md) covers understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
  - The evidence says the Runners guide is for understanding the control-plane/container contract and building a replacement runner image, which is exactly what the claim asserts.
- **PASS** In the AX documentation, the Sessions guide (docs/session.md) covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence states the Sessions guide is for associating multi-turn tasks with one sessionId and bringing custom session storage, matching the claim.
- **PASS** In the AX documentation, the Networking guide (docs/networking.md) covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence gives the Networking guide's purpose as reaching a running task through the atenet router from listed origins, which the claim states.
- **PASS** In the AX documentation, the Observability guide (docs/observability.md) covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The evidence says the Observability guide is for collecting ax-server logs, metrics, traces, and events and configuring their destination, matching the claim.
- **PASS** In the AX documentation, the Architecture guide (DESIGN.md) is for understanding how the control plane fits together, plus the API reference.
  - The evidence gives the Architecture guide's purpose as understanding how the control plane fits together plus the API reference, which the claim asserts.
- **PASS** In the AX documentation, the API reference is in DESIGN.md#api-reference, linked from the Architecture guide.
  - The evidence links the API reference from the Architecture row to DESIGN.md#api-reference, supporting the claimed location and link relationship.
- **PASS** In the AX documentation, the Development guide (docs/development.md) covers building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence says the Development guide is for building and running from source, running the end-to-end tour, and testing changes, which the claim states.
- **PASS** In the AX documentation, the Roadmap guide (docs/roadmap.md) shows planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence gives the Roadmap guide's purpose as seeing planned milestones across the listed areas, matching the claim.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **PASS** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
  - The comment says create anything from multi-document YAML, file, URL, or stdin, and the claim asserts exactly that.
- **PASS** ax get tasks lists tasks.
  - The comment for ax get tasks is list, and the claim states that it lists tasks.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The comment says list in another atespace, and the claim states the same for the -a flag.
- **PASS** ax get task task123 shows the task's full spec plus live status as YAML.
  - The comment says full spec + live status as YAML, and the claim states the same.
- **PASS** ax describe task task123 shows human-readable detail for the task.
  - The comment says human-readable detail, and the claim states the same for describe task.
- **PASS** ax suspend task checkpoints the task's actor state and pauses it.
  - The comment says checkpoint actor state and pause, and the claim states that behavior.
- **PASS** ax resume task resumes a suspended task.
  - The comment says resume a suspended task, and the claim states the same.
- **PASS** ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.
  - The comment describes copying the task and what it binds to the target kube context cluster and resuming it there, and the claim states the same.
- **PASS** ax delete task deletes the named task.
  - The command line shows deleting task123, and the claim generalizes that to deleting the named task in the same command pattern.
- **PASS** ax ssh shells into the task's running sandbox, giving an interactive shell.
  - The evidence says ax ssh provides an interactive shell into the running sandbox, and the claim states that while omitting the debug condition.
- **PASS** A task needs spec.debug: true before ax ssh can shell into it.
  - The evidence explicitly says the task needs spec.debug: true for the interactive shell, and the claim states that requirement.
- **PASS** ax ssh task123 -- ls -la /workspace runs a one-off command in the task's sandbox.
  - The comment says one-off command, and the command form shows running a command in the sandbox context.
- **PASS** In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks.
  - The preceding task commands establish the pattern, and the comment says workspaces, gateways, and models follow the same pattern.
- **PASS** ax local start creates or resumes a local Kind + Substrate + AX cluster, taking a server image with --server-image.
  - The comment says create/resume a local Kind + Substrate + AX cluster, and the command line shows the --server-image flag.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The comment says check local environment, Substrate, and AX health, and the claim states the same.
- **PASS** ax local stop stops the local environment while keeping its state.
  - The comment says stop the local environment while keeping state, and the claim states the same.
- **PASS** ax local delete destroys the local environment and cleans up the context it owns.
  - The comment says destroy the local environment and clean up owned context, and the claim states the same.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it. — not atomic
  - The evidence supports both install and uninstall, but the claim combines two separate command behaviors into one fact.
- **PASS** ax ctx lists kube contexts and the active AX tunnel status.
  - The comment says list kube contexts and active AX tunnel status, and the claim states the same.
- **PASS** ax ctx <name> switches the active Kubernetes context in kubeconfig.
  - The comment says switch active Kubernetes context in kubeconfig, and the claim states the same.
- **PASS** ax tunnel list shows background tunnels.
  - The comment says background tunnels, and the claim says ax tunnel list shows them.
- **PASS** ax tunnel state lives in ~/.ax/tunnels.
  - The evidence says state lives in ~/.ax/tunnels, and the claim states that state location.

**Missed**
- ax get workspaces lists workspaces with NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS columns.
- ax get gateways lists gateways with NAME, ATESPACE, and EGRESS-RULES columns.
- ax get models lists models with NAME, ATESPACE, PROVIDER, and MODEL columns.

---

## _ref/ax/README.md > README.md > License

- **FAIL** ax is released under the Apache License 2.0. — wrong kind (should be Status)
  - The License section names Apache License 2.0 for ax, which supports the claim that ax is released under that license.
- **PASS** For ax, the details of the Apache License 2.0 are in the LICENSE file.
  - The evidence directs the reader to the LICENSE file for details, so the claim that those details are in that file is sound.

