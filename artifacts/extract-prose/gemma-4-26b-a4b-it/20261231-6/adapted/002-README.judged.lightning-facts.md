# Judgement — README.md

Extractor `gemma-4-26b-a4b-it` (extract-facts/1), judge `nvidia-nemotron-3.5-lightning-30b-a3b`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence directly states that AX and several of its features are in heavy development; the claim asserts this exact status.
- **PASS** AX is actively refining its core concepts, protocols, and specifications.
  - The evidence states the team is actively refining core concepts, protocols, and specifications; the claim asserts this as an ongoing status.
- **PASS** AX will likely introduce major breaking changes prior to a stable release.
  - The evidence says the project will likely introduce major breaking changes before a stable release; the claim asserts this future possibility as intent.
- **PASS** AX is for declaring an agentic task with workspaces and model specifications, sandboxing it, wiring up its workspace, and helping run it at scale.
  - The evidence declares declaring agentic tasks with workspaces and model specifications, sandboxing, wiring up workspaces, and helping run at scale; the claim rephrases this as AX's purpose.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The evidence directly defines AX as a highly efficient, declarative orchestrator for running millions of autonomous agent workloads in a cluster; the claim asserts this definition.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence states AX runs on top of Agent Substrate for sandboxed execution; the claim asserts this design dependency.
- **FAIL** AX is built to run millions of tasks per cluster. — wrong kind (should be Design)
  - The evidence states AX is built to run millions of tasks per cluster; the claim asserts this as a design/scale capability.
- **FAIL** The AX CLI will feel similar to Kubernetes. — unfaithful
  - The evidence says if you have used Kubernetes, ax will feel similar; the claim removes the conditional and asserts the similarity as an unqualified fact.

---

## README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The evidence states 'Agents are a new kind of workload' and the claim asserts the same; the statement is sound.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence states 'They are neither stateless microservices nor run-to-completion batch jobs' and the claim asserts the same; the statement is sound.
- **PASS** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
  - The evidence lists the behaviours of agents (accumulate state, need strict isolation, call out to model APIs and tool servers, can burn money in a loop if nobody is watching) and the claim asserts those exact behaviours.
- **PASS** AX handles agent workloads declaratively using three small primitives.
  - The evidence states 'AX gives you three small primitives that handle all of that declaratively' and the claim asserts that AX handles agent workloads declaratively using three small primitives; the claim restates the evidence without adding new conditions.
- **PASS** In AX, the `Task` primitive is used to run untrusted agent code in an isolated sandbox with CPU and memory limits.
  - The evidence maps 'Run untrusted agent code in an isolated sandbox with CPU/memory limits' to Task and the claim asserts the same purpose; the claim is directly supported by the evidence row.
- **PASS** In AX, the `Workspace` primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
  - The evidence maps 'Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm' to Workspace and the claim asserts the same purpose; the claim is directly supported.
- **PASS** In AX, the `Model` primitive configures which LLM the platform itself uses, using credentials from a Kubernetes secret.
  - The evidence maps 'Configure which LLM the platform itself uses, with credentials from a Kubernetes secret' to Model and the claim asserts the same purpose; the claim is directly supported.
- **PASS** In AX, the `Gateway` primitive decides which hosts an agent can reach and injects credentials without the agent ever seeing them.
  - The evidence maps 'Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them' to Gateway and the claim asserts the same purpose; the claim is directly supported.
- **PASS** In AX, an idle agent can be paused and resumed later with its `/workspace` intact using `ax suspend` and `ax resume`.
  - The evidence maps 'Pause an idle agent and resume it later with its /workspace intact' to ax suspend/ax resume and the claim asserts the same behaviour; the claim is directly supported.
- **PASS** In AX, you can shell into a running agent to see what it is doing using `ax ssh`.
  - The evidence maps 'Shell into a running agent to see what it is doing' to ax ssh and the claim asserts the same behaviour; the claim is directly supported.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
  - The evidence states 'Everything is expressed as ax.io/v1alpha1 manifests and created with a single command' and the claim asserts the same design fact; the claim is directly supported.

