# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-muse-glimmer-1.5-30b-20270101-1-adapted` at 2027-01-01 11:03:50Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

118 facts from 13 sections, 4 rejected.

---

## README.md > README.md

1. **[Status]** AX and several of its features are in heavy development.
   > AX and several of its features are in heavy development.
2. **[Status]** In AX, core concepts, protocols, and specifications are being actively refined.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
3. **[Behaviour]** AX will likely introduce major breaking changes prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
4. **[Design]** In AX, an agentic task is declared with workspaces and model specifications.
   > **Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**
5. **[Behaviour]** AX sandboxes an agentic task, wires up the agentic task's workspace, and helps run the agentic task at scale.
   > **Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**
6. **[Definition]** AX is a highly efficient, declarative orchestrator.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
7. **[Purpose]** AX is for running millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
8. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
9. **[Design]** AX is built to run millions of tasks per cluster.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
10. **[Definition]** If you have used Kubernetes, `ax` will feel similar.
   > If you have used Kubernetes, `ax` will feel similar.

---

## README.md > README.md > Why?

1. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
2. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
3. **[Behaviour]** Agents accumulate state.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Behaviour]** Agents need strict isolation.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
5. **[Behaviour]** Agents call out to model APIs and tool servers.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
6. **[Behaviour]** Agents can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
7. **[Behaviour]** AX gives you three small primitives that handle agent workloads declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
8. **[Purpose]** In AX, `Task` runs untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
9. **[Purpose]** In AX, `Workspace` pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
10. **[Purpose]** In AX, `Model` configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
11. **[Purpose]** In AX, `Gateway` decides which hosts an agent can reach.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
12. **[Behaviour]** In AX, `Gateway` injects credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
13. **[Behaviour]** In AX, `ax suspend` pauses an idle agent and `ax resume` resumes the agent later with the agent's `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
14. **[Behaviour]** In AX, `ax ssh` shells into a running agent to see what the agent is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
15. **[Design]** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
16. **[Behaviour]** In AX, everything is created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Rule]** On `v0.4.0`, AX requires using `ax apply` where the docs say `ax create`.
   > On `v0.4.0`, use `ax apply` where the docs say `ax create`.
2. **[Behaviour]** AX Studio can be used to set up AX on a computer and to start tasks from a local app instead of using the CLI below.
   > See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

_No facts._

---

## README.md > README.md > Quick start > Run your first task

1. **[Behaviour]** The first resume also waits for the workspace to initialize by cloning the workspace's git repos, so the first resume can take a while.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** If the CLI gives up first, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** `ax get tasks` tells you where the task is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Design]** Every Task runs an image pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
5. **[Design]** The image every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Behaviour]** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
2. **[Behaviour]** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

1. **[Purpose]** The Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Purpose]** The Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
3. **[Purpose]** The AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
4. **[Purpose]** The Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
5. **[Purpose]** The Manifests guide is read to write your own YAML, with an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
6. **[Purpose]** The Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
7. **[Purpose]** The Runners guide is read to understand the contract between the control plane and the task container, and build your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Purpose]** The Sessions guide is read to associate multi-turn tasks with one `sessionId`, and bring your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Purpose]** The Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Purpose]** The Observability guide is read to collect ax-server's logs, metrics, traces, and events, and configure where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Purpose]** The Architecture guide is read to understand how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** The Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** The Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## README.md > README.md > CLI usage

1. **[Design]** `ax` talks to the control plane over gRPC.
   > `ax` talks to the control plane over gRPC.
2. **[Design]** `ax` is deliberately `kubectl`-shaped.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
3. **[Behaviour]** `ax` provides the verbs `create`, `get`, `describe`, and `delete`, plus a few agent-specific verbs.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

1. **[Behaviour]** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
   > # Create anything (multi-document YAML, file, URL, or stdin) ax create -f examples/simple.yaml
2. **[Behaviour]** ax create -f examples/simple.yaml creates from the file examples/simple.yaml.
   > # Create anything (multi-document YAML, file, URL, or stdin) ax create -f examples/simple.yaml
3. **[Behaviour]** ax get tasks lists tasks.
   > ax get tasks                          # list
4. **[Behaviour]** ax get tasks -a my-atespace lists tasks in another atespace.
   > ax get tasks -a my-atespace           # list in another atespace
5. **[Behaviour]** ax get task task123 shows the full spec and live status as YAML.
   > ax get task task123                   # full spec + live status as YAML
6. **[Behaviour]** ax describe task task123 shows human-readable detail about the task.
   > ax describe task task123              # human-readable detail
