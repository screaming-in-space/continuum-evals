# lab/extract-facts/1

- **Run** `extract-facts-1-204629-run` at 2026-12-29 20:46:29Z
- **Extractor** `continuum/swift-qwen4-35b-a3b-effort`
- **Config** extract-facts/1 /  (config 0, `none`)

86 facts from 7 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

0. **[Status]** The TASK_QUEUES.md document was written on 2026-09-27, after the fact-extraction dogfood run hit task queues getting blocked by slow activities twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
1. **[Behaviour]** The user asked that any other room be analyzed for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities.
2. **[Behaviour]** The user said that task queues getting blocked by slow activities is a common recurrence and wished the assistant would be proactive about it, and said that not everything needs to be a single worker.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Status]** The TASK_QUEUES.md analysis is based on an analysis from the code and one live run.
   > **Status:** an analysis from the code and one live run.
4. **[Status]** Extraction and projection are fixed, as documented below in TASK_QUEUES.md.
   > Extraction and projection are fixed (below); the rest are proposals.
5. **[Status]** The remaining items in TASK_QUEUES.md are proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

0. **[Rule]** A bounded resource sets its worker's concurrency.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
1. **[Rule]** Fast work never shares a queue with slow work.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
2. **[Rule]** Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
3. **[Design]** The runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Rule]** Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
   > Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
5. **[Rule]** Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.
   > Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

0. **[Design]** In the Projection work, `Embed` runs on its own queue named `projection-embed`, capped at the embedder's capacity.
   > **Projection** (it was live): put `Embed` on its own queue, capped at the embedder's capacity done 2026-09-27: `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
1. **[Status]** Putting `Embed` on its own queue, capped at the embedder's capacity, was done on 2026-09-27.
   > **Projection** (it was live): put `Embed` on its own queue, capped at the embedder's capacity done 2026-09-27: `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
2. **[Design]** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, and covers entries and facts.
   > **Projection** (it was live): put `Embed` on its own queue, capped at the embedder's capacity done 2026-09-27: `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** The `projection-embed` queue sits behind `Workflow.Patched` and has no schedule-to-close, since embedding may wait behind a bulk.
   > **Projection** (it was live): put `Embed` on its own queue, capped at the embedder's capacity done 2026-09-27: `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Status]** The context sweep's batch was raised to 2,000, and the live schedule was checked to carry 2,000.
   > raise the context sweep's batch done: 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
5. **[Behaviour]** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
   > raise the context sweep's batch done: 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
6. **[Status]** Both the reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule, as of 2026-09-27.
   > move the reconcile and orphan sweeps to a `maintenance` queue done 2026-09-27: both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
7. **[Behaviour]** The reconcile and orphan sweeps start their repairs on `projection`, named by that queue.
   > move the reconcile and orphan sweeps to a `maintenance` queue done 2026-09-27: both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
8. **[Intent]** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not with one workflow per section.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
9. **[Design]** In Messaging, `AwaitChatReply`'s poll is replaced by a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
   > **Messaging:** replace `AwaitChatReply`'s poll with a signal built 2026-09-27, not yet run live: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
10. **[Status]** Replacing `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and is not yet run live.
   > **Messaging:** replace `AwaitChatReply`'s poll with a signal built 2026-09-27, not yet run live: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
11. **[Design]** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.
   > **Messaging:** replace `AwaitChatReply`'s poll with a signal built 2026-09-27, not yet run live: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
12. **[Design]** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
   > **Messaging:** replace `AwaitChatReply`'s poll with a signal built 2026-09-27, not yet run live: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
13. **[Status]** No slot is held while a model writes under the Messaging change.
   > No slot is held while a model writes.
14. **[Decision]** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
15. **[Design]** The chat-model calls `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue.
   > **Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
16. **[Design]** The `model-chat` queue is capped at `chat-perf`'s 4 slots, by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency` set to 4.
   > **Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
17. **[Status]** Moving chat-model calls onto `model-chat` was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and `ExecuteInference` on `model-chat`.
   > **Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
18. **[Design]** The chat-model calls on `model-chat` are behind `Workflow.Patched`.
   > **Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