---

## README.md > README.md > Quick start > 1. Install AX

- **PASS** AX is installed by running `curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh`.
  - The evidence provides the install command `curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh`; the claim asserts that running it installs AX, which is directly sound and supported.
- **PASS** In AX, the PATH is updated by running `export PATH="$HOME/.ax/bin:$PATH"`.
  - The evidence provides the PATH export command `export PATH="$HOME/.ax/bin:$PATH"`; the claim asserts that running it updates the PATH in AX, which is directly supported.
- **FAIL** On AX v0.4.0, `ax apply` must be used where the documentation specifies `ax create`. — unfaithful
  - The evidence states a version-specific instruction to use `ax apply` where docs say `ax create` on v0.4.0; the claim adds the stronger modality `must` not present in the evidence, which only says `use`.
- **FAIL** AX Studio is a tool used to set up AX on a computer and start tasks from a local app instead of using the CLI. — unfaithful
  - The evidence promotes AX Studio for setting up AX and starting tasks via a UI; the claim adds the categorization `is a tool` not explicitly stated in the evidence, which only says `See AX Studio to set up...`.

---

## README.md > README.md > Quick start > Run your first task

- **PASS** The first resume waits for the workspace to initialize by cloning its git repos, so it can take a while.
  - The evidence states that the first resume waits for workspace initialization by cloning git repos, and the claim asserts this waiting occurs because it can take a while, matching the evidence's reason and outcome.
- **PASS** If the CLI gives up during the first resume, the task keeps coming up in the background.
  - The evidence states that if the CLI gives up first, the task keeps coming up in the background, and the claim asserts this conditional outcome.
- **PASS** In Ax, `ax get tasks` tells you where a task that is running in the background is.
  - The evidence states that `ax get tasks` tells you where the task is, and the claim asserts that in Ax this command locates a background-running task.
- **PASS** Every Task runs an image pinned by digest.
  - The evidence states that every Task runs an image pinned by digest, and the claim asserts this as a design fact about Task construction.
- **PASS** A Task's image is named by `spec.profile.image`, or `spec.profile.ateTemplate.name`, or is inherited from its Workspace's `spec.profile`.
  - The evidence provides the specific naming paths for a Task's image (by digest, spec.profile.image, spec.profile.ateTemplate.name, or Workspace inheritance), and the claim asserts these as the design mechanisms.

**Missed**
- New tasks start Suspended; resume schedules the actor and starts it.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
  - The evidence states that ready-to-run agent images (such as Antigravity) are published from agentexecutor/images, and the claim asserts exactly that; there is no discrepancy, so it is sound.
- **PASS** Each agent image's README has a complete Gateway and Task manifest.
  - The evidence states that each image's README has a complete Gateway and Task manifest, and the claim asserts the same; there is no discrepancy, so it is sound.

---

## README.md > README.md > Documentation

- **PASS** The Quickstart guide is used to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence lists the Quickstart guide's purpose as "Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see," which matches the claim exactly; no discrepancy.
- **PASS** The Local Installer guide is used to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence lists the Local Installer guide's purpose as "Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster," which matches the claim exactly; no discrepancy.
- **PASS** The AX Studio guide is used to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The evidence lists the AX Studio guide's purpose as "Set up AX on your computer and start, watch, and shell into tasks from a local web app," which matches the claim exactly; no discrepancy.
- **PASS** The Concepts guide is used to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence lists the Concepts guide's purpose as "Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions," which matches the claim exactly; no discrepancy.
- **PASS** The Manifests guide is used to write your own YAML, with an annotated example of every kind.
  - The evidence lists the Manifests guide's purpose as "Write your own YAML, with an annotated example of every kind," which matches the claim exactly; no discrepancy.
- **PASS** The Sandbox guide is used to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
  - The evidence lists the Sandbox guide's purpose as "See what the runner does on boot and what your command can rely on: metadata server, guest services, environment," which matches the claim exactly; no discrepancy.
