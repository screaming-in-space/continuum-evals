# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-gemma-4-26b-a4b-it-20261231-6-adapted` at 2026-12-31 07:43:13Z
- **Extractor** `gemma-4-26b-a4b-it`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

99 facts from 13 sections, 4 rejected.

---

## README.md > README.md

1. **[Status]** AX and several of its features are in heavy development.
   > AX and several of its features are in heavy development.
2. **[Status]** AX is actively refining its core concepts, protocols, and specifications.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
3. **[Intent]** AX will likely introduce major breaking changes prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
4. **[Purpose]** AX is for declaring an agentic task with workspaces and model specifications, sandboxing it, wiring up its workspace, and helping run it at scale.
   > **Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**
5. **[Definition]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
6. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
7. **[Intent]** AX is built to run millions of tasks per cluster.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
8. **[Design]** The AX CLI will feel similar to Kubernetes.
   > If you have used Kubernetes, `ax` will feel similar.

---

## README.md > README.md > Why?

1. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
2. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
3. **[Behaviour]** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Design]** AX handles agent workloads declaratively using three small primitives.
   > AX gives you three small primitives that handle all of that declaratively: 
5. **[Purpose]** In AX, the `Task` primitive is used to run untrusted agent code in an isolated sandbox with CPU and memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
6. **[Purpose]** In AX, the `Workspace` primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
7. **[Purpose]** In AX, the `Model` primitive configures which LLM the platform itself uses, using credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
8. **[Purpose]** In AX, the `Gateway` primitive decides which hosts an agent can reach and injects credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
9. **[Behaviour]** In AX, an idle agent can be paused and resumed later with its `/workspace` intact using `ax suspend` and `ax resume`.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
10. **[Behaviour]** In AX, you can shell into a running agent to see what it is doing using `ax ssh`.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
11. **[Design]** In AX, everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Behaviour]** AX is installed by running `curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh`.
   > curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh
2. **[Behaviour]** In AX, the PATH is updated by running `export PATH="$HOME/.ax/bin:$PATH"`.
   > export PATH="$HOME/.ax/bin:$PATH"
3. **[Rule]** On AX v0.4.0, `ax apply` must be used where the documentation specifies `ax create`.
   > On `v0.4.0`, use `ax apply` where the docs say `ax create`.
4. **[Purpose]** AX Studio is a tool used to set up AX on a computer and start tasks from a local app instead of using the CLI.
   > Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

_No facts._

---

## README.md > README.md > Quick start > Run your first task

1. **[Behaviour]** The first resume waits for the workspace to initialize by cloning its git repos, so it can take a while.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** If the CLI gives up during the first resume, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** In Ax, `ax get tasks` tells you where a task that is running in the background is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Design]** Every Task runs an image pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
5. **[Design]** A Task's image is named by `spec.profile.image`, or `spec.profile.ateTemplate.name`, or is inherited from its Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Behaviour]** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
2. **[Behaviour]** Each agent image's README has a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

1. **[Purpose]** The Quickstart guide is used to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Purpose]** The Local Installer guide is used to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
3. **[Purpose]** The AX Studio guide is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
4. **[Purpose]** The Concepts guide is used to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
5. **[Purpose]** The Manifests guide is used to write your own YAML, with an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
6. **[Purpose]** The Sandbox guide is used to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
7. **[Purpose]** The Runners guide is used to understand the contract between the control plane and the task container, and build your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Purpose]** The Sessions guide is used to associate multi-turn tasks with one `sessionId` and bring your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Purpose]** The Networking guide is used to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Purpose]** The Observability guide is used to collect ax-server's logs, metrics, traces, and events, and configure where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Purpose]** The Architecture guide is used to understand how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** The Development guide is used to build and run AX from source, run the end-to-end tour, and test changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** The Roadmap guide is used to see planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## README.md > README.md > CLI usage

1. **[Design]** The `ax` CLI talks to the control plane over gRPC.
   > `ax` talks to the control plane over gRPC.
2. **[Design]** The `ax` CLI is deliberately `kubectl`-shaped, using verbs such as `create`, `get`, `describe`, `delete`, and a few agent-specific verbs.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

1. **[Behaviour]** The 'ax create' command creates anything, such as multi-document YAML, a file, a URL, or stdin.
   > ax create -f examples/simple.yaml
