# Judgement — README.md

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The claim directly restates the description of AX provided in the text.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
  - The claim directly restates how AX is built and what it runs on.
- **PASS** If you have used Kubernetes, `ax` will feel similar.
  - The claim directly restates the comparison to Kubernetes.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - This is a duplicate of claim 1.
- **PASS** AX allows users to declare an agentic task with workspaces and model specifications.
  - The claim accurately summarizes the capability described in the bold text.
- **PASS** AX sandboxes the task, wires up its workspace, and helps running it at scale.
  - The claim restates the specific functions AX performs for a task.
- **PASS** AX and several of its features are in heavy development, and the project will likely introduce major breaking changes prior to a stable release.
  - The claim combines the warning header and the body text regarding development status and breaking changes.
- **PASS** AX and several of its features are in heavy development, and the project will likely introduce major breaking changes prior to a stable release.
  - This is a duplicate of claim 7.
- **PASS** AX is actively refining its core concepts, protocols, and specifications.
  - The claim accurately attributes the ongoing refinement mentioned in the text to AX.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
  - This is a duplicate of claim 2.
- **PASS** If you have used Kubernetes, `ax` will feel similar.
  - This is a duplicate of claim 3.
- **PASS** AX allows users to declare an agentic task with workspaces and model specifications.
  - This is a duplicate of claim 5.
- **PASS** Users can create the task, resume it, and look over the agent's shoulder.
  - The claim restates the user actions described in the text, clarifying the pronoun 'it'.
- **PASS** Users create a task in AX with the command `ax create -f task.yaml`.
  - The claim correctly identifies the command used to create a task from the provided code snippet.
- **PASS** A Gateway resource in AX has an egress field that allows HTTPS hostnames, for example github.com.
  - The claim correctly describes the structure of a Gateway resource as shown in the YAML.
- **PASS** A Workspace resource in AX has a profile field for the agent image, a setup field that references a Gateway and Git repository, and a files field for initial content.
  - The claim accurately summarizes the fields present in the Workspace resource YAML.
- **PASS** A Task resource in AX has a goal field with text, a workspace field that references a name, and a debug field that enables SSH.
  - The claim accurately summarizes the fields present in the Task resource YAML.
- **PASS** AX is in heavy development.
  - The claim is a subset of the information in the warning box.
- **PASS** The AX team is actively refining core concepts, protocols, and specifications.
  - The claim attributes the refinement process described in the warning box to the AX team.

**Missed**
- Users can resume a task using the command `ax resume task <name>`.
- Users can describe a task using the command `ax describe task <name>`.
- Users can SSH into a task using the command `ax ssh <name>`.
- AX resources use the `ax.io/v1alpha1` API version.

---

## README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The claim directly matches the provided evidence.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The claim directly matches the provided evidence, correctly substituting the pronoun 'They' for the subject 'Agents'.
- **FAIL** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. — not atomic
  - The evidence supports all parts of the claim, but the claim bundles four distinct characteristics into one assertion.
- **FAIL** AX gives you three small primitives that handle all of that declaratively. — not standalone
  - The claim matches the evidence, but it is not standalone because 'all of that' refers to a previous sentence.
- **PASS** The Task primitive runs untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The claim correctly identifies the purpose of the Task primitive based on the table's description.
- **PASS** The Workspace primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
  - The claim correctly identifies the purpose of the Workspace primitive based on the table's description.
- **PASS** The Model primitive configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The claim correctly identifies the purpose of the Model primitive based on the table's description.
- **PASS** The Gateway primitive decides which hosts an agent can reach, and injects credentials without the agent ever seeing them.
  - The claim correctly identifies the purpose of the Gateway primitive based on the table's description.
- **PASS** ax suspend and ax resume pause an idle agent and resume it later with its /workspace intact.
  - The claim correctly describes the behavior of the specified commands based on the table.
- **PASS** ax ssh shells into a running agent to see what it is doing.
  - The claim correctly describes the behavior of the ax ssh command based on the table.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not atomic
  - The claim bundles two separate design facts—the manifest format and the creation method—into one assertion.

---

## README.md > README.md > Quick start > 1. Install AX

