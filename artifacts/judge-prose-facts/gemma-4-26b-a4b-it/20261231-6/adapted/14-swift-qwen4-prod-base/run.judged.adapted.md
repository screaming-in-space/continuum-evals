# Judgement — 1

Extractor `continuum/swift-qwen4-35b-a3b-effort` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

- **PASS** The TASK_QUEUES.md document was written on 2026-09-27, after the fact-extraction dogfood run hit task queues getting blocked by slow activities twice in one morning.
  - The evidence provides the date and the specific event that prompted the document's creation, which the claim correctly identifies by resolving the pronoun 'it'.
- **PASS** The user asked that any other room be analyzed for improvement on task queues getting blocked by slow activities.
  - The evidence is a direct quote of the user's request.
- **FAIL** The user said that task queues getting blocked by slow activities is a common recurrence and wished the assistant would be proactive about it, and said that not everything needs to be a single worker. — not atomic
  - The evidence contains two distinct statements from the user, which the claim combines into one.
- **PASS** The TASK_QUEUES.md analysis is based on an analysis from the code and one live run.
  - The evidence explicitly states the sources used for the analysis.
- **PASS** Extraction and projection are fixed, as documented below in TASK_QUEUES.md.
  - The evidence confirms that extraction and projection are fixed.
- **PASS** The remaining items in TASK_QUEUES.md are proposals.
  - The evidence confirms that the items other than extraction and projection are proposals.

**Missed**
- The user is proactive about task queues getting blocked by slow activities.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

- **PASS** A bounded resource sets its worker's concurrency.
  - The evidence states this directly as a rule.
- **PASS** Fast work never shares a queue with slow work.
  - The evidence states this directly as a rule.
- **PASS** Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
  - The evidence explicitly defines this rule for model-calling activities.
- **PASS** The runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
  - The evidence provides details on how the runtime table determines slot counts.
- **PASS** Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
  - The evidence describes how specific activities are assigned queues.
- **PASS** Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.
  - The evidence describes the mechanism for waiting without holding slots.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **PASS** In the Projection work, `Embed` runs on its own queue named `projection-embed`, capped at the embedder's capacity.
  - The evidence specifies the name, purpose, and capacity constraints of the projection embed queue.
- **PASS** Putting `Embed` on its own queue, capped at the embedder's capacity, was done on 2026-09-27.
  - The evidence explicitly states the task was done on the specified date.
- **PASS** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, and covers entries and facts.
  - The evidence provides the specific cap value, the configuration key used, and the types of data covered.
- **PASS** The `projection-embed` queue sits behind `Workflow.Patched` and has no schedule-to-close, since embedding may wait behind a bulk.
  - The evidence confirms the queue's placement behind a specific workflow and the lack of a schedule-to-close for the stated reason.
- **PASS** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
  - The evidence confirms both the new batch size and the verification of the live schedule.
- **PASS** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
  - The evidence describes the behavior of the scheduler and the reason for the update's effect.
- **PASS** Both the reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule, as of 2026-09-27.
  - The evidence confirms the target queue, the source of the schedule, and the completion date.
- **PASS** The reconcile and orphan sweeps start their repairs on `projection`, named by that queue.
  - The evidence confirms which queue the repairs are targeted at and how they are identified.
- **PASS** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not with one workflow per section.
  - The evidence outlines the long-term intended change for the ingestion workflow.
- **PASS** In Messaging, `AwaitChatReply`'s poll is replaced by a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
  - The evidence explains the mechanism of the new messaging system replacement.
- **PASS** Replacing `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and is not yet run live.
  - The evidence specifies the build date and the current live status of the messaging change.
- **PASS** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.
  - The evidence details the timing and sequence of actions within the conversation workflow.
- **PASS** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
  - The evidence identifies the specific workflow patch name associated with the change.
- **PASS** No slot is held while a model writes under the Messaging change.
  - The evidence directly states that no slot is held during model writing.
- **PASS** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
  - The evidence explains the decision to keep the turn in the chat workflow and the reasoning behind it.
- **PASS** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue.
  - The evidence lists the specific activities that run on the `model-chat` queue.
- **PASS** The `model-chat` queue is capped at `chat-perf`'s 4 slots, by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` set to 4.
  - The evidence provides the capacity limit and the configuration keys responsible for it.
