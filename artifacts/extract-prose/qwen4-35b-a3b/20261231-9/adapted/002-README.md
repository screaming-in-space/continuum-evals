# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-qwen4-35b-a3b-20261231-9-adapted` at 2027-01-01 06:27:13Z
- **Extractor** `qwen4-35b-a3b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

118 facts from 13 sections, 5 rejected.

---

## README.md > README.md

1. **[Status]** AX and several of its features are in heavy development.
   > AX and several of its features are in heavy development.
2. **[Status]** AX's core concepts, protocols, and specifications are being actively refined, and major breaking changes are likely prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
3. **[Status]** AX will likely introduce major breaking changes prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
4. **[Purpose]** AX lets you declare an agentic task with workspaces and model specifications.
   > **Declare an agentic task with workspaces and model specifications.
5. **[Behaviour]** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.
   > AX sandboxes it, wires up its workspace, and helps running it at scale.
6. **[Definition]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
7. **[Purpose]** AX is built to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
8. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
9. **[Purpose]** AX is built to run millions of tasks per cluster.
   > It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
10. **[Definition]** The `ax` tool will feel similar to Kubernetes for those who have used Kubernetes.
   > If you have used Kubernetes, `ax` will feel similar.
11. **[Behaviour]** The command `ax create -f task.yaml` creates a task from a YAML file in AX.
   > ax create -f task.yaml
12. **[Behaviour]** The command `ax resume task test` resumes a task named 'test' in AX.
   > ax resume task test
13. **[Behaviour]** The command `ax describe task test` describes a task named 'test' in AX.
   > ax describe task test
14. **[Behaviour]** The command `ax ssh test -- ls -al /workspace` lets you SSH into a task named 'test' and run a command in its workspace in AX.
   > ax ssh test -- ls -al /workspace

---

## README.md > README.md > Why?

1. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
2. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
3. **[Definition]** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Purpose]** AX gives you small primitives that handle the characteristics of agents declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
5. **[Behaviour]** AX provides the `Task` primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
6. **[Behaviour]** AX provides the `Workspace` primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
7. **[Behaviour]** AX provides the `Model` primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
8. **[Behaviour]** AX provides the `Gateway` primitive to decide which hosts an agent can reach and to inject credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
9. **[Behaviour]** AX provides `ax suspend` and `ax resume` commands to pause an idle agent and resume it later with its `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
10. **[Behaviour]** AX provides the `ax ssh` command to shell into a running agent to see what it is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
11. **[Design]** Everything in AX is expressed as `ax.io/v1alpha1` manifests.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
12. **[Design]** Everything in AX is created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Decision]** In AX v0.4.0, the command `ax apply` is used where the docs say `ax create`.
   > On `v0.4.0`, use `ax apply` where the docs say `ax create`.
2. **[Definition]** AX Studio is a local app that lets users set up AX on their computer and start tasks without using the CLI.
   > Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

1. **[Behaviour]** In AX, to start AX on an existing cluster with Agent Substrate, you run `ax install` followed by `kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml`.
   > ax install; kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml

**Rejected**
- _[Behaviour]_ In AX, you start AX locally by running the command `ax local start`. — evidence is shorter than 16 characters
  - evidence: "ax local start"

---

## README.md > README.md > Quick start > Run your first task

1. **[Behaviour]** New tasks start in the Suspended state.
   > ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it
2. **[Behaviour]** The ax resume command schedules the actor and starts it.
   > ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it
3. **[Behaviour]** The ax ssh command lets you access the sandbox inside a task to run commands.
   > ax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox
4. **[Behaviour]** The ax suspend command checkpoints and pauses a task.
   > ax suspend task simple-task              # checkpoint and pause
5. **[Behaviour]** When a suspended task is resumed, ax resume restarts the command on the saved /workspace.
   > ax resume task simple-task               # restart the command on the saved /workspace
6. **[Behaviour]** The first resume of a task waits for the workspace to initialize, including cloning its git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
7. **[Behaviour]** If the CLI gives up waiting during the first resume, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
8. **[Behaviour]** The ax get tasks command tells you where a task that is still coming up in the background is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
9. **[Design]** Every Task runs an image pinned by digest, named by spec.profile.image or spec.profile.ateTemplate.name or inherited from its Workspace's spec.profile.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
10. **[Design]** The image for every Task is pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Design]** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
2. **[Behaviour]** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