- **PASS** The Runners guide is used to understand the contract between the control plane and the task container, and build your own runner image to replace the default.
  - The evidence lists the Runners guide's purpose as "Understand the contract between the control plane and the task container, and build your own runner image to replace the default," which matches the claim exactly; no discrepancy.
- **PASS** The Sessions guide is used to associate multi-turn tasks with one `sessionId` and bring your own session storage.
  - The evidence lists the Sessions guide's purpose as "Associate multi-turn tasks with one `sessionId", bring your own session storage," which matches the claim exactly; no discrepancy.
- **PASS** The Networking guide is used to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence lists the Networking guide's purpose as "Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client," which matches the claim exactly; no discrepancy.
- **PASS** The Observability guide is used to collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The evidence lists the Observability guide's purpose as "Collect ax-server's logs, metrics, traces, and events, and configure where they go," which matches the claim exactly; no discrepancy.
- **PASS** The Architecture guide is used to understand how the control plane fits together, plus the API reference.
  - The evidence lists the Architecture guide's purpose as "Understand how the control plane fits together, plus the [API reference]," which matches the claim exactly; no discrepancy.
- **PASS** The Development guide is used to build and run AX from source, run the end-to-end tour, and test changes.
  - The evidence lists the Development guide's purpose as "Build and run AX from source, run the end-to-end tour, and test changes," which matches the claim exactly; no discrepancy.
- **PASS** The Roadmap guide is used to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence lists the Roadmap guide's purpose as "See planned milestones across core specs, actor architecture, agentic environments, and governance," which matches the claim exactly; no discrepancy.

---

## README.md > README.md > CLI usage

- **PASS** The `ax` CLI talks to the control plane over gRPC.
  - The evidence states that `ax` talks to the control plane over gRPC, and the claim asserts the same; the match is sound.
- **PASS** The `ax` CLI is deliberately `kubectl`-shaped, using verbs such as `create`, `get`, `describe`, `delete`, and a few agent-specific verbs.
  - The evidence states that the `ax` CLI is deliberately `kubectl`-shaped with the verbs `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs, and the claim restates this design feature accurately; the match is sound.

---

## README.md > README.md > CLI usage > Everyday commands

- **PASS** The 'ax create' command creates anything, such as multi-document YAML, a file, a URL, or stdin.
  - The evidence invokes `ax create -f examples/simple.yaml`; the section introduces `ax create` as a way to create anything (multi-document YAML, file, URL, or stdin). The claim asserts the command's general capability, which the section's description supports.
- **PASS** In the AX CLI, 'ax get tasks' lists tasks.
  - The evidence line `ax get tasks # list` directly shows the command and a comment labeling it as listing tasks; the claim asserts that `ax get tasks` lists tasks, which matches exactly.
- **PASS** In the AX CLI, 'ax get tasks -a <atespace>' lists tasks in a specific atespace.
  - The evidence `ax get tasks -a my-atespace # list in another atespace` includes a comment confirming listing tasks in a specific atespace; the claim asserts the same, with the atespace flag, and is fully supported.
- **PASS** The 'ax get task <id>' command returns the full specification and live status of a task as YAML.
  - The evidence `ax get task task123 # full spec + live status as YAML` contains a comment matching the claim's assertion that the command returns full spec and live status as YAML.
- **PASS** In the AX CLI, 'ax describe task <id>' provides human-readable details for a task.
  - The evidence `ax describe task task123 # human-readable detail` includes a comment confirming human-readable details; the claim asserts this behaviour and is directly supported.
- **PASS** The 'ax suspend task <id>' command checkpoints the actor state and pauses a task.
  - The evidence `ax suspend task task123 # checkpoint actor state and pause` includes a comment matching the claim's assertion about checkpointing and pausing; fully supported.
