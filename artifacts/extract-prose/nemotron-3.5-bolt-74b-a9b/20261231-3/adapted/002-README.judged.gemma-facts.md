# Judgement — README.md

Extractor `nvidia-nemotron-3.5-bolt-74b-a9b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **FAIL** AX introduces major breaking changes prior to a stable release because AX is in heavy development and its core concepts, protocols, and specifications are being actively refined. — unfaithful, wrong kind (should be Status)
  - The evidence states that breaking changes are likely, whereas the claim asserts they will happen with certainty.
- **PASS** AX sandboxes the agentic task, wires up its workspace, and helps run it at scale.
  - The claim is a direct paraphrase of the text describing AX's actions.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The claim is a direct quote from the text defining AX.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence explicitly states that AX runs on Agent Substrate for sandboxed execution.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built to run millions of tasks per cluster.
- **PASS** For someone who has used Kubernetes, `ax` will feel similar to Kubernetes.
  - The claim accurately reflects the comparison made in the text.
- **PASS** In AX, a Gateway is a resource that allows egress to specified hostnames.
  - The provided YAML shows a Gateway resource with an egress configuration for hostnames.
- **PASS** In AX, a Workspace is a resource that holds a profile, a setup gateway, git repositories, and files.
  - The provided YAML shows a Workspace resource containing profile, setup (with gateway), git, and files.
- **PASS** In a Workspace, tasks that bind this Workspace and omit spec.profile use the Workspace's profile.
  - The comment in the Workspace YAML explicitly states this rule regarding the profile.
- **PASS** In a Workspace, setup can reach only the hosts the Workspace's gateway allows.
  - The comment in the Workspace YAML explicitly states this rule regarding gateway access.
- **PASS** In AX, a Task is a resource that declares a goal, binds to a workspace, and has a debug flag.
  - The provided YAML shows a Task resource containing a goal, workspace, and debug flag.
- **PASS** In a Task, the debug flag enables `ax ssh`.
  - The comment in the Task YAML explicitly states that the debug flag enables ax ssh.
- **FAIL** A user creates a task in AX by running `ax create -f task.yaml`. — unsupported
  - The quoted evidence does not contain the specific command `ax create -f task.yaml` used in the claim.
- **FAIL** A user resumes a task in AX by running `ax resume task test`. — unsupported
  - The quoted evidence does not contain the specific command `ax resume task test` used in the claim.
- **FAIL** A user looks over the agent's shoulder in AX by running `ax describe task test` or `ax ssh test -- ls -al /workspace`. — unsupported
  - The quoted evidence does not contain the specific commands used in the claim.

**Missed**
- AX uses the API version ax.io/v1alpha1.
- The profile in a Workspace specification defines a container image.

---

## README.md > README.md > Why?

- **FAIL** An agent is a new kind of workload that is neither a stateless microservice nor a run-to-completion batch job. — unsupported, unfaithful
  - The evidence only states that agents are a new kind of workload, while the claim includes additional details about what they are not.
- **FAIL** An agent is meant to accumulate state, to call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — unfaithful
  - The claim adds 'is meant to', which changes a descriptive fact about agents into a statement of purpose.
- **PASS** An agent needs strict isolation.
  - The evidence explicitly states that agents need strict isolation.
- **PASS** AX gives three small primitives that handle agent workloads declaratively.
  - The evidence confirms that AX provides three small primitives that handle the described tasks declaratively.
- **FAIL** For running untrusted agent code in an isolated sandbox with CPU/memory limits, AX gives Task. — unsupported, wrong kind (should be Purpose)
  - The evidence provided is only the table header and does not contain the specific mapping of the Task primitive.
- **FAIL** For pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm, AX gives Workspace. — unsupported, wrong kind (should be Purpose)
  - The evidence provided is only the table header and does not contain the specific mapping of the Workspace primitive.
- **FAIL** For configuring which LLM the platform itself uses, with credentials from a Kubernetes secret, AX gives Model. — unsupported, wrong kind (should be Purpose)
  - The evidence provided is only the table header and does not contain the specific mapping of the Model primitive.
- **FAIL** For deciding which hosts an agent can reach and injecting credentials without the agent ever seeing them, AX gives Gateway. — unsupported, wrong kind (should be Purpose)
  - The evidence provided is only the table header and does not contain the specific mapping of the Gateway primitive.
- **PASS** ax suspend pauses an idle agent and resumes it later with its /workspace intact.
  - The evidence directly describes the behavior of ax suspend and ax resume.
- **FAIL** ax resume resumes an idle agent paused by ax suspend with its /workspace intact. — unsupported
  - The evidence provided only lists the command names and does not describe their functionality or relationship.
- **PASS** ax ssh shells into a running agent to see what it is doing.
  - The evidence directly describes the functionality of the ax ssh command.
- **PASS** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.
  - The evidence matches the claim exactly.
- **FAIL** Task is meant to run untrusted agent code in an isolated sandbox with CPU and memory limits. — wrong kind (should be Purpose)
  - The evidence confirms the purpose of the Task primitive.
- **FAIL** Workspace is meant to pre-wire Git repos, MCP servers, and skill packages so that every agent starts warm. — wrong kind (should be Purpose)
  - The evidence confirms the purpose of the Workspace primitive.
- **FAIL** Model is meant to configure which LLM the platform itself uses, with credentials from a Kubernetes secret. — wrong kind (should be Purpose)
  - The evidence confirms the purpose of the Model primitive.
- **FAIL** Gateway is meant to decide which hosts an agent can reach. — wrong kind (should be Purpose)
  - The evidence confirms the purpose of the Gateway primitive regarding host reachability.
- **FAIL** Gateway is meant to inject credentials without the agent ever seeing them. — wrong kind (should be Purpose)
  - The evidence confirms the purpose of the Gateway primitive regarding credential injection.

---

## README.md > README.md > Quick start > 1. Install AX

- **PASS** AX is installed by downloading and executing the install script from the latest AX release on GitHub.
  - The evidence shows a command that downloads and executes a script from the latest GitHub release, which the claim correctly describes as the installation method.
- **FAIL** The AX bin directory under the home directory is added to PATH so the ax command is available. — unfaithful
  - While the evidence shows the PATH modification, the claim adds a reason (to make the ax command available) that is not explicitly stated in the text.
- **PASS** On v0.4.0 of AX, ax apply replaces ax create where the documentation says ax create.
  - The evidence provides a specific instruction for version 0.4.0, which the claim accurately reflects.
- **PASS** AX Studio is an alternative to the AX CLI for setting up AX on a computer and starting tasks from a local app.
  - The evidence suggests using AX Studio as a UI-based alternative to the CLI for setting up AX and starting tasks, which the claim asserts.

---

## README.md > README.md > Quick start > 2. Start AX

- **PASS** On an existing cluster for AX, the worker pool definition at https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml is applied with kubectl apply -f.
  - The evidence provides the exact command mentioned in the claim, confirming that the specified URL is applied using kubectl.

**Missed**
- AX can be started locally using the command `ax local start`.
- On an existing cluster with Agent Substrate, the command `ax install` is used to start AX.

---

## README.md > README.md > Quick start > Run your first task

- **PASS** In AX, a task is created by piping the remote YAML manifest from https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml into the ax create command with the -f flag.
  - The evidence shows a command that uses curl to pipe a manifest into ax create, which matches the claim's description of how to create a task.
- **PASS** In AX, a new task starts in the Suspended state.
  - The evidence explicitly states that new tasks start in the Suspended state.
- **PASS** In AX, resuming a task schedules the actor and starts it.
  - The evidence's comment explains that resuming a task schedules the actor and starts it.
- **PASS** In AX, a reader pokes around inside a task's sandbox by running the ax ssh command for the task followed by a shell command.
  - The evidence shows the ax ssh command being used with a shell command and includes a comment about poking around in the sandbox.
- **PASS** In AX, suspending a task checkpoints and pauses it.
  - The evidence's comment states that suspending a task performs a checkpoint and pause.
- **PASS** In AX, resuming a suspended task restarts the command on the saved /workspace.
  - The evidence's comment confirms that resuming a task restarts the command on the saved workspace.
- **PASS** In AX, the first resume of a task waits for the workspace to initialize by cloning its git repos, so it can take a while.
  - The evidence states that the first resume waits for workspace initialization via git cloning and can take time.
- **FAIL** In AX, when the CLI gives up on a task, the task keeps coming up in the background, and `ax get tasks` tells the reader where it is. — not atomic, wrong kind (should be Behaviour)
  - The claim is not atomic because it combines the behavior of the task when the CLI fails with the function of the ax get tasks command, and its kind should be Behaviour rather than Status.
- **PASS** In AX, every task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
  - The evidence directly states the rules for how a task's image and name are determined.

**Missed**
- The `ax get tasks` command displays the NAME, ATESPACE, STATE, ACTOR, and AGE of tasks.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images are published from the agentexecutor/images repository.
  - The evidence specifies the source of the image publication, which matches the claim's assertion about the repository.
- **PASS** Antigravity is a ready-to-run agent image.
  - The evidence uses Antigravity as an example of a ready-to-run agent image, which the claim correctly asserts.
- **FAIL** Each agent image's README contains a complete Gateway and Task manifest. — wrong kind (should be Design)
  - The evidence specifies the contents of the README, which the claim correctly asserts.

---

## README.md > README.md > Documentation

- **PASS** In README.md > README.md > Documentation, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The claim accurately captures the purpose of the Quickstart guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Local Installer guide is for walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The claim accurately captures the purpose of the Local Installer guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The claim accurately captures the purpose of the AX Studio guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Concepts guide is for learning what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The claim accurately captures the purpose of the Concepts guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Manifests guide is for writing your own YAML, with an annotated example of every kind.
  - The claim accurately captures the purpose of the Manifests guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Sandbox guide is for seeing what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
  - The claim accurately captures the purpose of the Sandbox guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Runners guide is for understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
  - The claim accurately captures the purpose of the Runners guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Sessions guide is for associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The claim accurately captures the purpose of the Sessions guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Networking guide is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The claim accurately captures the purpose of the Networking guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The claim accurately captures the purpose of the Observability guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Architecture guide is for understanding how the control plane fits together, plus the API reference.
  - The claim accurately captures the purpose of the Architecture guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The claim accurately captures the purpose of the Development guide as described in the documentation table.
- **PASS** In README.md > README.md > Documentation, the Roadmap guide is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The claim accurately captures the purpose of the Roadmap guide as described in the documentation table.

---

## README.md > README.md > CLI usage

- **PASS** In README.md > README.md > CLI usage, ax talks to the control plane over gRPC.
  - The evidence directly confirms that ax uses gRPC to communicate with the control plane.
- **FAIL** ax is deliberately kubectl-shaped so that its create, get, describe, and delete verbs match kubectl. — unsupported, unfaithful, wrong kind (should be Design)
  - While the evidence describes the shape of ax, it does not state the purpose or intention 'so that' the verbs match kubectl.
- **PASS** ax has create, get, describe, delete, plus a few agent-specific verbs.
  - The evidence lists the specific verbs that define the kubectl-shaped interface of ax.

---

## README.md > README.md > CLI usage > Everyday commands

- **PASS** In the CLI usage of Everyday commands, ax create creates anything as multi-document YAML, a file, a URL, or stdin.
  - The comment explicitly states the different types of content ax create can create.
- **PASS** In the CLI usage of Everyday commands, ax get tasks lists tasks.
  - The comment explicitly describes the command's purpose as 'list'.
- **PASS** In the CLI usage of Everyday commands, ax get tasks -a my-atespace lists tasks in another atespace.
  - The comment explicitly describes the command's purpose as listing in another atespace.
- **PASS** In the CLI usage of Everyday commands, ax get task task123 returns the full spec and live status of the task as YAML.
  - The comment describes the output as the full spec and live status as YAML.
- **PASS** In the CLI usage of Everyday commands, ax describe task task123 returns human-readable details of the task.
  - The comment explicitly describes the output as 'human-readable detail'.
- **PASS** In the CLI usage of Everyday commands, ax suspend task task123 checkpoints actor state and pauses the task.
  - The comment describes the action of checkpointing and pausing.
- **PASS** In the CLI usage of Everyday commands, ax resume task task123 resumes a suspended task.
  - The comment explicitly states the command resumes a suspended task.
- **PASS** In the CLI usage of Everyday commands, ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there.
  - The comment describes the command's action of copying, binding, and resuming in a specific context.
- **PASS** In the CLI usage of Everyday commands, ax delete task task123 deletes the task.
  - The command name 'delete task' implies the deletion of a task.
- **PASS** In the CLI usage of Everyday commands, ax ssh task123 opens an interactive shell into the running sandbox of the task.
  - The section header and comment indicate it provides an interactive shell into the sandbox.
- **PASS** In the CLI usage of Everyday commands, ax ssh task123 requires the task to have spec.debug set to true.
  - The comment explicitly states the requirement for 'spec.debug: true'.
- **PASS** In the CLI usage of Everyday commands, ax ssh task123 -- ls -la /workspace runs the one-off command ls -la /workspace into the running sandbox of the task.
  - The command and its section header indicate it runs a one-off command in the sandbox.
- **PASS** In the CLI usage of Everyday commands, ax ssh task123 -- python3 main.py runs the command python3 main.py into the running sandbox of the task.
  - The command syntax and section context support running a command in the sandbox.
- **PASS** In the CLI usage of Everyday commands, ax logs task123 -f follows a running task's output.
  - The section header describes the command as following a running task's output.
- **PASS** In the CLI usage of Everyday commands, ax get workspaces lists workspaces.
  - The command name 'get workspaces' implies listing them.
- **PASS** In the CLI usage of Everyday commands, the default workspace is named default-workspace, belongs to atespace default, has 1 git-repository, and has 1 MCP-server.
  - The output table provides all the attributes listed in the claim.
- **PASS** In the CLI usage of Everyday commands, ax describe workspace default-workspace returns details of the default-workspace.
  - The command name implies describing the workspace.
- **PASS** In the CLI usage of Everyday commands, ax delete workspace default-workspace deletes the default-workspace.
  - The command name implies deleting the workspace.
- **PASS** In the CLI usage of Everyday commands, the review-bot-gw gateway is named review-bot-gw, belongs to atespace default, and has 3 egress-rules.
  - The output table provides all the attributes listed in the claim.
- **PASS** In the CLI usage of Everyday commands, ax describe gateway review-bot-gw returns details of the review-bot-gw gateway.
  - The command name implies describing the gateway.
- **PASS** In the CLI usage of Everyday commands, ax delete gateway review-bot-gw deletes the review-bot-gw gateway.
  - The command name implies deleting the gateway.
- **PASS** In the CLI usage of Everyday commands, the default-model is named default-model, belongs to atespace default, is provided by google, and has model gemini-3.8-flash.
  - The output table provides all the attributes listed in the claim.
- **PASS** In the CLI usage of Everyday commands, ax describe model default-model returns details of the default-model.
  - The command name implies describing the model.
- **PASS** In the CLI usage of Everyday commands, ax delete model default-model deletes the default-model.
  - The command name implies deleting the model.
- **PASS** In the CLI usage of Everyday commands, ax local status checks the local environment, Substrate, and AX health.
  - The comment explicitly lists what the status command checks.
- **PASS** In the CLI usage of Everyday commands, ax local stop stops the local environment while keeping its state.
  - The comment explicitly describes stopping the environment while keeping state.
- **PASS** In the CLI usage of Everyday commands, ax local delete destroys the local environment and cleans up its owned context.
  - The comment explicitly describes destroying the environment and cleaning up context.
- **PASS** In the CLI usage of Everyday commands, ax install installs AX on the active Kubernetes cluster.
  - The comment describes installing AX on the active Kubernetes cluster.
- **PASS** In the CLI usage of Everyday commands, ax uninstall removes AX from the active Kubernetes cluster.
  - The comment describes removing AX on the active Kubernetes cluster.
- **PASS** In the CLI usage of Everyday commands, ax ctx lists the kube contexts and the active AX tunnel status.
  - The comment explicitly describes what the command lists.
- **PASS** In the CLI usage of Everyday commands, ax ctx <name> switches the active Kubernetes context in kubeconfig to the named context.
  - The comment explicitly describes switching the active Kubernetes context.
- **PASS** In the CLI usage of Everyday commands, ax tunnel list lists background tunnels whose state lives in ~/.ax/tunnels.
  - The comment explicitly describes the command as listing background tunnels and where their state lives.

**Missed**
- ax local start --server-image <img> creates or resumes a local Kind, Substrate, and AX cluster.
- ax tunnel stop stops background tunnels.
- ax version displays the version.
- ax logs requires ax-server to run with --enable-task-logs.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** ax follows the active Kubernetes context.
  - The claim is a direct and faithful restatement of the provided evidence.
- **PASS** When the Kubernetes context changes, ax resolves and tunnels to that cluster's control plane in the background.
  - The claim accurately describes the consequence of switching clusters as stated in the evidence.

**Missed**
- ax can target a specific context without switching the active one using the --context flag.

---

## README.md > README.md > CLI usage > Global flags

- **PASS** In the CLI, the `-n` or `--namespace` flag selects the Kubernetes namespace where AX is installed, defaulting to `ax-system`.
  - The evidence describes the purpose and default value of the flag, which the claim correctly captures.
- **FAIL** In the CLI, the `--context` flag targets the active `kubectx` or the `current-context`. — unfaithful
  - The claim asserts that the flag targets the active context, but the evidence states this is only the default value, implying other contexts can be targeted.
- **PASS** In the CLI, the `--server` flag uses the control-plane address derived from the kube context or `$AX_SERVER`, bypassing auto-detection.
  - The claim correctly combines the description and default value of the --server flag.
- **FAIL** In the CLI, when `--trace` is set, tracing traces the command and prints its trace ID to stderr; the CLI's RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. — not atomic
  - The claim accurately reflects the information provided for the --trace flag but combines multiple distinct functional details into a single assertion.
- **PASS** In the CLI, when `--trace` is not set, the CLI sends no trace context and ax-server samples on its own.
  - The claim correctly describes the behavior when the --trace flag is not used.

**Missed**
- The `-a` or `--atespace` flag sets the Atespace scope for the command, defaulting to `default`.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence directly states that Agent Substrate is the compute runtime layer for AX.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence explicitly lists the scheduling, isolation, and state management functions performed by the substrate.
- **PASS** Agent Substrate handles actors' networking, egress policies and credential injection.
  - The evidence confirms that the substrate handles networking, egress policies, and credential injection.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence directly states that the system is low-opinion regarding agentic abstractions.
- **FAIL** Besides task execution, AX and Agent Substrate are orthogonal to each other. — wrong kind (should be Design)
  - The evidence describes the relationship between AX and the substrate as orthogonal (excluding task execution), which is an architectural design description rather than a rule.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence describes AX's goal to expand its coverage to various agentic platform features.
- **PASS** We are building AX at Google as our portable agentic platform.
  - The evidence confirms that AX is being developed at Google to serve as a portable platform.
- **PASS** AX is meant to run the same way inside Google, on customer clusters, and on-prem.
  - The evidence specifies that the platform (AX) is intended to run consistently across Google, customer clusters, and on-prem environments.

---

## README.md > README.md > License

- **FAIL** The README's project uses the Apache License 2.0. — wrong kind (should be Status)
  - The evidence states the name of the license, which implies the project's licensing status, making the claim sound.
- **FAIL** In the README, the details of the Apache License 2.0 are found in LICENSE. — wrong kind (should be Behaviour)
  - The evidence provides a direction to find more information in the LICENSE file, which the claim accurately reflects.

