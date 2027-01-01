# Judgement — 1

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The TASK_QUEUES.md document was written on 2026-09-27, after the fact-extraction dogfood run hit task queues getting blocked by slow activities twice in one morning.
  - The evidence gives the 2026-09-27 writing date and the twice-in-one-morning dogfood hit, and the heading resolves the pronoun to task queues blocked by slow activities as the claim states, so the claim is sound.
- **PASS** The user asked that any other room be analyzed for improvement on task queues getting blocked by slow activities.
  - The quoted user request to analyze any other room for improvement on task queues blocked by slow activities matches the claim paraphrase without adding or strengthening anything.
- **FAIL** The user said that task queues getting blocked by slow activities is a common recurrence and wished the assistant would be proactive about it, and said that not everything needs to be a single worker. — not atomic
  - The evidence supports the common-recurrence and proactive-wish statements and the separate single-worker statement, but the claim bundles two distinct user statements answering different questions into one assertion.
- **PASS** The TASK_QUEUES.md analysis is based on an analysis from the code and one live run.
  - The status evidence gives an analysis from the code and one live run, which the claim reports as the basis of the document analysis without adding extra detail.
- **PASS** Extraction and projection are fixed, as documented below in TASK_QUEUES.md.
  - The evidence states that extraction and projection are fixed below, and the claim preserves that status and below reference without strengthening it.
- **PASS** The remaining items in TASK_QUEUES.md are proposals.
  - The evidence states that the rest are proposals, and the claim identifies those as the remaining items in the document without adding a condition or certainty.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** A bounded resource sets its worker's concurrency.
  - The evidence states 'A bounded resource sets its worker's concurrency' and the claim repeats that first half without adding or strengthening anything, so it is sound.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence states 'fast work never shares a queue with slow work' and the claim repeats that second half with its 'never' qualifier intact, so it is sound.
- **PASS** Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence states every model-calling activity runs on a queue whose MaxConcurrentActivities is that model's slots and the claim repeats that main clause while omitting only the parenthetical detail, so it is sound.
- **PASS** The runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence gives the runtime table's slot values as `chat-perf` 4, extraction 1, plus one to keep the next request ready and the claim reports those same values without adding anything, so it is sound.
- **PASS** Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
  - The evidence states writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store, and the claim repeats that wording exactly, so it is sound.
- **PASS** Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.
  - The evidence states anything that waits for something else waits by signal and never by holding a slot, with chat reply and person as examples, and the claim repeats that statement fully, so it is sound.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In the Projection work, `Embed` runs on its own queue named `projection-embed`, capped at the embedder's capacity.
  - The evidence names `projection-embed` and states that `Embed` was put on its own queue capped at the embedder's capacity, so the claim restates the same design placement.
- **PASS** Putting `Embed` on its own queue, capped at the embedder's capacity, was done on 2026-09-27.
  - The evidence gives `done 2026-09-27` for putting `Embed` on its own capped queue, matching the claim's status and date.
- **PASS** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, and covers entries and facts.
  - The evidence gives `Continuum:Projection:MaxConcurrentEmbeddings` (2) and says the queue was for entries and facts, supporting both configuration details.
- **PASS** The `projection-embed` queue sits behind `Workflow.Patched` and has no schedule-to-close, since embedding may wait behind a bulk.
  - The evidence states the queue was behind `Workflow.Patched`, had no schedule-to-close, and gives the bulk-waiting reason, matching the claim.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence says the batch was done at 2,000 and that the live schedule was checked to carry 2,000, supporting the status claim.
- **PASS** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence says the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
- **PASS** Both the reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule, as of 2026-09-27.
  - The evidence dates the move to 2026-09-27 and says both schedules start their sweeps on `maintenance`, read back from the live schedule.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection`, named by that queue.
  - The evidence says the sweeps start their repairs on `projection` by name, matching the claim's behaviour.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not with one workflow per section.
  - The evidence gives the long-term intention to embed a source's sections in batches rather than one workflow each, and the claim preserves the long-term qualifier.
- **PASS** In Messaging, `AwaitChatReply`'s poll is replaced by a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence says the poll was replaced by a signal and that the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
- **PASS** Replacing `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and is not yet run live.
  - The evidence explicitly says the signal replacement was built on 2026-09-27 and not yet run live, matching the claim.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence describes durable timers, a 10-second typing activity between ticks, and recording the reply in one short activity, matching the claim.
- **PASS** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the change behind `Workflow.Patched("chat-reply-by-signal")`, exactly as the claim states.
- **FAIL** No slot is held while a model writes under the Messaging change. — wrong kind (should be Behaviour)
  - The evidence states no slot is held while a model writes, but that is a description of system behaviour rather than a temporal status marker, so its kind is Behaviour.
- **PASS** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
  - The evidence states the turn stays in the chat workflow rather than a child because it only had to tell its waiter, a choice with its reason.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue.
  - The evidence lists `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat`, matching the claim.
