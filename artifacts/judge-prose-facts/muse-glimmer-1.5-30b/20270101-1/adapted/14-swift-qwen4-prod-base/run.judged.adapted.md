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
  - The evidence gives `Embed` on its own `projection-embed` queue capped at the embedder's capacity and the claim restates that placement without adding detail.
- **PASS** Putting `Embed` on its own queue, capped at the embedder's capacity, was done on 2026-09-27.
  - The evidence marks the `Embed` queue change done on 2026-09-27 and the claim asserts only that completion status.
- **PASS** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, and covers entries and facts.
  - The evidence gives the cap configuration, its value of 2, and coverage for entries and facts, and the claim restates those queue details.
- **PASS** The `projection-embed` queue sits behind `Workflow.Patched` and has no schedule-to-close, since embedding may wait behind a bulk.
  - The evidence gives the `Workflow.Patched` guard, the absence of schedule-to-close, and the bulk-waiting reason, and the claim restates them.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence gives a completed batch of 2,000 and a checked live schedule carrying 2,000, and the claim restates both status facts.
- **PASS** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence gives that the scheduler updates an existing schedule to the current definition so a changed sweep reaches it, and the claim restates that behaviour.
- **PASS** Both the reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule, as of 2026-09-27.
  - The evidence gives completion on 2026-09-27 and both schedules starting sweeps on `maintenance` as read back from the live schedule, and the claim restates that status.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection`, named by that queue.
  - The evidence gives that the sweeps start their repairs on `projection` by name, and the claim restates that starting behaviour.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not with one workflow per section.
  - The evidence gives a long-term batch-embedding intent rather than one workflow each, and the claim preserves both the long-term qualifier and the contrast.
- **PASS** In Messaging, `AwaitChatReply`'s poll is replaced by a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence gives signal replacement through `ChatReplyReady` to the conversation workflow named in the prompt, and the claim restates that design.
- **PASS** Replacing `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and is not yet run live.
  - The evidence gives the signal change as built on 2026-09-27 and not yet run live, and the claim restates that status.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence gives durable timers, a 10-second typing activity between ticks, and one short recording activity, and the claim restates that workflow design.
- **PASS** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence places the change behind `Workflow.Patched("chat-reply-by-signal")`, and the claim restates that guard.
- **FAIL** No slot is held while a model writes under the Messaging change. — wrong kind (should be Behaviour)
  - The evidence states no slot is held while a model writes as a present system behaviour rather than a temporal status, so the expected kind is Behaviour even though the claim faithfully restates the fact.
- **PASS** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
  - The evidence gives staying in the chat workflow rather than a child because the turn only had to tell its waiter, and the claim restates that decision and reason.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue.
  - The evidence lists `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` on `model-chat`, and the claim restates that activity placement.
- **PASS** The `model-chat` queue is capped at `chat-perf`'s 4 slots, by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` set to 4.
  - The evidence gives the `model-chat` cap at `chat-perf`'s 4 slots through `ModelQueues` and the concurrency configuration set to 4, and the claim restates that cap design.
- **PASS** Moving chat-model calls onto `model-chat` was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
  - The evidence gives completion on 2026-09-27, proof live at 12:00, four Gateway inferences, and histories recording the patch and `ExecuteInference` on `model-chat`, and the claim restates that status evidence.
- **PASS** The chat-model calls on `model-chat` are behind `Workflow.Patched`.
  - The evidence places the `model-chat` calls behind `Workflow.Patched`, and the claim restates that guard.
- **PASS** One worker serves the `model-chat` queue, composed by the Swarm Worker's host.
  - The evidence gives one worker serving the queue and composed by the Swarm Worker's host, and the claim resolves the queue reference to `model-chat`.
- **PASS** A queue's activities must all be registered on the worker that polls that queue, which is why one worker serves the `model-chat` queue.
  - The evidence gives the must-register activities rule and its role as the reason for one worker, and the claim restates that rule with its reason.
- **PASS** Titles share the `model-chat` queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them.
  - The evidence gives titles sharing the queue and being scheduled after replies so they wait behind and never ahead, and the claim resolves and restates that behaviour.