1. **[Behaviour]** The Quickstart guide covers how to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Behaviour]** The Local Installer guide covers walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
3. **[Behaviour]** AX Studio covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
4. **[Behaviour]** The Concepts guide covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
5. **[Behaviour]** The Manifests guide covers writing your own YAML, with an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
6. **[Behaviour]** The Sandbox guide covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
7. **[Behaviour]** The Runners guide covers the contract between the control plane and the task container, and how to build your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Behaviour]** The Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Behaviour]** The Networking guide covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Behaviour]** The Observability guide covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Behaviour]** The Architecture document covers how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Behaviour]** The Development guide covers building and running AX from source, running the end-to-end tour, and testing changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Behaviour]** The Roadmap document covers planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## README.md > README.md > CLI usage

1. **[Design]** `ax` talks to the control plane over gRPC.
   > `ax` talks to the control plane over gRPC.
2. **[Design]** The `ax` CLI is deliberately `kubectl`-shaped, with verbs such as `create`, `get`, `describe`, and `delete`, plus a few agent-specific verbs.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

1. **[Behaviour]** The `ax create` command accepts multi-document YAML, a file, a URL, or stdin as input.
   > # Create anything (multi-document YAML, file, URL, or stdin)
2. **[Behaviour]** You create a resource from a file by running `ax create -f <path>`, for example `ax create -f examples/simple.yaml`.
   > ax create -f examples/simple.yaml
3. **[Behaviour]** You list tasks by running `ax get tasks`.
   > ax get tasks                          # list
4. **[Behaviour]** You list tasks in a specific atespace by running `ax get tasks -a <atespace>`.
   > ax get tasks -a my-atespace           # list in another atespace
5. **[Behaviour]** `ax get task <name>` returns the full spec and live status of a task as YAML.
   > ax get task task123                   # full spec + live status as YAML
6. **[Behaviour]** `ax describe task <name>` returns human-readable detail about a task.
   > ax describe task task123              # human-readable detail
7. **[Behaviour]** `ax suspend task <name>` checkpoints the actor state and pauses the task.
   > ax suspend task task123               # checkpoint actor state and pause
8. **[Behaviour]** You resume a suspended task by running `ax resume task <name>`.
   > ax resume task task123                # resume a suspended task
9. **[Behaviour]** `ax promote task <name> --to <context>` copies the task and everything it binds to the cluster of the specified kube context, and resumes it there.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
10. **[Behaviour]** You delete a task by running `ax delete task <name>`.
   > ax delete task task123
11. **[Behaviour]** You open an interactive shell into a running task's sandbox by running `ax ssh <name>`.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
12. **[Rule]** For `ax ssh` to work on a task, the task must have `spec.debug: true`.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
13. **[Behaviour]** You run a one-off command in a task's sandbox by running `ax ssh <name> -- <command>`, for example `ax ssh task123 -- ls -la /workspace`.
   > ax ssh task123 -- ls -la /workspace   # one-off command
14. **[Behaviour]** You run a Python script in a task's sandbox by running `ax ssh <name> -- python3 main.py`.
   > ax ssh task123 -- python3 main.py
15. **[Rule]** For the `ax logs` command to work, ax-server must run with the `--enable-task-logs` flag.
   > # Follow a running task's output (experimental: ax-server must run with --enable-task-logs)
16. **[Status]** The `ax logs` command is experimental.
   > # Follow a running task's output (experimental: ax-server must run with --enable-task-logs)
17. **[Behaviour]** You follow a running task's output by running `ax logs <name> -f`.
   > ax logs task123 -f
18. **[Behaviour]** Workspaces, gateways, and models follow the same CLI command pattern as tasks.
   > # Workspaces, gateways, and models follow the same pattern
19. **[Behaviour]** You list workspaces by running `ax get workspaces`.
   > ax get workspaces
20. **[Behaviour]** `ax get workspaces` displays columns for NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
   > # NAME                ATESPACE   GIT-REPOS   MCP-SERVERS
21. **[Behaviour]** You describe a workspace by running `ax describe workspace <name>`.
   > ax describe workspace default-workspace