- **PASS** The `model-chat` queue is capped at `chat-perf`'s 4 slots, by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` set to 4.
  - The evidence gives the `model-chat` cap as `chat-perf`'s 4 slots with `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` at 4, matching the claim.
- **PASS** Moving chat-model calls onto `model-chat` was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
  - The evidence says the work was done on 2026-09-27, proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
- **PASS** The chat-model calls on `model-chat` are behind `Workflow.Patched`.
  - The evidence places the chat-model calls on `model-chat` behind `Workflow.Patched`, as the claim states.
- **PASS** One worker serves the `model-chat` queue, composed by the Swarm Worker's host.
  - The evidence says one worker serves the queue and is composed by the Swarm Worker's host, with the claim resolving the queue reference to `model-chat`.
- **PASS** A queue's activities must all be registered on the worker that polls that queue, which is why one worker serves the `model-chat` queue.
  - The evidence gives the must-register rule and the since-clause explaining why one worker serves the queue, matching the claim.
- **PASS** Titles share the `model-chat` queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them.
  - The evidence says titles share the queue and, because a title is scheduled after its reply, waits behind replies and never ahead, matching the claim.
- **PASS** The Visibility work was done on 2026-09-27 and proven live.
  - The evidence explicitly says Visibility was done on 2026-09-27 and proven live, matching the claim.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence says `continuum ops queues` and MCP `ops_status`'s `queues` scope read pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence says the command exits 1 when work waits with nobody polling, matching the claim.
