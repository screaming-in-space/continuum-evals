# lab/extract-facts/1

- **Run** `extract-facts-1-215502-run` at 2026-12-29 21:55:02Z
- **Extractor** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Config** extract-facts/1 /  (config 0, `none`)

108 facts from 7 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

0. **[Status]** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
   > `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed
1. **[Status]** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.
   > `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions)
2. **[Status]** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
3. **[Status]** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
4. **[Status]** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
   > `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog
5. **[Status]** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio.
   > `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio
6. **[Status]** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply.
   > `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply
7. **[Status]** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in.
   > `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed
8. **[Status]** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card.
   > `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)
9. **[Status]** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
   > `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27)
10. **[Status]** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
   > `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`
11. **[Design]** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue.
   > `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`
12. **[Status]** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
   > `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it
13. **[Status]** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
   > `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

0. **[Design]** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2.
   > Projection embeddings are on their own queue, capped at the embedder's capacity.
1. **[Design]** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts.
   > Projection embeddings are on their own queue, capped at the embedder's capacity.
2. **[Design]** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.
   > Projection embeddings are on their own queue, capped at the embedder's capacity.
3. **[Design]** In Continuum Engine, the context sweep's batch size is 2,000.
   > The context sweep's batch size is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone.
4. **[Design]** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
   > The context sweep's batch size is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone.
5. **[Design]** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name.
   > Reconcile and orphan sweeps run on a maintenance queue.
6. **[Design]** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt.
   > In order to reduce model-chat queue load, AwaitChatReply's poll has been replaced with a signal.
7. **[Design]** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal").
   > In order to reduce model-chat queue load, AwaitChatReply's poll has been replaced with a signal.
8. **[Design]** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4.
   > Chat-model calls are on a model-chat queue capped at 4 slots, with one worker serving all activities.
9. **[Design]** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
   > Chat-model calls are on a model-chat queue capped at 4 slots, with one worker serving all activities.
10. **[Design]** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead.
   > Chat-model calls are on a model-chat queue capped at 4 slots, with one worker serving all activities.
11. **[Design]** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now.
   > Queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls.
12. **[Design]** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility.
   > Queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls.
13. **[Design]** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing.
   > GPU lease commands are available via MCP, with ownership enforcement.
14. **[Rule]** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy.
   > GPU lease commands are available via MCP, with ownership enforcement.
15. **[Design]** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.
   > Projection was put on its own queue, capped at the embedder's capacity: projection-embed, Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.
16. **[Design]** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
   > The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
17. **[Design]** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name.
   > The reconcile and orphan sweeps were moved to a maintenance queue: both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name.
18. **[Design]** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
   > AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
19. **[Design]** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead.
   > Chat-model calls are on a model-chat queue capped at chat-perf's 4 slots: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
20. **[Design]** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest.
   > Visibility into queues was done via continuum ops queues and MCP ops_status's queues scope: each queue's pollers, backlog, oldest wait and rates are read from DescribeTaskQueue, and it exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls. The SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest.
21. **[Design]** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy.
   > A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP): a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy.

---

## _ref/ax/README.md > README.md > Why?

0. **[Definition]** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
   > Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs.
1. **[Behaviour]** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
2. **[Purpose]** AX provides three small primitives that handle agent workloads declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
3. **[Purpose]** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
   > You want to... Run untrusted agent code in an isolated sandbox with CPU/memory limits
4. **[Purpose]** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
   > Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm
5. **[Purpose]** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > Configure which LLM the platform itself uses, with credentials from a Kubernetes secret
6. **[Purpose]** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them.
   > Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them
7. **[Purpose]** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact.
   > Pause an idle agent and resume it later with its /workspace intact
8. **[Purpose]** AX provides the ax ssh primitive to shell into a running agent to see what it is doing.
   > Shell into a running agent to see what it is doing
9. **[Design]** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.
   > Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.

---

