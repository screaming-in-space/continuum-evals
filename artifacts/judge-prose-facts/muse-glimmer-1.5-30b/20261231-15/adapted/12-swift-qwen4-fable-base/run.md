# lab/extract-facts/2-fable

- **Run** `extract-facts-2-fable-204946-run` at 2026-12-29 20:49:46Z
- **Extractor** `continuum/swift-qwen4-35b-a3b-effort`
- **Config** extract-facts/2-fable /  (config 0, `none`)

118 facts from 9 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

0. **[Status]** docs/performance/TASK_QUEUES.md was written on 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
1. **[Behaviour]** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities.
2. **[Behaviour]** The user says task queues getting blocked by slow activities is a common recurrence and wishes the assistant were proactive about the recurrence as the user is.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Behaviour]** The user says that not everything needs to be a single worker.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
4. **[Status]** The status of docs/performance/TASK_QUEUES.md is an analysis from the code and one live run.
   > **Status:** an analysis from the code and one live run.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

0. **[Design]** In the three ways a queue blocks, the first is that the runtime is oversubscribed.
   > 1. **The runtime is oversubscribed.**
1. **[Design]** A worker runs up to 100 activities at once, which is the SDK's default.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Design]** A model has a few slots.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Behaviour]** When the runtime is oversubscribed, the excess activities queue inside LM Studio.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
4. **[Design]** While the excess activities queue inside LM Studio, each activity's StartToClose is already running.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Behaviour]** A burst times out while the excess activities queue inside LM Studio, and the burst retries into the same queue.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
6. **[Rule]** When the runtime is oversubscribed, waiting belongs at Temporal.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Design]** At Temporal, where waiting belongs, no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
8. **[Design]** In the three ways a queue blocks, the second is the FIFO backlog.
   > 2. **FIFO backlog.**
9. **[Design]** A task queue serves in order.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
10. **[Behaviour]** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
11. **[Status]** Today a FIFO backlog of 760 fact records queued behind 760 extractions was found, and no fact landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
12. **[Design]** In the three ways a queue blocks, the third is slot starvation.
   > 3. **Slot starvation.**
13. **[Behaviour]** A slow activity holds one of the worker's slots for its whole run.
   > A slow activity holds one of the worker's slots for its whole run.
14. **[Behaviour]** With enough slow activities holding slots, the fast activities on the same queue can't get one.
   > Enough of them, and the fast activities on the same queue can't get one.
15. **[Design]** Queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
16. **[Status]** Nothing in Continuum reports either schedule-to-start latency per queue or the queue's backlog yet.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
17. **[Design]** The dogfood run was watched by hand through Temporal's HTTP API.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

0. **[Design]** Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because externally it all looks like one app.
   > > **Tristan:** "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an > infrastructure standpoint, it all looks like one app externally"
1. **[Status]** On 2026-09-27 the Workers, not one worker change was built and proven live with three roles: `model`, `ingest` and `sessions`, run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
2. **[Design]** The `model`, `ingest` and `sessions` roles run as `continuum-swarm-worker`, `continuum-ingest-worker` and `continuum-sessions-worker`.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Status]** After the restart of the Workers, not one worker change, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Design]** Under the Workers, not one worker change, the three `model`, `ingest` and `sessions` roles are coarser than the five workers described below.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
5. **[Rule]** `model-chat`'s activities need the model role's registrations in the same process, so the roles are coarser than the five workers below.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Design]** Extraction, with its records and embedding, shares the `ingest` role.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
7. **[Rule]** Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
8. **[Design]** The AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
9. **[Design]** The Swarm Worker's role naming the queues it serves is set by `Continuum__Worker__Roles`.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
10. **[Design]** The several Swarm Worker runs of the AppHost are the resources `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store` and `continuum-worker-sessions`.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
11. **[Behaviour]** The dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
12. **[Status]** Today the dashboard, the health tree and the traces read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
13. **[Design]** The one binary, many roles approach costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
14. **[Behaviour]** A role moves to another machine by starting it there.
   > It costs no new project, and a role moves to another machine by starting it there.
15. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
16. **[Design]** In the task queue design, queues already give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
17. **[Design]** Processes give each workload its own failure, memory and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
18. **[Design]** Under the Workers, not one worker change, there are model workers, one per model host, running only the model-calling queues.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling   queues, each capped at its model's slots.
19. **[Status]** Today the 5090 is the model host running a model worker.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling   queues, each capped at its model's slots.
20. **[Intent]** The laptop's GPU is the model host expected to run a model worker later.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling   queues, each capped at its model's slots.
21. **[Rule]** Each model worker is capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling   queues, each capped at its model's slots.
22. **[Design]** Under the model workers, adding a GPU is adding a worker.
   > Adding a GPU is adding a worker.
23. **[Design]** The store worker handles records, projections' writes, purges and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps.
24. **[Design]** The store worker is CPU and I/O bound and uncapped.
   > CPU and I/O bound, uncapped.
25. **[Design]** The Events Worker handles signals and deliveries, with no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
26. **[Status]** The Events Worker already exists.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
27. **[Design]** Sessions handles Claude Code turns, which run for minutes and spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
28. **[Rule]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
29. **[Rule]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

0. **[Definition]** Under the task queues guidance's 'To verify before relying on it' list, task queue priority means a priority key on an activity, so a record or a title jumps ahead in one queue.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
1. **[Design]** Task queue priority is in newer Temporal servers and SDKs.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Status]** Under the task queues guidance's 'To verify before relying on it' list, whether the dev server and `Temporalio` here support task queue priority is unchecked.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
3. **[Status]** Separate queues work today either way, whether the dev server and `Temporalio` here support task queue priority or not.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

## _ref/ax/README.md > README.md > Why?

0. **[Definition]** In AX, agents are a new kind of workload.
   > Agents are a new kind of workload.