- **PASS** The Visibility work was done on 2026-09-27 and proven live.
  - The evidence marks Visibility done on 2026-09-27 and proven live, and the claim restates that status.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence gives `continuum ops queues` and the MCP `queues` scope reading pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`, and the claim restates that behaviour.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence gives exit code 1 when work waits with nobody polling, and the claim restricts that behaviour to `continuum ops queues` without adding detail.
- **PASS** `continuum ops sweep`, exposed over MCP as `ops_sweep`, runs the reconcile sweeps.
  - The evidence gives `continuum ops sweep` as `ops_sweep` running the reconcile sweeps, and the claim restates that behaviour in present tense.
- **PASS** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
  - The evidence says they replaced the hand-run polls, and the claim names the preceding `continuum ops queues` and `continuum ops sweep` commands as the replacements.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest of the metrics.
  - The evidence gives the SDK metrics, including the named latency metric, going through OpenTelemetry to the same place as the rest, and the claim restates that routing design.
- **PASS** The GPU lease is managed by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence gives `continuum lease take|release|list` and `lease_*` over MCP, and the claim restates that management interface.
- **PASS** The GPU lease was done on 2026-09-27 and proven live.
  - The evidence marks the GPU lease done on 2026-09-27 and proven live, and the claim restates that status.
- **PASS** A load, unload or restart refuses while another owner holds `gpu`.
  - The evidence gives a load, unload, or restart refusing while another owner holds `gpu`, and the claim restates that refusal behaviour.
- **PASS** The session preflight reports the GPU busy when another owner holds `gpu`.
  - The evidence gives the session preflight reporting it busy in the `gpu` lease context, and the claim resolves that report to the GPU being busy.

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
  - The evidence comment says create anything from multi-document YAML, a file, a URL, or stdin, and the claim restates exactly that capability.
- **PASS** ax get tasks lists tasks.
  - The evidence shows ax get tasks with the comment list, and the claim states that it lists tasks.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The evidence shows ax get tasks -a my-atespace with the comment list in another atespace, and the claim restates that.
- **PASS** ax get task task123 shows the task's full spec plus live status as YAML.
  - The evidence comment says ax get task task123 gives the full spec plus live status as YAML, and the claim restates that.
- **PASS** ax describe task task123 shows human-readable detail for the task.
  - The evidence comment says ax describe task task123 gives human-readable detail, and the claim restates that.
- **PASS** ax suspend task checkpoints the task's actor state and pauses it.
  - The evidence comment says ax suspend task checkpoints actor state and pauses, and the claim restates both effects of that one command.
- **PASS** ax resume task resumes a suspended task.
  - The evidence comment says ax resume task resumes a suspended task, and the claim restates that.
- **PASS** ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.
  - The evidence comment says promote copies the task and what it binds to the cluster of kube context prod and resumes it there, and the claim restates that.
- **PASS** ax delete task deletes the named task.
  - The bare ax delete task task123 example in the tasks section shows the delete command for a named task, and the claim states that behaviour.
- **PASS** ax ssh shells into the task's running sandbox, giving an interactive shell.
  - The heading and comment show ax ssh task123 gives an interactive shell into the running sandbox, and the claim restates that.
- **PASS** A task needs spec.debug: true before ax ssh can shell into it.
  - The parenthetical on the ssh line says the task needs spec.debug: true, and the claim states that prerequisite as a rule.
- **PASS** ax ssh task123 -- ls -la /workspace runs a one-off command in the task's sandbox.
  - The ssh section heading and the one-off command comment support running ls -la /workspace as a one-off command in the sandbox, and the claim states that.
- **PASS** In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks.
  - The heading after the tasks examples says workspaces, gateways, and models follow the same pattern, and the claim identifies tasks as the reference pattern from the surrounding context.
- **PASS** ax local start creates or resumes a local Kind + Substrate + AX cluster, taking a server image with --server-image.
  - The evidence shows ax local start --server-image with the comment create/resume local Kind + Substrate + AX cluster, and the claim restates that.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The evidence comment says ax local status checks the local environment, Substrate, and AX health, and the claim restates that.
- **PASS** ax local stop stops the local environment while keeping its state.
  - The evidence comment says ax local stop stops the local environment while keeping state, and the claim restates that.
- **PASS** ax local delete destroys the local environment and cleans up the context it owns.
  - The evidence comment says ax local delete destroys the local environment and cleans up owned context, and the claim restates both effects of that one command.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it. — not atomic
  - The evidence line pairs ax install and ax uninstall with install or remove AX on the active Kubernetes cluster, but the claim asserts both separate commands, so it is non-atomic despite being supported and faithful.
- **PASS** ax ctx lists kube contexts and the active AX tunnel status.
  - The evidence comment says ax ctx lists kube contexts and active AX tunnel status, and the claim restates that.
- **PASS** ax ctx <name> switches the active Kubernetes context in kubeconfig.
  - The evidence comment says ax ctx <name> switches the active Kubernetes context in kubeconfig, and the claim restates that.
- **PASS** ax tunnel list shows background tunnels.
  - The evidence shows ax tunnel list with the comment background tunnels, and the claim states that it shows background tunnels.
- **PASS** ax tunnel state lives in ~/.ax/tunnels.
  - The evidence parenthetical says tunnel state lives in ~/.ax/tunnels, and the claim restates that storage location.

**Missed**
- ax tunnel stop stops a tunnel.
- ax version reports the ax version.

---

## _ref/ax/README.md > README.md > License

- **FAIL** ax is released under the Apache License 2.0. — wrong kind (should be Decision)
  - The evidence under the License heading gives the Apache license for ax, and the claim restates that licensing choice without adding a requirement or other detail.
- **PASS** For ax, the details of the Apache License 2.0 are in the LICENSE file.
  - The evidence directs the reader to the LICENSE file for details, and the claim restates that location for the license details without adding a condition.

