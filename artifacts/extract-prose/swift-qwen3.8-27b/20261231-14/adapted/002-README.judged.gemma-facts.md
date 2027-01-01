# Judgement — README.md

Extractor `swift-qwen3.8-27b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX and several of its features are in heavy development today.
  - The evidence states that AX and some features are under heavy development, which the claim accurately reflects as the current state.
- **PASS** AX will likely introduce major breaking changes to its core concepts, protocols, and specifications prior to a stable release.
  - The evidence describes a likely future action by the developers to refine concepts, which the claim attributes to the software itself.
- **PASS** AX sandboxes an agentic task, wires up its workspace, and helps run it at scale.
  - The evidence explicitly describes the actions AX takes regarding agentic tasks and workspaces.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The evidence provides a direct definition/description of AX.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence states that AX runs on top of Agent Substrate for sandboxed execution.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built to run millions of tasks per cluster.
- **PASS** If a user has used Kubernetes, `ax` will feel similar to Kubernetes.
  - The evidence compares the experience of using AX to Kubernetes for users familiar with it.

**Missed**
- The API version for AX resources is `ax.io/v1alpha1`.
- The `ax` CLI includes commands for creating, resuming, describing, and SSH-ing into tasks.
- Setting `debug: true` in a Task specification enables the `ax ssh` command.

---

## README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The evidence directly supports the classification of agents.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence directly supports the description of what agents are not.
- **FAIL** An agent accumulates state, needs strict isolation, calls out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence lists multiple distinct characteristics of agents in a single statement.
- **PASS** AX provides three small primitives that handle agent workloads declaratively.
  - The evidence directly states the number and nature of the primitives provided.
- **PASS** The AX `Task` primitive runs untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The evidence describes the purpose of the Task primitive.
- **PASS** The AX `Workspace` primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
  - The evidence describes the purpose of the Workspace primitive.
- **PASS** The AX `Model` primitive configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The evidence describes the purpose of the Model primitive.
- **PASS** The AX `Gateway` primitive decides which hosts an agent can reach, and injects credentials without the agent ever seeing them.
  - The evidence describes the purpose of the Gateway primitive.
- **PASS** The `ax suspend` and `ax resume` commands pause an idle agent and resume it later with its `/workspace` intact.
  - The evidence describes the purpose of the suspend and resume commands.
- **PASS** The `ax ssh` command shells into a running agent to see what it is doing.
  - The evidence describes the purpose of the ssh command.
- **PASS** Everything in AX is expressed as `ax.io/v1alpha1` manifests and created with a single command.
  - The evidence describes how AX components are expressed and created.

**Missed**
- The table lists four primitives: Task, Workspace, Model, and Gateway, despite the text stating there are three.

---

## README.md > README.md > Quick start > 1. Install AX

- **PASS** In AX version 0.4.0, a user uses `ax apply` where the documentation says `ax create`.
  - The evidence provides a specific instruction for version 0.4.0, which the claim correctly identifies as a requirement for users of that version.
- **FAIL** AX Studio sets up AX on the user's computer and starts tasks from a local app instead of using the CLI. — wrong kind (should be Behaviour)
  - The evidence describes the utility of AX Studio, and the claim accurately summarizes what it does.

**Missed**
- AX can be installed by executing a shell script downloaded via curl.
- The directory $HOME/.ax/bin must be added to the PATH to use AX.

---

## README.md > README.md > Quick start > Run your first task

- **PASS** The first resume of an AX task can take a while because it waits for the workspace to initialize, which includes cloning its git repos.
  - The evidence explicitly states that the first resume involves workspace initialization (cloning git repos), which causes a delay.
- **PASS** If the CLI gives up during the first resume of an AX task, the task keeps coming up in the background.
  - The evidence confirms that if the CLI gives up during the first resume, the task continues to run in the background.
- **PASS** After the CLI gives up on resuming an AX task, the user can run `ax get tasks` to see where the task is.
  - The evidence says that `ax get tasks` provides the location of the task if the CLI gives up.
- **PASS** Every AX Task runs an image pinned by digest.
  - The evidence directly states that every task uses an image pinned by digest.
- **PASS** The image for an AX Task is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or inherited from its Workspace's `spec.profile`.
  - The evidence specifies the various ways the task image can be named or inherited.

**Missed**
- New tasks start in the `Suspended` state.
- The `ax resume` command schedules the actor and starts it.
- The `ax suspend` command checkpoints and pauses a task.
- Resuming a suspended task restarts the command on the saved `/workspace`.
- The `ax ssh` command allows users to explore the task's sandbox.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
  - The claim is a direct restatement of the evidence.
- **FAIL** Antigravity is an example of a ready-to-run agent image. — wrong kind (should be Status)
  - The evidence uses Antigravity as an example of the stated category, which the claim correctly identifies.
- **PASS** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
  - The claim accurately describes the content of the image READMEs based on the evidence.

---

## README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a reader run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence explicitly describes the content and goal of the Quickstart guide, matching the claim.
- **PASS** The Local Installer guide helps a reader walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence explicitly describes the content and goal of the Local Installer guide, matching the claim.
- **PASS** The AX Studio guide helps a reader set up AX on their computer and start, watch, and shell into tasks from a local web app.
  - The evidence explicitly describes the content and goal of the AX Studio guide, matching the claim.
- **PASS** The Concepts guide helps a reader learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence explicitly describes the content and goal of the Concepts guide, matching the claim.
- **PASS** The Manifests guide helps a reader write their own YAML, with an annotated example of every kind.
  - The evidence explicitly describes the content and goal of the Manifests guide, matching the claim.
- **PASS** The Sandbox guide helps a reader see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The evidence explicitly describes the content and goal of the Sandbox guide, matching the claim.
- **PASS** The Runners guide helps a reader understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The evidence explicitly describes the content and goal of the Runners guide, matching the claim.
- **PASS** The Sessions guide helps a reader associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The evidence explicitly describes the content and goal of the Sessions guide, matching the claim.
- **PASS** The Networking guide helps a reader reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The evidence explicitly describes the content and goal of the Networking guide, matching the claim.
- **PASS** The Observability guide helps a reader collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence explicitly describes the content and goal of the Observability guide, matching the claim.
- **PASS** The Architecture guide helps a reader understand how the control plane fits together, plus the API reference.
  - The evidence explicitly describes the content and goal of the Architecture guide, matching the claim.
- **PASS** The Development guide helps a reader build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence explicitly describes the content and goal of the Development guide, matching the claim.
- **PASS** The Roadmap guide helps a reader see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence explicitly describes the content and goal of the Roadmap guide, matching the claim.

---

## README.md > README.md > CLI usage

- **PASS** ax talks to the control plane over gRPC.
  - The claim matches the evidence verbatim, describing how the tool communicates.
- **PASS** The ax CLI is deliberately kubectl-shaped.
  - The claim accurately describes the design intent expressed in the evidence.
- **PASS** The ax CLI provides the verbs create, get, describe, and delete, plus a few agent-specific verbs.
  - The evidence explicitly lists the verbs that the claim asserts the CLI provides.

---

## README.md > README.md > CLI usage > Everyday commands

- **PASS** The command 'ax create' creates anything, such as a multi-document YAML, file, URL, or stdin input.
  - The comment explicitly lists the types of input the 'ax create' command can handle.
- **PASS** The command 'ax get tasks -a my-atespace' lists tasks in the my-atespace atespace.
  - The command uses a specific atespace name with the -a flag, and the comment confirms it is for listing in another atespace.
- **PASS** The command 'ax get task task123' displays the full spec and live status of task123 as YAML.
  - The comment describes the content and the YAML format of the output.
- **PASS** The command 'ax describe task task123' displays human-readable detail for task123.
  - The comment describes the nature of the output for the describe command.
- **PASS** The command 'ax suspend task task123' checkpoints the actor state and pauses task123.
  - The comment describes the two actions performed by the suspend command.
- **PASS** The command 'ax resume task task123' resumes a suspended task.
  - The comment describes the action performed by the resume command.
- **PASS** The command 'ax promote task task123 --to prod' copies the task and what it binds to the cluster of kube context prod, and resumes it there.
  - The comment describes the complex set of actions performed by the promote command.
- **PASS** The command 'ax delete task task123' deletes task123.
  - The command syntax clearly indicates the deletion of the specified task.
- **PASS** The command 'ax ssh task123 -- ls -la /workspace' runs a one-off command in the sandbox of task123.
  - The command and its comment indicate that it is used for executing a single command within the task's sandbox.
- **PASS** The command 'ax logs task123 -f' follows a running task's output.
  - The comment describes the function of the logs command.
- **PASS** The ax-server must run with the --enable-task-logs flag for the ax logs command to follow a running task's output.
  - The comment provides a requirement for the logs command to work as described.

**Missed**
- The 'ax ssh' command requires 'spec.debug: true' to provide an interactive shell.
- The 'ax logs' command is experimental.
- The 'ax tunnel list' command shows background tunnels whose state is stored in '~/.ax/tunnels'.
- The 'ax local stop' command stops the local environment while keeping its state.
- The 'ax local delete' command destroys the local environment and cleans up the owned context.
- The 'ax ctx <name>' command switches the active Kubernetes context in kubeconfig.
- The 'ax install' and 'ax uninstall' commands install or remove AX on the active Kubernetes cluster.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** In the CLI usage, `ax` follows the user's active Kubernetes context.
  - The evidence explicitly states that `ax` follows the active Kubernetes context.
- **PASS** In the CLI usage, when the user switches Kubernetes clusters, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters causes `ax` to perform resolution and tunneling in the background.
- **PASS** In the CLI usage, a user can target a specific Kubernetes context with `ax` without switching by using the `--context` flag, as in `ax --context=dev-cluster get tasks`.
  - The evidence shows an example of using the `--context` flag to target a context without switching.

---

## README.md > README.md > CLI usage > Global flags

- **PASS** The -a/--atespace global CLI flag sets the Atespace scope for the command.
  - The evidence describes the purpose of the flag, which the claim correctly identifies.
- **PASS** The default value of the -a/--atespace global CLI flag is default.
  - The evidence explicitly states the default value for the flag.
- **PASS** The -n/--namespace global CLI flag specifies the Kubernetes namespace where AX is installed.
  - The evidence describes the purpose of the flag, which the claim correctly identifies.
- **PASS** The default value of the -n/--namespace global CLI flag is ax-system.
  - The evidence explicitly states the default value for the flag.
- **PASS** The --context global CLI flag targets a specific Kubernetes context.
  - The evidence describes the purpose of the flag, which the claim correctly identifies.
- **PASS** The default value of the --context global CLI flag is the active kubectx or current-context.
  - The evidence explicitly states the default value for the flag.
- **PASS** The --server global CLI flag sets the control plane address, bypassing auto-detection.
  - The evidence describes the purpose/function of the flag.
- **PASS** The default value of the --server global CLI flag is derived from the kube context, or $AX_SERVER.
  - The evidence explicitly states the default value for the flag.
- **PASS** The --trace global CLI flag traces the command and prints its trace ID to stderr.
  - The evidence describes the function of the flag.
- **PASS** When the --trace global CLI flag is used, the CLI's RPCs send a sampled W3C traceparent.
  - The evidence states that the RPCs send a sampled W3C traceparent when the flag is active.
- **PASS** When the --trace global CLI flag is used and OTEL_EXPORTER_OTLP_ENDPOINT is set, CLI spans are exported over OTLP.
  - The evidence provides the condition (OTEL_EXPORTER_OTLP_ENDPOINT being set) for OTLP span export.
- **PASS** When the --trace global CLI flag is not used, the CLI sends no trace context.
  - The evidence states that without the flag, no trace context is sent.
- **PASS** When the --trace global CLI flag is not used, ax-server samples on its own.
  - The evidence states that without the flag, the server performs its own sampling.
- **PASS** The default value of the --trace global CLI flag is off.
  - The evidence explicitly states the default value for the flag.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence directly states that Agent Substrate is the compute runtime layer AX relies on, which matches the claim.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes, and snapshots them.
  - The evidence lists the specific tasks Agent Substrate performs on actors, which is exactly what the claim asserts.
- **PASS** Agent Substrate handles the networking, egress policies, and credential injection of actors.
  - The evidence confirms that the system handles networking, egress policies, and credential injection for the actors mentioned in the previous sentence.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence explicitly describes Agent Substrate as a low-opinion system regarding agentic abstractions.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence states that AX and Agent Substrate are orthogonal except for task execution, which is accurately captured.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence provides the specific list of features AX aims to incorporate into its future agentic platform.
- **PASS** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes the development context (Google) and the intended portability/deployment environments of AX.

---

## README.md > README.md > License

- **FAIL** The project is distributed under the Apache License 2.0. — wrong kind (should be Status)
  - The evidence names the license, and the claim correctly interprets this as the project's current distribution status.
- **FAIL** The details of the project's Apache License 2.0 are available in the LICENSE file. — wrong kind (should be Behaviour)
  - The evidence provides a pointer to a file for further information, which the claim accurately summarizes.