1. **[Definition]** In AX, agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
2. **[Behaviour]** In AX, agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
3. **[Behaviour]** In AX, an agent can burn money in a loop if nobody is watching it.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Behaviour]** AX gives you three small primitives that handle agent workloads declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
5. **[Behaviour]** In AX, you get `Task` to run untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
6. **[Behaviour]** In AX, you get `Workspace` to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
7. **[Behaviour]** In AX, you get `Model` to configure which LLM the platform itself uses, with credentials taken from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
8. **[Behaviour]** In AX, you get `Gateway` to decide which hosts an agent can reach.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
9. **[Behaviour]** In AX, `Gateway` injects credentials for an agent without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
10. **[Behaviour]** In AX, `ax suspend` and `ax resume` pause an idle agent and resume it later with its `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
11. **[Behaviour]** In AX, `ax ssh` shells into a running agent so you can see what it is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
12. **[Design]** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
13. **[Behaviour]** In AX, everything is created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## _ref/ax/README.md > README.md > Documentation

0. **[Purpose]** The Quickstart guide in _ref/ax/README.md is to be read for running an Antigravity coding agent on a local cluster.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
1. **[Purpose]** The Quickstart guide in _ref/ax/README.md is to be read for keeping the coding agent's Gemini API key outside the sandbox.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Purpose]** The Quickstart guide in _ref/ax/README.md is to be read for checking what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
3. **[Purpose]** The Local Installer guide in _ref/ax/README.md is to be read to walk through `ax local`, `ax ctx`, and `ax install`.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
4. **[Purpose]** The Local Installer guide in _ref/ax/README.md is to be read for promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
5. **[Purpose]** The AX Studio guide in _ref/ax/README.md, hosted at https://github.com/agentexecutor/studio, is to be read to set up AX on your computer.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
6. **[Purpose]** The AX Studio guide in _ref/ax/README.md is to be read for starting, watching, and shelling into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
7. **[Purpose]** The Concepts guide in _ref/ax/README.md is to be read to learn what a `Task`, a `Workspace`, and a `Model` each do.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
8. **[Purpose]** The Concepts guide in _ref/ax/README.md is to be read to learn how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
9. **[Purpose]** The Manifests guide in _ref/ax/README.md is to be read for writing your own YAML, and it carries an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
10. **[Purpose]** The Sandbox guide in _ref/ax/README.md is to be read to see what the runner does on boot.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
11. **[Purpose]** The Sandbox guide in _ref/ax/README.md is to be read to see what your command can rely on: the metadata server, guest services, and environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
12. **[Purpose]** The Runners guide in _ref/ax/README.md is to be read to understand the contract between the control plane and the task container.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
13. **[Purpose]** The Runners guide in _ref/ax/README.md is to be read for building your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
14. **[Purpose]** The Sessions guide in _ref/ax/README.md is to be read to associate multi-turn tasks with one `sessionId`.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
15. **[Purpose]** The Sessions guide in _ref/ax/README.md is to be read for bringing your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
16. **[Purpose]** The Networking guide in _ref/ax/README.md is to be read for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
17. **[Purpose]** The Observability guide in _ref/ax/README.md is to be read for collecting ax-server's logs, metrics, traces, and events.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
18. **[Purpose]** The Observability guide in _ref/ax/README.md is to be read for configuring where ax-server's logs, metrics, traces, and events go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
19. **[Purpose]** The Architecture guide in _ref/ax/README.md is to be read to understand how the control plane fits together.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
20. **[Behaviour]** The Architecture guide in _ref/ax/README.md, at DESIGN.md, is paired with the API reference at DESIGN.md#api-reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
21. **[Purpose]** The Development guide in _ref/ax/README.md is to be read for building and running AX from source, running the end-to-end tour, and testing changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
22. **[Purpose]** The Roadmap guide in _ref/ax/README.md is to be read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

0. **[Behaviour]** In CLI usage, `ax` follows your active Kubernetes context.
   > `ax` follows your active Kubernetes context.
1. **[Behaviour]** In CLI usage, after clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

0. **[Behaviour]** In the CLI usage global flags, the `-a` / `--atespace` flag provides the Atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
1. **[Design]** In the CLI usage global flags, the `-a` / `--atespace` flag defaults to `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Behaviour]** In the CLI usage global flags, the `-n` / `--namespace` flag refers to the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
3. **[Design]** In the CLI usage global flags, the `-n` / `--namespace` flag defaults to `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Behaviour]** In the CLI usage global flags, the `--context` flag targets a Kubernetes context.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
5. **[Design]** In the CLI usage global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Behaviour]** In the CLI usage global flags, the `--server` flag sets the control plane address and thereby bypasses auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
7. **[Design]** In the CLI usage global flags, the `--server` flag defaults to a value derived from the kube context, or to `$AX_SERVER`.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Behaviour]** In the CLI usage global flags, the `--trace` flag traces the command and prints the command's trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
9. **[Behaviour]** In the CLI usage global flags, with `--trace` the RPCs send a sampled W3C `traceparent`.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** In the CLI usage global flags, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** In the CLI usage global flags, without `--trace` the CLI sends no trace context and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Design]** In the CLI usage global flags, the `--trace` flag is off by default.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

## _ref/ax/README.md > README.md > AX and Agent Substrate

0. **[Design]** AX relies on Agent Substrate as its compute runtime layer.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
1. **[Design]** Agent Substrate schedules actors onto workers and isolates them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
2. **[Design]** Agent Substrate suspends, resumes and snapshots actors.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Design]** Agent Substrate also handles actors' networking, egress policies and credential injection.
   > It also handles their networking, egress policies and credential injection.
4. **[Design]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
5. **[Design]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
6. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
7. **[Intent]** AX is being built at Google as Google's portable agentic platform.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.
8. **[Intent]** AX is meant to run the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-2-fable-204946-run",
  "startedAt": "2026-12-29T20:49:46.5825353Z",
  "sourcePath": "lab/extract-facts/2-fable",
  "extractor": {
    "modelKey": "continuum/swift-qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/2-fable",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c390-f456-7969-9423-6f36fb9c4fba",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-7ccc-b5c4-6bdbfbb2285f",
          "kind": "Status",
          "statement": "docs/performance/TASK_QUEUES.md was written on 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-789b-af91-12c58ccdba9a",
          "kind": "Behaviour",
          "statement": "The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities."
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-7f1d-b2f3-e9ae99d2c98e",
          "kind": "Behaviour",
          "statement": "The user says task queues getting blocked by slow activities is a common recurrence and wishes the assistant were proactive about the recurrence as the user is.",
          "evidence": "This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-767b-b1d7-ffd8e5ed1c9c",
          "kind": "Behaviour",
          "statement": "The user says that not everything needs to be a single worker.",
          "evidence": "This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-7ade-900c-4dc1e5c34118",
          "kind": "Status",
          "statement": "The status of docs/performance/TASK_QUEUES.md is an analysis from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-79bd-90f0-1154340190b0",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-7b0e-a211-7dfbb9b9d8f9",
          "kind": "Design",
          "statement": "In the three ways a queue blocks, the first is that the runtime is oversubscribed.",
          "evidence": "1. **The runtime is oversubscribed.**"
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-70b9-aa97-4206b8b5acac",
          "kind": "Design",
          "statement": "A worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-709a-8e93-fbdc09e98c76",
          "kind": "Design",
          "statement": "A model has a few slots.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-7ddf-9ad4-ae59a6d1c8c8",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed, the excess activities queue inside LM Studio.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-7cbf-a866-016df9979a35",
          "kind": "Design",
          "statement": "While the excess activities queue inside LM Studio, each activity\u0027s StartToClose is already running.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "01a2c390-f457-7aab-a6f3-0cdbdb8c633c",
          "kind": "Behaviour",
          "statement": "A burst times out while the excess activities queue inside LM Studio, and the burst retries into the same queue.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 6,
          "factId": "01a2c390-f457-73fa-9a38-6f97ba18c70a",
          "kind": "Rule",
          "statement": "When the runtime is oversubscribed, waiting belongs at Temporal.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "01a2c390-f457-7804-85a3-018aa087d2ed",
          "kind": "Design",
          "statement": "At Temporal, where waiting belongs, no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 8,
          "factId": "01a2c390-f457-7d3b-b198-6e0dd146dacc",
          "kind": "Design",
          "statement": "In the three ways a queue blocks, the second is the FIFO backlog.",
          "evidence": "2. **FIFO backlog.**"
        },
        {
          "ordinal": 9,
          "factId": "01a2c390-f457-771a-b59d-2e8a75cae296",
          "kind": "Design",
          "statement": "A task queue serves in order.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 10,
          "factId": "01a2c390-f457-744f-9682-a275faf3aa24",
          "kind": "Behaviour",
          "statement": "Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of them.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 11,
          "factId": "01a2c390-f457-7cfd-bbfb-51e91bd8b3f1",
          "kind": "Status",
          "statement": "Today a FIFO backlog of 760 fact records queued behind 760 extractions was found, and no fact landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 12,
          "factId": "01a2c390-f457-7c73-8152-6fc4e5801a6c",
          "kind": "Design",
          "statement": "In the three ways a queue blocks, the third is slot starvation.",
          "evidence": "3. **Slot starvation.**"
        },
        {
          "ordinal": 13,
          "factId": "01a2c390-f457-7d36-b5b1-40760793da01",
          "kind": "Behaviour",
          "statement": "A slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 14,
          "factId": "01a2c390-f457-7db6-a545-b286c24c0c96",
          "kind": "Behaviour",
          "statement": "With enough slow activities holding slots, the fast activities on the same queue can\u0027t get one.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 15,
          "factId": "01a2c390-f457-7af0-8f96-fffbb23151ea",
          "kind": "Design",
          "statement": "Queue blocking is found first in schedule-to-start latency per queue and in the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 16,
          "factId": "01a2c390-f457-7b12-85b1-b2f3a19adc0c",
          "kind": "Status",
          "statement": "Nothing in Continuum reports either schedule-to-start latency per queue or the queue\u0027s backlog yet.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 17,
          "factId": "01a2c390-f457-710e-bc02-e8f483caed86",
          "kind": "Design",
          "statement": "The dogfood run was watched by hand through Temporal\u0027s HTTP API.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-729c-b111-a182ffc02e1c",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-7470-82e5-9b77f97b8c5c",
          "kind": "Design",
          "statement": "Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because externally it all looks like one app.",
          "evidence": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-7f25-9ceb-eda4948c20cd",
          "kind": "Status",
          "statement": "On 2026-09-27 the Workers, not one worker change was built and proven live with three roles: \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060, run as \u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060 and \u0060continuum-sessions-worker\u0060.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-7fab-937b-03601f6b0f11",
          "kind": "Design",
          "statement": "The \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 roles run as \u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060 and \u0060continuum-sessions-worker\u0060.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-78b4-be0a-96d0afb0fede",
          "kind": "Status",
          "statement": "After the restart of the Workers, not one worker change, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-70cc-b358-ba0ede8233ba",
          "kind": "Design",
          "statement": "Under the Workers, not one worker change, the three \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 roles are coarser than the five workers described below.",
          "evidence": "Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 5,
          "factId": "01a2c390-f457-7a38-be31-5e14d3249abe",
          "kind": "Rule",
          "statement": "\u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, so the roles are coarser than the five workers below.",
          "evidence": "Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "01a2c390-f457-75e4-8d19-cba79dcf0848",
          "kind": "Design",
          "statement": "Extraction, with its records and embedding, shares the \u0060ingest\u0060 role.",
          "evidence": "Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 7,
          "factId": "01a2c390-f457-7ca9-94b1-a833a107b1fc",
          "kind": "Rule",
          "statement": "Extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 8,
          "factId": "01a2c390-f457-7ae9-9369-140bb75c75a2",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 9,
          "factId": "01a2c390-f457-7ccc-88ae-9e2d8e43793a",
          "kind": "Design",
          "statement": "The Swarm Worker\u0027s role naming the queues it serves is set by \u0060Continuum__Worker__Roles\u0060.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 10,
          "factId": "01a2c390-f457-7be5-909a-dedf4fb14112",
          "kind": "Design",
          "statement": "The several Swarm Worker runs of the AppHost are the resources \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060 and \u0060continuum-worker-sessions\u0060.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 11,
          "factId": "01a2c390-f457-7291-8ec1-e7369d9bab3f",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app."
        },
        {
          "ordinal": 12,
          "factId": "01a2c390-f457-7ded-84e1-acd3ecc7a2d4",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app."
        },
        {
          "ordinal": 13,
          "factId": "01a2c390-f457-74fd-b8ba-98f1be86e143",
          "kind": "Design",
          "statement": "The one binary, many roles approach costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 14,
          "factId": "01a2c390-f457-766f-9f99-f8848319dc91",
          "kind": "Behaviour",
          "statement": "A role moves to another machine by starting it there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 15,
          "factId": "01a2c390-f457-7cba-a816-ac19e55b6b76",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 16,
          "factId": "01a2c390-f457-7a76-b59c-167bdf42ab85",
          "kind": "Design",
          "statement": "In the task queue design, queues already give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling."
        },
        {
          "ordinal": 17,
          "factId": "01a2c390-f457-7348-a896-df5168347968",
          "kind": "Design",
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling."
        },
        {
          "ordinal": 18,
          "factId": "01a2c390-f457-7562-b6ef-2b9b7bd631f0",
          "kind": "Design",
          "statement": "Under the Workers, not one worker change, there are model workers, one per model host, running only the model-calling queues.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 19,
          "factId": "01a2c390-f457-7b8c-9a5f-bef683221185",
          "kind": "Status",
          "statement": "Today the 5090 is the model host running a model worker.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 20,
          "factId": "01a2c390-f457-7b47-a414-6aeafec46b2c",
          "kind": "Intent",
          "statement": "The laptop\u0027s GPU is the model host expected to run a model worker later.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 21,
          "factId": "01a2c390-f457-7632-9820-7856d779770e",
          "kind": "Rule",
          "statement": "Each model worker is capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 22,
          "factId": "01a2c390-f457-7e29-94df-c541a86f429f",
          "kind": "Design",
          "statement": "Under the model workers, adding a GPU is adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 23,
          "factId": "01a2c390-f457-7708-a2f0-56d7c6e4def8",
          "kind": "Design",
          "statement": "The store worker handles records, projections\u0027 writes, purges and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 24,
          "factId": "01a2c390-f457-7d47-a2fb-6550e00f3a20",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound and uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 25,
          "factId": "01a2c390-f457-7b68-be8e-884c259f4ae1",
          "kind": "Design",
          "statement": "The Events Worker handles signals and deliveries, with no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 26,
          "factId": "01a2c390-f457-746e-b465-0f0143b13d3c",
          "kind": "Status",
          "statement": "The Events Worker already exists.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 27,
          "factId": "01a2c390-f457-7652-931a-c59a2570b0af",
          "kind": "Design",
          "statement": "Sessions handles Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 28,
          "factId": "01a2c390-f457-7863-88cb-b5fca11aa73b",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from."
        },
        {
          "ordinal": 29,
          "factId": "01a2c390-f457-7f24-85dc-ee647138884d",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-71ba-919b-5f31fbb85529",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-748e-ab36-47a050c9ca60",
          "kind": "Definition",
          "statement": "Under the task queues guidance\u0027s \u0027To verify before relying on it\u0027 list, task queue priority means a priority key on an activity, so a record or a title jumps ahead in one queue.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-7efb-8c57-b59c7a51f7e5",
          "kind": "Design",
          "statement": "Task queue priority is in newer Temporal servers and SDKs.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-78c8-9301-8cd7f608ed33",
          "kind": "Status",
          "statement": "Under the task queues guidance\u0027s \u0027To verify before relying on it\u0027 list, whether the dev server and \u0060Temporalio\u0060 here support task queue priority is unchecked.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-7546-92e0-95d59c584546",
          "kind": "Status",
          "statement": "Separate queues work today either way, whether the dev server and \u0060Temporalio\u0060 here support task queue priority or not.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-7afe-be9f-7d77cb8830a5",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Why?",
      "content": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs. They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. AX gives you three small primitives that handle all of that declaratively:\n\n| You want to... | AX gives you |\n|---|---|\n| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |\n| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |\n| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |\n| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |\n| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |\n| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |\n\nEverything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-7010-b426-d2003f88b882",
          "kind": "Definition",
          "statement": "In AX, agents are a new kind of workload.",
          "evidence": "Agents are a new kind of workload."
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-7e00-b42b-d3b1a8a28901",
          "kind": "Definition",
          "statement": "In AX, agents are neither stateless microservices nor run-to-completion batch jobs.",
          "evidence": "They are neither stateless microservices nor run-to-completion batch jobs."
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-7a1d-b761-8156372e437b",
          "kind": "Behaviour",
          "statement": "In AX, agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-737f-bfb3-653045e2e134",
          "kind": "Behaviour",
          "statement": "In AX, an agent can burn money in a loop if nobody is watching it.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-72f4-9656-478f7cfceedd",
          "kind": "Behaviour",
          "statement": "AX gives you three small primitives that handle agent workloads declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 5,
          "factId": "01a2c390-f457-7c82-9aab-94defe5f0804",
          "kind": "Behaviour",
          "statement": "In AX, you get \u0060Task\u0060 to run untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c390-f457-7c10-a7d9-c359e41fab6d",
          "kind": "Behaviour",
          "statement": "In AX, you get \u0060Workspace\u0060 to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c390-f457-7e36-8e0c-2b8bbb18d1c8",
          "kind": "Behaviour",
          "statement": "In AX, you get \u0060Model\u0060 to configure which LLM the platform itself uses, with credentials taken from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c390-f457-7fcd-8827-424bd69ea71d",
          "kind": "Behaviour",
          "statement": "In AX, you get \u0060Gateway\u0060 to decide which hosts an agent can reach.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c390-f457-7fd9-8dae-31d6d69230e3",
          "kind": "Behaviour",
          "statement": "In AX, \u0060Gateway\u0060 injects credentials for an agent without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c390-f457-7cbc-956b-a94ad1ff95fb",
          "kind": "Behaviour",
          "statement": "In AX, \u0060ax suspend\u0060 and \u0060ax resume\u0060 pause an idle agent and resume it later with its \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c390-f457-7fa9-99db-57af427dd070",
          "kind": "Behaviour",
          "statement": "In AX, \u0060ax ssh\u0060 shells into a running agent so you can see what it is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c390-f457-7400-a88c-c2fb139017d9",
          "kind": "Design",
          "statement": "In AX, everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        },
        {
          "ordinal": 13,
          "factId": "01a2c390-f457-7d52-83b5-82fce637572c",
          "kind": "Behaviour",
          "statement": "In AX, everything is created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-75e7-a353-67dfb9886789",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-7cf3-9743-fa282c3f86cd",
          "kind": "Purpose",
          "statement": "The Quickstart guide in _ref/ax/README.md is to be read for running an Antigravity coding agent on a local cluster.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-706b-aa9c-3724cf00601e",
          "kind": "Purpose",
          "statement": "The Quickstart guide in _ref/ax/README.md is to be read for keeping the coding agent\u0027s Gemini API key outside the sandbox.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-728c-8e34-287aa65937f3",
          "kind": "Purpose",
          "statement": "The Quickstart guide in _ref/ax/README.md is to be read for checking what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-7347-98c5-41ac2c4bf9fb",
          "kind": "Purpose",
          "statement": "The Local Installer guide in _ref/ax/README.md is to be read to walk through \u0060ax local\u0060, \u0060ax ctx\u0060, and \u0060ax install\u0060.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-7dbf-9576-bb2fd8af0c49",
          "kind": "Purpose",
          "statement": "The Local Installer guide in _ref/ax/README.md is to be read for promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c390-f457-7b4f-8325-a2f06a8ce114",
          "kind": "Purpose",
          "statement": "The AX Studio guide in _ref/ax/README.md, hosted at https://github.com/agentexecutor/studio, is to be read to set up AX on your computer.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c390-f457-7814-844d-95133feddc05",
          "kind": "Purpose",
          "statement": "The AX Studio guide in _ref/ax/README.md is to be read for starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c390-f457-7c02-9fd4-bb9bc2019b98",
          "kind": "Purpose",
          "statement": "The Concepts guide in _ref/ax/README.md is to be read to learn what a \u0060Task\u0060, a \u0060Workspace\u0060, and a \u0060Model\u0060 each do.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c390-f457-7500-a09d-bc3a62e1b781",
          "kind": "Purpose",
          "statement": "The Concepts guide in _ref/ax/README.md is to be read to learn how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c390-f457-7003-9899-b7523fad0b83",
          "kind": "Purpose",
          "statement": "The Manifests guide in _ref/ax/README.md is to be read for writing your own YAML, and it carries an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c390-f457-78eb-a724-a247a97e4f69",
          "kind": "Purpose",
          "statement": "The Sandbox guide in _ref/ax/README.md is to be read to see what the runner does on boot.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c390-f457-7044-b8ab-754676676aef",
          "kind": "Purpose",
          "statement": "The Sandbox guide in _ref/ax/README.md is to be read to see what your command can rely on: the metadata server, guest services, and environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c390-f457-7558-ae3a-08955947e962",
          "kind": "Purpose",
          "statement": "The Runners guide in _ref/ax/README.md is to be read to understand the contract between the control plane and the task container.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c390-f457-79a4-be3d-a3d34c699c57",
          "kind": "Purpose",
          "statement": "The Runners guide in _ref/ax/README.md is to be read for building your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c390-f457-78dc-8a85-3b6537ca2ab7",
          "kind": "Purpose",
          "statement": "The Sessions guide in _ref/ax/README.md is to be read to associate multi-turn tasks with one \u0060sessionId\u0060.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 15,
          "factId": "01a2c390-f457-733b-b662-74c220acf628",
          "kind": "Purpose",
          "statement": "The Sessions guide in _ref/ax/README.md is to be read for bringing your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 16,
          "factId": "01a2c390-f457-740e-be5f-db425ecff280",
          "kind": "Purpose",
          "statement": "The Networking guide in _ref/ax/README.md is to be read for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 17,
          "factId": "01a2c390-f457-7a59-bc8e-51836e3148b9",
          "kind": "Purpose",
          "statement": "The Observability guide in _ref/ax/README.md is to be read for collecting ax-server\u0027s logs, metrics, traces, and events.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 18,
          "factId": "01a2c390-f457-719e-a9a9-ba4d75114006",
          "kind": "Purpose",
          "statement": "The Observability guide in _ref/ax/README.md is to be read for configuring where ax-server\u0027s logs, metrics, traces, and events go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 19,
          "factId": "01a2c390-f457-773f-909f-b8b16444069a",
          "kind": "Purpose",
          "statement": "The Architecture guide in _ref/ax/README.md is to be read to understand how the control plane fits together.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 20,
          "factId": "01a2c390-f457-7230-b53b-f66511b0d2c7",
          "kind": "Behaviour",
          "statement": "The Architecture guide in _ref/ax/README.md, at DESIGN.md, is paired with the API reference at DESIGN.md#api-reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 21,
          "factId": "01a2c390-f457-7fac-8c66-ac5358cdf619",
          "kind": "Purpose",
          "statement": "The Development guide in _ref/ax/README.md is to be read for building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 22,
          "factId": "01a2c390-f457-7279-b4ef-eba731886bb4",
          "kind": "Purpose",
          "statement": "The Roadmap guide in _ref/ax/README.md is to be read to see planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-7cf7-bbc5-31805864bc34",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-79b1-b819-55fe26f435dc",
          "kind": "Behaviour",
          "statement": "In CLI usage, \u0060ax\u0060 follows your active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-7f65-8f61-2375a6e48eca",
          "kind": "Behaviour",
          "statement": "In CLI usage, after clusters are switched, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-7a5a-a995-71b87949ea27",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-76c9-8e10-a82479ce6c75",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, the \u0060-a\u0060 / \u0060--atespace\u0060 flag provides the Atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-7fe3-b567-02ec9116a165",
          "kind": "Design",
          "statement": "In the CLI usage global flags, the \u0060-a\u0060 / \u0060--atespace\u0060 flag defaults to \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-78af-9cfa-0e5ef31df407",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, the \u0060-n\u0060 / \u0060--namespace\u0060 flag refers to the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-7218-b626-55b09a7ac6be",
          "kind": "Design",
          "statement": "In the CLI usage global flags, the \u0060-n\u0060 / \u0060--namespace\u0060 flag defaults to \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-7674-873e-6aa0636bd2cb",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, the \u0060--context\u0060 flag targets a Kubernetes context.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c390-f457-7d0c-bddc-ebfa9e53a791",
          "kind": "Design",
          "statement": "In the CLI usage global flags, the \u0060--context\u0060 flag defaults to the active \u0060kubectx\u0060 / \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c390-f457-7e17-94c8-275534def49c",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, the \u0060--server\u0060 flag sets the control plane address and thereby bypasses auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c390-f457-7710-91a1-ac8507ce3c34",
          "kind": "Design",
          "statement": "In the CLI usage global flags, the \u0060--server\u0060 flag defaults to a value derived from the kube context, or to \u0060$AX_SERVER\u0060.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c390-f457-7398-897b-d5a6b2d9173c",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, the \u0060--trace\u0060 flag traces the command and prints the command\u0027s trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c390-f457-7b91-81b6-5eaed3a13b6d",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, with \u0060--trace\u0060 the RPCs send a sampled W3C \u0060traceparent\u0060.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c390-f457-776b-90cc-f25676eca835",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, the CLI\u0027s spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c390-f457-7b65-a8e8-ea997c3ed1ef",
          "kind": "Behaviour",
          "statement": "In the CLI usage global flags, without \u0060--trace\u0060 the CLI sends no trace context and ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c390-f457-74d3-927e-296566616b2c",
          "kind": "Design",
          "statement": "In the CLI usage global flags, the \u0060--trace\u0060 flag is off by default.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c390-f457-70cd-b1b8-49cdcf582233",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E AX and Agent Substrate",
      "content": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on. It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them. It also handles their networking, egress policies and credential injection.\n\nAgent Substrate is a low-opinion system in terms of agentic abstractions.\nBesides task execution, AX and Agent Substrate are orthogonal to each other.\n\nAX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection. We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c390-f457-7bd3-9bf7-0852e94c2654",
          "kind": "Design",
          "statement": "AX relies on Agent Substrate as its compute runtime layer.",
          "evidence": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on."
        },
        {
          "ordinal": 1,
          "factId": "01a2c390-f457-729f-955d-28ccf7866a30",
          "kind": "Design",
          "statement": "Agent Substrate schedules actors onto workers and isolates them.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 2,
          "factId": "01a2c390-f457-75f4-a976-f55daa19acb8",
          "kind": "Design",
          "statement": "Agent Substrate suspends, resumes and snapshots actors.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 3,
          "factId": "01a2c390-f457-7422-a8b4-e318e781b7a4",
          "kind": "Design",
          "statement": "Agent Substrate also handles actors\u0027 networking, egress policies and credential injection.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 4,
          "factId": "01a2c390-f457-72b8-b7f2-e6077e320705",
          "kind": "Design",
          "statement": "Agent Substrate is a low-opinion system in terms of agentic abstractions.",
          "evidence": "Agent Substrate is a low-opinion system in terms of agentic abstractions."
        },
        {
          "ordinal": 5,
          "factId": "01a2c390-f457-70ec-b618-9f0d3b95c721",
          "kind": "Design",
          "statement": "Besides task execution, AX and Agent Substrate are orthogonal to each other.",
          "evidence": "Besides task execution, AX and Agent Substrate are orthogonal to each other."
        },
        {
          "ordinal": 6,
          "factId": "01a2c390-f457-7217-af94-1c66e2a121b5",
          "kind": "Intent",
          "statement": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.",
          "evidence": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection."
        },
        {
          "ordinal": 7,
          "factId": "01a2c390-f457-7409-a75d-ef13ba0b3be3",
          "kind": "Intent",
          "statement": "AX is being built at Google as Google\u0027s portable agentic platform.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        },
        {
          "ordinal": 8,
          "factId": "01a2c390-f457-71d1-9bc3-9dd2abb373d2",
          "kind": "Intent",
          "statement": "AX is meant to run the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    }
  ]
}
```