## _ref/ax/README.md > README.md > Documentation

0. **[Purpose]** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
   > | Quickstart | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
1. **[Purpose]** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | Local Installer | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
2. **[Purpose]** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
   > | AX Studio | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
3. **[Purpose]** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | Concepts | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
4. **[Purpose]** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
   > | Manifests | Write your own YAML, with an annotated example of every kind. |
5. **[Purpose]** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
   > | Sandbox | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
6. **[Purpose]** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
   > | Runners | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
7. **[Purpose]** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
   > | Sessions | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
8. **[Purpose]** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
   > | Networking | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
9. **[Purpose]** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
   > | Observability | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
10. **[Purpose]** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
   > | Architecture | Understand how the control plane fits together, plus the API reference. |
11. **[Purpose]** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
   > | Development | Build and run AX from source, run the end-to-end tour, and test changes. |
12. **[Purpose]** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | Roadmap | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

0. **[Purpose]** ax create accepts multi-document YAML, a file, a URL, or stdin as input.
   > # Create anything (multi-document YAML, file, URL, or stdin)
1. **[Behaviour]** ax get tasks lists all tasks.
   > # Tasks
2. **[Behaviour]** ax get tasks -a my-atespace lists tasks in another atespace.
   > # Tasks
3. **[Behaviour]** ax get task task123 shows the full spec and live status of the task as YAML.
   > # Tasks
4. **[Behaviour]** ax describe task task123 shows human-readable detail of the task.
   > # Tasks
5. **[Behaviour]** ax suspend task task123 checkpoints actor state and pauses the task.
   > # Tasks
6. **[Behaviour]** ax resume task task123 resumes a suspended task.
   > # Tasks
7. **[Behaviour]** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there.
   > # Tasks
8. **[Behaviour]** ax delete task task123 deletes the task.
   > # Tasks
9. **[Behaviour]** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true.
   > # Shell into the running sandbox
10. **[Behaviour]** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell.
   > # Shell into the running sandbox
11. **[Behaviour]** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox.
   > # Shell into the running sandbox
12. **[Design]** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks.
   > # Workspaces, gateways, and models follow the same pattern
13. **[Behaviour]** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
   > ax get workspaces
14. **[Definition]** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
   > # NAME                ATESPACE   GIT-REPOS   MCP-SERVERS
15. **[Behaviour]** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
   > ax describe workspace default-workspace
16. **[Behaviour]** ax delete workspace default-workspace deletes the workspace named default-workspace.
   > ax delete workspace default-workspace
17. **[Behaviour]** ax get gateways lists gateways with columns NAME and EGRESS-RULES.
   > ax get gateways
18. **[Definition]** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES.
   > # NAME            ATESPACE   EGRESS-RULES
19. **[Behaviour]** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
   > ax describe gateway review-bot-gw
20. **[Behaviour]** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
   > ax delete gateway review-bot-gw
21. **[Behaviour]** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL.
   > ax get models
22. **[Definition]** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL.
   > # NAME            ATESPACE   PROVIDER   MODEL
23. **[Behaviour]** ax describe model default-model shows the detail of the model named default-model.
   > ax describe model default-model
24. **[Behaviour]** ax delete model default-model deletes the model named default-model.
   > ax delete model default-model
25. **[Purpose]** The following commands handle environment and connection plumbing for AX.
   > # Environment & connection plumbing
26. **[Behaviour]** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image.
   > ax local start --server-image <img>
27. **[Behaviour]** ax local status checks the local environment, Substrate, and AX health.
   > ax local status
28. **[Behaviour]** ax local stop stops the local environment while keeping its state.
   > ax local stop
29. **[Behaviour]** ax local delete destroys the local environment and cleans up owned context.
   > ax local delete
30. **[Behaviour]** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.
   > ax install / ax uninstall
31. **[Behaviour]** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.
   > ax install / ax uninstall
32. **[Behaviour]** ax ctx lists kube contexts and active AX tunnel status.
   > ax ctx