7. **[Behaviour]** ax suspend task task123 checkpoints actor state.
   > ax suspend task task123               # checkpoint actor state and pause
8. **[Behaviour]** ax suspend task task123 pauses the task.
   > ax suspend task task123               # checkpoint actor state and pause
9. **[Behaviour]** ax resume task task123 resumes a suspended task.
   > ax resume task task123                # resume a suspended task
10. **[Behaviour]** ax promote task task123 --to prod copies, to the cluster of kube context prod, the task and what the task binds to.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
11. **[Behaviour]** ax promote task task123 --to prod resumes the task in the cluster of kube context prod after copying the task.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
12. **[Behaviour]** ax delete task task123 deletes the task identified as task123.
   > ax delete task task123
13. **[Behaviour]** ax ssh task123 opens an interactive shell.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
14. **[Rule]** The task needs spec.debug: true to use ax ssh task123.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
15. **[Behaviour]** ax ssh task123 -- ls -la /workspace runs the one-off command ls -la /workspace.
   > ax ssh task123 -- ls -la /workspace   # one-off command
16. **[Behaviour]** ax ssh task123 -- python3 main.py runs the one-off command python3 main.py.
   > ax ssh task123 -- python3 main.py
17. **[Behaviour]** ax logs task123 -f follows the output of a running task.
   > # Follow a running task's output (experimental: ax-server must run with --enable-task-logs) ax logs task123 -f
18. **[Status]** ax logs task123 -f is experimental.
   > # Follow a running task's output (experimental: ax-server must run with --enable-task-logs) ax logs task123 -f
19. **[Rule]** ax-server must run with --enable-task-logs for ax logs task123 -f to follow task output.
   > # Follow a running task's output (experimental: ax-server must run with --enable-task-logs) ax logs task123 -f
20. **[Behaviour]** In Everyday commands, workspaces, gateways, and models follow the same pattern as tasks.
   > # Workspaces, gateways, and models follow the same pattern
21. **[Behaviour]** ax get workspaces lists workspaces.
   > ax get workspaces
22. **[Behaviour]** ax describe workspace default-workspace shows human-readable detail about the workspace.
   > ax describe workspace default-workspace
23. **[Behaviour]** ax delete workspace default-workspace deletes the workspace.
   > ax delete workspace default-workspace
24. **[Behaviour]** ax describe gateway review-bot-gw shows human-readable detail about the gateway.
   > ax describe gateway review-bot-gw
25. **[Behaviour]** ax delete gateway review-bot-gw deletes the gateway.
   > ax delete gateway review-bot-gw
26. **[Behaviour]** ax describe model default-model shows human-readable detail about the model.
   > ax describe model default-model
27. **[Behaviour]** ax delete model default-model deletes the model.
   > ax delete model default-model
28. **[Behaviour]** ax local start --server-image <img> creates or resumes a local Kind + Substrate + AX cluster.
   > ax local start --server-image <img>   # create/resume local Kind + Substrate + AX cluster
29. **[Behaviour]** ax local status checks the local environment, Substrate, and AX health.
   > ax local status                       # check local environment, Substrate, and AX health
30. **[Behaviour]** ax local stop stops the local environment while keeping state.
   > ax local stop                         # stop local environment while keeping state
31. **[Behaviour]** ax local delete destroys the local environment and cleans up the owned context.
   > ax local delete                       # destroy local environment and clean up owned context
32. **[Behaviour]** ax install installs AX on the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
33. **[Behaviour]** ax uninstall removes AX on the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
34. **[Behaviour]** ax ctx lists kube contexts and active AX tunnel status.
   > ax ctx                                # list kube contexts and active AX tunnel status
35. **[Behaviour]** ax ctx <name> switches the active Kubernetes context in kubeconfig.
   > ax ctx <name>                         # switch active Kubernetes context in kubeconfig
36. **[Behaviour]** ax tunnel list lists background tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)
37. **[Design]** Background tunnel state lives in ~/.ax/tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)

**Rejected**
- _[Behaviour]_ ax get gateways lists gateways. — evidence is shorter than 16 characters
  - evidence: "ax get gateways"
- _[Behaviour]_ ax get models lists models. — evidence is shorter than 16 characters
  - evidence: "ax get models"
- _[Behaviour]_ ax tunnel stop stops the background tunnel. — evidence is shorter than 16 characters
  - evidence: "ax tunnel stop"
- _[Behaviour]_ ax version shows the AX version. — evidence is shorter than 16 characters
  - evidence: "ax version"

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** `ax` follows the active Kubernetes context.
   > `ax` follows your active Kubernetes context.