2. **[Behaviour]** In the AX CLI, 'ax get tasks' lists tasks.
   > ax get tasks                          # list
3. **[Behaviour]** In the AX CLI, 'ax get tasks -a <atespace>' lists tasks in a specific atespace.
   > ax get tasks -a my-atespace           # list in another atespace
4. **[Behaviour]** The 'ax get task <id>' command returns the full specification and live status of a task as YAML.
   > ax get task task123                   # full spec + live status as YAML
5. **[Behaviour]** In the AX CLI, 'ax describe task <id>' provides human-readable details for a task.
   > ax describe task task123              # human-readable detail
6. **[Behaviour]** The 'ax suspend task <id>' command checkpoints the actor state and pauses a task.
   > ax suspend task task123               # checkpoint actor state and pause
7. **[Behaviour]** In the AX CLI, 'ax resume task <id>' resumes a suspended task.
   > ax resume task task123                # resume a suspended task
8. **[Behaviour]** The 'ax promote task <id> --to <context>' command copies the task and its bindings to the cluster of the specified kube context and resumes it there.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
9. **[Behaviour]** In the AX CLI, 'ax delete task <id>' deletes a task.
   > ax delete task task123
10. **[Rule]** To use 'ax ssh <id>' for an interactive shell, the task must have 'spec.debug' set to true.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
11. **[Behaviour]** In the AX CLI, 'ax ssh <id>' provides an interactive shell for a task, provided the task has spec.debug: true.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
12. **[Behaviour]** In the AX CLI, 'ax ssh <id> -- <command>' runs a one-off command in a task.
   > ax ssh task123 -- ls -la /workspace   # one-off command
13. **[Behaviour]** In the AX CLI, 'ax ssh <id> -- <command>' is used to run commands such as 'python3 main.py' in a task.
   > ax ssh task123 -- python3 main.py
14. **[Behaviour]** In the AX CLI, 'ax logs <id> -f' follows a running task's output, though this is experimental and requires ax-server to run with --enable-task-logs.
   > ax logs task123 -f
15. **[Rule]** To use 'ax logs <id> -f', the ax-server must be running with the --enable-task-logs flag.
   > ax logs task123 -f
16. **[Behaviour]** In the AX CLI, 'ax get workspaces' lists workspaces.
   > ax get workspaces
17. **[Behaviour]** In the AX CLI, 'ax describe workspace <name>' describes a workspace.
   > ax describe workspace default-workspace
18. **[Behaviour]** In the AX CLI, 'ax delete workspace <name>' deletes a workspace.
   > ax delete workspace default-workspace
19. **[Behaviour]** In the AX CLI, 'ax describe gateway <name>' describes a gateway.
   > ax describe gateway review-bot-gw
20. **[Behaviour]** In the AX CLI, 'ax delete gateway <name>' deletes a gateway.
   > ax delete gateway review-bot-gw
21. **[Behaviour]** In the AX CLI, 'ax describe model <name>' describes a model.
   > ax describe model default-model
22. **[Behaviour]** In the AX CLI, 'ax delete model <name>' deletes a model.
   > ax delete model default-model
23. **[Behaviour]** The 'ax local start --server-image <img>' command creates or resumes a local Kind, Substrate, and AX cluster.
   > ax local start --server-image <img>   # create/resume local Kind + Substrate + AX cluster
24. **[Behaviour]** In the AX CLI, 'ax local status' checks the health of the local environment, Substrate, and AX.
   > ax local status                       # check local environment, Substrate, and AX health
25. **[Behaviour]** The 'ax local stop' command stops the local environment while keeping its state.
   > ax local stop                         # stop local environment while keeping state
26. **[Behaviour]** The 'ax local delete' command destroys the local environment and cleans up owned context.
   > ax local delete                       # destroy local environment and clean up owned context
27. **[Behaviour]** In the AX CLI, 'ax install' installs AX on the active Kubernetes cluster, and 'ax uninstall' removes it.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
28. **[Behaviour]** The 'ax ctx' command lists kube contexts and the active AX tunnel status.
   > ax ctx                                # list kube contexts and active AX tunnel status
29. **[Behaviour]** In the AX CLI, 'ax ctx <name>' switches the active Kubernetes context in kubeconfig.
   > ax ctx <name>                         # switch active Kubernetes context in kubeconfig