33. **[Behaviour]** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name.
   > ax ctx <name>
34. **[Behaviour]** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels.
   > ax tunnel list
35. **[Behaviour]** ax tunnel stop stops background tunnels.
   > ax tunnel stop
36. **[Behaviour]** ax version shows the AX version.
   > ax version

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

0. **[Behaviour]** The `ax` tool follows the active Kubernetes context.
   > `ax` follows your active Kubernetes context.
1. **[Behaviour]** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.
2. **[Behaviour]** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster.
   > `kubectx staging-cluster`
3. **[Behaviour]** The `ax get tasks` command retrieves tasks from the currently targeted cluster.
   > `ax get tasks`
4. **[Behaviour]** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster.
   > `kubectx prod-cluster`
5. **[Behaviour]** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context.
   > `ax --context=dev-cluster get tasks`

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

0. **[Rule]** The --atespace flag sets the Atespace scope for the command, defaulting to `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
1. **[Rule]** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
2. **[Rule]** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
3. **[Rule]** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
4. **[Behaviour]** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
5. **[Rule]** When --trace is not set, the CLI sends no trace context and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-1-215502-run",
  "startedAt": "2026-12-29T21:55:02.1215861Z",
  "sourcePath": "lab/extract-facts/1",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c3cc-b36a-7f4f-a542-e21e71d40ad1",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-7725-838f-726849948bbb",
          "kind": "Status",
          "statement": "In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.",
          "evidence": "\u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-76b2-9677-97ef8b71046f",
          "kind": "Status",
          "statement": "In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.",
          "evidence": "\u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions)"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-7337-a7c8-b91c8b2eda58",
          "kind": "Status",
          "statement": "In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-7469-ad68-6d5cc3249068",
          "kind": "Status",
          "statement": "In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-721a-a478-189cdb858340",
          "kind": "Status",
          "statement": "In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.",
          "evidence": "\u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-7604-9674-e7033bd9cb24",
          "kind": "Status",
          "statement": "In the inference queue, the concurrency is 100, with \u0060chat-perf\u0060 having 4 slots, and a burst beyond 4 queues in LM Studio.",
          "evidence": "\u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3cc-b36a-74cc-aa88-7b8422e38a14",
          "kind": "Status",
          "statement": "In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person\u0027s reply.",
          "evidence": "\u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3cc-b36a-749c-b0eb-50da440ce94a",
          "kind": "Status",
          "statement": "In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in.",
          "evidence": "\u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3cc-b36a-764d-9233-93a7a9405d12",
          "kind": "Status",
          "statement": "In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card.",
          "evidence": "\u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below)"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3cc-b36a-748f-98a1-f58647eacfe6",
          "kind": "Status",
          "statement": "In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.",
          "evidence": "\u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27)"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3cc-b36a-7be7-b41c-4930b21289d6",
          "kind": "Status",
          "statement": "In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.",
          "evidence": "\u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3cc-b36a-7b9b-a655-4870df1623cf",
          "kind": "Design",
          "statement": "In the task queue system, the embedder\u0027s cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn\u0027s recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue.",
          "evidence": "\u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3cc-b36a-7129-b0c8-297098422e94",
          "kind": "Status",
          "statement": "In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.",
          "evidence": "\u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3cc-b36a-75cc-94f3-673b728e1551",
          "kind": "Status",
          "statement": "In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "\u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3cc-b36a-7fdc-875f-445e7f24ac53",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-7596-8117-aca86a3cd022",
          "kind": "Design",
          "statement": "In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder\u0027s capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2.",
          "evidence": "Projection embeddings are on their own queue, capped at the embedder\u0027s capacity."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-787e-a17b-aad59e237af9",
          "kind": "Design",
          "statement": "In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts.",
          "evidence": "Projection embeddings are on their own queue, capped at the embedder\u0027s capacity."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-72f6-a59f-6300d453d29c",
          "kind": "Design",
          "statement": "In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.",
          "evidence": "Projection embeddings are on their own queue, capped at the embedder\u0027s capacity."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-7c00-b38a-6fcfa9ce9d16",
          "kind": "Design",
          "statement": "In Continuum Engine, the context sweep\u0027s batch size is 2,000.",
          "evidence": "The context sweep\u0027s batch size is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-78a8-805f-840a6462652f",
          "kind": "Design",
          "statement": "In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "evidence": "The context sweep\u0027s batch size is 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-7814-9e83-73fd450414a8",
          "kind": "Design",
          "statement": "In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name.",
          "evidence": "Reconcile and orphan sweeps run on a maintenance queue."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3cc-b36a-7ad7-9428-6b72624220a0",
          "kind": "Design",
          "statement": "In Continuum Engine, AwaitChatReply\u0027s poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt.",
          "evidence": "In order to reduce model-chat queue load, AwaitChatReply\u0027s poll has been replaced with a signal."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3cc-b36a-7e69-b1b7-60adcaacfcef",
          "kind": "Design",
          "statement": "In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched(\u0022chat-reply-by-signal\u0022).",
          "evidence": "In order to reduce model-chat queue load, AwaitChatReply\u0027s poll has been replaced with a signal."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3cc-b36a-7002-aafa-abe1e3a67383",
          "kind": "Design",
          "statement": "In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf\u0027s 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4.",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots, with one worker serving all activities."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3cc-b36a-7c56-a39b-75e65ef46e8c",
          "kind": "Design",
          "statement": "In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it.",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots, with one worker serving all activities."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3cc-b36a-7585-ab96-fe91c6ed67c6",
          "kind": "Design",
          "statement": "In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead.",
          "evidence": "Chat-model calls are on a model-chat queue capped at 4 slots, with one worker serving all activities."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3cc-b36a-738a-98b8-70fada8576b6",
          "kind": "Design",
          "statement": "In Continuum Engine, continuum ops queues (and MCP ops_status\u0027s queues scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now.",
          "evidence": "Queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3cc-b36a-7a1b-a39f-ad64906aa041",
          "kind": "Design",
          "statement": "In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility.",
          "evidence": "Queue visibility is provided through ops queues and ops_sweep, replacing hand-run polls."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3cc-b36a-75d5-a2c1-25c0d7571d49",
          "kind": "Design",
          "statement": "In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing.",
          "evidence": "GPU lease commands are available via MCP, with ownership enforcement."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3cc-b36a-7413-be1d-6af2d8570291",
          "kind": "Rule",
          "statement": "In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy.",
          "evidence": "GPU lease commands are available via MCP, with ownership enforcement."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3cc-b36a-77f6-a929-bee3d8782172",
          "kind": "Design",
          "statement": "Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk.",
          "evidence": "Projection was put on its own queue, capped at the embedder\u0027s capacity: projection-embed, Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3cc-b36a-7aa3-a753-09db1124b23e",
          "kind": "Design",
          "statement": "The context sweep\u0027s batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "evidence": "The context sweep\u0027s batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3cc-b36a-7341-81dc-e03b93e40bc3",
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name.",
          "evidence": "The reconcile and orphan sweeps were moved to a maintenance queue: both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name."
        },
        {
          "ordinal": 18,
          "factId": "01a2c3cc-b36a-752f-a47b-b3d9f1bb3c78",
          "kind": "Design",
          "statement": "AwaitChatReply\u0027s poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.",
          "evidence": "AwaitChatReply\u0027s poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched(\u0022chat-reply-by-signal\u0022). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3cc-b36a-73ff-af99-eef2b7944e51",
          "kind": "Design",
          "statement": "Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead.",
          "evidence": "Chat-model calls are on a model-chat queue capped at chat-perf\u0027s 4 slots: ExecuteInference, GenerateResponse, the title and CallLlm on model-chat (ModelQueues, Continuum:Workers:ModelChatConcurrency, 4), behind Workflow.Patched. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3cc-b36a-7cad-97b7-b555c3166f2a",
          "kind": "Design",
          "statement": "Queue visibility is achieved via continuum ops queues and MCP ops_status\u0027s queues scope, which reads each queue\u0027s pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK\u0027s metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest.",
          "evidence": "Visibility into queues was done via continuum ops queues and MCP ops_status\u0027s queues scope: each queue\u0027s pollers, backlog, oldest wait and rates are read from DescribeTaskQueue, and it exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls. The SDK\u0027s metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3cc-b36a-736e-9064-5c898d492d62",
          "kind": "Design",
          "statement": "A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy.",
          "evidence": "A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP): a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3cc-b36a-7857-9583-1c03b47355c6",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Why?",
      "content": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs. They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. AX gives you three small primitives that handle all of that declaratively:\n\n| You want to... | AX gives you |\n|---|---|\n| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |\n| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |\n| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |\n| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |\n| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |\n| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |\n\nEverything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-7d03-abe1-6ea429b9bb9e",
          "kind": "Definition",
          "statement": "Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.",
          "evidence": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-7160-93cb-d188204c6460",
          "kind": "Behaviour",
          "statement": "Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-7f31-acab-76c4d3911f43",
          "kind": "Purpose",
          "statement": "AX provides three small primitives that handle agent workloads declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-748c-b7a2-6ce822fa754a",
          "kind": "Purpose",
          "statement": "AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "You want to... Run untrusted agent code in an isolated sandbox with CPU/memory limits"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-7e5d-99b2-790683caa634",
          "kind": "Purpose",
          "statement": "AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-78bf-9561-5788c879ce05",
          "kind": "Purpose",
          "statement": "AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "Configure which LLM the platform itself uses, with credentials from a Kubernetes secret"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3cc-b36a-7a41-91e9-27aa031f6a5c",
          "kind": "Purpose",
          "statement": "AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them.",
          "evidence": "Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3cc-b36a-7197-9b00-11e00b598ca0",
          "kind": "Purpose",
          "statement": "AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact.",
          "evidence": "Pause an idle agent and resume it later with its /workspace intact"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3cc-b36a-7c19-a265-ab41faa6181a",
          "kind": "Purpose",
          "statement": "AX provides the ax ssh primitive to shell into a running agent to see what it is doing.",
          "evidence": "Shell into a running agent to see what it is doing"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3cc-b36a-7582-9486-b67bdb837422",
          "kind": "Design",
          "statement": "Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.",
          "evidence": "Everything is expressed as ax.io/v1alpha1 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3cc-b36a-71d3-a6e9-24787d00f9d4",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-7217-9a1f-558c3d1e16fb",
          "kind": "Purpose",
          "statement": "The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "evidence": "| Quickstart | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-794d-81d5-41fa097f706a",
          "kind": "Purpose",
          "statement": "The Local Installer guide walks a user through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| Local Installer | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-7af9-a8f2-286c92386c19",
          "kind": "Purpose",
          "statement": "AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.",
          "evidence": "| AX Studio | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-7a72-8b97-83658aefd89c",
          "kind": "Purpose",
          "statement": "The Concepts guide teaches what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| Concepts | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-78dc-a7ba-7436e10f3432",
          "kind": "Purpose",
          "statement": "The Manifests guide helps a user write their own YAML, with an annotated example of every kind.",
          "evidence": "| Manifests | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-7040-840d-c5bdc92f1d41",
          "kind": "Purpose",
          "statement": "The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.",
          "evidence": "| Sandbox | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3cc-b36a-756a-9daf-a92f03c347e9",
          "kind": "Purpose",
          "statement": "The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.",
          "evidence": "| Runners | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3cc-b36a-7ff6-b796-4898ea3bbcff",
          "kind": "Purpose",
          "statement": "The Sessions guide helps a user associate multi-turn tasks with one \u0060sessionId\u0060 and bring their own session storage.",
          "evidence": "| Sessions | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3cc-b36a-7439-94a1-d54a796a8516",
          "kind": "Purpose",
          "statement": "The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.",
          "evidence": "| Networking | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3cc-b36a-79c0-a971-193e64de7b40",
          "kind": "Purpose",
          "statement": "The Observability guide helps a user collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go.",
          "evidence": "| Observability | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3cc-b36a-7b73-bbc0-44fb5105d8c4",
          "kind": "Purpose",
          "statement": "The Architecture guide helps a user understand how the control plane fits together, plus the API reference.",
          "evidence": "| Architecture | Understand how the control plane fits together, plus the API reference. |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3cc-b36a-7f7c-8f7c-a1a9386672dd",
          "kind": "Purpose",
          "statement": "The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.",
          "evidence": "| Development | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3cc-b36a-78a5-bf71-b9910cb62034",
          "kind": "Purpose",
          "statement": "The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| Roadmap | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3cc-b36a-7207-9d44-6f852b6589fc",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-7c84-a587-1d8e53d2ffce",
          "kind": "Purpose",
          "statement": "ax create accepts multi-document YAML, a file, a URL, or stdin as input.",
          "evidence": "# Create anything (multi-document YAML, file, URL, or stdin)"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-767a-b9a5-20ad7ae2ac31",
          "kind": "Behaviour",
          "statement": "ax get tasks lists all tasks.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-71b8-9a4f-68ca3a54d23b",
          "kind": "Behaviour",
          "statement": "ax get tasks -a my-atespace lists tasks in another atespace.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-7ee3-915e-6b6175c71fe8",
          "kind": "Behaviour",
          "statement": "ax get task task123 shows the full spec and live status of the task as YAML.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-785e-b0fd-c3e74a5c3473",
          "kind": "Behaviour",
          "statement": "ax describe task task123 shows human-readable detail of the task.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-7250-944a-d8d7fc00eea9",
          "kind": "Behaviour",
          "statement": "ax suspend task task123 checkpoints actor state and pauses the task.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3cc-b36a-794b-bf65-40da21579f79",
          "kind": "Behaviour",
          "statement": "ax resume task task123 resumes a suspended task.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3cc-b36a-7e29-a1cb-e5410a768959",
          "kind": "Behaviour",
          "statement": "ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3cc-b36a-72ee-b037-12d639b8b8e5",
          "kind": "Behaviour",
          "statement": "ax delete task task123 deletes the task.",
          "evidence": "# Tasks"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3cc-b36a-78ae-a6df-13ac51df42b2",
          "kind": "Behaviour",
          "statement": "ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true.",
          "evidence": "# Shell into the running sandbox"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3cc-b36a-7bfd-92a8-4863dbea2f46",
          "kind": "Behaviour",
          "statement": "ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell.",
          "evidence": "# Shell into the running sandbox"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3cc-b36a-7da7-86ac-a86bc5045ac4",
          "kind": "Behaviour",
          "statement": "ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox.",
          "evidence": "# Shell into the running sandbox"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3cc-b36a-7448-927d-6a03fc67fa7f",
          "kind": "Design",
          "statement": "Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks.",
          "evidence": "# Workspaces, gateways, and models follow the same pattern"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3cc-b36a-7faf-88d7-5e72226f0334",
          "kind": "Behaviour",
          "statement": "ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.",
          "evidence": "ax get workspaces"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3cc-b36a-7bb8-932a-28abbd742880",
          "kind": "Definition",
          "statement": "The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.",
          "evidence": "# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS"
        },
        {
          "ordinal": 15,
          "factId": "01a2c3cc-b36a-70b4-931f-1c247861c3c9",
          "kind": "Behaviour",
          "statement": "ax describe workspace default-workspace shows the detail of the workspace named default-workspace.",
          "evidence": "ax describe workspace default-workspace"
        },
        {
          "ordinal": 16,
          "factId": "01a2c3cc-b36a-7df9-b5a4-5be15857ae6b",
          "kind": "Behaviour",
          "statement": "ax delete workspace default-workspace deletes the workspace named default-workspace.",
          "evidence": "ax delete workspace default-workspace"
        },
        {
          "ordinal": 17,
          "factId": "01a2c3cc-b36a-7290-836c-657d6d9a208b",
          "kind": "Behaviour",
          "statement": "ax get gateways lists gateways with columns NAME and EGRESS-RULES.",
          "evidence": "ax get gateways"
        },
        {
          "ordinal": 18,
          "factId": "01a2c3cc-b36a-73ba-97d1-e43930ad75ce",
          "kind": "Definition",
          "statement": "The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES.",
          "evidence": "# NAME            ATESPACE   EGRESS-RULES"
        },
        {
          "ordinal": 19,
          "factId": "01a2c3cc-b36a-74de-b639-c563f233baea",
          "kind": "Behaviour",
          "statement": "ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.",
          "evidence": "ax describe gateway review-bot-gw"
        },
        {
          "ordinal": 20,
          "factId": "01a2c3cc-b36a-7da1-b961-5cbbe25e23d6",
          "kind": "Behaviour",
          "statement": "ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.",
          "evidence": "ax delete gateway review-bot-gw"
        },
        {
          "ordinal": 21,
          "factId": "01a2c3cc-b36a-7564-b712-b2fdd2569a9c",
          "kind": "Behaviour",
          "statement": "ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL.",
          "evidence": "ax get models"
        },
        {
          "ordinal": 22,
          "factId": "01a2c3cc-b36a-7712-b78f-2f18a8496351",
          "kind": "Definition",
          "statement": "The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL.",
          "evidence": "# NAME            ATESPACE   PROVIDER   MODEL"
        },
        {
          "ordinal": 23,
          "factId": "01a2c3cc-b36a-7a57-91d6-6ef39dbd9143",
          "kind": "Behaviour",
          "statement": "ax describe model default-model shows the detail of the model named default-model.",
          "evidence": "ax describe model default-model"
        },
        {
          "ordinal": 24,
          "factId": "01a2c3cc-b36a-72b6-9ac0-2bc99d68ec71",
          "kind": "Behaviour",
          "statement": "ax delete model default-model deletes the model named default-model.",
          "evidence": "ax delete model default-model"
        },
        {
          "ordinal": 25,
          "factId": "01a2c3cc-b36a-73fc-87d9-3d3c1bb0534f",
          "kind": "Purpose",
          "statement": "The following commands handle environment and connection plumbing for AX.",
          "evidence": "# Environment \u0026 connection plumbing"
        },
        {
          "ordinal": 26,
          "factId": "01a2c3cc-b36a-73d2-add2-24c14a4ea8a6",
          "kind": "Behaviour",
          "statement": "ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image.",
          "evidence": "ax local start --server-image \u003Cimg\u003E"
        },
        {
          "ordinal": 27,
          "factId": "01a2c3cc-b36a-779b-99f3-935464c34e76",
          "kind": "Behaviour",
          "statement": "ax local status checks the local environment, Substrate, and AX health.",
          "evidence": "ax local status"
        },
        {
          "ordinal": 28,
          "factId": "01a2c3cc-b36a-73c8-9184-af76add870b9",
          "kind": "Behaviour",
          "statement": "ax local stop stops the local environment while keeping its state.",
          "evidence": "ax local stop"
        },
        {
          "ordinal": 29,
          "factId": "01a2c3cc-b36a-7ea9-8054-c35351dc895a",
          "kind": "Behaviour",
          "statement": "ax local delete destroys the local environment and cleans up owned context.",
          "evidence": "ax local delete"
        },
        {
          "ordinal": 30,
          "factId": "01a2c3cc-b36a-7a79-aca5-4bc819423f24",
          "kind": "Behaviour",
          "statement": "ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall"
        },
        {
          "ordinal": 31,
          "factId": "01a2c3cc-b36a-7fb0-9be3-8e464bca18e3",
          "kind": "Behaviour",
          "statement": "ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall"
        },
        {
          "ordinal": 32,
          "factId": "01a2c3cc-b36a-7ec8-a488-3886f3854698",
          "kind": "Behaviour",
          "statement": "ax ctx lists kube contexts and active AX tunnel status.",
          "evidence": "ax ctx"
        },
        {
          "ordinal": 33,
          "factId": "01a2c3cc-b36a-7e9e-b767-8a444f185317",
          "kind": "Behaviour",
          "statement": "ax ctx \u003Cname\u003E switches the active Kubernetes context in kubeconfig to the specified name.",
          "evidence": "ax ctx \u003Cname\u003E"
        },
        {
          "ordinal": 34,
          "factId": "01a2c3cc-b36a-7889-8dd5-32fc3ed90df2",
          "kind": "Behaviour",
          "statement": "ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels.",
          "evidence": "ax tunnel list"
        },
        {
          "ordinal": 35,
          "factId": "01a2c3cc-b36a-7e9b-ac15-1af482932346",
          "kind": "Behaviour",
          "statement": "ax tunnel stop stops background tunnels.",
          "evidence": "ax tunnel stop"
        },
        {
          "ordinal": 36,
          "factId": "01a2c3cc-b36a-710b-a026-d43836e356e4",
          "kind": "Behaviour",
          "statement": "ax version shows the AX version.",
          "evidence": "ax version"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3cc-b36a-7c70-b6a0-a8aeb7283cee",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-785c-917b-960e5dee0378",
          "kind": "Behaviour",
          "statement": "The \u0060ax\u0060 tool follows the active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-7fdb-a3fd-7180b74072f4",
          "kind": "Behaviour",
          "statement": "When the cluster is switched, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-7964-9b2b-75da6749a3db",
          "kind": "Behaviour",
          "statement": "Running \u0060kubectx staging-cluster\u0060 sets the active Kubernetes context to staging-cluster.",
          "evidence": "\u0060kubectx staging-cluster\u0060"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-7d35-ac7c-a8925fe4b2a6",
          "kind": "Behaviour",
          "statement": "The \u0060ax get tasks\u0060 command retrieves tasks from the currently targeted cluster.",
          "evidence": "\u0060ax get tasks\u0060"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-7f0d-aa6c-0e251bbdcb84",
          "kind": "Behaviour",
          "statement": "Running \u0060kubectx prod-cluster\u0060 sets the active Kubernetes context to prod-cluster.",
          "evidence": "\u0060kubectx prod-cluster\u0060"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-7822-b869-b7345f15ad32",
          "kind": "Behaviour",
          "statement": "The \u0060ax --context=dev-cluster get tasks\u0060 command targets the dev-cluster context without switching the active context.",
          "evidence": "\u0060ax --context=dev-cluster get tasks\u0060"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3cc-b36a-7d8f-aa3e-db202c1485f8",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3cc-b36a-7d6b-81d9-7694f7b84b9c",
          "kind": "Rule",
          "statement": "The --atespace flag sets the Atespace scope for the command, defaulting to \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3cc-b36a-76f8-bdf0-d2f6bd527983",
          "kind": "Rule",
          "statement": "The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3cc-b36a-733b-bfc4-08c50c8367c9",
          "kind": "Rule",
          "statement": "The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3cc-b36a-7791-9702-9cea098f230b",
          "kind": "Rule",
          "statement": "The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3cc-b36a-7ea7-ac43-c70e37373131",
          "kind": "Behaviour",
          "statement": "The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3cc-b36a-78a8-8cc0-29fb3d2fc1df",
          "kind": "Rule",
          "statement": "When --trace is not set, the CLI sends no trace context and ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    }
  ]
}
```