- **PASS** The AX tool is installed by piping the install script from the latest release to sh.
  - The evidence shows the installation command fetching a script from the latest release and piping it to sh, which matches the claim.
- **PASS** The PATH environment variable is set to include $HOME/.ax/bin.
  - The evidence shows the PATH environment variable being updated to include the specified directory.
- **PASS** In AX version 0.4.0, `ax apply` replaces `ax create`.
  - The evidence explicitly instructs to use 'ax apply' instead of 'ax create' for version 0.4.0.
- **PASS** AX Studio is the recommended UI alternative to the CLI for setting up and using AX locally.
  - The evidence suggests using AX Studio as a UI option for setting up AX and starting tasks locally instead of the CLI.

---

## README.md > README.md > Quick start > 2. Start AX

- **FAIL** To install AX on an existing cluster with Agent Substrate, run `ax install` and apply the workerpool.yaml manifest. — unsupported, wrong kind (should be Behaviour)
  - The evidence provides the context for using Agent Substrate but does not contain the specific commands mentioned in the claim.
- **FAIL** Agent Substrate is a tool used to run AX on an existing cluster. — unsupported
  - The evidence mentions Agent Substrate as an option for existing clusters but does not explicitly define what it is or its function.
- **FAIL** The command to apply the workerpool manifest is `kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml`. — wrong kind (should be Behaviour)
  - The evidence is the command itself, which contains the filename of the manifest it applies.

**Missed**
- To start AX locally, run `ax local start`.

---

## README.md > README.md > Quick start > Run your first task

- **FAIL** A new task is created by piping the simple.yaml example file from the ax repository into ax create. — wrong kind (should be Behaviour)
  - The evidence describes a procedure for creating a task, which is a behavior rather than a purpose.
- **FAIL** New tasks start in the Suspended state, and resume schedules the actor and starts the task. — not atomic
  - The evidence provides two distinct pieces of information regarding task state and the resume command, which makes the claim non-atomic.
- **FAIL** The task table header shows the column names NAME, ATESPACE, STATE, ACTOR, and AGE. — wrong kind (should be Behaviour)
  - The evidence shows the header of a command's output, which is a behavior rather than a definition.
- **FAIL** A sample task row shows the name simple-task, ATEspace default, state Running, actor simple-task, and age 1 minute. — wrong kind (should be Behaviour)
  - The evidence provides an example of command output, which describes behavior rather than status.
- **FAIL** You can access the inside of a task's sandbox by using ax ssh with the task name and a command. — wrong kind (should be Behaviour)
  - The evidence shows how to use a command to access a sandbox, which is a behavior rather than a purpose.
- **FAIL** ax suspend checkpoints and pauses a task. — wrong kind (should be Behaviour)
  - The evidence describes the function of a command, which is a behavior rather than a purpose.
- **PASS** Resuming a suspended task restarts the command on the saved /workspace.
  - The claim accurately describes the behavior mentioned in the command comment.
- **PASS** The first resume waits for the workspace to initialize by cloning its git repos, and this can take a while.
  - The claim accurately describes the behavior detailed in the text.
- **PASS** A task's container image is pinned by digest and named by spec.profile.image, spec.profile.ateTemplate.name, or inherited from its Workspace's spec.profile.
  - The claim accurately describes the design specifications for task images provided in the text.

**Missed**
- If the CLI gives up during the first resume, the task continues running in the background and its status can be found using `ax get tasks`.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images are published from agentexecutor/images.
  - The evidence confirms the publication source for agent images, which describes the system's organization/design.
- **FAIL** Each agent image's README has a complete Gateway and Task manifest. — wrong kind (should be Design)
  - The claim describes the content of the READMEs rather than defining a specific term.

---

## README.md > README.md > CLI usage

- **PASS** In the `ax` CLI, the tool talks to the control plane over gRPC.
  - The evidence directly states that the tool communicates with the control plane via gRPC, which matches the claim.
