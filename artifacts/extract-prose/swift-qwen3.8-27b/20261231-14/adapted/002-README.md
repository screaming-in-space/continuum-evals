# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-swift-qwen3.8-27b-20261231-14-adapted` at 2027-01-01 02:04:18Z
- **Extractor** `swift-qwen3.8-27b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

81 facts from 13 sections, 3 rejected.

---

## README.md > README.md

1. **[Status]** AX and several of its features are in heavy development today.
   > AX and several of its features are in heavy development.
2. **[Intent]** AX will likely introduce major breaking changes to its core concepts, protocols, and specifications prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
3. **[Behaviour]** AX sandboxes an agentic task, wires up its workspace, and helps run it at scale.
   > Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.
4. **[Definition]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
5. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
6. **[Design]** AX is built to run millions of tasks per cluster.
   > It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
7. **[Behaviour]** If a user has used Kubernetes, `ax` will feel similar to Kubernetes.
   > If you have used Kubernetes, `ax` will feel similar.

---

## README.md > README.md > Why?

1. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
2. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
3. **[Behaviour]** An agent accumulates state, needs strict isolation, calls out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Behaviour]** AX provides three small primitives that handle agent workloads declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
5. **[Behaviour]** The AX `Task` primitive runs untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
6. **[Behaviour]** The AX `Workspace` primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
7. **[Behaviour]** The AX `Model` primitive configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
8. **[Behaviour]** The AX `Gateway` primitive decides which hosts an agent can reach, and injects credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
9. **[Behaviour]** The `ax suspend` and `ax resume` commands pause an idle agent and resume it later with its `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
10. **[Behaviour]** The `ax ssh` command shells into a running agent to see what it is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
11. **[Design]** Everything in AX is expressed as `ax.io/v1alpha1` manifests and created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Rule]** In AX version 0.4.0, a user uses `ax apply` where the documentation says `ax create`.
   > On `v0.4.0`, use `ax apply` where the docs say `ax create`.
2. **[Purpose]** AX Studio sets up AX on the user's computer and starts tasks from a local app instead of using the CLI.
   > Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

_No facts._

---

## README.md > README.md > Quick start > Run your first task

1. **[Behaviour]** The first resume of an AX task can take a while because it waits for the workspace to initialize, which includes cloning its git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** If the CLI gives up during the first resume of an AX task, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** After the CLI gives up on resuming an AX task, the user can run `ax get tasks` to see where the task is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Design]** Every AX Task runs an image pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
5. **[Design]** The image for an AX Task is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or inherited from its Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Design]** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
2. **[Definition]** Antigravity is an example of a ready-to-run agent image.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
3. **[Design]** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

1. **[Purpose]** The Quickstart guide helps a reader run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Purpose]** The Local Installer guide helps a reader walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
3. **[Purpose]** The AX Studio guide helps a reader set up AX on their computer and start, watch, and shell into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
4. **[Purpose]** The Concepts guide helps a reader learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
5. **[Purpose]** The Manifests guide helps a reader write their own YAML, with an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
6. **[Purpose]** The Sandbox guide helps a reader see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
7. **[Purpose]** The Runners guide helps a reader understand the contract between the control plane and the task container, and build their own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Purpose]** The Sessions guide helps a reader associate multi-turn tasks with one `sessionId` and bring their own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Purpose]** The Networking guide helps a reader reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Purpose]** The Observability guide helps a reader collect ax-server's logs, metrics, traces, and events, and configure where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Purpose]** The Architecture guide helps a reader understand how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** The Development guide helps a reader build and run AX from source, run the end-to-end tour, and test changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** The Roadmap guide helps a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## README.md > README.md > CLI usage

1. **[Design]** ax talks to the control plane over gRPC.
   > `ax` talks to the control plane over gRPC.
2. **[Design]** The ax CLI is deliberately kubectl-shaped.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
3. **[Behaviour]** The ax CLI provides the verbs create, get, describe, and delete, plus a few agent-specific verbs.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