22. **[Behaviour]** You delete a workspace by running `ax delete workspace <name>`.
   > ax delete workspace default-workspace
23. **[Behaviour]** `ax get gateways` displays columns for NAME, ATESPACE, and EGRESS-RULES.
   > # NAME            ATESPACE   EGRESS-RULES
24. **[Behaviour]** You describe a gateway by running `ax describe gateway <name>`.
   > ax describe gateway review-bot-gw
25. **[Behaviour]** You delete a gateway by running `ax delete gateway <name>`.
   > ax delete gateway review-bot-gw
26. **[Behaviour]** `ax get models` displays columns for NAME, ATESPACE, PROVIDER, and MODEL.
   > # NAME            ATESPACE   PROVIDER   MODEL
27. **[Behaviour]** You describe a model by running `ax describe model <name>`.
   > ax describe model default-model
28. **[Behaviour]** You delete a model by running `ax delete model <name>`.
   > ax delete model default-model
29. **[Behaviour]** `ax local start --server-image <img>` creates or resumes a local Kind + Substrate + AX cluster.
   > ax local start --server-image <img>   # create/resume local Kind + Substrate + AX cluster
30. **[Behaviour]** `ax local status` checks the local environment, Substrate, and AX health.
   > ax local status                       # check local environment, Substrate, and AX health
31. **[Behaviour]** `ax local stop` stops the local environment while keeping state.
   > ax local stop                         # stop local environment while keeping state
32. **[Behaviour]** `ax local delete` destroys the local environment and cleans up the owned context.
   > ax local delete                       # destroy local environment and clean up owned context
33. **[Behaviour]** `ax install` installs AX on the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
34. **[Behaviour]** `ax uninstall` removes AX from the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
35. **[Behaviour]** `ax ctx` lists kube contexts and the active AX tunnel status.
   > ax ctx                                # list kube contexts and active AX tunnel status
36. **[Behaviour]** `ax ctx <name>` switches the active Kubernetes context in kubeconfig.
   > ax ctx <name>                         # switch active Kubernetes context in kubeconfig
37. **[Behaviour]** `ax tunnel list` lists background tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)
38. **[Design]** The state of background tunnels lives in `~/.ax/tunnels`.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)

**Rejected**
- _[Behaviour]_ You list gateways by running `ax get gateways`. — evidence is shorter than 16 characters
  - evidence: "ax get gateways"
- _[Behaviour]_ You list models by running `ax get models`. — evidence is shorter than 16 characters
  - evidence: "ax get models"
- _[Behaviour]_ You stop a background tunnel by running `ax tunnel stop`. — evidence is shorter than 16 characters
  - evidence: "ax tunnel stop"
- _[Behaviour]_ You check the CLI version by running `ax version`. — evidence is shorter than 16 characters
  - evidence: "ax version"

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** Ax follows the active Kubernetes context to determine which cluster to connect to.
   > `ax` follows your active Kubernetes context.
2. **[Behaviour]** When you switch clusters, ax resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.
3. **[Behaviour]** You can target a specific context with ax without switching your active Kubernetes context.
   > Or target a context without switching

---

## README.md > README.md > CLI usage > Global flags