- **PASS** Moving chat-model calls onto `model-chat` was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
  - The evidence confirms the completion date, live status, and specific evidence of that status.
- **PASS** The chat-model calls on `model-chat` are behind `Workflow.Patched`.
  - The evidence confirms that the calls are behind the specified workflow patch.
- **PASS** One worker serves the `model-chat` queue, composed by the Swarm Worker's host.
  - The evidence describes the composition of the worker serving the queue.
- **PASS** A queue's activities must all be registered on the worker that polls that queue, which is why one worker serves the `model-chat` queue.
  - The evidence states the rule for activity registration and explains why it applies to the `model-chat` queue.
- **PASS** Titles share the `model-chat` queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them.
  - The evidence describes the queue sharing behavior and the resulting wait order for titles.
- **PASS** The Visibility work was done on 2026-09-27 and proven live.
  - The evidence confirms the date the visibility work was completed and its live status.
- **PASS** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
  - The evidence describes what data the visibility tools read and from where.
- **PASS** `continuum ops queues` exits 1 when work waits with nobody polling.
  - The evidence provides the exit code condition for `continuum ops queues`.
- **PASS** `continuum ops sweep`, exposed over MCP as `ops_sweep`, runs the reconcile sweeps.
  - The evidence identifies the tool and its purpose in running reconcile sweeps.
- **PASS** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
  - The evidence states that these tools replaced the previous manual process.
- **PASS** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest of the metrics.
  - The evidence describes the path for SDK metrics and where they are sent.
- **PASS** The GPU lease is managed by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
  - The evidence identifies the command and its MCP exposure for GPU lease management.
- **PASS** The GPU lease was done on 2026-09-27 and proven live.
  - The evidence confirms the date the GPU lease work was done and its live status.
- **PASS** A load, unload or restart refuses while another owner holds `gpu`.
  - The evidence describes the behavior of system operations when a GPU is held by another owner.
- **PASS** The session preflight reports the GPU busy when another owner holds `gpu`.
  - The evidence confirms what the session preflight reports in the event of a busy GPU.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

- **PASS** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
  - The evidence provides a definition in parentheses, and the claim accurately extracts it.
- **PASS** Task queue priority is in newer Temporal servers and SDKs.
  - The evidence states that task queue priority is available in newer versions, and the claim reflects this.
- **PASS** In this project, whether the dev server and Temporalio support task queue priority is unchecked.
  - The evidence states that the support status for the dev server and Temporalio is unchecked, and the claim asserts this.
- **PASS** Separate queues work today either way, whether or not the dev server and Temporalio support task queue priority.
  - The evidence indicates that separate queues function regardless of the support status, which the claim summarizes.

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** In the AX documentation, the Quickstart guide (docs/quickstart.md) covers running an Antigravity coding agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence explicitly lists the three tasks covered by the Quickstart guide, and the claim accurately reflects them.
- **PASS** In the AX documentation, the Local Installer guide (docs/local_installer.md) walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The claim accurately summarizes the contents described in the Local Installer row of the table.
- **PASS** In the AX documentation, the AX Studio guide (github.com/agentexecutor/studio) covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The claim accurately reflects the purpose of the AX Studio guide as stated in the table.
- **PASS** In the AX documentation, the Concepts guide (docs/concepts.md) covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The claim accurately summarizes the subjects covered by the Concepts guide.
- **PASS** In the AX documentation, the Manifests guide (docs/manifests.md) is for writing your own YAML and includes an annotated example of every kind.
  - The claim accurately summarizes the purpose and content of the Manifests guide.
- **PASS** In the AX documentation, the Sandbox guide (docs/sandbox.md) covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
  - The claim accurately summarizes what the Sandbox guide covers based on the table entry.
- **PASS** In the AX documentation, the Runners guide (docs/runner.md) covers understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
  - The claim accurately summarizes the content of the Runners guide.