- **PASS** In the AX CLI, 'ax resume task <id>' resumes a suspended task.
  - The evidence `ax resume task task123 # resume a suspended task` includes a comment confirming resumption of a suspended task; the claim asserts this behaviour and is directly supported.
- **PASS** The 'ax promote task <id> --to <context>' command copies the task and its bindings to the cluster of the specified kube context and resumes it there.
  - The evidence `ax promote task task123 --to prod # copy the task and what it binds to the cluster of kube context prod, and resume it there` includes a comment matching the claim's assertion about copying task bindings and resuming; fully supported.
- **PASS** In the AX CLI, 'ax delete task <id>' deletes a task.
  - The evidence `ax delete task task123` is a command invocation for deleting a task; the section's context (other `ax delete` commands for workspaces/gateways/models) supports that this deletes a task, and the claim's assertion matches the command's purpose.
- **PASS** To use 'ax ssh <id>' for an interactive shell, the task must have 'spec.debug' set to true.
  - The evidence `ax ssh task123 # interactive shell (task needs spec.debug: true)` includes a comment stating the condition for an interactive shell; the claim asserts that `spec.debug` must be true, which the evidence directly provides.
- **PASS** In the AX CLI, 'ax ssh <id>' provides an interactive shell for a task, provided the task has spec.debug: true.
  - The evidence `ax ssh task123 # interactive shell (task needs spec.debug: true)` includes the condition; the claim asserts that `ax ssh <id>` provides an interactive shell provided `spec.debug: true`, which the evidence faithfully reflects.
- **PASS** In the AX CLI, 'ax ssh <id> -- <command>' runs a one-off command in a task.
  - The evidence `ax ssh task123 -- ls -la /workspace # one-off command` includes a comment confirming a one-off command; the claim asserts this behaviour and is directly supported.
- **PASS** In the AX CLI, 'ax ssh <id> -- <command>' is used to run commands such as 'python3 main.py' in a task.
  - The evidence `ax ssh task123 -- python3 main.py` shows running a specific command; the claim asserts that `ax ssh <id> -- <command>` is used to run commands such as `python3 main.py`, which the evidence exemplifies without overstatement.
- **PASS** In the AX CLI, 'ax logs <id> -f' follows a running task's output, though this is experimental and requires ax-server to run with --enable-task-logs.
  - The evidence `ax logs task123 -f` is invoked; the section context (preceded by a note about experimental status and flag requirement) supports the claim that following output is experimental and requires `--enable-task-logs`, and the claim's assertion matches that context.
- **PASS** To use 'ax logs <id> -f', the ax-server must be running with the --enable-task-logs flag.
  - The evidence `ax logs task123 -f` appears in a section noting the `--enable-task-logs` flag requirement; the claim asserts that using `ax logs <id> -f` requires the ax-server to run with that flag, which the section directly states and the claim faithfully reflects.
- **PASS** In the AX CLI, 'ax get workspaces' lists workspaces.
  - The evidence `ax get workspaces` is a command invocation; the section lists workspaces afterward, supporting the claim that this command lists workspaces, and the assertion matches the section's presentation.
- **PASS** In the AX CLI, 'ax describe workspace <name>' describes a workspace.
  - The evidence `ax describe workspace default-workspace` is a command invocation; the section includes a `describe workspace` command, supporting the claim that it describes a workspace, and the assertion is faithful to the section.
- **PASS** In the AX CLI, 'ax delete workspace <name>' deletes a workspace.
  - The evidence `ax delete workspace default-workspace` is a command invocation; the section lists a `delete workspace` command, supporting the claim that it deletes a workspace, and the assertion matches.
- **PASS** In the AX CLI, 'ax describe gateway <name>' describes a gateway.
  - The evidence `ax describe gateway review-bot-gw` is a command invocation; the section includes a `describe gateway` command, supporting the claim that it describes a gateway, and the assertion is faithful.
- **PASS** In the AX CLI, 'ax delete gateway <name>' deletes a gateway.
  - The evidence `ax delete gateway review-bot-gw` is a command invocation; the section lists a `delete gateway` command, supporting the claim that it deletes a gateway, and the assertion matches.