2. **[Behaviour]** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.

---

## README.md > README.md > CLI usage > Global flags

1. **[Definition]** The `-a`, `--atespace` CLI global flag sets the Atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Behaviour]** The default value of the `-a`, `--atespace` CLI global flag is `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
3. **[Definition]** The `-n`, `--namespace` CLI global flag specifies the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Behaviour]** The default value of the `-n`, `--namespace` CLI global flag is `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
5. **[Definition]** The `--context` CLI global flag specifies the Kubernetes context to target.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Behaviour]** The default value of the `--context` CLI global flag is the active `kubectx` / `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
7. **[Definition]** The `--server` CLI global flag specifies the control plane address, bypassing auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Behaviour]** The default value of the `--server` CLI global flag is derived from kube context, or `$AX_SERVER`.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
9. **[Behaviour]** The `--trace` CLI global flag traces the command and prints its trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** When `--trace` is used, the CLI's RPCs send a sampled W3C `traceparent`.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** With `--trace`, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Behaviour]** Without `--trace`, the CLI sends no trace context.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
13. **[Behaviour]** Without `--trace`, ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
14. **[Behaviour]** The default value of the `--trace` CLI global flag is off.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

## README.md > README.md > AX and Agent Substrate

1. **[Definition]** Agent Substrate is the compute runtime layer AX relies on.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate isolates actors.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
4. **[Behaviour]** Agent Substrate suspends, resumes and snapshots actors.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
5. **[Behaviour]** Agent Substrate also handles actors' networking.
   > It also handles their networking, egress policies and credential injection.
6. **[Behaviour]** Agent Substrate also handles actors' egress policies.
   > It also handles their networking, egress policies and credential injection.
7. **[Behaviour]** Agent Substrate also handles actors' credential injection.
   > It also handles their networking, egress policies and credential injection.
8. **[Definition]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
9. **[Design]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
10. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
11. **[Design]** AX is being built at Google as a portable agentic platform.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.
12. **[Design]** AX runs the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

## README.md > README.md > License

1. **[Decision]** README.md states that the license is Apache License 2.0.
   > Apache License 2.0.
2. **[Behaviour]** The LICENSE file contains the details of Apache License 2.0.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-muse-glimmer-1.5-30b-20270101-1-adapted",
  "startedAt": "2027-01-01T11:03:50.3274797Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/ax/README.md",
  "extractor": {
    "modelKey": "muse-glimmer-1.5-30b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2d0eb-9739-7acc-abc0-2a678b8612fd",
      "sectionPath": "README.md \u003E README.md",
      "content": "\u003Ch1\u003E\n  \u003Cimg src=\u0022assets/axel.svg\u0022 width=\u002270\u0022 align=\u0022absmiddle\u0022 alt=\u0022AX axolotl\u0022\u003E\n  AX\n\u003C/h1\u003E\n\n\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release.\n\n**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**\n\nAX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster. It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster. If you have used Kubernetes, \u0060ax\u0060 will feel similar.\n\n\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n---\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n---\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060\n\nThen create it, resume it, and look over the agent\u0027s shoulder:\n\n\u0060\u0060\u0060bash\nax create -f task.yaml\nax resume task test\nax describe task test\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX and several of its features are in heavy development.",
          "evidence": "AX and several of its features are in heavy development."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In AX, core concepts, protocols, and specifications are being actively refined.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX will likely introduce major breaking changes prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In AX, an agentic task is declared with workspaces and model specifications.",
          "evidence": "**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX sandboxes an agentic task, wires up the agentic task\u0027s workspace, and helps run the agentic task at scale.",
          "evidence": "**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is for running millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "If you have used Kubernetes, \u0060ax\u0060 will feel similar.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-79d2-bc1c-d9fb30a360c5",
      "sectionPath": "README.md \u003E README.md \u003E Why?",
      "content": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs. They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. AX gives you three small primitives that handle all of that declaratively:\n\n| You want to... | AX gives you |\n|---|---|\n| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |\n| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |\n| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |\n| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |\n| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |\n| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |\n\nEverything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Agents are a new kind of workload.",
          "evidence": "Agents are a new kind of workload."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Agents are neither stateless microservices nor run-to-completion batch jobs.",
          "evidence": "They are neither stateless microservices nor run-to-completion batch jobs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agents accumulate state.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agents need strict isolation.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agents call out to model APIs and tool servers.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agents can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX gives you three small primitives that handle agent workloads declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, \u0060Task\u0060 runs untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, \u0060Workspace\u0060 pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, \u0060Model\u0060 configures which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, \u0060Gateway\u0060 decides which hosts an agent can reach.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, \u0060Gateway\u0060 injects credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, \u0060ax suspend\u0060 pauses an idle agent and \u0060ax resume\u0060 resumes the agent later with the agent\u0027s \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, \u0060ax ssh\u0060 shells into a running agent to see what the agent is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In AX, everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, everything is created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-7c82-82bd-bf855db0a43f",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "On \u0060v0.4.0\u0060, AX requires using \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.",
          "evidence": "On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX Studio can be used to set up AX on a computer and to start tasks from a local app instead of using the CLI below.",
          "evidence": "See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-7e8f-9aad-f65ff7073769",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-7c31-afa5-2583d5a57271",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume also waits for the workspace to initialize by cloning the workspace\u0027s git repos, so the first resume can take a while.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If the CLI gives up first, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax get tasks\u0060 tells you where the task is.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every Task runs an image pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The image every Task runs is named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060, or is inherited from the Task\u0027s Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-71bd-8fd3-68f21711a9f0",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Prebuilt agent images",
      "content": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images). Each image\u0027s README has a complete Gateway and Task manifest.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.",
          "evidence": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images)."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Each ready-to-run agent image\u0027s README has a complete Gateway and Task manifest.",
          "evidence": "Each image\u0027s README has a complete Gateway and Task manifest."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-7208-a94f-7281c45c64cb",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Local Installer guide is read to walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Concepts guide is read to learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Manifests guide is read to write your own YAML, with an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Runners guide is read to understand the contract between the control plane and the task container, and build your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sessions guide is read to associate multi-turn tasks with one \u0060sessionId\u0060, and bring your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Observability guide is read to collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Architecture guide is read to understand how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-7d06-878c-647a4247ff7f",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage",
      "content": "\u0060ax\u0060 talks to the control plane over gRPC. It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "\u0060ax\u0060 talks to the control plane over gRPC.",
          "evidence": "\u0060ax\u0060 talks to the control plane over gRPC."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "\u0060ax\u0060 is deliberately \u0060kubectl\u0060-shaped.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax\u0060 provides the verbs \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, and \u0060delete\u0060, plus a few agent-specific verbs.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-9739-766b-9e9e-331190c02f80",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax create can create anything from multi-document YAML, a file, a URL, or stdin.",
          "evidence": "# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax create -f examples/simple.yaml creates from the file examples/simple.yaml.",
          "evidence": "# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get tasks lists tasks.",
          "evidence": "ax get tasks                          # list"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get tasks -a my-atespace lists tasks in another atespace.",
          "evidence": "ax get tasks -a my-atespace           # list in another atespace"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get task task123 shows the full spec and live status as YAML.",
          "evidence": "ax get task task123                   # full spec \u002B live status as YAML"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe task task123 shows human-readable detail about the task.",
          "evidence": "ax describe task task123              # human-readable detail"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax suspend task task123 checkpoints actor state.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax suspend task task123 pauses the task.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax resume task task123 resumes a suspended task.",
          "evidence": "ax resume task task123                # resume a suspended task"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax promote task task123 --to prod copies, to the cluster of kube context prod, the task and what the task binds to.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax promote task task123 --to prod resumes the task in the cluster of kube context prod after copying the task.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete task task123 deletes the task identified as task123.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh task123 opens an interactive shell.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The task needs spec.debug: true to use ax ssh task123.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh task123 -- ls -la /workspace runs the one-off command ls -la /workspace.",
          "evidence": "ax ssh task123 -- ls -la /workspace   # one-off command"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh task123 -- python3 main.py runs the one-off command python3 main.py.",
          "evidence": "ax ssh task123 -- python3 main.py"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax logs task123 -f follows the output of a running task.",
          "evidence": "# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "ax logs task123 -f is experimental.",
          "evidence": "# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "ax-server must run with --enable-task-logs for ax logs task123 -f to follow task output.",
          "evidence": "# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Everyday commands, workspaces, gateways, and models follow the same pattern as tasks.",
          "evidence": "# Workspaces, gateways, and models follow the same pattern"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get workspaces lists workspaces.",
          "evidence": "ax get workspaces"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe workspace default-workspace shows human-readable detail about the workspace.",
          "evidence": "ax describe workspace default-workspace"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete workspace default-workspace deletes the workspace.",
          "evidence": "ax delete workspace default-workspace"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe gateway review-bot-gw shows human-readable detail about the gateway.",
          "evidence": "ax describe gateway review-bot-gw"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete gateway review-bot-gw deletes the gateway.",
          "evidence": "ax delete gateway review-bot-gw"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe model default-model shows human-readable detail about the model.",
          "evidence": "ax describe model default-model"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete model default-model deletes the model.",
          "evidence": "ax delete model default-model"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local start --server-image \u003Cimg\u003E creates or resumes a local Kind \u002B Substrate \u002B AX cluster.",
          "evidence": "ax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local status checks the local environment, Substrate, and AX health.",
          "evidence": "ax local status                       # check local environment, Substrate, and AX health"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local stop stops the local environment while keeping state.",
          "evidence": "ax local stop                         # stop local environment while keeping state"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local delete destroys the local environment and cleans up the owned context.",
          "evidence": "ax local delete                       # destroy local environment and clean up owned context"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax install installs AX on the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 33,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax uninstall removes AX on the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 34,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ctx lists kube contexts and active AX tunnel status.",
          "evidence": "ax ctx                                # list kube contexts and active AX tunnel status"
        },
        {
          "ordinal": 35,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ctx \u003Cname\u003E switches the active Kubernetes context in kubeconfig.",
          "evidence": "ax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig"
        },
        {
          "ordinal": 36,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax tunnel list lists background tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        },
        {
          "ordinal": 37,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Background tunnel state lives in ~/.ax/tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "ax get gateways lists gateways.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get gateways"
        },
        {
          "kind": "Behaviour",
          "statement": "ax get models lists models.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get models"
        },
        {
          "kind": "Behaviour",
          "statement": "ax tunnel stop stops the background tunnel.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax tunnel stop"
        },
        {
          "kind": "Behaviour",
          "statement": "ax version shows the AX version.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax version"
        }
      ]
    },
    {
      "entryId": "01a2d0eb-973a-709d-bab0-5a70fa5dad1a",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax\u0060 follows the active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When clusters are switched, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-973a-78c6-9461-68103dd4bf51",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The \u0060-a\u0060, \u0060--atespace\u0060 CLI global flag sets the Atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The default value of the \u0060-a\u0060, \u0060--atespace\u0060 CLI global flag is \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The \u0060-n\u0060, \u0060--namespace\u0060 CLI global flag specifies the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The default value of the \u0060-n\u0060, \u0060--namespace\u0060 CLI global flag is \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The \u0060--context\u0060 CLI global flag specifies the Kubernetes context to target.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The default value of the \u0060--context\u0060 CLI global flag is the active \u0060kubectx\u0060 / \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The \u0060--server\u0060 CLI global flag specifies the control plane address, bypassing auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The default value of the \u0060--server\u0060 CLI global flag is derived from kube context, or \u0060$AX_SERVER\u0060.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060--trace\u0060 CLI global flag traces the command and prints its trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When \u0060--trace\u0060 is used, the CLI\u0027s RPCs send a sampled W3C \u0060traceparent\u0060.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "With \u0060--trace\u0060, the CLI\u0027s spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Without \u0060--trace\u0060, the CLI sends no trace context.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Without \u0060--trace\u0060, ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The default value of the \u0060--trace\u0060 CLI global flag is off.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-973a-7193-bfda-747fb6ade77e",
      "sectionPath": "README.md \u003E README.md \u003E AX and Agent Substrate",
      "content": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on. It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them. It also handles their networking, egress policies and credential injection.\n\nAgent Substrate is a low-opinion system in terms of agentic abstractions.\nBesides task execution, AX and Agent Substrate are orthogonal to each other.\n\nAX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection. We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Agent Substrate is the compute runtime layer AX relies on.",
          "evidence": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate schedules actors onto workers.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate isolates actors.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate suspends, resumes and snapshots actors.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate also handles actors\u0027 networking.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate also handles actors\u0027 egress policies.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate also handles actors\u0027 credential injection.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Agent Substrate is a low-opinion system in terms of agentic abstractions.",
          "evidence": "Agent Substrate is a low-opinion system in terms of agentic abstractions."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Besides task execution, AX and Agent Substrate are orthogonal to each other.",
          "evidence": "Besides task execution, AX and Agent Substrate are orthogonal to each other."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.",
          "evidence": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX is being built at Google as a portable agentic platform.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2d0eb-973a-76b0-b3fa-248c7a678197",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "README.md states that the license is Apache License 2.0.",
          "evidence": "Apache License 2.0."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The LICENSE file contains the details of Apache License 2.0.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
