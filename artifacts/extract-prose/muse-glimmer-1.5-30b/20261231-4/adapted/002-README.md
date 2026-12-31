# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-muse-glimmer-1.5-30b-20261231-4-adapted` at 2026-12-31 03:13:14Z
- **Extractor** `muse-glimmer-1.5-30b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

86 facts from 13 sections, 1 rejected.

---

## README.md > README.md

1. **[Status]** AX and several features of AX are in heavy development.
   > AX and several of its features are in heavy development.
2. **[Behaviour]** The AX project is actively refining its core concepts, protocols, and specifications.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
3. **[Intent]** The AX project will likely introduce major breaking changes prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
4. **[Design]** An agentic task is declared with workspaces and model specifications.
   > **Declare an agentic task with workspaces and model specifications.
5. **[Behaviour]** AX sandboxes an agentic task.
   > AX sandboxes it, wires up its workspace, and helps running it at scale.**
6. **[Behaviour]** AX wires up the workspace of an agentic task.
   > AX sandboxes it, wires up its workspace, and helps running it at scale.**
7. **[Behaviour]** AX helps run an agentic task at scale.
   > AX sandboxes it, wires up its workspace, and helps running it at scale.**
8. **[Definition]** AX is a highly efficient, declarative orchestrator.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
9. **[Purpose]** AX runs millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
10. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
11. **[Intent]** AX is built to run millions of tasks per cluster.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
12. **[Definition]** If you have used Kubernetes, `ax` will feel similar to Kubernetes.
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
7. **[Behaviour]** AX gives three small primitives that handle agent workloads declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
8. **[Purpose]** Task is for running untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
9. **[Purpose]** Workspace is for pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
10. **[Purpose]** Model is for configuring which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
11. **[Behaviour]** Gateway decides which hosts an agent can reach.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
12. **[Behaviour]** Gateway injects credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
13. **[Behaviour]** `ax suspend` pauses an idle agent.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
14. **[Behaviour]** `ax resume` resumes an agent later with its `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
15. **[Behaviour]** `ax ssh` shells into a running agent to see what the agent is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
16. **[Design]** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
17. **[Behaviour]** In AX, everything is created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Rule]** On `v0.4.0`, users must use `ax apply` where the docs say `ax create`.
   > On `v0.4.0`, use `ax apply` where the docs say `ax create`.
2. **[Behaviour]** AX Studio can be used to set up AX on your computer.
   > See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.
3. **[Behaviour]** AX Studio can be used to start tasks from a local app instead of using the CLI below.
   > See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

1. **[Behaviour]** AX can also be started on an existing cluster with Agent Substrate.
   > Or on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):

**Rejected**
- _[Behaviour]_ AX can be started locally. — evidence is shorter than 16 characters
  - evidence: "Locally:"

---

## README.md > README.md > Quick start > Run your first task

1. **[Behaviour]** The first resume also waits for the workspace to initialize by cloning the workspace's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** The first resume can take a while because the first resume waits for the workspace to initialize.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** If the CLI gives up first, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Behaviour]** `ax get tasks` tells you where the task is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
5. **[Design]** Every Task runs an image pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
6. **[Design]** Every Task runs an image named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Behaviour]** Ready-to-run agent images are published from agentexecutor/images.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
2. **[Definition]** Antigravity is a ready-to-run agent image.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
3. **[Design]** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

1. **[Purpose]** The Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping the agent's Gemini API key outside the sandbox, and checking what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Purpose]** The Local Installer guide is for walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
3. **[Purpose]** AX Studio is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
4. **[Purpose]** The Concepts guide is for learning what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
5. **[Purpose]** The Manifests guide is for writing your own YAML, with an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
6. **[Purpose]** The Sandbox guide is for seeing what the runner does on boot and what a command can rely on: metadata server, guest services, and environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
7. **[Purpose]** The Runners guide is for understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Purpose]** The Sessions guide is for associating multi-turn tasks with one `sessionId` and bringing your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Purpose]** The Networking guide is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Purpose]** The Observability guide is for collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Purpose]** The Architecture guide is for understanding how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** The Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** The Roadmap guide is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## README.md > README.md > CLI usage