- **PASS** `continuum ops sweep`, exposed over MCP as `ops_sweep`, runs the reconcile sweeps.
  - The evidence says `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps, matching the claim.
- **PASS** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
  - The evidence says the new ops tools replaced the hand-run polls, and the claim names the two tools that the evidence's pronoun referred to.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest of the metrics.
  - The evidence says the SDK's metrics go through OpenTelemetry to the same place as the rest, matching the claim's routing description.
- **PASS** The GPU lease is managed by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence gives `continuum lease take|release|list` with `lease_*` over MCP, matching the claim's management interface.
- **PASS** The GPU lease was done on 2026-09-27 and proven live.
  - The evidence explicitly says the GPU lease was done on 2026-09-27 and proven live, matching the claim.
- **PASS** A load, unload or restart refuses while another owner holds `gpu`.
  - The evidence says a load, unload or restart refuses while another owner holds `gpu`, matching the claim.
- **PASS** The session preflight reports the GPU busy when another owner holds `gpu`.
  - The evidence says the session preflight reports it busy in the GPU-lease context, and the claim resolves that reference to the GPU.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence defines task queue priority as a priority key on an activity that lets a record or title jump ahead in one queue, and the claim restates that definition without addition.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The evidence states task queue priority is in newer Temporal servers and SDKs, and the claim repeats that availability statement exactly.
- **PASS** In this project, whether the dev server and Temporalio support task queue priority is unchecked.
  - The evidence says whether the dev server and Temporalio here support it is unchecked, and the claim restates that unchecked status for this project with the subject named in full.
- **PASS** Separate queues work today either way, whether or not the dev server and Temporalio support task queue priority.
  - The evidence says separate queues work today either way following the unchecked support question, and the claim restates that today-qualified availability with either way spelled out as support or non-support.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation, the Quickstart guide (docs/quickstart.md) covers running an Antigravity coding agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence lists the Quickstart row as running an Antigravity agent locally, keeping the Gemini key outside the sandbox, and checking sandbox visibility, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Local Installer guide (docs/local_installer.md) walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists the Local Installer row as walking through ax local, ax ctx, ax install, and promoting tasks unchanged from Kind to GKE, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the AX Studio guide (github.com/agentexecutor/studio) covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence lists the AX Studio row as setting up AX locally and starting, watching, and shelling into tasks from a local web app, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Concepts guide (docs/concepts.md) covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence lists the Concepts row as learning what Task, Workspace, and Model do and how tasks move through phases and conditions, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Manifests guide (docs/manifests.md) is for writing your own YAML and includes an annotated example of every kind.
  - The evidence lists the Manifests row as writing your own YAML with an annotated example of every kind, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Sandbox guide (docs/sandbox.md) covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
  - The evidence lists the Sandbox row as seeing what the runner does on boot and what a command can rely on, including the metadata server, guest services, and environment, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Runners guide (docs/runner.md) covers understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
  - The evidence lists the Runners row as understanding the control plane to task container contract and building a replacement runner image, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Sessions guide (docs/session.md) covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence lists the Sessions row as associating multi-turn tasks with one sessionId and bringing your own session storage, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Networking guide (docs/networking.md) covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence lists the Networking row as reaching a running task through the atenet router from the cluster, laptop, or a gRPC client, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Observability guide (docs/observability.md) covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The evidence lists the Observability row as collecting ax-server logs, metrics, traces, and events and configuring where they go, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Architecture guide (DESIGN.md) is for understanding how the control plane fits together, plus the API reference.
  - The evidence lists the Architecture row as understanding how the control plane fits together, plus the API reference, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the API reference is in DESIGN.md#api-reference, linked from the Architecture guide.
  - The evidence shows the Architecture row linking the API reference to DESIGN.md#api-reference, which the claim faithfully restates as its location and link source.
- **PASS** In the AX documentation, the Development guide (docs/development.md) covers building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence lists the Development row as building and running AX from source, running the end-to-end tour, and testing changes, which the claim faithfully restates as its purpose.
- **PASS** In the AX documentation, the Roadmap guide (docs/roadmap.md) shows planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence lists the Roadmap row as seeing planned milestones across core specs, actor architecture, agentic environments, and governance, which the claim faithfully restates as the guide's purpose.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **PASS** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
  - The evidence comment lists creation from multi-document YAML, a file, a URL, or stdin, matching the claim's stated sources.
- **PASS** ax get tasks lists tasks.
  - The evidence shows `ax get tasks` annotated as a list, directly supporting that it lists tasks.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The evidence shows `ax get tasks -a my-atespace` annotated as listing in another atespace, matching the claim.
- **PASS** ax get task task123 shows the task's full spec plus live status as YAML.
  - The evidence annotates `ax get task task123` as showing the full spec plus live status as YAML, matching the claim.
- **PASS** ax describe task task123 shows human-readable detail for the task.
  - The evidence annotates `ax describe task task123` as human-readable detail, matching the claim.
- **PASS** ax suspend task checkpoints the task's actor state and pauses it.
  - The evidence annotates `ax suspend task task123` as checkpointing actor state and pausing, matching the claim's two effects of one command.
- **PASS** ax resume task resumes a suspended task.
  - The evidence annotates `ax resume task task123` as resuming a suspended task, matching the claim.
- **PASS** ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.
  - The evidence annotates promote with copying the task and its bindings to the kube context prod cluster and resuming it there, matching the claim.
- **PASS** ax delete task deletes the named task.
  - The `ax delete task task123` example in the tasks section supports deleting the named task, with no added detail.
- **PASS** ax ssh shells into the task's running sandbox, giving an interactive shell.
  - The section heading and evidence describe shelling into the running sandbox with an interactive shell, matching the claim.
- **PASS** A task needs spec.debug: true before ax ssh can shell into it.
  - The evidence parenthetical states the task needs `spec.debug: true` for the ssh example, supporting the stated prerequisite as a rule.
- **PASS** ax ssh task123 -- ls -la /workspace runs a one-off command in the task's sandbox.
  - The ssh section and the evidence line show `ax ssh task123 -- ls -la /workspace` as a one-off command, matching the claim.
- **PASS** In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks.
  - The evidence states workspaces, gateways, and models follow the same pattern, in the context of the preceding task commands, matching the claim.
- **PASS** ax local start creates or resumes a local Kind + Substrate + AX cluster, taking a server image with --server-image.
  - The evidence shows `ax local start --server-image <img>` annotated as creating/resuming a local Kind + Substrate + AX cluster, matching the claim.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The evidence annotates `ax local status` as checking the local environment, Substrate, and AX health, matching the claim.
- **PASS** ax local stop stops the local environment while keeping its state.
  - The evidence annotates `ax local stop` as stopping the local environment while keeping state, matching the claim.
- **PASS** ax local delete destroys the local environment and cleans up the context it owns.
  - The evidence annotates `ax local delete` as destroying the local environment and cleaning up the owned context, matching the claim.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it. — not atomic
  - The evidence supports install installing and uninstall removing AX on the active cluster, but the claim combines two distinct commands answering two different questions.
- **PASS** ax ctx lists kube contexts and the active AX tunnel status.
  - The evidence annotates `ax ctx` as listing kube contexts and active AX tunnel status, matching the claim.
- **PASS** ax ctx <name> switches the active Kubernetes context in kubeconfig.
  - The evidence annotates `ax ctx <name>` as switching the active Kubernetes context in kubeconfig, matching the claim.
- **PASS** ax tunnel list shows background tunnels.
  - The evidence shows `ax tunnel list` for background tunnels, supporting that it shows them.
- **PASS** ax tunnel state lives in ~/.ax/tunnels.
  - The evidence parenthetical states tunnel state lives in ~/.ax/tunnels, supporting the claim about where state is stored.

**Missed**
- `ax tunnel stop` stops a tunnel.
- `ax version` reports the AX version.

---

## _ref/ax/README.md > README.md > License

- **FAIL** ax is released under the Apache License 2.0. — wrong kind (should be Decision)
  - The evidence under the License heading gives the Apache license for ax, and the claim restates that licensing choice without adding a requirement or other detail.
- **PASS** For ax, the details of the Apache License 2.0 are in the LICENSE file.
  - The evidence directs the reader to the LICENSE file for details, and the claim restates that location for the license details without adding a condition.