- **PASS** The `ax` CLI is deliberately `kubectl`-shaped, using the verbs `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
  - The evidence describes the intended structure and command verbs of the tool, which supports the claim about its design.

---

## README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The comment describes the capability of the ax create command, and the claim correctly identifies it.
- **PASS** ax get tasks lists all tasks.
  - The evidence shows the command used to list tasks.
- **PASS** ax get tasks with the -a flag lists tasks in another atespace.
  - The evidence explicitly states that the -a flag is used to list in another atespace.
- **PASS** ax get task task123 shows the full spec and live status of the task as YAML.
  - The evidence explicitly states the output includes the full spec and live status as YAML.
- **PASS** ax describe task task123 shows human-readable detail of the task.
  - The evidence explicitly states the command provides human-readable detail.
- **PASS** ax suspend task task123 checkpoints the actor state and pauses the task.
  - The evidence explicitly states the command checkpoints the actor state and pauses the task.
- **PASS** ax resume task task123 resumes a suspended task.
  - The evidence explicitly states the command resumes a suspended task.
- **PASS** ax promote task task123 with --to prod copies the task and its bindings to the Kubernetes cluster of context prod and resumes it there.
  - The evidence describes the command's action of copying the task/bindings and resuming it in a specific context.
- **PASS** ax delete task task123 deletes the task.
  - The command name 'ax delete task' directly supports the assertion that it deletes a task.
- **PASS** ax ssh task123 provides an interactive shell into the running sandbox, requiring the task to have spec.debug set to true.
  - The evidence explicitly states it is an interactive shell and mentions the debug requirement.
- **PASS** ax ssh task123 with a command argument runs a one-off command in the sandbox.
  - The evidence explicitly labels the command usage as a one-off command.
- **PASS** ax ssh task123 with python3 main.py runs a one-off Python script in the sandbox.
  - The evidence shows the execution of a python script as a command.
- **FAIL** ax logs task123 -f follows the running task's output, requiring ax-server to run with --enable-task-logs. — unsupported
  - The requirement for --enable-task-logs is in the source comment but is absent from the provided evidence string.
- **FAIL** ax get workspaces lists workspaces with their name, atespace, git-repos, and mcp-servers. — unsupported
  - The evidence is only the command and does not contain the list of columns mentioned in the claim.
- **PASS** The workspace table header shows the columns name, atespace, git-repos, and mcp-servers.
  - The evidence explicitly shows the column headers.
- **PASS** The default workspace row shows name default-workspace, atespace default, git-repos 1, and mcp-servers 1.
  - The evidence explicitly shows the values in the default workspace row.
- **FAIL** ax describe workspace default-workspace shows human-readable detail of the workspace. — unsupported
  - The evidence is just the command and, unlike the task command, lacks a comment stating it shows human-readable detail.
- **PASS** ax delete workspace default-workspace deletes the workspace.
  - The command name 'ax delete workspace' directly supports the assertion that it deletes a workspace.
- **PASS** The gateway table header shows the columns name, atespace, and egress-rules.
  - The evidence explicitly shows the gateway table headers.
- **PASS** The review-bot-gateway row shows name review-bot-gw, atespace default, and egress-rules 3.
  - The evidence explicitly shows the values in the review-bot-gw row.
- **FAIL** ax describe gateway review-bot-gw shows human-readable detail of the gateway. — unsupported
  - The evidence is just the command and lacks a comment stating it shows human-readable detail.
- **PASS** ax delete gateway review-bot-gw deletes the gateway.
  - The command name 'ax delete gateway' directly supports the assertion that it deletes a gateway.
- **PASS** The model table header shows the columns name, atespace, provider, and model.
  - The evidence explicitly shows the model table headers.
- **PASS** The default model row shows name default-model, atespace default, provider google, and model gemini-3.8-flash.
  - The evidence explicitly shows the values in the default model row.
- **FAIL** ax describe model default-model shows human-readable detail of the model. — unsupported
  - The evidence is just the command and lacks a comment stating it shows human-readable detail.
- **PASS** ax delete model default-model deletes the model.
  - The command name 'ax delete model' directly supports the assertion that it deletes a model.
- **PASS** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image.
  - The evidence explicitly states the command creates or resumes the specified clusters.
- **PASS** ax local status checks the local environment, Substrate, and AX health.
  - The evidence explicitly states the command checks the specified health/status.
- **PASS** ax local stop stops the local environment while keeping its state.
  - The evidence explicitly states the command stops the environment while keeping state.
- **PASS** ax local delete destroys the local environment and cleans up owned context.
  - The evidence explicitly states the command destroys the environment and cleans up context.
- **PASS** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.
  - The evidence explicitly states the purpose of both install and uninstall commands.
- **PASS** ax uninstall removes AX from the active Kubernetes cluster.
  - The evidence explicitly states that uninstall removes AX from the cluster.
- **PASS** ax ctx lists kube contexts and the active AX tunnel status.
  - The evidence explicitly states the command lists kube contexts and tunnel status.
- **PASS** ax ctx with a name argument switches the active Kubernetes context in kubeconfig.
  - The evidence explicitly states the command switches the active Kubernetes context.
- **PASS** ax tunnel list shows background tunnels, with state stored in ~/.ax/tunnels.
  - The evidence explicitly states that it shows background tunnels and where their state is stored.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **FAIL** In Continuum Engine, `ax` follows the active Kubernetes context. — unfaithful
  - The claim adds the context "In Continuum Engine" which is not present in the provided evidence.
- **FAIL** In Continuum Engine, when a cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background. — unfaithful
  - The claim adds the context "In Continuum Engine" which is not present in the provided evidence.
- **FAIL** In Continuum Engine, after switching to staging-cluster with kubectx, `ax get tasks` resolves and tunnels to that cluster's control plane. — unsupported, unfaithful
  - The provided evidence is a code snippet that shows a sequence of commands but does not explicitly state the resulting behavior described in the claim.
- **FAIL** In Continuum Engine, `ax` can target a context without switching by using the `--context=dev-cluster` flag. — unfaithful
  - The claim adds the context "In Continuum Engine" which is not present in the provided evidence.

---

## README.md > README.md > CLI usage > Global flags

- **FAIL** In the CLI, the default atespace scope for commands is `default`. — wrong kind (should be Status)
  - The evidence explicitly states that the default value for the `--atespace` flag is `default`.
- **FAIL** In the CLI, the default Kubernetes namespace where AX is installed is `ax-system`. — wrong kind (should be Status)
  - The evidence explicitly states that the default value for the `--namespace` flag is `ax-system`.
- **FAIL** In the CLI, the default Kubernetes context is the active `kubectx` / `current-context`. — wrong kind (should be Status)
  - The evidence explicitly states that the default value for the `--context` flag is the active `kubectx` / `current-context`.
- **PASS** In the CLI, the control plane address is derived from the kube context, or from the `$AX_SERVER` environment variable.
  - The evidence specifies how the control plane address is derived (via kube context or `$AX_SERVER`).
- **PASS** In the CLI, the `--trace` flag traces the command and prints its trace ID to stderr, sends sampled W3C `traceparent` on RPCs, and exports CLI spans over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
  - The evidence describes the specific functionalities and conditions provided by the `--trace` flag.
- **FAIL** In the CLI, without `--trace`, no trace context is sent and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The evidence describes the system behavior when the `--trace` flag is not used.

**Missed**
- The `--server` flag allows bypassing auto-detection of the control plane address.
- The default value for the `--trace` flag is `off`.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer AX relies on.
  - The evidence explicitly states the relationship between Agent Substrate and AX.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
  - The evidence describes the specific functional actions performed by the substrate.
- **PASS** Agent Substrate also handles actor networking, egress policies and credential injection.
  - The evidence describes the additional tasks managed by the substrate, and the claim correctly resolves the pronoun 'their' to 'actor'.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence describes the characteristic nature of the substrate system.
- **PASS** AX and Agent Substrate are orthogonal to each other besides task execution.
  - The evidence describes the relationship between the two components.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence describes the future roadmap and intended scope for AX.
- **FAIL** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem. — wrong kind (should be Intent)
  - The evidence describes the current development context and the portability goal of AX.

---

## README.md > README.md > License

- **FAIL** This project uses the Apache License 2.0. — not standalone, wrong kind (should be Status)
  - The evidence names the license, and the claim asserts the project uses it, though it uses a demonstrative pronoun instead of the project's name.
- **FAIL** The full license text is available in the LICENSE file. — wrong kind (should be Status)
  - The evidence points to the LICENSE file for details, which the claim interprets as the location of the full license text.

