# lab/extract-facts/2-fable

- **Run** `extract-facts-2-fable-214019-run` at 2026-12-29 21:40:19Z
- **Extractor** `continuum/qwen4-35b-a3b-effort`
- **Config** extract-facts/2-fable /  (config 0, `none`)

82 facts from 6 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

0. **[Status]** This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
1. **[Rule]** The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities.
2. **[Definition]** The user calls task queues getting blocked by slow activities a common recurrence.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Rule]** The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
4. **[Rule]** The user says that not everything needs to be a single worker.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
5. **[Status]** The document is an analysis from the code and one live run.
   > **Status:** an analysis from the code and one live run.
6. **[Status]** In this document, extraction and projection are fixed.
   > Extraction and projection are fixed (below); the rest are proposals.
7. **[Status]** In this document, the rest are proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

0. **[Design]** Under the rule for what to change in task queues, a bounded resource sets its worker's concurrency.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
1. **[Rule]** Under the rule for what to change in task queues, fast work never shares a queue with slow work.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
2. **[Rule]** Under the rule for what to change in task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots.
   > - Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the   runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
3. **[Design]** Under the rule for what to change in task queues, the runtime table knows the models' slots: `chat-perf` 4, extraction 1, plus one to keep the next request ready.
   > - Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the   runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Rule]** Under the rule for what to change in task queues, writes, notifications, deliveries and sweeps must get queues of their own.
   > - Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
5. **[Design]** The queues for writes, notifications, deliveries and sweeps are uncapped or capped by their store.
   > - Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
6. **[Rule]** Under the rule for what to change in task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
   > - Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

0. **[Decision]** Tristan proposes spinning up multiple workers with arguments for role etc.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc.
1. **[Behaviour]** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
   > This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Design]** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Status]** After the restart, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
5. **[Design]** The built roles are coarser than the five roles below because model-chat's activities need the model role's registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Design]** Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
7. **[Design]** Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Design]** Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
9. **[Design]** Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
10. **[Behaviour]** With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
11. **[Status]** Today the dashboard, the health tree and the traces read all the workloads as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
12. **[Design]** The one binary, many roles approach costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
13. **[Behaviour]** A role moves to another machine by starting that role on that machine.
   > It costs no new project, and a role moves to another machine by starting it there.
14. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
15. **[Behaviour]** Queues already give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
16. **[Behaviour]** Processes give each workload its own failure, memory and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
17. **[Design]** Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop's GPU later.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
18. **[Rule]** Each model worker runs only the model-calling queues.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
19. **[Rule]** Each model worker is capped at its model's slots.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
20. **[Behaviour]** Adding a GPU means adding a model worker.
   > Adding a GPU is adding a worker.
21. **[Behaviour]** Under the Workers, not one worker split, the store worker handles records, projections' writes, purges and sweeps.
   > **The store worker:** records, projections' writes, purges, sweeps.
22. **[Design]** The store worker is uncapped and is CPU and I/O bound.
   > CPU and I/O bound, uncapped.
23. **[Status]** The Events Worker, which already exists, handles signals and deliveries and contains no model code.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
24. **[Behaviour]** The sessions queue carries Claude Code turns, which run for minutes and spawn processes.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
25. **[Rule]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
26. **[Rule]** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## _ref/ax/README.md > README.md

0. **[Status]** AX and several of its features are in heavy development.
   > AX and several of its features are in heavy development.
1. **[Behaviour]** The AX developers are actively refining AX's core concepts, protocols, and specifications.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
2. **[Intent]** Prior to a stable release, AX will likely introduce major breaking changes.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
3. **[Behaviour]** In AX, the declaration covers declaring an agentic task with workspaces and model specifications.
   > Declare an agentic task with workspaces and model specifications.
4. **[Behaviour]** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.
   > AX sandboxes it, wires up its workspace, and helps running it at scale.
5. **[Definition]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
6. **[Purpose]** AX is an orchestrator for running millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
7. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
8. **[Design]** AX is built to run millions of tasks per cluster.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
9. **[Definition]** To someone who has used Kubernetes, the ax command-line tool will feel similar.
   > If you have used Kubernetes, `ax` will feel similar.
10. **[Rule]** After declaring a task, one creates it, resumes it, and looks over the agent's shoulder.
   > Then create it, resume it, and look over the agent's shoulder:

---

## _ref/ax/README.md > README.md > Documentation