30. **[Behaviour]** In the AX CLI, 'ax tunnel list' lists background tunnels, whose state lives in ~/.ax/tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)
31. **[Design]** The state for background tunnels lives in ~/.ax/tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)

**Rejected**
- _[Behaviour]_ In the AX CLI, 'ax get gateways' lists gateways. — evidence is shorter than 16 characters
  - evidence: "ax get gateways"
- _[Behaviour]_ In the AX CLI, 'ax get models' lists models. — evidence is shorter than 16 characters
  - evidence: "ax get models"
- _[Behaviour]_ In the AX CLI, 'ax tunnel stop' stops a background tunnel. — evidence is shorter than 16 characters
  - evidence: "ax tunnel stop"
- _[Behaviour]_ In the AX CLI, 'ax version' shows the version. — evidence is shorter than 16 characters
  - evidence: "ax version"

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** `ax` follows the active Kubernetes context.
   > `ax` follows your active Kubernetes context.
2. **[Behaviour]** When you switch clusters, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.

---

## README.md > README.md > CLI usage > Global flags

1. **[Definition]** In the CLI, the `-a` or `--atespace` flag sets the Atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Status]** The default value for the `-a` or `--atespace` flag in the CLI is `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
3. **[Definition]** In the CLI, the `-n` or `--namespace` flag specifies the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Status]** The default value for the `-n` or `--namespace` flag in the CLI is `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
5. **[Definition]** In the CLI, the `--context` flag specifies the Kubernetes context to target.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Status]** The default value for the `--context` flag in the CLI is the active `kubectx` or `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
7. **[Definition]** In the CLI, the `--server` flag specifies the control plane address, bypassing auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Design]** The default control plane address for the CLI is derived from the kube context or the `$AX_SERVER` environment variable.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
9. **[Definition]** In the CLI, the `--trace` flag traces the command and prints its trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** When the `--trace` flag is used in the CLI, its RPCs send a sampled W3C `traceparent`.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** In the CLI, spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Behaviour]** Without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
13. **[Status]** The default state of the `--trace` flag in the CLI is off.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

## README.md > README.md > AX and Agent Substrate

1. **[Definition]** Agent Substrate is the compute runtime layer AX relies on.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate handles actor networking, egress policies and credential injection.
   > It also handles their networking, egress policies and credential injection.
4. **[Design]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
5. **[Design]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
6. **[Intent]** AX is meant to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
7. **[Purpose]** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

## README.md > README.md > License

1. **[Definition]** This project uses the Apache License 2.0.
   > Apache License 2.0. See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-gemma-4-26b-a4b-it-20261231-6-adapted",
  "startedAt": "2026-12-31T07:43:13.6386878Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/ax/README.md",
  "extractor": {
    "modelKey": "gemma-4-26b-a4b-it",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cb0d-90e8-7f13-8dc8-efb81ea734b8",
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
          "statement": "AX is actively refining its core concepts, protocols, and specifications.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX will likely introduce major breaking changes prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is for declaring an agentic task with workspaces and model specifications, sandboxing it, wiring up its workspace, and helping run it at scale.",
          "evidence": "**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The AX CLI will feel similar to Kubernetes.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7419-8f39-151974518aa4",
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
          "statement": "Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX handles agent workloads declaratively using three small primitives.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively: "
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, the \u0060Task\u0060 primitive is used to run untrusted agent code in an isolated sandbox with CPU and memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, the \u0060Workspace\u0060 primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, the \u0060Model\u0060 primitive configures which LLM the platform itself uses, using credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In AX, the \u0060Gateway\u0060 primitive decides which hosts an agent can reach and injects credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, an idle agent can be paused and resumed later with its \u0060/workspace\u0060 intact using \u0060ax suspend\u0060 and \u0060ax resume\u0060.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, you can shell into a running agent to see what it is doing using \u0060ax ssh\u0060.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In AX, everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7027-ac4f-33bed051f221",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX is installed by running \u0060curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\u0060.",
          "evidence": "curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, the PATH is updated by running \u0060export PATH=\u0022$HOME/.ax/bin:$PATH\u0022\u0060.",
          "evidence": "export PATH=\u0022$HOME/.ax/bin:$PATH\u0022"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "On AX v0.4.0, \u0060ax apply\u0060 must be used where the documentation specifies \u0060ax create\u0060.",
          "evidence": "On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX Studio is a tool used to set up AX on a computer and start tasks from a local app instead of using the CLI.",
          "evidence": "Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7d57-a223-a9bc9f89a7d2",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7328-90b7-8701acc04ee8",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume waits for the workspace to initialize by cloning its git repos, so it can take a while.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If the CLI gives up during the first resume, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Ax, \u0060ax get tasks\u0060 tells you where a task that is running in the background is.",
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
          "statement": "A Task\u0027s image is named by \u0060spec.profile.image\u0060, or \u0060spec.profile.ateTemplate.name\u0060, or is inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7d2c-911e-abd7bba483d5",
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
          "statement": "Each agent image\u0027s README has a complete Gateway and Task manifest.",
          "evidence": "Each image\u0027s README has a complete Gateway and Task manifest."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7ba2-96ce-67afe6aecaff",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Quickstart guide is used to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Local Installer guide is used to walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The AX Studio guide is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Concepts guide is used to learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Manifests guide is used to write your own YAML, with an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sandbox guide is used to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Runners guide is used to understand the contract between the control plane and the task container, and build your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sessions guide is used to associate multi-turn tasks with one \u0060sessionId\u0060 and bring your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Networking guide is used to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Observability guide is used to collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Architecture guide is used to understand how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Development guide is used to build and run AX from source, run the end-to-end tour, and test changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Roadmap guide is used to see planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7ef4-af55-6df18a598c70",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage",
      "content": "\u0060ax\u0060 talks to the control plane over gRPC. It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060ax\u0060 CLI talks to the control plane over gRPC.",
          "evidence": "\u0060ax\u0060 talks to the control plane over gRPC."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060ax\u0060 CLI is deliberately \u0060kubectl\u0060-shaped, using verbs such as \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, and a few agent-specific verbs.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e8-7bb8-b5c7-aaf3d77affe6",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax create\u0027 command creates anything, such as multi-document YAML, a file, a URL, or stdin.",
          "evidence": "ax create -f examples/simple.yaml"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax get tasks\u0027 lists tasks.",
          "evidence": "ax get tasks                          # list"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax get tasks -a \u003Catespace\u003E\u0027 lists tasks in a specific atespace.",
          "evidence": "ax get tasks -a my-atespace           # list in another atespace"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax get task \u003Cid\u003E\u0027 command returns the full specification and live status of a task as YAML.",
          "evidence": "ax get task task123                   # full spec \u002B live status as YAML"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax describe task \u003Cid\u003E\u0027 provides human-readable details for a task.",
          "evidence": "ax describe task task123              # human-readable detail"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax suspend task \u003Cid\u003E\u0027 command checkpoints the actor state and pauses a task.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax resume task \u003Cid\u003E\u0027 resumes a suspended task.",
          "evidence": "ax resume task task123                # resume a suspended task"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax promote task \u003Cid\u003E --to \u003Ccontext\u003E\u0027 command copies the task and its bindings to the cluster of the specified kube context and resumes it there.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax delete task \u003Cid\u003E\u0027 deletes a task.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "To use \u0027ax ssh \u003Cid\u003E\u0027 for an interactive shell, the task must have \u0027spec.debug\u0027 set to true.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax ssh \u003Cid\u003E\u0027 provides an interactive shell for a task, provided the task has spec.debug: true.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax ssh \u003Cid\u003E -- \u003Ccommand\u003E\u0027 runs a one-off command in a task.",
          "evidence": "ax ssh task123 -- ls -la /workspace   # one-off command"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax ssh \u003Cid\u003E -- \u003Ccommand\u003E\u0027 is used to run commands such as \u0027python3 main.py\u0027 in a task.",
          "evidence": "ax ssh task123 -- python3 main.py"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax logs \u003Cid\u003E -f\u0027 follows a running task\u0027s output, though this is experimental and requires ax-server to run with --enable-task-logs.",
          "evidence": "ax logs task123 -f"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "To use \u0027ax logs \u003Cid\u003E -f\u0027, the ax-server must be running with the --enable-task-logs flag.",
          "evidence": "ax logs task123 -f"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax get workspaces\u0027 lists workspaces.",
          "evidence": "ax get workspaces"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax describe workspace \u003Cname\u003E\u0027 describes a workspace.",
          "evidence": "ax describe workspace default-workspace"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax delete workspace \u003Cname\u003E\u0027 deletes a workspace.",
          "evidence": "ax delete workspace default-workspace"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax describe gateway \u003Cname\u003E\u0027 describes a gateway.",
          "evidence": "ax describe gateway review-bot-gw"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax delete gateway \u003Cname\u003E\u0027 deletes a gateway.",
          "evidence": "ax delete gateway review-bot-gw"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax describe model \u003Cname\u003E\u0027 describes a model.",
          "evidence": "ax describe model default-model"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax delete model \u003Cname\u003E\u0027 deletes a model.",
          "evidence": "ax delete model default-model"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax local start --server-image \u003Cimg\u003E\u0027 command creates or resumes a local Kind, Substrate, and AX cluster.",
          "evidence": "ax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax local status\u0027 checks the health of the local environment, Substrate, and AX.",
          "evidence": "ax local status                       # check local environment, Substrate, and AX health"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax local stop\u0027 command stops the local environment while keeping its state.",
          "evidence": "ax local stop                         # stop local environment while keeping state"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax local delete\u0027 command destroys the local environment and cleans up owned context.",
          "evidence": "ax local delete                       # destroy local environment and clean up owned context"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax install\u0027 installs AX on the active Kubernetes cluster, and \u0027ax uninstall\u0027 removes it.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0027ax ctx\u0027 command lists kube contexts and the active AX tunnel status.",
          "evidence": "ax ctx                                # list kube contexts and active AX tunnel status"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax ctx \u003Cname\u003E\u0027 switches the active Kubernetes context in kubeconfig.",
          "evidence": "ax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax tunnel list\u0027 lists background tunnels, whose state lives in ~/.ax/tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The state for background tunnels lives in ~/.ax/tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax get gateways\u0027 lists gateways.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get gateways"
        },
        {
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax get models\u0027 lists models.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get models"
        },
        {
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax tunnel stop\u0027 stops a background tunnel.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax tunnel stop"
        },
        {
          "kind": "Behaviour",
          "statement": "In the AX CLI, \u0027ax version\u0027 shows the version.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax version"
        }
      ]
    },
    {
      "entryId": "01a2cb0d-90e9-712f-8d9f-45800561b7d0",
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
          "statement": "When you switch clusters, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e9-7929-8821-b1ed1838b92b",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI, the \u0060-a\u0060 or \u0060--atespace\u0060 flag sets the Atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The default value for the \u0060-a\u0060 or \u0060--atespace\u0060 flag in the CLI is \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI, the \u0060-n\u0060 or \u0060--namespace\u0060 flag specifies the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The default value for the \u0060-n\u0060 or \u0060--namespace\u0060 flag in the CLI is \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI, the \u0060--context\u0060 flag specifies the Kubernetes context to target.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The default value for the \u0060--context\u0060 flag in the CLI is the active \u0060kubectx\u0060 or \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI, the \u0060--server\u0060 flag specifies the control plane address, bypassing auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default control plane address for the CLI is derived from the kube context or the \u0060$AX_SERVER\u0060 environment variable.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI, the \u0060--trace\u0060 flag traces the command and prints its trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the \u0060--trace\u0060 flag is used in the CLI, its RPCs send a sampled W3C \u0060traceparent\u0060.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Without the \u0060--trace\u0060 flag, the CLI sends no trace context and ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The default state of the \u0060--trace\u0060 flag in the CLI is off.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e9-7d9e-b545-e9d55eb0684a",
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
          "statement": "Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate handles actor networking, egress policies and credential injection.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Agent Substrate is a low-opinion system in terms of agentic abstractions.",
          "evidence": "Agent Substrate is a low-opinion system in terms of agentic abstractions."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Besides task execution, AX and Agent Substrate are orthogonal to each other.",
          "evidence": "Besides task execution, AX and Agent Substrate are orthogonal to each other."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is meant to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.",
          "evidence": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0d-90e9-7f91-bef8-10386296aa48",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "This project uses the Apache License 2.0.",
          "evidence": "Apache License 2.0. See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