19. **[Design]** One worker serves the `model-chat` queue, composed by the Swarm Worker's host.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
20. **[Rule]** A queue's activities must all be registered on the worker that polls that queue, which is why one worker serves the `model-chat` queue.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
21. **[Behaviour]** Titles share the `model-chat` queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
22. **[Status]** The Visibility work was done on 2026-09-27 and proven live.
   > **Visibility** done 2026-09-27, proven live: `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
23. **[Behaviour]** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
   > **Visibility** done 2026-09-27, proven live: `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
24. **[Behaviour]** `continuum ops queues` exits 1 when work waits with nobody polling.
   > **Visibility** done 2026-09-27, proven live: `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
25. **[Behaviour]** `continuum ops sweep`, exposed over MCP as `ops_sweep`, runs the reconcile sweeps.
   > **Visibility** done 2026-09-27, proven live: `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
26. **[Decision]** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
   > They replaced the hand-run polls.
27. **[Design]** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest of the metrics.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
28. **[Design]** The GPU lease is managed by `continuum lease take|release|list`, exposed over MCP as `lease_*`.
   > **A GPU lease** done 2026-09-27, proven live: `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
29. **[Status]** The GPU lease was done on 2026-09-27 and proven live.
   > **A GPU lease** done 2026-09-27, proven live: `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
30. **[Behaviour]** A load, unload or restart refuses while another owner holds `gpu`.
   > **A GPU lease** done 2026-09-27, proven live: `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
31. **[Behaviour]** The session preflight reports the GPU busy when another owner holds `gpu`.
   > **A GPU lease** done 2026-09-27, proven live: `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

0. **[Definition]** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
1. **[Status]** Task queue priority is in newer Temporal servers and SDKs.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Status]** In this project, whether the dev server and Temporalio support task queue priority is unchecked.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
3. **[Status]** Separate queues work today either way, whether or not the dev server and Temporalio support task queue priority.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

## _ref/ax/README.md > README.md > Documentation

0. **[Purpose]** In the AX documentation, the Quickstart guide (docs/quickstart.md) covers running an Antigravity coding agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
1. **[Purpose]** In the AX documentation, the Local Installer guide (docs/local_installer.md) walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
2. **[Purpose]** In the AX documentation, the AX Studio guide (github.com/agentexecutor/studio) covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
3. **[Purpose]** In the AX documentation, the Concepts guide (docs/concepts.md) covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
4. **[Purpose]** In the AX documentation, the Manifests guide (docs/manifests.md) is for writing your own YAML and includes an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
5. **[Purpose]** In the AX documentation, the Sandbox guide (docs/sandbox.md) covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
6. **[Purpose]** In the AX documentation, the Runners guide (docs/runner.md) covers understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
7. **[Purpose]** In the AX documentation, the Sessions guide (docs/session.md) covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
8. **[Purpose]** In the AX documentation, the Networking guide (docs/networking.md) covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
9. **[Purpose]** In the AX documentation, the Observability guide (docs/observability.md) covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
10. **[Purpose]** In the AX documentation, the Architecture guide (DESIGN.md) is for understanding how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
11. **[Design]** In the AX documentation, the API reference is in DESIGN.md#api-reference, linked from the Architecture guide.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** In the AX documentation, the Development guide (docs/development.md) covers building and running AX from source, running the end-to-end tour, and testing changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** In the AX documentation, the Roadmap guide (docs/roadmap.md) shows planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

0. **[Behaviour]** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
   > # Create anything (multi-document YAML, file, URL, or stdin) ax create -f examples/simple.yaml
1. **[Behaviour]** ax get tasks lists tasks.
   > ax get tasks                          # list
2. **[Behaviour]** ax get tasks -a my-atespace lists tasks in another atespace.
   > ax get tasks -a my-atespace           # list in another atespace
3. **[Behaviour]** ax get task task123 shows the task's full spec plus live status as YAML.
   > ax get task task123                   # full spec + live status as YAML
4. **[Behaviour]** ax describe task task123 shows human-readable detail for the task.
   > ax describe task task123              # human-readable detail
5. **[Behaviour]** ax suspend task checkpoints the task's actor state and pauses it.
   > ax suspend task task123               # checkpoint actor state and pause
6. **[Behaviour]** ax resume task resumes a suspended task.
   > ax resume task task123                # resume a suspended task
7. **[Behaviour]** ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
8. **[Behaviour]** ax delete task deletes the named task.
   > ax delete task task123
9. **[Behaviour]** ax ssh shells into the task's running sandbox, giving an interactive shell.
   > # Shell into the running sandbox ax ssh task123                        # interactive shell (task needs spec.debug: true)