1. **[Design]** `ax` talks to the control plane over gRPC.
   > `ax` talks to the control plane over gRPC.
2. **[Design]** `ax` is deliberately `kubectl`-shaped.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
3. **[Behaviour]** `ax` provides `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

_No facts._

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** `ax` follows the active Kubernetes context.
   > `ax` follows your active Kubernetes context.
2. **[Behaviour]** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.

---

## README.md > README.md > CLI usage > Global flags

1. **[Behaviour]** The `-a`, `--atespace` flag sets the Atespace scope for the command.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Design]** The `-a`, `--atespace` flag defaults to `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
3. **[Behaviour]** The `-n`, `--namespace` flag specifies the Kubernetes namespace where AX is installed.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
4. **[Design]** The `-n`, `--namespace` flag defaults to `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
5. **[Behaviour]** The `--context` flag specifies the Kubernetes context to target.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
6. **[Design]** The `--context` flag defaults to the active `kubectx` / `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
7. **[Behaviour]** The `--server` flag sets the control plane address, bypassing auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
8. **[Design]** The `--server` flag defaults to the value derived from the kube context, or `$AX_SERVER`.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
9. **[Behaviour]** The `--trace` flag traces the command and prints the command's trace ID to stderr.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
10. **[Behaviour]** The `--trace` flag's RPCs send a sampled W3C `traceparent`.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
11. **[Behaviour]** With the `--trace` flag, CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
12. **[Behaviour]** Without the `--trace` flag, the CLI sends no trace context.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
13. **[Behaviour]** Without the `--trace` flag, ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
14. **[Design]** The `--trace` flag defaults to off.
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
5. **[Behaviour]** Agent Substrate also handles actors' networking, egress policies and credential injection.
   > It also handles their networking, egress policies and credential injection.
6. **[Definition]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
7. **[Design]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
8. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
9. **[Design]** AX is being built at Google as a portable agentic platform.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.
10. **[Design]** AX runs the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

## README.md > README.md > License

1. **[Decision]** The project is licensed under Apache License 2.0.
   > Apache License 2.0.