- **PASS** In the AX documentation, the Sessions guide (docs/session.md) covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The claim accurately summarizes the purpose of the Sessions guide.
- **PASS** In the AX documentation, the Networking guide (docs/networking.md) covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The claim accurately summarizes the contents of the Networking guide.
- **PASS** In the AX documentation, the Observability guide (docs/observability.md) covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The claim accurately summarizes the contents of the Observability guide.
- **PASS** In the AX documentation, the Architecture guide (DESIGN.md) is for understanding how the control plane fits together, plus the API reference.
  - The claim accurately summarizes the purpose of the Architecture guide.
- **PASS** In the AX documentation, the API reference is in DESIGN.md#api-reference, linked from the Architecture guide.
  - The claim correctly identifies the structural relationship/link between the Architecture guide and the API reference as shown in the evidence.
- **PASS** In the AX documentation, the Development guide (docs/development.md) covers building and running AX from source, running the end-to-end tour, and testing changes.
  - The claim accurately summarizes the purpose of the Development guide.
- **PASS** In the AX documentation, the Roadmap guide (docs/roadmap.md) shows planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The claim accurately summarizes the content of the Roadmap guide.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **PASS** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
  - The evidence explicitly lists the types of things ax create can handle, which matches the claim.
- **PASS** ax get tasks lists tasks.
  - The evidence shows the command used to list tasks and includes a comment 'list'.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The evidence shows the command with the -a flag and a comment saying it lists in another atespace.
- **PASS** ax get task task123 shows the task's full spec plus live status as YAML.
  - The evidence confirms the command provides the full spec and live status as YAML.
- **PASS** ax describe task task123 shows human-readable detail for the task.
  - The evidence confirms the command provides human-readable details.
- **PASS** ax suspend task checkpoints the task's actor state and pauses it.
  - The evidence confirms the command checkpoints actor state and pauses the task.
- **PASS** ax resume task resumes a suspended task.
  - The evidence confirms the command resumes a suspended task.
- **PASS** ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.
  - The evidence confirms the command copies the task and its bindings to the specified kube context and resumes it.
- **PASS** ax delete task deletes the named task.
  - The evidence shows the command used to delete a task.
- **PASS** ax ssh shells into the task's running sandbox, giving an interactive shell.
  - The evidence confirms the command provides an interactive shell into the task's sandbox.
- **PASS** A task needs spec.debug: true before ax ssh can shell into it.
  - The evidence explicitly states that a task needs spec.debug: true for the ssh command to work.
- **PASS** ax ssh task123 -- ls -la /workspace runs a one-off command in the task's sandbox.
  - The evidence shows the command syntax for running a one-off command in the sandbox.
- **FAIL** In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks. — wrong kind (should be Design)
  - The evidence explicitly states that workspaces, gateways, and models follow the same pattern.
- **PASS** ax local start creates or resumes a local Kind + Substrate + AX cluster, taking a server image with --server-image.
  - The evidence confirms the command's function and its use of the --server-image flag.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The evidence confirms the command checks the local environment, Substrate, and AX health.
- **PASS** ax local stop stops the local environment while keeping its state.
  - The evidence confirms the command stops the environment while keeping its state.
- **PASS** ax local delete destroys the local environment and cleans up the context it owns.
  - The evidence confirms the command destroys the environment and cleans up owned context.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it. — not atomic
  - The evidence confirms both commands, but the claim combines two distinct actions into one statement.
- **PASS** ax ctx lists kube contexts and the active AX tunnel status.
  - The evidence confirms the command lists kube contexts and AX tunnel status.
- **PASS** ax ctx <name> switches the active Kubernetes context in kubeconfig.
  - The evidence confirms the command switches the active Kubernetes context.
- **PASS** ax tunnel list shows background tunnels.
  - The evidence confirms the command lists background tunnels.
- **PASS** ax tunnel state lives in ~/.ax/tunnels.
  - The evidence confirms that the state for background tunnels is stored in ~/.ax/tunnels.

---

## _ref/ax/README.md > README.md > License

- **FAIL** ax is released under the Apache License 2.0. — wrong kind (should be Status)
  - The evidence specifies the license name, which supports the claim that ax is released under it.
- **FAIL** For ax, the details of the Apache License 2.0 are in the LICENSE file. — wrong kind (should be Behaviour)
  - The evidence directs the reader to the LICENSE file for details, supporting the claim that the details are located there.