0. **[Purpose]** In the AX documentation's guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
1. **[Purpose]** In the AX documentation's guide table, the Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
2. **[Purpose]** In the AX documentation's guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
3. **[Purpose]** In the AX documentation's guide table, the Concepts guide teaches what a `Task`, a `Workspace`, and a `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
4. **[Purpose]** In the AX documentation's guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
5. **[Purpose]** In the AX documentation's guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader's command can rely on: metadata server, guest services, and environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
6. **[Purpose]** In the AX documentation's guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
7. **[Purpose]** In the AX documentation's guide table, the Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
8. **[Purpose]** In the AX documentation's guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
9. **[Purpose]** In the AX documentation's guide table, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and for configuring where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
10. **[Purpose]** In the AX documentation's guide table, the Architecture guide is for understanding how the control plane fits together.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
11. **[Design]** In the AX documentation's guide table, the Architecture entry also leads to the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** In the AX documentation's guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** In the AX documentation's guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

0. **[Behaviour]** In the AX CLI's global flags, `--atespace` (short form `-a`) sets the Atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
1. **[Definition]** In the AX CLI's global flags, the atespace scope flag is written as `-a` in its short form and `--atespace` in its long form.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Design]** In the AX CLI's global flags, the `--atespace` flag has a default value of `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
3. **[Behaviour]** In the AX CLI's global flags, `--namespace` (short form `-n`) specifies the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Design]** In the AX CLI's global flags, the `--namespace` flag defaults to `ax-system`, the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
5. **[Behaviour]** In the AX CLI's global flags, `--context` chooses the Kubernetes context to target.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Design]** In the AX CLI's global flags, the `--context` flag defaults to the active `kubectx` / `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
7. **[Behaviour]** In the AX CLI's global flags, `--server` provides the control plane address and bypasses auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Design]** In the AX CLI's global flags, the `--server` flag defaults to a control plane address derived from the kube context, or from `$AX_SERVER`.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
9. **[Behaviour]** In the AX CLI's global flags, `--trace` traces the command and prints its trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** With the AX CLI's `--trace` flag, the command's RPCs send a sampled W3C `traceparent`.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** The AX CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Behaviour]** Without the `--trace` flag, the AX CLI sends no trace context.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
13. **[Behaviour]** Without the `--trace` flag, ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
14. **[Design]** In the AX CLI's global flags, the `--trace` flag has a default value of off.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-2-fable-214019-run",
  "startedAt": "2026-12-29T21:40:19.4239396Z",
  "sourcePath": "lab/extract-facts/2-fable",
  "extractor": {
    "modelKey": "continuum/qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/2-fable",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c3bf-3b60-7831-8029-a0a63403396d",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bf-3b60-7d5f-9f02-732e28d61d45",
          "kind": "Status",
          "statement": "This document was written on 2026-09-27, after the fact-extraction dogfood run hit the issue twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bf-3b60-7664-99c6-3c4a00e76e10",
          "kind": "Rule",
          "statement": "The user asked for another room to be analyzed for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bf-3b60-7312-965e-c567a8c1dd9f",
          "kind": "Definition",
          "statement": "The user calls task queues getting blocked by slow activities a common recurrence.",
          "evidence": "This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bf-3b60-7e71-9771-aff17f14f32a",
          "kind": "Rule",
          "statement": "The user wishes that the person would be proactive about task queues getting blocked by slow activities, like the user is.",
          "evidence": "This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bf-3b60-7e3d-ad55-ae977af43c2f",
          "kind": "Rule",
          "statement": "The user says that not everything needs to be a single worker.",
          "evidence": "This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bf-3b60-77ef-9962-a2a40de601db",
          "kind": "Status",
          "statement": "The document is an analysis from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bf-3b60-7e15-8b3a-1f825aec03ef",
          "kind": "Status",
          "statement": "In this document, extraction and projection are fixed.",
          "evidence": "Extraction and projection are fixed (below); the rest are\nproposals."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bf-3b60-7544-86c3-4a9aedb23664",
          "kind": "Status",
          "statement": "In this document, the rest are proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are\nproposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bf-3b60-74d7-abe1-7ed8f8e0098f",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bf-3b60-7099-aa89-51ad39e8db3e",
          "kind": "Design",
          "statement": "Under the rule for what to change in task queues, a bounded resource sets its worker\u0027s concurrency.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bf-3b60-7d5d-b5cf-90b15791a3ff",
          "kind": "Rule",
          "statement": "Under the rule for what to change in task queues, fast work never shares a queue with slow work.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bf-3b60-7476-b280-df9d61e217ed",
          "kind": "Rule",
          "statement": "Under the rule for what to change in task queues, every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots.",
          "evidence": "- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bf-3b60-75a3-b4cc-d38cef0c9d4f",
          "kind": "Design",
          "statement": "Under the rule for what to change in task queues, the runtime table knows the models\u0027 slots: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready.",
          "evidence": "- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bf-3b60-7339-a552-c394fefea5fa",
          "kind": "Rule",
          "statement": "Under the rule for what to change in task queues, writes, notifications, deliveries and sweeps must get queues of their own.",
          "evidence": "- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bf-3b60-766d-b407-03c7a3bc16d0",
          "kind": "Design",
          "statement": "The queues for writes, notifications, deliveries and sweeps are uncapped or capped by their store.",
          "evidence": "- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bf-3b60-7349-8dd1-8e2f6f48567b",
          "kind": "Rule",
          "statement": "Under the rule for what to change in task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.",
          "evidence": "- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bf-3b60-7acd-866f-846f6b387086",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bf-3b60-76c7-b334-2aaf9c742ef0",
          "kind": "Decision",
          "statement": "Tristan proposes spinning up multiple workers with arguments for role etc.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bf-3b60-7c50-96f5-3a9395dad00c",
          "kind": "Behaviour",
          "statement": "Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.",
          "evidence": "This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bf-3b60-729f-90f1-79a4f2a3c9ae",
          "kind": "Status",
          "statement": "Under the Workers, not one worker change, three roles were built on 2026-09-27 and proven live: model, ingest and sessions.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bf-3b60-7e5e-854e-833a9eed651a",
          "kind": "Design",
          "statement": "The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker respectively.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bf-3b60-71c0-b198-2dd06e5fa3ab",
          "kind": "Status",
          "statement": "After the restart, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bf-3b60-7d93-839a-1d8401269b2f",
          "kind": "Design",
          "statement": "The built roles are coarser than the five roles below because model-chat\u0027s activities need the model role\u0027s registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bf-3b60-742e-8123-17d0893ff0ac",
          "kind": "Design",
          "statement": "Extraction, with its records and embedding, shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bf-3b60-7b7b-b6f8-7ed619e2a0e8",
          "kind": "Design",
          "statement": "Under one binary, many roles, the AppHost starts the Swarm Worker several times, each time with a role naming the queues it serves.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bf-3b60-72ff-afd9-5fbb40d50782",
          "kind": "Design",
          "statement": "Each Swarm Worker started by the AppHost is given a role naming the queues it serves through Continuum__Worker__Roles.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3bf-3b60-7892-80a1-a1c5d5545c1c",
          "kind": "Design",
          "statement": "Each Swarm Worker role is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3bf-3b60-735b-90c9-c0b8f54b7722",
          "kind": "Behaviour",
          "statement": "With one binary, many roles, the dashboard, the health tree and the traces show each workload apart, its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3bf-3b60-73ba-b9fd-55f319fd18eb",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces read all the workloads as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3bf-3b60-7eda-94de-03717c0282e7",
          "kind": "Design",
          "statement": "The one binary, many roles approach costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3bf-3b60-73e7-860b-41282c4350ee",
          "kind": "Behaviour",
          "statement": "A role moves to another machine by starting that role on that machine.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3bf-3b60-7faf-a1ed-077f9f340a4b",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3bf-3b60-7ee7-9857-cb7549cc6cf1",
          "kind": "Behaviour",
          "statement": "Queues already give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3bf-3b60-7a2d-b5af-113298bc74a1",
          "kind": "Behaviour",
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3bf-3b60-7529-865a-103225b780b3",
          "kind": "Design",
          "statement": "Under the Workers, not one worker split there are model workers, one per model host: the 5090 today and the laptop\u0027s GPU later.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 18,
          "factId": "01a2c3bf-3b60-742b-9eaf-ccd889ce52ec",
          "kind": "Rule",
          "statement": "Each model worker runs only the model-calling queues.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3bf-3b60-76fe-a79a-028c03966a7d",
          "kind": "Rule",
          "statement": "Each model worker is capped at its model\u0027s slots.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3bf-3b60-7321-aab3-9505015fdb0d",
          "kind": "Behaviour",
          "statement": "Adding a GPU means adding a model worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3bf-3b60-7ed1-a55d-b218933f50cc",
          "kind": "Behaviour",
          "statement": "Under the Workers, not one worker split, the store worker handles records, projections\u0027 writes, purges and sweeps.",
          "evidence": "**The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 22,
          "factId": "01a2c3bf-3b60-789d-8219-13e521491c75",
          "kind": "Design",
          "statement": "The store worker is uncapped and is CPU and I/O bound.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 23,
          "factId": "01a2c3bf-3b60-71a6-b0e9-60277c4d4977",
          "kind": "Status",
          "statement": "The Events Worker, which already exists, handles signals and deliveries and contains no model code.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 24,
          "factId": "01a2c3bf-3b60-7658-aede-b0c86f1c05ed",
          "kind": "Behaviour",
          "statement": "The sessions queue carries Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 25,
          "factId": "01a2c3bf-3b60-79d2-b6ec-d5986046e111",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 26,
          "factId": "01a2c3bf-3b60-72a8-a151-ed644c5876e0",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bf-3b60-777b-87df-cc02c9ebf0d1",
      "sectionPath": "_ref/ax/README.md \u003E README.md",
      "content": "\u003Ch1\u003E\n  \u003Cimg src=\u0022assets/axel.svg\u0022 width=\u002270\u0022 align=\u0022absmiddle\u0022 alt=\u0022AX axolotl\u0022\u003E\n  AX\n\u003C/h1\u003E\n\n\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release.\n\n**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**\n\nAX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster. It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster. If you have used Kubernetes, \u0060ax\u0060 will feel similar.\n\n\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n---\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n---\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060\n\nThen create it, resume it, and look over the agent\u0027s shoulder:\n\n\u0060\u0060\u0060bash\nax create -f task.yaml\nax resume task test\nax describe task test\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bf-3b60-7c0e-ac5e-72c208938bd0",
          "kind": "Status",
          "statement": "AX and several of its features are in heavy development.",
          "evidence": "AX and several of its features are in heavy development."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bf-3b60-7080-a686-a644ea97556b",
          "kind": "Behaviour",
          "statement": "The AX developers are actively refining AX\u0027s core concepts, protocols, and specifications.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bf-3b60-75a9-94b1-d5b4824781c8",
          "kind": "Intent",
          "statement": "Prior to a stable release, AX will likely introduce major breaking changes.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bf-3b60-7262-b144-e38d928bd4c8",
          "kind": "Behaviour",
          "statement": "In AX, the declaration covers declaring an agentic task with workspaces and model specifications.",
          "evidence": "Declare an agentic task with workspaces and model specifications."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bf-3b60-76a3-b7b3-3ce3c6698429",
          "kind": "Behaviour",
          "statement": "AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.",
          "evidence": "AX sandboxes it, wires up its workspace, and helps running it at scale."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bf-3b60-7058-8c2d-14265564a782",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bf-3b60-71a9-866d-3849f82f68dd",
          "kind": "Purpose",
          "statement": "AX is an orchestrator for running millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bf-3b60-789e-a033-617059acea54",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bf-3b60-7de8-b542-242d66cb7bcd",
          "kind": "Design",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3bf-3b60-72e0-ae83-61f7fb6228f4",
          "kind": "Definition",
          "statement": "To someone who has used Kubernetes, the ax command-line tool will feel similar.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3bf-3b60-7800-bce2-327ecbe567f8",
          "kind": "Rule",
          "statement": "After declaring a task, one creates it, resumes it, and looks over the agent\u0027s shoulder.",
          "evidence": "Then create it, resume it, and look over the agent\u0027s shoulder:"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bf-3b60-7d84-b0d3-92a652872a97",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bf-3b60-782a-88f9-420141307854",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bf-3b60-7df8-b867-2643d8aa7837",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Local Installer guide walks through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bf-3b60-7748-ae29-87ecbd602cdd",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bf-3b60-7632-b73c-0b718d8ed935",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Concepts guide teaches what a \u0060Task\u0060, a \u0060Workspace\u0060, and a \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bf-3b60-7e10-99b9-0d03b1725d16",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Manifests guide is for writing your own YAML, and the Manifests guide also carries an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bf-3b60-7456-83db-ae32c533c182",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Sandbox guide lets a reader see what the runner does on boot and what the reader\u0027s command can rely on: metadata server, guest services, and environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bf-3b60-70b9-926d-22ed32167d58",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Runners guide is for understanding the contract between the control plane and the task container, and for building your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bf-3b60-7479-90f1-5e3f9a24f127",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Sessions guide covers associating multi-turn tasks with one \u0060sessionId\u0060 and bringing your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bf-3b60-7672-96ce-1802d1b6ba52",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Networking guide is for reaching a running task through the atenet router, from the cluster, from your laptop, or from a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3bf-3b60-7148-b9f2-a321cf809a01",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Observability guide is for collecting ax-server\u0027s logs, metrics, traces, and events, and for configuring where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3bf-3b60-7f3f-90c2-b574ac3a8341",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Architecture guide is for understanding how the control plane fits together.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3bf-3b60-7d99-938d-282dc79ce203",
          "kind": "Design",
          "statement": "In the AX documentation\u0027s guide table, the Architecture entry also leads to the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3bf-3b60-7f7a-9e28-de9aceb2be38",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3bf-3b60-7abe-8e05-6846fd8e886e",
          "kind": "Purpose",
          "statement": "In the AX documentation\u0027s guide table, the Roadmap guide lets a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3bf-3b60-7413-a4d2-e73c67bffa9b",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3bf-3b60-76ac-a093-da9a45f507cf",
          "kind": "Behaviour",
          "statement": "In the AX CLI\u0027s global flags, \u0060--atespace\u0060 (short form \u0060-a\u0060) sets the Atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3bf-3b60-7044-b5dd-e56721c60332",
          "kind": "Definition",
          "statement": "In the AX CLI\u0027s global flags, the atespace scope flag is written as \u0060-a\u0060 in its short form and \u0060--atespace\u0060 in its long form.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3bf-3b60-74cd-b6a4-005a1b6fc465",
          "kind": "Design",
          "statement": "In the AX CLI\u0027s global flags, the \u0060--atespace\u0060 flag has a default value of \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3bf-3b60-75ff-96d3-1a87a0af2938",
          "kind": "Behaviour",
          "statement": "In the AX CLI\u0027s global flags, \u0060--namespace\u0060 (short form \u0060-n\u0060) specifies the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3bf-3b60-73d6-b17b-7d1d001702e4",
          "kind": "Design",
          "statement": "In the AX CLI\u0027s global flags, the \u0060--namespace\u0060 flag defaults to \u0060ax-system\u0060, the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3bf-3b60-79e2-9838-8afefd1cc316",
          "kind": "Behaviour",
          "statement": "In the AX CLI\u0027s global flags, \u0060--context\u0060 chooses the Kubernetes context to target.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3bf-3b60-7176-a56f-4c7c220cc786",
          "kind": "Design",
          "statement": "In the AX CLI\u0027s global flags, the \u0060--context\u0060 flag defaults to the active \u0060kubectx\u0060 / \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3bf-3b60-7daa-8017-b0447dbae2ae",
          "kind": "Behaviour",
          "statement": "In the AX CLI\u0027s global flags, \u0060--server\u0060 provides the control plane address and bypasses auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3bf-3b60-7f96-aaf6-a6db024384ca",
          "kind": "Design",
          "statement": "In the AX CLI\u0027s global flags, the \u0060--server\u0060 flag defaults to a control plane address derived from the kube context, or from \u0060$AX_SERVER\u0060.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3bf-3b60-72e9-8e98-ef27eb26a5cf",
          "kind": "Behaviour",
          "statement": "In the AX CLI\u0027s global flags, \u0060--trace\u0060 traces the command and prints its trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3bf-3b60-7b63-93a1-c5830762fe2f",
          "kind": "Behaviour",
          "statement": "With the AX CLI\u0027s \u0060--trace\u0060 flag, the command\u0027s RPCs send a sampled W3C \u0060traceparent\u0060.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3bf-3b60-71b5-9a2b-294a0f86a3fa",
          "kind": "Behaviour",
          "statement": "The AX CLI\u0027s spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3bf-3b60-7557-98f4-e0541b45f4f6",
          "kind": "Behaviour",
          "statement": "Without the \u0060--trace\u0060 flag, the AX CLI sends no trace context.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3bf-3b60-7f4e-ae24-ac7afea262e0",
          "kind": "Behaviour",
          "statement": "Without the \u0060--trace\u0060 flag, ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3bf-3b60-7e11-934b-a671b0ce76aa",
          "kind": "Design",
          "statement": "In the AX CLI\u0027s global flags, the \u0060--trace\u0060 flag has a default value of off.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    }
  ]
}
```