1. **[Behaviour]** The `-a` / `--atespace` flag sets the atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Design]** The default value of the `--atespace` flag is `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
3. **[Behaviour]** The `-n` / `--namespace` flag specifies the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Design]** The default value of the `--namespace` flag is `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
5. **[Behaviour]** The `--context` flag specifies the Kubernetes context to target.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Design]** The default value of the `--context` flag is the active `kubectx` / `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
7. **[Behaviour]** The `--server` flag sets the control plane address, bypassing auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Design]** The default value of the `--server` flag is derived from the kube context, or from `$AX_SERVER`.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
9. **[Behaviour]** The `--trace` flag traces the command and prints its trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** When the `--trace` flag is used, the command's RPCs send a sampled W3C `traceparent`.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** When the `--trace` flag is used, CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Behaviour]** Without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
13. **[Design]** The default state of the `--trace` flag is off.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

## README.md > README.md > AX and Agent Substrate

1. **[Design]** Agent Substrate is the compute runtime layer that AX relies on.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes, and snapshots them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate handles actors' networking, egress policies, and credential injection.
   > It also handles their networking, egress policies and credential injection.
4. **[Design]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
5. **[Design]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
6. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
7. **[Design]** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

## README.md > README.md > License

1. **[Definition]** The project is licensed under the Apache License 2.0.
   > Apache License 2.0. See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-qwen4-35b-a3b-20261231-9-adapted",
  "startedAt": "2027-01-01T06:27:13.9652449Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/ax/README.md",
  "extractor": {
    "modelKey": "qwen4-35b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cfee-59af-7ad9-8ceb-3570443574b7",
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
          "statement": "AX\u0027s core concepts, protocols, and specifications are being actively refined, and major breaking changes are likely prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX will likely introduce major breaking changes prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX lets you declare an agentic task with workspaces and model specifications.",
          "evidence": "**Declare an agentic task with workspaces and model specifications."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.",
          "evidence": "AX sandboxes it, wires up its workspace, and helps running it at scale."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is built to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The \u0060ax\u0060 tool will feel similar to Kubernetes for those who have used Kubernetes.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0060ax create -f task.yaml\u0060 creates a task from a YAML file in AX.",
          "evidence": "ax create -f task.yaml"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0060ax resume task test\u0060 resumes a task named \u0027test\u0027 in AX.",
          "evidence": "ax resume task test"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0060ax describe task test\u0060 describes a task named \u0027test\u0027 in AX.",
          "evidence": "ax describe task test"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0060ax ssh test -- ls -al /workspace\u0060 lets you SSH into a task named \u0027test\u0027 and run a command in its workspace in AX.",
          "evidence": "ax ssh test -- ls -al /workspace"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7642-9089-41a84f786c15",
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
          "kind": "Definition",
          "statement": "Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX gives you small primitives that handle the characteristics of agents declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides the \u0060Task\u0060 primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides the \u0060Workspace\u0060 primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides the \u0060Model\u0060 primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides the \u0060Gateway\u0060 primitive to decide which hosts an agent can reach and to inject credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides \u0060ax suspend\u0060 and \u0060ax resume\u0060 commands to pause an idle agent and resume it later with its \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides the \u0060ax ssh\u0060 command to shell into a running agent to see what it is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Everything in AX is expressed as \u0060ax.io/v1alpha1\u0060 manifests.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Everything in AX is created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7e6f-97ad-885e9b4fb8c1",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "In AX v0.4.0, the command \u0060ax apply\u0060 is used where the docs say \u0060ax create\u0060.",
          "evidence": "On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX Studio is a local app that lets users set up AX on their computer and start tasks without using the CLI.",
          "evidence": "Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7c50-82b9-ff5088d61b2f",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, to start AX on an existing cluster with Agent Substrate, you run \u0060ax install\u0060 followed by \u0060kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\u0060.",
          "evidence": "ax install; kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "In AX, you start AX locally by running the command \u0060ax local start\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax local start"
        }
      ]
    },
    {
      "entryId": "01a2cfee-59af-7b72-a276-5ed0838d575d",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "New tasks start in the Suspended state.",
          "evidence": "ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The ax resume command schedules the actor and starts it.",
          "evidence": "ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The ax ssh command lets you access the sandbox inside a task to run commands.",
          "evidence": "ax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The ax suspend command checkpoints and pauses a task.",
          "evidence": "ax suspend task simple-task              # checkpoint and pause"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When a suspended task is resumed, ax resume restarts the command on the saved /workspace.",
          "evidence": "ax resume task simple-task               # restart the command on the saved /workspace"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume of a task waits for the workspace to initialize, including cloning its git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If the CLI gives up waiting during the first resume, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The ax get tasks command tells you where a task that is still coming up in the background is.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every Task runs an image pinned by digest, named by spec.profile.image or spec.profile.ateTemplate.name or inherited from its Workspace\u0027s spec.profile.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The image for every Task is pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7677-a392-6009183ab466",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Prebuilt agent images",
      "content": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images). Each image\u0027s README has a complete Gateway and Task manifest.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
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
      "entryId": "01a2cfee-59af-706f-8b37-2efe62e15b59",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Quickstart guide covers how to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Local Installer guide covers walking through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX Studio covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Concepts guide covers what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Manifests guide covers writing your own YAML, with an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Sandbox guide covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Runners guide covers the contract between the control plane and the task container, and how to build your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Sessions guide covers associating multi-turn tasks with one \u0060sessionId\u0060 and bringing your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Networking guide covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Observability guide covers collecting ax-server\u0027s logs, metrics, traces, and events, and configuring where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Architecture document covers how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Development guide covers building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The Roadmap document covers planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7659-9ae8-0168206ccd11",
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
          "statement": "The \u0060ax\u0060 CLI is deliberately \u0060kubectl\u0060-shaped, with verbs such as \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, and \u0060delete\u0060, plus a few agent-specific verbs.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-781d-9338-64180583ce77",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060ax create\u0060 command accepts multi-document YAML, a file, a URL, or stdin as input.",
          "evidence": "# Create anything (multi-document YAML, file, URL, or stdin)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You create a resource from a file by running \u0060ax create -f \u003Cpath\u003E\u0060, for example \u0060ax create -f examples/simple.yaml\u0060.",
          "evidence": "ax create -f examples/simple.yaml"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You list tasks by running \u0060ax get tasks\u0060.",
          "evidence": "ax get tasks                          # list"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You list tasks in a specific atespace by running \u0060ax get tasks -a \u003Catespace\u003E\u0060.",
          "evidence": "ax get tasks -a my-atespace           # list in another atespace"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax get task \u003Cname\u003E\u0060 returns the full spec and live status of a task as YAML.",
          "evidence": "ax get task task123                   # full spec \u002B live status as YAML"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax describe task \u003Cname\u003E\u0060 returns human-readable detail about a task.",
          "evidence": "ax describe task task123              # human-readable detail"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax suspend task \u003Cname\u003E\u0060 checkpoints the actor state and pauses the task.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You resume a suspended task by running \u0060ax resume task \u003Cname\u003E\u0060.",
          "evidence": "ax resume task task123                # resume a suspended task"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax promote task \u003Cname\u003E --to \u003Ccontext\u003E\u0060 copies the task and everything it binds to the cluster of the specified kube context, and resumes it there.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You delete a task by running \u0060ax delete task \u003Cname\u003E\u0060.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You open an interactive shell into a running task\u0027s sandbox by running \u0060ax ssh \u003Cname\u003E\u0060.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "For \u0060ax ssh\u0060 to work on a task, the task must have \u0060spec.debug: true\u0060.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You run a one-off command in a task\u0027s sandbox by running \u0060ax ssh \u003Cname\u003E -- \u003Ccommand\u003E\u0060, for example \u0060ax ssh task123 -- ls -la /workspace\u0060.",
          "evidence": "ax ssh task123 -- ls -la /workspace   # one-off command"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You run a Python script in a task\u0027s sandbox by running \u0060ax ssh \u003Cname\u003E -- python3 main.py\u0060.",
          "evidence": "ax ssh task123 -- python3 main.py"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "For the \u0060ax logs\u0060 command to work, ax-server must run with the \u0060--enable-task-logs\u0060 flag.",
          "evidence": "# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060ax logs\u0060 command is experimental.",
          "evidence": "# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You follow a running task\u0027s output by running \u0060ax logs \u003Cname\u003E -f\u0060.",
          "evidence": "ax logs task123 -f"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Workspaces, gateways, and models follow the same CLI command pattern as tasks.",
          "evidence": "# Workspaces, gateways, and models follow the same pattern"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You list workspaces by running \u0060ax get workspaces\u0060.",
          "evidence": "ax get workspaces"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax get workspaces\u0060 displays columns for NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.",
          "evidence": "# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You describe a workspace by running \u0060ax describe workspace \u003Cname\u003E\u0060.",
          "evidence": "ax describe workspace default-workspace"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You delete a workspace by running \u0060ax delete workspace \u003Cname\u003E\u0060.",
          "evidence": "ax delete workspace default-workspace"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax get gateways\u0060 displays columns for NAME, ATESPACE, and EGRESS-RULES.",
          "evidence": "# NAME            ATESPACE   EGRESS-RULES"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You describe a gateway by running \u0060ax describe gateway \u003Cname\u003E\u0060.",
          "evidence": "ax describe gateway review-bot-gw"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You delete a gateway by running \u0060ax delete gateway \u003Cname\u003E\u0060.",
          "evidence": "ax delete gateway review-bot-gw"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax get models\u0060 displays columns for NAME, ATESPACE, PROVIDER, and MODEL.",
          "evidence": "# NAME            ATESPACE   PROVIDER   MODEL"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You describe a model by running \u0060ax describe model \u003Cname\u003E\u0060.",
          "evidence": "ax describe model default-model"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You delete a model by running \u0060ax delete model \u003Cname\u003E\u0060.",
          "evidence": "ax delete model default-model"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax local start --server-image \u003Cimg\u003E\u0060 creates or resumes a local Kind \u002B Substrate \u002B AX cluster.",
          "evidence": "ax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax local status\u0060 checks the local environment, Substrate, and AX health.",
          "evidence": "ax local status                       # check local environment, Substrate, and AX health"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax local stop\u0060 stops the local environment while keeping state.",
          "evidence": "ax local stop                         # stop local environment while keeping state"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax local delete\u0060 destroys the local environment and cleans up the owned context.",
          "evidence": "ax local delete                       # destroy local environment and clean up owned context"
        },
        {
          "ordinal": 33,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax install\u0060 installs AX on the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 34,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax uninstall\u0060 removes AX from the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 35,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax ctx\u0060 lists kube contexts and the active AX tunnel status.",
          "evidence": "ax ctx                                # list kube contexts and active AX tunnel status"
        },
        {
          "ordinal": 36,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax ctx \u003Cname\u003E\u0060 switches the active Kubernetes context in kubeconfig.",
          "evidence": "ax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig"
        },
        {
          "ordinal": 37,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax tunnel list\u0060 lists background tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        },
        {
          "ordinal": 38,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The state of background tunnels lives in \u0060~/.ax/tunnels\u0060.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "You list gateways by running \u0060ax get gateways\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get gateways"
        },
        {
          "kind": "Behaviour",
          "statement": "You list models by running \u0060ax get models\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get models"
        },
        {
          "kind": "Behaviour",
          "statement": "You stop a background tunnel by running \u0060ax tunnel stop\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax tunnel stop"
        },
        {
          "kind": "Behaviour",
          "statement": "You check the CLI version by running \u0060ax version\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax version"
        }
      ]
    },
    {
      "entryId": "01a2cfee-59af-7cbf-833e-a49afe3e2d3f",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Ax follows the active Kubernetes context to determine which cluster to connect to.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When you switch clusters, ax resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "You can target a specific context with ax without switching your active Kubernetes context.",
          "evidence": "Or target a context without switching"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7f89-b222-9c0b32a0286c",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060-a\u0060 / \u0060--atespace\u0060 flag sets the atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the \u0060--atespace\u0060 flag is \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060-n\u0060 / \u0060--namespace\u0060 flag specifies the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the \u0060--namespace\u0060 flag is \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060--context\u0060 flag specifies the Kubernetes context to target.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the \u0060--context\u0060 flag is the active \u0060kubectx\u0060 / \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060--server\u0060 flag sets the control plane address, bypassing auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the \u0060--server\u0060 flag is derived from the kube context, or from \u0060$AX_SERVER\u0060.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060--trace\u0060 flag traces the command and prints its trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the \u0060--trace\u0060 flag is used, the command\u0027s RPCs send a sampled W3C \u0060traceparent\u0060.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the \u0060--trace\u0060 flag is used, CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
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
          "kind": "Design",
          "statement": "The default state of the \u0060--trace\u0060 flag is off.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-7338-a4a4-5d3a071efb21",
      "sectionPath": "README.md \u003E README.md \u003E AX and Agent Substrate",
      "content": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on. It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them. It also handles their networking, egress policies and credential injection.\n\nAgent Substrate is a low-opinion system in terms of agentic abstractions.\nBesides task execution, AX and Agent Substrate are orthogonal to each other.\n\nAX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection. We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Agent Substrate is the compute runtime layer that AX relies on.",
          "evidence": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes, and snapshots them.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate handles actors\u0027 networking, egress policies, and credential injection.",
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
          "statement": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.",
          "evidence": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfee-59af-70d1-b2fc-136f912bd560",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The project is licensed under the Apache License 2.0.",
          "evidence": "Apache License 2.0. See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