10. **[Rule]** A task needs spec.debug: true before ax ssh can shell into it.
   > # Shell into the running sandbox ax ssh task123                        # interactive shell (task needs spec.debug: true)
11. **[Behaviour]** ax ssh task123 -- ls -la /workspace runs a one-off command in the task's sandbox.
   > ax ssh task123 -- ls -la /workspace   # one-off command
12. **[Behaviour]** In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks.
   > # Workspaces, gateways, and models follow the same pattern
13. **[Behaviour]** ax local start creates or resumes a local Kind + Substrate + AX cluster, taking a server image with --server-image.
   > # Environment & connection plumbing ax local start --server-image <img>   # create/resume local Kind + Substrate + AX cluster
14. **[Behaviour]** ax local status checks the local environment, Substrate, and AX health.
   > ax local status                       # check local environment, Substrate, and AX health
15. **[Behaviour]** ax local stop stops the local environment while keeping its state.
   > ax local stop                         # stop local environment while keeping state
16. **[Behaviour]** ax local delete destroys the local environment and cleans up the context it owns.
   > ax local delete                       # destroy local environment and clean up owned context
17. **[Behaviour]** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
18. **[Behaviour]** ax ctx lists kube contexts and the active AX tunnel status.
   > ax ctx                                # list kube contexts and active AX tunnel status
19. **[Behaviour]** ax ctx <name> switches the active Kubernetes context in kubeconfig.
   > ax ctx <name>                         # switch active Kubernetes context in kubeconfig
20. **[Behaviour]** ax tunnel list shows background tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)
21. **[Design]** ax tunnel state lives in ~/.ax/tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)

---

## _ref/ax/README.md > README.md > License

0. **[Rule]** ax is released under the Apache License 2.0.
   > Apache License 2.0.