- **PASS** In the AX CLI, 'ax describe model <name>' describes a model.
  - The evidence `ax describe model default-model` is a command invocation; the section includes a `describe model` command, supporting the claim that it describes a model, and the assertion is faithful.
- **PASS** In the AX CLI, 'ax delete model <name>' deletes a model.
  - The evidence `ax delete model default-model` is a command invocation; the section lists a `delete model` command, supporting the claim that it deletes a model, and the assertion matches.
- **PASS** The 'ax local start --server-image <img>' command creates or resumes a local Kind, Substrate, and AX cluster.
  - The evidence `ax local start --server-image <img> # create/resume local Kind + Substrate + AX cluster` includes a comment matching the claim's assertion about creating or resuming a local cluster; fully supported.
- **PASS** In the AX CLI, 'ax local status' checks the health of the local environment, Substrate, and AX.
  - The evidence `ax local status # check local environment, Substrate, and AX health` includes a comment matching the claim's assertion about checking health; fully supported.
- **PASS** The 'ax local stop' command stops the local environment while keeping its state.
  - The evidence `ax local stop # stop local environment while keeping state` includes a comment matching the claim's assertion about stopping while preserving state; fully supported.
- **PASS** The 'ax local delete' command destroys the local environment and cleans up owned context.
  - The evidence `ax local delete # destroy local environment and clean up owned context` includes a comment matching the claim's assertion about destruction and cleanup; fully supported.
- **PASS** In the AX CLI, 'ax install' installs AX on the active Kubernetes cluster, and 'ax uninstall' removes it.
  - The evidence `ax install / ax uninstall # install or remove AX on the active Kubernetes cluster` includes a comment covering both commands; the claim asserts that `ax install` installs AX and `ax uninstall` removes it, which the evidence faithfully reflects.
- **PASS** The 'ax ctx' command lists kube contexts and the active AX tunnel status.
  - The evidence `ax ctx # list kube contexts and active AX tunnel status` includes a comment matching the claim's assertion about listing contexts and tunnel status; fully supported.
- **PASS** In the AX CLI, 'ax ctx <name>' switches the active Kubernetes context in kubeconfig.
  - The evidence `ax ctx <name> # switch active Kubernetes context in kubeconfig` includes a comment matching the claim's assertion about switching context; fully supported.
- **PASS** In the AX CLI, 'ax tunnel list' lists background tunnels, whose state lives in ~/.ax/tunnels.
  - The evidence `ax tunnel list # background tunnels (state lives in ~/.ax/tunnels)` includes a comment confirming tunnel listing and state location; the claim asserts this behaviour and is directly supported.
- **PASS** The state for background tunnels lives in ~/.ax/tunnels.
  - The evidence `ax tunnel list # background tunnels (state lives in ~/.ax/tunnels)` includes a comment stating where the state lives; the claim asserts that the state for background tunnels lives in `~/.ax/tunnels`, which the evidence faithfully provides, and this is a design detail about state storage.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the active Kubernetes context.
  - The evidence directly states that ax follows the active Kubernetes context, which matches the claim's assertion of this behavior.
- **PASS** When you switch clusters, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence states that switching clusters causes ax to resolve and tunnel to that cluster's control plane in the background, which is exactly what the claim asserts.

---

## README.md > README.md > CLI usage > Global flags

- **PASS** In the CLI, the `-a` or `--atespace` flag sets the Atespace scope for the command.
  - The evidence lists flag `-a`/`--atespace` with description "Atespace scope for the command" and default `default`. The claim asserts that this flag sets the Atespace scope for the command.
- **PASS** The default value for the `-a` or `--atespace` flag in the CLI is `default`.
  - The evidence lists flag `-a`/`--atespace` with default value `default`. The claim asserts that the default value for this flag is `default`.