1. **[Behaviour]** The command 'ax create' creates anything, such as a multi-document YAML, file, URL, or stdin input.
   > ax create -f examples/simple.yaml
2. **[Behaviour]** The command 'ax get tasks -a my-atespace' lists tasks in the my-atespace atespace.
   > ax get tasks -a my-atespace
3. **[Behaviour]** The command 'ax get task task123' displays the full spec and live status of task123 as YAML.
   > ax get task task123
4. **[Behaviour]** The command 'ax describe task task123' displays human-readable detail for task123.
   > ax describe task task123
5. **[Behaviour]** The command 'ax suspend task task123' checkpoints the actor state and pauses task123.
   > ax suspend task task123
6. **[Behaviour]** The command 'ax resume task task123' resumes a suspended task.
   > ax resume task task123
7. **[Behaviour]** The command 'ax promote task task123 --to prod' copies the task and what it binds to the cluster of kube context prod, and resumes it there.
   > ax promote task task123 --to prod
8. **[Behaviour]** The command 'ax delete task task123' deletes task123.
   > ax delete task task123
9. **[Behaviour]** The command 'ax ssh task123 -- ls -la /workspace' runs a one-off command in the sandbox of task123.
   > ax ssh task123 -- ls -la /workspace
10. **[Behaviour]** The command 'ax logs task123 -f' follows a running task's output.
   > ax logs task123 -f
11. **[Rule]** The ax-server must run with the --enable-task-logs flag for the ax logs command to follow a running task's output.
   > ax logs task123 -f

**Rejected**
- _[Behaviour]_ The command 'ax get tasks' lists tasks. — evidence is shorter than 16 characters
  - evidence: "ax get tasks"
- _[Behaviour]_ The command 'ax ssh task123' provides an interactive shell in the running sandbox of task123, which requires the task spec to have debug set to true. — evidence is shorter than 16 characters
  - evidence: "ax ssh task123"
- _[Rule]_ The task must have spec.debug set to true for the ax ssh command to provide an interactive shell. — evidence is shorter than 16 characters
  - evidence: "ax ssh task123"

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** In the CLI usage, `ax` follows the user's active Kubernetes context.
   > `ax` follows your active Kubernetes context.
2. **[Behaviour]** In the CLI usage, when the user switches Kubernetes clusters, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.
3. **[Behaviour]** In the CLI usage, a user can target a specific Kubernetes context with `ax` without switching by using the `--context` flag, as in `ax --context=dev-cluster get tasks`.
   > # Or target a context without switching ax --context=dev-cluster get tasks

---

## README.md > README.md > CLI usage > Global flags

1. **[Behaviour]** The -a/--atespace global CLI flag sets the Atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Design]** The default value of the -a/--atespace global CLI flag is default.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
3. **[Behaviour]** The -n/--namespace global CLI flag specifies the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Design]** The default value of the -n/--namespace global CLI flag is ax-system.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
5. **[Behaviour]** The --context global CLI flag targets a specific Kubernetes context.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Design]** The default value of the --context global CLI flag is the active kubectx or current-context.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
7. **[Behaviour]** The --server global CLI flag sets the control plane address, bypassing auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Design]** The default value of the --server global CLI flag is derived from the kube context, or $AX_SERVER.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
9. **[Behaviour]** The --trace global CLI flag traces the command and prints its trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** When the --trace global CLI flag is used, the CLI's RPCs send a sampled W3C traceparent.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** When the --trace global CLI flag is used and OTEL_EXPORTER_OTLP_ENDPOINT is set, CLI spans are exported over OTLP.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Behaviour]** When the --trace global CLI flag is not used, the CLI sends no trace context.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
13. **[Behaviour]** When the --trace global CLI flag is not used, ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
14. **[Design]** The default value of the --trace global CLI flag is off.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

## README.md > README.md > AX and Agent Substrate

1. **[Design]** Agent Substrate is the compute runtime layer that AX relies on.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes, and snapshots them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate handles the networking, egress policies, and credential injection of actors.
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