1. **[Design]** For ax, the details of the Apache License 2.0 are in the LICENSE file.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-1-204629-run",
  "startedAt": "2026-12-29T20:46:29.2663513Z",
  "sourcePath": "lab/extract-facts/1",
  "extractor": {
    "modelKey": "continuum/swift-qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c38d-f192-7132-87c4-5334a3ac727a",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f192-78a8-88e4-de7f58a430a1",
          "kind": "Status",
          "statement": "The TASK_QUEUES.md document was written on 2026-09-27, after the fact-extraction dogfood run hit task queues getting blocked by slow activities twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f192-7e75-aef7-122dc2d7f7a9",
          "kind": "Behaviour",
          "statement": "The user asked that any other room be analyzed for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities."
        },
        {
          "ordinal": 2,
          "factId": "01a2c38d-f192-7780-a4c3-1c14fba3ff80",
          "kind": "Behaviour",
          "statement": "The user said that task queues getting blocked by slow activities is a common recurrence and wished the assistant would be proactive about it, and said that not everything needs to be a single worker.",
          "evidence": "This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "01a2c38d-f192-7db5-999c-01121959d7fb",
          "kind": "Status",
          "statement": "The TASK_QUEUES.md analysis is based on an analysis from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 4,
          "factId": "01a2c38d-f192-785b-af4c-3a61f9f37c81",
          "kind": "Status",
          "statement": "Extraction and projection are fixed, as documented below in TASK_QUEUES.md.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 5,
          "factId": "01a2c38d-f192-7599-a95b-4ac76059a823",
          "kind": "Status",
          "statement": "The remaining items in TASK_QUEUES.md are proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38d-f192-75b4-9ac4-e51daa39dab4",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f192-7fdd-a768-36d32d233eac",
          "kind": "Rule",
          "statement": "A bounded resource sets its worker\u0027s concurrency.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f192-79f2-a934-80c9f7afadcd",
          "kind": "Rule",
          "statement": "Fast work never shares a queue with slow work.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38d-f192-75a7-bc81-7e0662ced42e",
          "kind": "Rule",
          "statement": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 3,
          "factId": "01a2c38d-f192-779a-93d0-021f8b933074",
          "kind": "Design",
          "statement": "The runtime table knows the models\u0027 slots: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "01a2c38d-f192-7c2d-85e5-275628216d39",
          "kind": "Rule",
          "statement": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.",
          "evidence": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 5,
          "factId": "01a2c38d-f192-761d-af89-7ba201fa42f0",
          "kind": "Rule",
          "statement": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
          "evidence": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38d-f192-7b13-9501-67efd2150ca8",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f192-7355-aa81-a84406d3ff39",
          "kind": "Design",
          "statement": "In the Projection work, \u0060Embed\u0060 runs on its own queue named \u0060projection-embed\u0060, capped at the embedder\u0027s capacity.",
          "evidence": "**Projection** (it was live): put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity done 2026-09-27: \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f192-701d-90bb-9f2657f54f9f",
          "kind": "Status",
          "statement": "Putting \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity, was done on 2026-09-27.",
          "evidence": "**Projection** (it was live): put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity done 2026-09-27: \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38d-f192-7875-8400-4a1429271edf",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue is capped by \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 at 2, and covers entries and facts.",
          "evidence": "**Projection** (it was live): put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity done 2026-09-27: \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "01a2c38d-f192-7bf7-957a-1a177b04d7c2",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue sits behind \u0060Workflow.Patched\u0060 and has no schedule-to-close, since embedding may wait behind a bulk.",
          "evidence": "**Projection** (it was live): put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity done 2026-09-27: \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "01a2c38d-f192-78ab-9d07-a036f8a1f496",
          "kind": "Status",
          "statement": "The context sweep\u0027s batch was raised to 2,000, and the live schedule was checked to carry 2,000.",
          "evidence": "raise the context sweep\u0027s batch done: 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 5,
          "factId": "01a2c38d-f192-71a2-949c-27f98769c836",
          "kind": "Behaviour",
          "statement": "The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.",
          "evidence": "raise the context sweep\u0027s batch done: 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 6,
          "factId": "01a2c38d-f192-77f9-9afa-b725b089afce",
          "kind": "Status",
          "statement": "Both the reconcile and orphan sweep schedules start their sweeps on the \u0060maintenance\u0060 queue, read back from the live schedule, as of 2026-09-27.",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue done 2026-09-27: both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 7,
          "factId": "01a2c38d-f192-7529-a191-20308ab7d152",
          "kind": "Behaviour",
          "statement": "The reconcile and orphan sweeps start their repairs on \u0060projection\u0060, named by that queue.",
          "evidence": "move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue done 2026-09-27: both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 8,
          "factId": "01a2c38d-f192-75a3-bf44-19e1ddda7bac",
          "kind": "Intent",
          "statement": "Long term, step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches, not with one workflow per section.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 9,
          "factId": "01a2c38d-f192-7924-be57-a3a48d9bc367",
          "kind": "Design",
          "statement": "In Messaging, \u0060AwaitChatReply\u0060\u0027s poll is replaced by a signal: the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt.",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal built 2026-09-27, not yet run live: the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 10,
          "factId": "01a2c38d-f192-746d-a05d-a721182da769",
          "kind": "Status",
          "statement": "Replacing \u0060AwaitChatReply\u0060\u0027s poll with a signal was built on 2026-09-27 and is not yet run live.",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal built 2026-09-27, not yet run live: the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 11,
          "factId": "01a2c38d-f192-71e1-b59a-e4fed02006ae",
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers, with a 10-second typing activity between ticks, then records the reply in one short activity.",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal built 2026-09-27, not yet run live: the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 12,
          "factId": "01a2c38d-f192-7b05-a8a4-c52aae98644a",
          "kind": "Design",
          "statement": "The chat-reply-by-signal change sits behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal built 2026-09-27, not yet run live: the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 13,
          "factId": "01a2c38d-f192-707d-86fd-4509c0bc013f",
          "kind": "Status",
          "statement": "No slot is held while a model writes under the Messaging change.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 14,
          "factId": "01a2c38d-f192-7e88-9b0c-58826b980e75",
          "kind": "Decision",
          "statement": "The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 15,
          "factId": "01a2c38d-f192-7a55-8aa7-1c55d49ab982",
          "kind": "Design",
          "statement": "The chat-model calls \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 run on the \u0060model-chat\u0060 queue.",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 16,
          "factId": "01a2c38d-f192-7446-92bb-b854e0d0c750",
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is capped at \u0060chat-perf\u0060\u0027s 4 slots, by \u0060ModelQueues\u0060 and \u0060Continuum:Workers:ModelChatConcurrency\u0060 set to 4.",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 17,
          "factId": "01a2c38d-f192-7ead-9e90-33e46177604e",
          "kind": "Status",
          "statement": "Moving chat-model calls onto \u0060model-chat\u0060 was done on 2026-09-27 and proven live at 12:00, with four Gateway inferences whose histories record the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060.",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 18,
          "factId": "01a2c38d-f192-71e1-ac8a-13db1d1cc8ce",
          "kind": "Design",
          "statement": "The chat-model calls on \u0060model-chat\u0060 are behind \u0060Workflow.Patched\u0060.",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots done 2026-09-27, proven live at 12:00 (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 19,
          "factId": "01a2c38d-f192-7a9d-9ab3-44294acdd6c0",
          "kind": "Design",
          "statement": "One worker serves the \u0060model-chat\u0060 queue, composed by the Swarm Worker\u0027s host.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 20,
          "factId": "01a2c38d-f192-7c24-a30f-b786445034d8",
          "kind": "Rule",
          "statement": "A queue\u0027s activities must all be registered on the worker that polls that queue, which is why one worker serves the \u0060model-chat\u0060 queue.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 21,
          "factId": "01a2c38d-f192-74ff-b81c-b9bf03e50209",
          "kind": "Behaviour",
          "statement": "Titles share the \u0060model-chat\u0060 queue, and because a title is scheduled after its reply, a title waits behind replies and never ahead of them.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 22,
          "factId": "01a2c38d-f192-70cd-8fa0-14d4887ffad5",
          "kind": "Status",
          "statement": "The Visibility work was done on 2026-09-27 and proven live.",
          "evidence": "**Visibility** done 2026-09-27, proven live: \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 23,
          "factId": "01a2c38d-f192-7fcd-8e13-f1cc1530d5bc",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060, and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope, reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "**Visibility** done 2026-09-27, proven live: \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 24,
          "factId": "01a2c38d-f192-78b0-acc7-a7725ac9af99",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "**Visibility** done 2026-09-27, proven live: \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 25,
          "factId": "01a2c38d-f192-72f8-abee-6ff04215c6d6",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops sweep\u0060, exposed over MCP as \u0060ops_sweep\u0060, runs the reconcile sweeps.",
          "evidence": "**Visibility** done 2026-09-27, proven live: \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 26,
          "factId": "01a2c38d-f192-7c26-9926-bbcb4d2c8d7b",
          "kind": "Decision",
          "statement": "\u0060continuum ops queues\u0060 and \u0060continuum ops sweep\u0060 replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 27,
          "factId": "01a2c38d-f192-70ba-bac9-46517dfd9522",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics, including \u0060temporal_activity_schedule_to_start_latency\u0060, go through OpenTelemetry to the same place as the rest of the metrics.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 28,
          "factId": "01a2c38d-f192-7651-a654-d65cb9fd0dc0",
          "kind": "Design",
          "statement": "The GPU lease is managed by \u0060continuum lease take|release|list\u0060, exposed over MCP as \u0060lease_*\u0060.",
          "evidence": "**A GPU lease** done 2026-09-27, proven live: \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 29,
          "factId": "01a2c38d-f192-7b4f-a014-af560da13ff3",
          "kind": "Status",
          "statement": "The GPU lease was done on 2026-09-27 and proven live.",
          "evidence": "**A GPU lease** done 2026-09-27, proven live: \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 30,
          "factId": "01a2c38d-f192-7a48-baa4-6c4b6793988d",
          "kind": "Behaviour",
          "statement": "A load, unload or restart refuses while another owner holds \u0060gpu\u0060.",
          "evidence": "**A GPU lease** done 2026-09-27, proven live: \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 31,
          "factId": "01a2c38d-f192-7f0a-a352-40cd4e14c46e",
          "kind": "Behaviour",
          "statement": "The session preflight reports the GPU busy when another owner holds \u0060gpu\u0060.",
          "evidence": "**A GPU lease** done 2026-09-27, proven live: \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38d-f192-776c-b903-a6d03b7139da",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f192-753e-afbd-fe6b5db3a38e",
          "kind": "Definition",
          "statement": "Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f192-76a5-bc07-445bbf3d34c2",
          "kind": "Status",
          "statement": "Task queue priority is in newer Temporal servers and SDKs.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "01a2c38d-f192-79d8-a645-9b5134ee0280",
          "kind": "Status",
          "statement": "In this project, whether the dev server and Temporalio support task queue priority is unchecked.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 3,
          "factId": "01a2c38d-f192-7c05-8885-fb568dae8640",
          "kind": "Status",
          "statement": "Separate queues work today either way, whether or not the dev server and Temporalio support task queue priority.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38d-f192-717b-9988-b7414697e0d7",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f192-7342-9631-babfa3c95fd9",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Quickstart guide (docs/quickstart.md) covers running an Antigravity coding agent on a local cluster, keeping the Gemini API key outside the sandbox, and checking what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f192-7fa8-9dd0-1024ebc8eb47",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Local Installer guide (docs/local_installer.md) walks through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38d-f192-7c9c-82ec-9ce4dddaf05c",
          "kind": "Purpose",
          "statement": "In the AX documentation, the AX Studio guide (github.com/agentexecutor/studio) covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c38d-f192-7efa-a82f-5457f64f2214",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Concepts guide (docs/concepts.md) covers what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c38d-f192-7084-b4db-5ef57cc581ac",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Manifests guide (docs/manifests.md) is for writing your own YAML and includes an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c38d-f192-7e7e-a7f5-e6146f608677",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Sandbox guide (docs/sandbox.md) covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c38d-f192-79fb-9028-9d931a7e9fe8",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Runners guide (docs/runner.md) covers understanding the contract between the control plane and the task container, and building your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c38d-f192-739a-865a-3a4dd1e98fef",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Sessions guide (docs/session.md) covers associating multi-turn tasks with one \u0060sessionId\u0060 and bringing your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c38d-f192-7bcb-b42f-cb237a78b0d9",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Networking guide (docs/networking.md) covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c38d-f192-72c9-86a8-afbb35abad6e",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Observability guide (docs/observability.md) covers collecting ax-server\u0027s logs, metrics, traces, and events, and configuring where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c38d-f192-7c1c-9ce6-1657deeace78",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Architecture guide (DESIGN.md) is for understanding how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c38d-f192-7b6a-8ee1-d535fa085388",
          "kind": "Design",
          "statement": "In the AX documentation, the API reference is in DESIGN.md#api-reference, linked from the Architecture guide.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c38d-f192-79fa-b8fb-7e27445eca5e",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Development guide (docs/development.md) covers building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c38d-f192-7ebf-b288-74bd6449445e",
          "kind": "Purpose",
          "statement": "In the AX documentation, the Roadmap guide (docs/roadmap.md) shows planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38d-f192-7368-aff6-2f0b0f1a7d91",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f192-783e-a057-dc356358375f",
          "kind": "Behaviour",
          "statement": "ax create can create anything from multi-document YAML, a file, a URL, or stdin.",
          "evidence": "# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml"
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f193-79fa-9388-9dea6912a297",
          "kind": "Behaviour",
          "statement": "ax get tasks lists tasks.",
          "evidence": "ax get tasks                          # list"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38d-f193-7df3-9239-1f28c933a8e9",
          "kind": "Behaviour",
          "statement": "ax get tasks -a my-atespace lists tasks in another atespace.",
          "evidence": "ax get tasks -a my-atespace           # list in another atespace"
        },
        {
          "ordinal": 3,
          "factId": "01a2c38d-f193-7857-90f3-b15400584dee",
          "kind": "Behaviour",
          "statement": "ax get task task123 shows the task\u0027s full spec plus live status as YAML.",
          "evidence": "ax get task task123                   # full spec \u002B live status as YAML"
        },
        {
          "ordinal": 4,
          "factId": "01a2c38d-f193-7318-963b-c1dc3fd48011",
          "kind": "Behaviour",
          "statement": "ax describe task task123 shows human-readable detail for the task.",
          "evidence": "ax describe task task123              # human-readable detail"
        },
        {
          "ordinal": 5,
          "factId": "01a2c38d-f193-7dee-8416-d2c743c087c5",
          "kind": "Behaviour",
          "statement": "ax suspend task checkpoints the task\u0027s actor state and pauses it.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 6,
          "factId": "01a2c38d-f193-7808-9dd2-87711fef449a",
          "kind": "Behaviour",
          "statement": "ax resume task resumes a suspended task.",
          "evidence": "ax resume task task123                # resume a suspended task"
        },
        {
          "ordinal": 7,
          "factId": "01a2c38d-f193-75ea-97d5-8842e988cc12",
          "kind": "Behaviour",
          "statement": "ax promote task --to prod copies the task and what the task binds to the cluster of kube context prod, and resumes it there.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 8,
          "factId": "01a2c38d-f193-7506-b196-9c174161cc00",
          "kind": "Behaviour",
          "statement": "ax delete task deletes the named task.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 9,
          "factId": "01a2c38d-f193-7d41-8f64-501036ae6ff9",
          "kind": "Behaviour",
          "statement": "ax ssh shells into the task\u0027s running sandbox, giving an interactive shell.",
          "evidence": "# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 10,
          "factId": "01a2c38d-f193-77d1-8d4c-792be33eec15",
          "kind": "Rule",
          "statement": "A task needs spec.debug: true before ax ssh can shell into it.",
          "evidence": "# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 11,
          "factId": "01a2c38d-f193-7ecf-ab3d-ec8a71aabbc8",
          "kind": "Behaviour",
          "statement": "ax ssh task123 -- ls -la /workspace runs a one-off command in the task\u0027s sandbox.",
          "evidence": "ax ssh task123 -- ls -la /workspace   # one-off command"
        },
        {
          "ordinal": 12,
          "factId": "01a2c38d-f193-7c2b-8087-c12940eb5857",
          "kind": "Behaviour",
          "statement": "In the ax CLI, workspaces, gateways, and models follow the same command pattern as tasks.",
          "evidence": "# Workspaces, gateways, and models follow the same pattern"
        },
        {
          "ordinal": 13,
          "factId": "01a2c38d-f193-77c9-a005-8705503c26bb",
          "kind": "Behaviour",
          "statement": "ax local start creates or resumes a local Kind \u002B Substrate \u002B AX cluster, taking a server image with --server-image.",
          "evidence": "# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster"
        },
        {
          "ordinal": 14,
          "factId": "01a2c38d-f193-71bc-916d-a327380fed81",
          "kind": "Behaviour",
          "statement": "ax local status checks the local environment, Substrate, and AX health.",
          "evidence": "ax local status                       # check local environment, Substrate, and AX health"
        },
        {
          "ordinal": 15,
          "factId": "01a2c38d-f193-702d-bc81-bcd5c87fbf1a",
          "kind": "Behaviour",
          "statement": "ax local stop stops the local environment while keeping its state.",
          "evidence": "ax local stop                         # stop local environment while keeping state"
        },
        {
          "ordinal": 16,
          "factId": "01a2c38d-f193-7a01-b56c-33a298bb05ca",
          "kind": "Behaviour",
          "statement": "ax local delete destroys the local environment and cleans up the context it owns.",
          "evidence": "ax local delete                       # destroy local environment and clean up owned context"
        },
        {
          "ordinal": 17,
          "factId": "01a2c38d-f193-7fe2-9120-8d1ddb8366e7",
          "kind": "Behaviour",
          "statement": "ax install installs AX on the active Kubernetes cluster, and ax uninstall removes it.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 18,
          "factId": "01a2c38d-f193-705a-a3db-fc1569f06b08",
          "kind": "Behaviour",
          "statement": "ax ctx lists kube contexts and the active AX tunnel status.",
          "evidence": "ax ctx                                # list kube contexts and active AX tunnel status"
        },
        {
          "ordinal": 19,
          "factId": "01a2c38d-f193-7c7e-b888-9c2eaf8ee3c4",
          "kind": "Behaviour",
          "statement": "ax ctx \u003Cname\u003E switches the active Kubernetes context in kubeconfig.",
          "evidence": "ax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig"
        },
        {
          "ordinal": 20,
          "factId": "01a2c38d-f193-7e62-bfd3-f4aca878a322",
          "kind": "Behaviour",
          "statement": "ax tunnel list shows background tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        },
        {
          "ordinal": 21,
          "factId": "01a2c38d-f193-7113-a112-8e23eccf7666",
          "kind": "Design",
          "statement": "ax tunnel state lives in ~/.ax/tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38d-f193-74da-870e-a7496c59fbbb",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38d-f193-70da-a223-ac92f921fb93",
          "kind": "Rule",
          "statement": "ax is released under the Apache License 2.0.",
          "evidence": "Apache License 2.0."
        },
        {
          "ordinal": 1,
          "factId": "01a2c38d-f193-7874-ae26-166c894bca15",
          "kind": "Design",
          "statement": "For ax, the details of the Apache License 2.0 are in the LICENSE file.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