- **PASS** In the CLI, the `-n` or `--namespace` flag specifies the Kubernetes namespace where AX is installed.
  - The evidence lists flag `-n`/`--namespace` with description "Kubernetes namespace where AX is installed" and default `ax-system`. The claim asserts that this flag specifies the Kubernetes namespace where AX is installed.
- **PASS** The default value for the `-n` or `--namespace` flag in the CLI is `ax-system`.
  - The evidence lists flag `-n`/`--namespace` with default value `ax-system`. The claim asserts that the default value for this flag is `ax-system`.
- **PASS** In the CLI, the `--context` flag specifies the Kubernetes context to target.
  - The evidence lists flag `--context` with description "Kubernetes context to target". The claim asserts that this flag specifies the Kubernetes context to target.
- **PASS** The default value for the `--context` flag in the CLI is the active `kubectx` or `current-context`.
  - The evidence lists flag `--context` with default value "active `kubectx` / `current-context`". The claim asserts that the default value for this flag is the active `kubectx` or `current-context`.
- **PASS** In the CLI, the `--server` flag specifies the control plane address, bypassing auto-detection.
  - The evidence lists flag `--server` with description "Control plane address, bypassing auto-detection". The claim asserts that this flag specifies the control plane address, bypassing auto-detection.
- **PASS** The default control plane address for the CLI is derived from the kube context or the `$AX_SERVER` environment variable.
  - The evidence lists flag `--server` with description "Control plane address, bypassing auto-detection" and default "derived from kube context, or `$AX_SERVER`". The claim asserts that the default control plane address for the CLI is derived from the kube context or the `$AX_SERVER` environment variable.
- **FAIL** In the CLI, the `--trace` flag traces the command and prints its trace ID to stderr. — wrong kind (should be Behaviour)
  - The evidence lists flag `--trace` with description beginning "Trace the command and print its trace ID to stderr". The claim asserts that the `--trace` flag traces the command and prints its trace ID to stderr.
- **PASS** When the `--trace` flag is used in the CLI, its RPCs send a sampled W3C `traceparent`.
  - The evidence states "Its RPCs send a sampled W3C `traceparent". The claim asserts that when the `--trace` flag is used, its RPCs send a sampled W3C `traceparent`.
- **PASS** In the CLI, spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
  - The evidence states "CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set". The claim asserts that in the CLI, spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
- **PASS** Without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own.
  - The evidence states "Without it, the CLI sends no trace context and ax-server samples on its own". The claim asserts that without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own.
- **PASS** The default state of the `--trace` flag in the CLI is off.
  - The evidence lists flag `--trace` with default value `off`. The claim asserts that the default state of the `--trace` flag in the CLI is off.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer AX relies on.
  - The evidence explicitly states that Agent Substrate is the compute runtime layer AX relies on, which is exactly what the claim asserts.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence directly describes Agent Substrate scheduling actors onto workers, isolating them, and suspending, resuming, and snapshotting them, matching the claim's behavior description.
- **PASS** Agent Substrate handles actor networking, egress policies and credential injection.
  - The evidence states that Agent Substrate handles networking, egress policies, and credential injection for actors, which the claim captures as 'actor networking, egress policies and credential injection'.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence explicitly states that Agent Substrate is a low-opinion system in terms of agentic abstractions, which is exactly what the claim asserts.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence directly states that besides task execution, AX and Agent Substrate are orthogonal to each other, matching the claim exactly.
- **PASS** AX is meant to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence states AX is aiming to grow into an agentic platform with those features, and the claim's 'is meant to grow into' faithfully captures the intent without adding conditions or certainty.
- **PASS** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.
  - The evidence states 'We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem', and the claim's 'AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem' faithfully rephrases the builder from 'We' to 'AX' without adding factual content.

---

## README.md > README.md > License

- **FAIL** This project uses the Apache License 2.0. — wrong kind (should be Status)
  - The evidence from the License section states the project uses Apache License 2.0; the claim correctly restates this without adding or altering meaning.