1. **[Definition]** The project is distributed under the Apache License 2.0.
   > Apache License 2.0.
2. **[Design]** The details of the project's Apache License 2.0 are available in the LICENSE file.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-swift-qwen3.8-27b-20261231-14-adapted",
  "startedAt": "2027-01-01T02:04:18.4237455Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/ax/README.md",
  "extractor": {
    "modelKey": "swift-qwen3.8-27b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cefd-a279-70e4-b71d-3b82cdd9e235",
      "sectionPath": "README.md \u003E README.md",
      "content": "\u003Ch1\u003E\n  \u003Cimg src=\u0022assets/axel.svg\u0022 width=\u002270\u0022 align=\u0022absmiddle\u0022 alt=\u0022AX axolotl\u0022\u003E\n  AX\n\u003C/h1\u003E\n\n\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release.\n\n**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**\n\nAX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster. It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster. If you have used Kubernetes, \u0060ax\u0060 will feel similar.\n\n\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n---\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n---\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060\n\nThen create it, resume it, and look over the agent\u0027s shoulder:\n\n\u0060\u0060\u0060bash\nax create -f task.yaml\nax resume task test\nax describe task test\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX and several of its features are in heavy development today.",
          "evidence": "AX and several of its features are in heavy development."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX will likely introduce major breaking changes to its core concepts, protocols, and specifications prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX sandboxes an agentic task, wires up its workspace, and helps run it at scale.",
          "evidence": "Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If a user has used Kubernetes, \u0060ax\u0060 will feel similar to Kubernetes.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7c27-959e-cf611f464574",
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
          "statement": "An agent accumulates state, needs strict isolation, calls out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX provides three small primitives that handle agent workloads declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX \u0060Task\u0060 primitive runs untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX \u0060Workspace\u0060 primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX \u0060Model\u0060 primitive configures which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX \u0060Gateway\u0060 primitive decides which hosts an agent can reach, and injects credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060ax suspend\u0060 and \u0060ax resume\u0060 commands pause an idle agent and resume it later with its \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060ax ssh\u0060 command shells into a running agent to see what it is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Everything in AX is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7c75-add7-8f9b161fb9d7",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In AX version 0.4.0, a user uses \u0060ax apply\u0060 where the documentation says \u0060ax create\u0060.",
          "evidence": "On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX Studio sets up AX on the user\u0027s computer and starts tasks from a local app instead of using the CLI.",
          "evidence": "Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7d18-a6d3-7bc30b74b21f",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-79de-82c7-fc42ac61ac8e",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume of an AX task can take a while because it waits for the workspace to initialize, which includes cloning its git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If the CLI gives up during the first resume of an AX task, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "After the CLI gives up on resuming an AX task, the user can run \u0060ax get tasks\u0060 to see where the task is.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every AX Task runs an image pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The image for an AX Task is named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060, or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7adc-a7af-b1bdbbab24fe",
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
          "kind": "Definition",
          "statement": "Antigravity is an example of a ready-to-run agent image.",
          "evidence": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images)."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Each ready-to-run agent image\u0027s README has a complete Gateway and Task manifest.",
          "evidence": "Each image\u0027s README has a complete Gateway and Task manifest."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7d96-b03d-afb8b05656de",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Quickstart guide helps a reader run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Local Installer guide helps a reader walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The AX Studio guide helps a reader set up AX on their computer and start, watch, and shell into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Concepts guide helps a reader learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Manifests guide helps a reader write their own YAML, with an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sandbox guide helps a reader see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Runners guide helps a reader understand the contract between the control plane and the task container, and build their own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sessions guide helps a reader associate multi-turn tasks with one \u0060sessionId\u0060 and bring their own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Networking guide helps a reader reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Observability guide helps a reader collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Architecture guide helps a reader understand how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Development guide helps a reader build and run AX from source, run the end-to-end tour, and test changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Roadmap guide helps a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7e39-a6b6-2468378957f8",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage",
      "content": "\u0060ax\u0060 talks to the control plane over gRPC. It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "ax talks to the control plane over gRPC.",
          "evidence": "\u0060ax\u0060 talks to the control plane over gRPC."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The ax CLI is deliberately kubectl-shaped.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The ax CLI provides the verbs create, get, describe, and delete, plus a few agent-specific verbs.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-75ea-a12f-b0090d6b3fe6",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax create\u0027 creates anything, such as a multi-document YAML, file, URL, or stdin input.",
          "evidence": "ax create -f examples/simple.yaml"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax get tasks -a my-atespace\u0027 lists tasks in the my-atespace atespace.",
          "evidence": "ax get tasks -a my-atespace"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax get task task123\u0027 displays the full spec and live status of task123 as YAML.",
          "evidence": "ax get task task123"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax describe task task123\u0027 displays human-readable detail for task123.",
          "evidence": "ax describe task task123"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax suspend task task123\u0027 checkpoints the actor state and pauses task123.",
          "evidence": "ax suspend task task123"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax resume task task123\u0027 resumes a suspended task.",
          "evidence": "ax resume task task123"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax promote task task123 --to prod\u0027 copies the task and what it binds to the cluster of kube context prod, and resumes it there.",
          "evidence": "ax promote task task123 --to prod"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax delete task task123\u0027 deletes task123.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax ssh task123 -- ls -la /workspace\u0027 runs a one-off command in the sandbox of task123.",
          "evidence": "ax ssh task123 -- ls -la /workspace"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The command \u0027ax logs task123 -f\u0027 follows a running task\u0027s output.",
          "evidence": "ax logs task123 -f"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The ax-server must run with the --enable-task-logs flag for the ax logs command to follow a running task\u0027s output.",
          "evidence": "ax logs task123 -f"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "The command \u0027ax get tasks\u0027 lists tasks.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get tasks"
        },
        {
          "kind": "Behaviour",
          "statement": "The command \u0027ax ssh task123\u0027 provides an interactive shell in the running sandbox of task123, which requires the task spec to have debug set to true.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax ssh task123"
        },
        {
          "kind": "Rule",
          "statement": "The task must have spec.debug set to true for the ax ssh command to provide an interactive shell.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax ssh task123"
        }
      ]
    },
    {
      "entryId": "01a2cefd-a279-7205-bf11-92d1cee005d2",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage, \u0060ax\u0060 follows the user\u0027s active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage, when the user switches Kubernetes clusters, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage, a user can target a specific Kubernetes context with \u0060ax\u0060 without switching by using the \u0060--context\u0060 flag, as in \u0060ax --context=dev-cluster get tasks\u0060.",
          "evidence": "# Or target a context without switching\nax --context=dev-cluster get tasks"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7526-bae4-af8be17c1d3b",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The -a/--atespace global CLI flag sets the Atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the -a/--atespace global CLI flag is default.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The -n/--namespace global CLI flag specifies the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the -n/--namespace global CLI flag is ax-system.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The --context global CLI flag targets a specific Kubernetes context.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the --context global CLI flag is the active kubectx or current-context.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The --server global CLI flag sets the control plane address, bypassing auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the --server global CLI flag is derived from the kube context, or $AX_SERVER.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The --trace global CLI flag traces the command and prints its trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the --trace global CLI flag is used, the CLI\u0027s RPCs send a sampled W3C traceparent.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the --trace global CLI flag is used and OTEL_EXPORTER_OTLP_ENDPOINT is set, CLI spans are exported over OTLP.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the --trace global CLI flag is not used, the CLI sends no trace context.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the --trace global CLI flag is not used, ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The default value of the --trace global CLI flag is off.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cefd-a279-7d23-b284-29ee5ba8b9d6",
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
          "statement": "Agent Substrate handles the networking, egress policies, and credential injection of actors.",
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
      "entryId": "01a2cefd-a279-74c6-9613-8e2d7a0f0e64",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The project is distributed under the Apache License 2.0.",
          "evidence": "Apache License 2.0."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The details of the project\u0027s Apache License 2.0 are available in the LICENSE file.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