2. **[Design]** The details of Apache License 2.0 are in the LICENSE file.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-muse-glimmer-1.5-30b-20261231-4-adapted",
  "startedAt": "2026-12-31T03:13:14.6661516Z",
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
      "entryId": "01a2ca16-63b4-7d0f-8d07-e992fff379fb",
      "sectionPath": "README.md \u003E README.md",
      "content": "\u003Ch1\u003E\n  \u003Cimg src=\u0022assets/axel.svg\u0022 width=\u002270\u0022 align=\u0022absmiddle\u0022 alt=\u0022AX axolotl\u0022\u003E\n  AX\n\u003C/h1\u003E\n\n\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release.\n\n**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**\n\nAX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster. It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster. If you have used Kubernetes, \u0060ax\u0060 will feel similar.\n\n\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n---\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n---\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060\n\nThen create it, resume it, and look over the agent\u0027s shoulder:\n\n\u0060\u0060\u0060bash\nax create -f task.yaml\nax resume task test\nax describe task test\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX and several features of AX are in heavy development.",
          "evidence": "AX and several of its features are in heavy development."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX project is actively refining its core concepts, protocols, and specifications.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "The AX project will likely introduce major breaking changes prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "An agentic task is declared with workspaces and model specifications.",
          "evidence": "**Declare an agentic task with workspaces and model specifications."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX sandboxes an agentic task.",
          "evidence": "AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX wires up the workspace of an agentic task.",
          "evidence": "AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX helps run an agentic task at scale.",
          "evidence": "AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX runs millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "If you have used Kubernetes, \u0060ax\u0060 will feel similar to Kubernetes.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-799c-952b-2f4511602874",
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
          "statement": "AX gives three small primitives that handle agent workloads declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "Task is for running untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "Workspace is for pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "Model is for configuring which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Gateway decides which hosts an agent can reach.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Gateway injects credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax suspend\u0060 pauses an idle agent.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax resume\u0060 resumes an agent later with its \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax ssh\u0060 shells into a running agent to see what the agent is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In AX, everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, everything is created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-787a-9041-224c48be1fed",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "On \u0060v0.4.0\u0060, users must use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.",
          "evidence": "On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX Studio can be used to set up AX on your computer.",
          "evidence": "See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX Studio can be used to start tasks from a local app instead of using the CLI below.",
          "evidence": "See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-7314-a193-2ef7981865e0",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX can also be started on an existing cluster with Agent Substrate.",
          "evidence": "Or on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "AX can be started locally.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "Locally:"
        }
      ]
    },
    {
      "entryId": "01a2ca16-63b4-716a-b068-190c14b4bcf8",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume also waits for the workspace to initialize by cloning the workspace\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume can take a while because the first resume waits for the workspace to initialize.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If the CLI gives up first, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060ax get tasks\u0060 tells you where the task is.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every Task runs an image pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Every Task runs an image named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-79fd-969c-a4884f98a034",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Prebuilt agent images",
      "content": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images). Each image\u0027s README has a complete Gateway and Task manifest.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Ready-to-run agent images are published from agentexecutor/images.",
          "evidence": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images)."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Antigravity is a ready-to-run agent image.",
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
      "entryId": "01a2ca16-63b4-7a2e-b763-ac3fa7735f4b",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping the agent\u0027s Gemini API key outside the sandbox, and checking what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Local Installer guide is for walking through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX Studio is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Concepts guide is for learning what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Manifests guide is for writing your own YAML, with an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sandbox guide is for seeing what the runner does on boot and what a command can rely on: metadata server, guest services, and environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Runners guide is for understanding the contract between the control plane and the task container, and building your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Sessions guide is for associating multi-turn tasks with one \u0060sessionId\u0060 and bringing your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Networking guide is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Observability guide is for collecting ax-server\u0027s logs, metrics, traces, and events, and configuring where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Architecture guide is for understanding how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Roadmap guide is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-73c4-84bb-25c1c5c320f3",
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
          "statement": "\u0060ax\u0060 provides \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-7715-a344-da6fc9b92f80",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-71bc-ae61-80f8c44de46c",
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
      "entryId": "01a2ca16-63b4-77ef-a095-2b9cb39110a0",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060-a\u0060, \u0060--atespace\u0060 flag sets the Atespace scope for the command.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060-a\u0060, \u0060--atespace\u0060 flag defaults to \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060-n\u0060, \u0060--namespace\u0060 flag specifies the Kubernetes namespace where AX is installed.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060-n\u0060, \u0060--namespace\u0060 flag defaults to \u0060ax-system\u0060.",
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
          "statement": "The \u0060--context\u0060 flag defaults to the active \u0060kubectx\u0060 / \u0060current-context\u0060.",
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
          "statement": "The \u0060--server\u0060 flag defaults to the value derived from the kube context, or \u0060$AX_SERVER\u0060.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060--trace\u0060 flag traces the command and prints the command\u0027s trace ID to stderr.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The \u0060--trace\u0060 flag\u0027s RPCs send a sampled W3C \u0060traceparent\u0060.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "With the \u0060--trace\u0060 flag, CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Without the \u0060--trace\u0060 flag, the CLI sends no trace context.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Without the \u0060--trace\u0060 flag, ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060--trace\u0060 flag defaults to off.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-750a-b331-ba18a3df392f",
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
          "statement": "Agent Substrate also handles actors\u0027 networking, egress policies and credential injection.",
          "evidence": "It also handles their networking, egress policies and credential injection."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Agent Substrate is a low-opinion system in terms of agentic abstractions.",
          "evidence": "Agent Substrate is a low-opinion system in terms of agentic abstractions."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Besides task execution, AX and Agent Substrate are orthogonal to each other.",
          "evidence": "Besides task execution, AX and Agent Substrate are orthogonal to each other."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.",
          "evidence": "AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX is being built at Google as a portable agentic platform.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2ca16-63b4-7d4e-bdeb-9d251cc92d97",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "The project is licensed under Apache License 2.0.",
          "evidence": "Apache License 2.0."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The details of Apache License 2.0 are in the LICENSE file.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
