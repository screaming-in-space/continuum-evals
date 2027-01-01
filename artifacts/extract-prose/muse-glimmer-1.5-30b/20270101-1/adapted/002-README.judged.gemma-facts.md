# Judgement — README.md

Extractor `muse-glimmer-1.5-30b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence directly states that AX and its features are in heavy development.
- **PASS** In AX, core concepts, protocols, and specifications are being actively refined.
  - The evidence explicitly states that core concepts, protocols, and specifications are being actively refined.
- **FAIL** AX will likely introduce major breaking changes prior to a stable release. — wrong kind (should be Intent)
  - The evidence mentions the likelihood of breaking changes, but this describes the project's development trajectory rather than the software's functional behaviour.
- **PASS** In AX, an agentic task is declared with workspaces and model specifications.
  - The evidence describes the components used to declare an agentic task.
- **PASS** AX sandboxes an agentic task, wires up the agentic task's workspace, and helps run the agentic task at scale.
  - The evidence explicitly describes AX's functions regarding sandboxing, workspace wiring, and scaling.
- **PASS** AX is a highly efficient, declarative orchestrator.
  - The evidence provides a direct description that functions as a definition for AX.
- **PASS** AX is for running millions of autonomous agent workloads in a cluster.
  - The evidence describes the purpose of AX (to run autonomous agent workloads in a cluster).
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence states that AX runs on top of Agent Substrate.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built for millions of tasks per cluster.
- **FAIL** If you have used Kubernetes, `ax` will feel similar. — wrong kind (should be Status)
  - The evidence provides a comparison to Kubernetes, but this is a description of the tool's current status/feel rather than a definition of the term AX.

**Missed**
- AX uses the ax.io/v1alpha1 API version.
- AX defines Gateway, Workspace, and Task kinds.
- Setting 'debug: true' in a task specification enables 'ax ssh'.
- The 'ax' CLI provides commands to create, resume, describe, and ssh into tasks.

---

## README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The evidence directly states the claim.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence directly states what agents are not.
- **PASS** Agents accumulate state.
  - The evidence explicitly mentions that agents accumulate state.
- **PASS** Agents need strict isolation.
  - The evidence explicitly states that agents need strict isolation.
- **PASS** Agents call out to model APIs and tool servers.
  - The evidence explicitly mentions that agents call out to model APIs and tool servers.
- **PASS** Agents can burn money in a loop if nobody is watching.
  - The evidence explicitly states the risk of burning money in a loop.
- **PASS** AX gives you three small primitives that handle agent workloads declaratively.
  - The evidence states that AX provides three primitives to handle those workload aspects declaratively.
- **PASS** In AX, `Task` runs untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The evidence links the description of running untrusted code in a sandbox to the `Task` primitive.
- **PASS** In AX, `Workspace` pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
  - The evidence links the description of pre-wiring repos and servers to the `Workspace` primitive.
- **PASS** In AX, `Model` configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The evidence links the description of LLM configuration and credentials to the `Model` primitive.
- **PASS** In AX, `Gateway` decides which hosts an agent can reach.
  - The evidence contains the information about host reachability within the `Gateway` description.
- **PASS** In AX, `Gateway` injects credentials without the agent ever seeing them.
  - The evidence contains the information about credential injection within the `Gateway` description.
- **PASS** In AX, `ax suspend` pauses an idle agent and `ax resume` resumes the agent later with the agent's `/workspace` intact.
  - The evidence links the specific commands to the described actions of pausing and resuming.
- **PASS** In AX, `ax ssh` shells into a running agent to see what the agent is doing.
  - The evidence links the `ax ssh` command to the action of shelling into a running agent.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
  - The evidence explicitly states that everything is expressed as `ax.io/v1alpha1` manifests.
- **PASS** In AX, everything is created with a single command.
  - The evidence explicitly states that everything is created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

- **PASS** On `v0.4.0`, AX requires using `ax apply` where the docs say `ax create`.
  - The evidence provides an instruction for version 0.4.0, which the claim correctly interprets as a requirement.
- **FAIL** AX Studio can be used to set up AX on a computer and to start tasks from a local app instead of using the CLI below. — wrong kind (should be Purpose)
  - The evidence describes the functionality of AX Studio, which the claim accurately summarizes.

**Missed**
- AX is installed by running a curl command that executes a script from a GitHub URL.
- The directory $HOME/.ax/bin must be added to the PATH.

---

## README.md > README.md > Quick start > Run your first task

- **PASS** The first resume also waits for the workspace to initialize by cloning the workspace's git repos, so the first resume can take a while.
  - The evidence directly states that the first resume waits for workspace initialization via git cloning and may take time.
- **PASS** If the CLI gives up first, the task keeps coming up in the background.
  - The evidence confirms that if the CLI gives up, the task continues in the background.
- **PASS** `ax get tasks` tells you where the task is.
  - The evidence states that `ax get tasks` provides the location/status of the task in the background.
- **PASS** Every Task runs an image pinned by digest.
  - The evidence explicitly states every task runs an image pinned by digest.
- **PASS** The image every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
  - The evidence specifies the possible sources for the task image name.

**Missed**
- New tasks start in the Suspended state.
- The `ax resume` command schedules the actor and starts it.
- The `ax suspend` command checkpoints and pauses a task.
- Resuming a task restarts the command on the saved workspace.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
  - The claim is a direct transcription of the provided evidence.
- **PASS** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
  - The claim correctly uses the context from the first sentence to provide a complete subject for the statement.

---

## README.md > README.md > Documentation

- **PASS** The Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The claim correctly restates the purpose of the Quickstart guide as described in the table.
- **PASS** The Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The claim correctly restates the purpose of the Local Installer guide as described in the table.
- **PASS** The AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
  - The claim correctly restates the purpose of the AX Studio guide as described in the table.
- **PASS** The Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The claim correctly restates the purpose of the Concepts guide as described in the table.
- **PASS** The Manifests guide is read to write your own YAML, with an annotated example of every kind.
  - The claim correctly restates the purpose of the Manifests guide as described in the table.
- **PASS** The Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
  - The claim correctly restates the purpose of the Sandbox guide as described in the table.
- **PASS** The Runners guide is read to understand the contract between the control plane and the task container, and build your own runner image to replace the default.
  - The claim correctly restates the purpose of the Runners guide as described in the table.
- **PASS** The Sessions guide is read to associate multi-turn tasks with one `sessionId`, and bring your own session storage.
  - The claim correctly restates the purpose of the Sessions guide as described in the table.
- **PASS** The Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The claim correctly restates the purpose of the Networking guide as described in the table.
- **PASS** The Observability guide is read to collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The claim correctly restates the purpose of the Observability guide as described in the table.
- **PASS** The Architecture guide is read to understand how the control plane fits together, plus the API reference.
  - The claim correctly restates the purpose of the Architecture guide as described in the table.
- **PASS** The Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
  - The claim correctly restates the purpose of the Development guide as described in the table.
- **PASS** The Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The claim correctly restates the purpose of the Roadmap guide as described in the table.

---

## README.md > README.md > CLI usage

- **PASS** `ax` talks to the control plane over gRPC.
  - The evidence directly states the protocol used by `ax` to communicate with the control plane.
- **PASS** `ax` is deliberately `kubectl`-shaped.
  - The evidence explicitly describes the intended structural shape of the CLI.
- **PASS** `ax` provides the verbs `create`, `get`, `describe`, and `delete`, plus a few agent-specific verbs.
  - The evidence lists the specific verbs that the CLI provides.

---

## README.md > README.md > CLI usage > Everyday commands

- **PASS** ax create can create anything from multi-document YAML, a file, a URL, or stdin.
  - The evidence explicitly states that ax create can handle all those formats, and the claim accurately reflects this.
- **PASS** ax create -f examples/simple.yaml creates from the file examples/simple.yaml.
  - The command example shows the -f flag being used with a file path, supporting the claim.
- **PASS** ax get tasks lists tasks.
  - The comment next to the command explicitly says 'list', supporting the claim.
- **PASS** ax get tasks -a my-atespace lists tasks in another atespace.
  - The comment next to the command explicitly says 'list in another atespace', supporting the claim.
- **PASS** ax get task task123 shows the full spec and live status as YAML.
  - The comment next to the command states it provides the full spec and live status as YAML, matching the claim.
- **PASS** ax describe task task123 shows human-readable detail about the task.
  - The comment next to the command states it provides human-readable detail, supporting the claim.
- **PASS** ax suspend task task123 checkpoints actor state.
  - The comment next to the command states it checkpoints actor state, supporting the claim.
- **PASS** ax suspend task task123 pauses the task.
  - The comment next to the command states it pauses, supporting the claim.
- **PASS** ax resume task task123 resumes a suspended task.
  - The comment next to the command states it resumes a suspended task, supporting the claim.
- **PASS** ax promote task task123 --to prod copies, to the cluster of kube context prod, the task and what the task binds to.
  - The comment confirms the command copies the task and what it binds to the specified kube context, supporting the claim.
- **PASS** ax promote task task123 --to prod resumes the task in the cluster of kube context prod after copying the task.
  - The comment confirms the command resumes the task at the target location, supporting the claim.
- **PASS** ax delete task task123 deletes the task identified as task123.
  - The command 'ax delete task task123' clearly asserts the deletion of that specific task.
- **PASS** ax ssh task123 opens an interactive shell.
  - The comment next to the command explicitly says 'interactive shell', supporting the claim.
- **PASS** The task needs spec.debug: true to use ax ssh task123.
  - The comment in the evidence explicitly states that the task needs spec.debug: true for the ssh command to work.
- **PASS** ax ssh task123 -- ls -la /workspace runs the one-off command ls -la /workspace.
  - The command example shows passing a one-off command, supporting the claim.
- **PASS** ax ssh task123 -- python3 main.py runs the one-off command python3 main.py.
  - The command example shows passing a one-off command, supporting the claim.
- **PASS** ax logs task123 -f follows the output of a running task.
  - The comment describes the command as following a running task's output, supporting the claim.
- **PASS** ax logs task123 -f is experimental.
  - The comment explicitly labels the feature as 'experimental', supporting the claim.
- **PASS** ax-server must run with --enable-task-logs for ax logs task123 -f to follow task output.
  - The comment explicitly states the requirement for ax-server to run with the specific flag, supporting the claim.
- **FAIL** In Everyday commands, workspaces, gateways, and models follow the same pattern as tasks. — wrong kind (should be Design)
  - The comment explicitly states that workspaces, gateways, and models follow the same pattern, supporting the claim.
- **PASS** ax get workspaces lists workspaces.
  - The command 'ax get workspaces' implies listing workspaces, and the pattern mentioned in the text supports this.
- **PASS** ax describe workspace default-workspace shows human-readable detail about the workspace.
  - Given the pattern established in the text, the describe command for a workspace provides details, supporting the claim.
- **PASS** ax delete workspace default-workspace deletes the workspace.
  - The command 'ax delete workspace default-workspace' clearly implies deleting the specified workspace.
- **PASS** ax describe gateway review-bot-gw shows human-readable detail about the gateway.
  - Given the pattern established in the text, the describe command for a gateway provides details, supporting the claim.
- **PASS** ax delete gateway review-bot-gw deletes the gateway.
  - The command 'ax delete gateway review-bot-gw' clearly implies deleting the specified gateway.
- **PASS** ax describe model default-model shows human-readable detail about the model.
  - Given the pattern established in the text, the describe command for a model provides details, supporting the claim.
- **PASS** ax delete model default-model deletes the model.
  - The command 'ax delete model default-model' clearly implies deleting the specified model.
- **PASS** ax local start --server-image <img> creates or resumes a local Kind + Substrate + AX cluster.
  - The comment explicitly says the command creates or resumes the local cluster, supporting the claim.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The comment explicitly states the command checks the local environment, Substrate, and AX health, supporting the claim.
- **PASS** ax local stop stops the local environment while keeping state.
  - The comment explicitly says it stops the local environment while keeping state, supporting the claim.
- **PASS** ax local delete destroys the local environment and cleans up the owned context.
  - The comment explicitly says it destroys the local environment and cleans up the context, supporting the claim.
- **PASS** ax install installs AX on the active Kubernetes cluster.
  - The comment states 'install or remove AX on the active Kubernetes cluster', supporting the 'install' claim.
- **PASS** ax uninstall removes AX on the active Kubernetes cluster.
  - The comment states 'install or remove AX on the active Kubernetes cluster', supporting the 'uninstall' claim.
- **PASS** ax ctx lists kube contexts and active AX tunnel status.
  - The comment explicitly states it lists kube contexts and active AX tunnel status, supporting the claim.
- **PASS** ax ctx <name> switches the active Kubernetes context in kubeconfig.
  - The comment explicitly states it switches the active Kubernetes context, supporting the claim.
- **PASS** ax tunnel list lists background tunnels.
  - The command 'ax tunnel list' is described by its context as listing background tunnels, supporting the claim.
- **PASS** Background tunnel state lives in ~/.ax/tunnels.
  - The comment explicitly states that state lives in ~/.ax/tunnels, supporting the claim.

**Missed**
- The command 'ax tunnel stop' stops background tunnels.
- The command 'ax version' shows the version of the CLI.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context, making the claim sound.
- **PASS** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence describes how `ax` reacts when clusters are switched, matching the claim.

**Missed**
- Users can target a specific context without switching the active Kubernetes context using the `--context` flag.

---

## README.md > README.md > CLI usage > Global flags

- **FAIL** The `-a`, `--atespace` CLI global flag sets the Atespace scope for the command. — wrong kind (should be Purpose)
  - The evidence describes the purpose of the flag, while the claim asserts its function.
- **FAIL** The default value of the `-a`, `--atespace` CLI global flag is `default`. — wrong kind (should be Status)
  - The evidence explicitly states the default value of the flag.
- **FAIL** The `-n`, `--namespace` CLI global flag specifies the Kubernetes namespace where AX is installed. — wrong kind (should be Purpose)
  - The evidence describes the purpose of the flag, while the claim asserts its function.
- **FAIL** The default value of the `-n`, `--namespace` CLI global flag is `ax-system`. — wrong kind (should be Status)
  - The evidence explicitly states the default value of the flag.
- **FAIL** The `--context` CLI global flag specifies the Kubernetes context to target. — wrong kind (should be Purpose)
  - The evidence describes the purpose of the flag, while the claim asserts its function.
- **FAIL** The default value of the `--context` CLI global flag is the active `kubectx` / `current-context`. — wrong kind (should be Status)
  - The evidence explicitly states the default value of the flag.
- **FAIL** The `--server` CLI global flag specifies the control plane address, bypassing auto-detection. — wrong kind (should be Purpose)
  - The evidence describes the purpose of the flag, while the claim asserts its function.
- **FAIL** The default value of the `--server` CLI global flag is derived from kube context, or `$AX_SERVER`. — wrong kind (should be Status)
  - The evidence explicitly states the default value of the flag.
- **FAIL** The `--trace` CLI global flag traces the command and prints its trace ID to stderr. — wrong kind (should be Purpose)
  - The evidence describes the primary function of the flag.
- **PASS** When `--trace` is used, the CLI's RPCs send a sampled W3C `traceparent`.
  - The evidence describes a specific behavior of the flag when enabled.
- **PASS** With `--trace`, the CLI's spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
  - The evidence describes the conditional behavior and dependency of the flag.
- **PASS** Without `--trace`, the CLI sends no trace context.
  - The evidence describes the behavior of the CLI when the flag is not used.
- **PASS** Without `--trace`, ax-server samples on its own.
  - The evidence describes the behavior of the server when the flag is not used.
- **FAIL** The default value of the `--trace` CLI global flag is off. — wrong kind (should be Status)
  - The evidence explicitly states the default value of the flag.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer AX relies on.
  - The evidence directly defines Agent Substrate's role in relation to AX.
- **PASS** Agent Substrate schedules actors onto workers.
  - The evidence explicitly states this specific scheduling behavior.
- **PASS** Agent Substrate isolates actors.
  - The evidence explicitly states this isolation behavior.
- **PASS** Agent Substrate suspends, resumes and snapshots actors.
  - The evidence explicitly states these lifecycle management behaviors.
- **PASS** Agent Substrate also handles actors' networking.
  - The evidence explicitly states that it handles networking for the actors.
- **PASS** Agent Substrate also handles actors' egress policies.
  - The evidence explicitly states that it handles egress policies for the actors.
- **PASS** Agent Substrate also handles actors' credential injection.
  - The evidence explicitly states that it handles credential injection for the actors.
- **FAIL** Agent Substrate is a low-opinion system in terms of agentic abstractions. — wrong kind (should be Status)
  - The claim describes a current property of the system rather than defining a term.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence explicitly describes the architectural relationship between the two systems.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence explicitly states the long-term goal and direction for AX.
- **PASS** AX is being built at Google as a portable agentic platform.
  - The evidence describes how AX is being constructed and its intended nature.
- **PASS** AX runs the same way inside Google, on customer clusters, and on-prem.
  - The evidence describes how the system operates across different environments.

---

## README.md > README.md > License

- **FAIL** README.md states that the license is Apache License 2.0. — wrong kind (should be Status)
  - The evidence directly names the license, and the claim correctly attributes this statement to the README.md.
- **PASS** The LICENSE file contains the details of Apache License 2.0.
  - The evidence directs the reader to the LICENSE file for more information, supporting the claim that it contains the license details.

