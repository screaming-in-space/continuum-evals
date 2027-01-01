# Judgement — README.md

Extractor `qwen4-35b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence explicitly states the current development status of AX.
- **PASS** AX's core concepts, protocols, and specifications are being actively refined, and major breaking changes are likely prior to a stable release.
  - The evidence mentions both the refinement of components and the likelihood of breaking changes.
- **PASS** AX will likely introduce major breaking changes prior to a stable release.
  - The evidence explicitly states that major breaking changes are likely before a stable release.
- **PASS** AX lets you declare an agentic task with workspaces and model specifications.
  - The evidence is a statement of capability regarding task declaration.
- **PASS** AX sandboxes the declared agentic task, wires up its workspace, and helps running it at scale.
  - The evidence describes the specific actions AX takes regarding tasks and workspaces.
- **PASS** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
  - The evidence provides a direct definition of what AX is.
- **PASS** AX is built to run millions of autonomous agent workloads in a cluster.
  - The evidence states the design goal/purpose of AX regarding scale.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence specifies the platform AX runs on for sandboxing.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence specifies the scale for which AX is built.
- **PASS** The `ax` tool will feel similar to Kubernetes for those who have used Kubernetes.
  - The evidence compares the user experience of AX to Kubernetes.
- **PASS** The command `ax create -f task.yaml` creates a task from a YAML file in AX.
  - The evidence provided is a command example that aligns with the claim's description of the command's function.
- **PASS** The command `ax resume task test` resumes a task named 'test' in AX.
  - The evidence is a command example for resuming a specific task.
- **PASS** The command `ax describe task test` describes a task named 'test' in AX.
  - The evidence is a command example for describing a specific task.
- **PASS** The command `ax ssh test -- ls -al /workspace` lets you SSH into a task named 'test' and run a command in its workspace in AX.
  - The evidence is a command example that shows SSH usage and a remote command execution in a workspace.

---

## README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The evidence directly states that agents are a new kind of workload.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The evidence explicitly states what agents are not.
- **PASS** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
  - The evidence lists the specific characteristics mentioned in the claim.
- **PASS** AX gives you small primitives that handle the characteristics of agents declaratively.
  - The evidence states that AX provides primitives to handle the previously mentioned agent characteristics declaratively.
- **PASS** AX provides the `Task` primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The table entry directly maps the Task primitive to the described function.
- **PASS** AX provides the `Workspace` primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm.
  - The table entry directly maps the Workspace primitive to the described function.
- **PASS** AX provides the `Model` primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The table entry directly maps the Model primitive to the described function.
- **PASS** AX provides the `Gateway` primitive to decide which hosts an agent can reach and to inject credentials without the agent ever seeing them.
  - The table entry directly maps the Gateway primitive to the described function.
- **PASS** AX provides `ax suspend` and `ax resume` commands to pause an idle agent and resume it later with its `/workspace` intact.
  - The table entry directly maps the suspend/resume commands to the described function.
- **PASS** AX provides the `ax ssh` command to shell into a running agent to see what it is doing.
  - The table entry directly maps the ax ssh command to the described function.
- **PASS** Everything in AX is expressed as `ax.io/v1alpha1` manifests.
  - The evidence states that everything is expressed as these manifests.
- **PASS** Everything in AX is created with a single command.
  - The evidence states that everything is created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

- **FAIL** In AX v0.4.0, the command `ax apply` is used where the docs say `ax create`. — wrong kind (should be Rule)
  - The evidence provides a specific instruction for version 0.4.0, which the claim accurately reflects as a command substitution.
- **FAIL** AX Studio is a local app that lets users set up AX on their computer and start tasks without using the CLI. — wrong kind (should be Behaviour)
  - The evidence describes AX Studio as a local UI alternative to the CLI for setting up AX and starting tasks, which the claim accurately summarizes.

**Missed**
- AX can be installed by running a curl command to download and execute an install script.
- The user's PATH must be updated to include $HOME/.ax/bin to use AX.

---

## README.md > README.md > Quick start > 2. Start AX

- **PASS** In AX, to start AX on an existing cluster with Agent Substrate, you run `ax install` followed by `kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml`.
  - The evidence provides the specific commands listed for starting AX on a cluster with Agent Substrate, which matches the claim's assertion.

**Missed**
- To start AX locally, run the command `ax local start`.

---

## README.md > README.md > Quick start > Run your first task

- **PASS** New tasks start in the Suspended state.
  - The evidence explicitly states that new tasks start in the Suspended state.
- **PASS** The ax resume command schedules the actor and starts it.
  - The evidence explicitly states that the resume command schedules the actor and starts it.
- **PASS** The ax ssh command lets you access the sandbox inside a task to run commands.
  - The evidence shows an ssh command being used to 'poke around' the workspace, which supports the idea of accessing the sandbox to run commands.
- **PASS** The ax suspend command checkpoints and pauses a task.
  - The evidence explicitly states that the suspend command performs a checkpoint and a pause.
- **PASS** When a suspended task is resumed, ax resume restarts the command on the saved /workspace.
  - The evidence explicitly states that the resume command restarts the command on the saved /workspace.
- **PASS** The first resume of a task waits for the workspace to initialize, including cloning its git repos.
  - The evidence explicitly states that the first resume waits for workspace initialization, including git cloning.
- **PASS** If the CLI gives up waiting during the first resume, the task keeps coming up in the background.
  - The evidence explicitly states that if the CLI gives up first, the task continues to come up in the background.
- **PASS** The ax get tasks command tells you where a task that is still coming up in the background is.
  - The evidence states that 'ax get tasks' tells you where the task is if it is coming up in the background.
- **PASS** Every Task runs an image pinned by digest, named by spec.profile.image or spec.profile.ateTemplate.name or inherited from its Workspace's spec.profile.
  - The claim perfectly matches the information provided in the final sentence regarding task image pinning and naming.
- **PASS** The image for every Task is pinned by digest.
  - The claim is a correct subset of the information provided in the final sentence regarding image pinning.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
  - The evidence directly states the repository where the ready-to-run agent images are published.
- **FAIL** Each ready-to-run agent image's README has a complete Gateway and Task manifest. — wrong kind (should be Design)
  - The evidence confirms that the README for each image contains both a Gateway and Task manifest.

---

## README.md > README.md > Documentation

- **FAIL** The Quickstart guide covers how to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. — wrong kind (should be Purpose)
  - The evidence explicitly states what the Quickstart guide is for, which matches the claim's assertion.
- **FAIL** The Local Installer guide covers walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. — wrong kind (should be Purpose)
  - The evidence describes the topics covered by the Local Installer guide, which the claim accurately summarizes.
- **FAIL** AX Studio covers setting up AX on your computer and starting, watching, and shelling into tasks from a local web app. — wrong kind (should be Purpose)
  - The evidence defines the purpose of AX Studio, matching the claim.
- **FAIL** The Concepts guide covers what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. — wrong kind (should be Purpose)
  - The evidence states what a user learns from the Concepts guide, which the claim restates.
- **FAIL** The Manifests guide covers writing your own YAML, with an annotated example of every kind. — wrong kind (should be Purpose)
  - The evidence describes the content of the Manifests guide, which the claim summarizes.
- **FAIL** The Sandbox guide covers what the runner does on boot and what your command can rely on: metadata server, guest services, and environment. — wrong kind (should be Purpose)
  - The evidence describes the purpose of the Sandbox guide, and the claim is a faithful restatement.
- **FAIL** The Runners guide covers the contract between the control plane and the task container, and how to build your own runner image to replace the default. — wrong kind (should be Purpose)
  - The evidence describes the topics in the Runners guide, and the claim accurately conveys them.
- **FAIL** The Sessions guide covers associating multi-turn tasks with one `sessionId` and bringing your own session storage. — wrong kind (should be Purpose)
  - The evidence defines the purpose of the Sessions guide, which the claim captures.
- **FAIL** The Networking guide covers reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client. — wrong kind (should be Purpose)
  - The evidence describes what the Networking guide allows a user to do, which matches the claim.
- **FAIL** The Observability guide covers collecting ax-server's logs, metrics, traces, and events, and configuring where they go. — wrong kind (should be Purpose)
  - The evidence describes the purpose of the Observability guide, which the claim restates.
- **FAIL** The Architecture document covers how the control plane fits together, plus the API reference. — wrong kind (should be Purpose)
  - The evidence describes the content of the Architecture document, which the claim summarizes.
- **FAIL** The Development guide covers building and running AX from source, running the end-to-end tour, and testing changes. — wrong kind (should be Purpose)
  - The evidence lists the purposes of the Development guide, which the claim covers.
- **FAIL** The Roadmap document covers planned milestones across core specs, actor architecture, agentic environments, and governance. — wrong kind (should be Purpose)
  - The evidence describes the content of the Roadmap document, which the claim accurately reflects.

---

## README.md > README.md > CLI usage

- **PASS** `ax` talks to the control plane over gRPC.
  - The evidence directly states that ax communicates with the control plane via gRPC, matching the claim.
- **PASS** The `ax` CLI is deliberately `kubectl`-shaped, with verbs such as `create`, `get`, `describe`, and `delete`, plus a few agent-specific verbs.
  - The evidence explicitly describes the CLI's shape and lists the specific verbs used, which the claim accurately summarizes.

---

## README.md > README.md > CLI usage > Everyday commands

- **PASS** The `ax create` command accepts multi-document YAML, a file, a URL, or stdin as input.
  - The evidence explicitly lists the types of input the ax create command can handle.
- **PASS** You create a resource from a file by running `ax create -f <path>`, for example `ax create -f examples/simple.yaml`.
  - The example provided in the evidence supports the assertion that the -f flag is used to specify a file path.
- **PASS** You list tasks by running `ax get tasks`.
  - The evidence provides the specific command and its purpose.
- **PASS** You list tasks in a specific atespace by running `ax get tasks -a <atespace>`.
  - The evidence provides the specific command and its purpose for another atespace.
- **PASS** `ax get task <name>` returns the full spec and live status of a task as YAML.
  - The evidence describes the output of the specific command.
- **PASS** `ax describe task <name>` returns human-readable detail about a task.
  - The evidence describes the output of the specific command.
- **PASS** `ax suspend task <name>` checkpoints the actor state and pauses the task.
  - The evidence describes the action performed by the specific command.
- **PASS** You resume a suspended task by running `ax resume task <name>`.
  - The evidence describes the action performed by the specific command.
- **PASS** `ax promote task <name> --to <context>` copies the task and everything it binds to the cluster of the specified kube context, and resumes it there.
  - The evidence describes the action performed by the command including the context and resumption.
- **PASS** You delete a task by running `ax delete task <name>`.
  - The evidence provides the specific command to delete a task.
- **PASS** You open an interactive shell into a running task's sandbox by running `ax ssh <name>`.
  - The evidence describes the purpose of the ax ssh command.
- **PASS** For `ax ssh` to work on a task, the task must have `spec.debug: true`.
  - The evidence specifies a condition required for the ax ssh command to work.
- **PASS** You run a one-off command in a task's sandbox by running `ax ssh <name> -- <command>`, for example `ax ssh task123 -- ls -la /workspace`.
  - The evidence provides an example of a one-off command using the ax ssh syntax.
- **PASS** You run a Python script in a task's sandbox by running `ax ssh <name> -- python3 main.py`.
  - The evidence provides an example of running a python script via ax ssh.
- **PASS** For the `ax logs` command to work, ax-server must run with the `--enable-task-logs` flag.
  - The evidence specifies a requirement for the ax logs command.
- **PASS** The `ax logs` command is experimental.
  - The evidence explicitly labels the command as experimental.
- **PASS** You follow a running task's output by running `ax logs <name> -f`.
  - The evidence provides the specific command to follow task output.
- **PASS** Workspaces, gateways, and models follow the same CLI command pattern as tasks.
  - The evidence states that these resources follow the same pattern as tasks.
- **PASS** You list workspaces by running `ax get workspaces`.
  - The evidence provides the specific command to list workspaces.
- **PASS** `ax get workspaces` displays columns for NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS.
  - The evidence shows the header row of the workspace list command.
- **PASS** You describe a workspace by running `ax describe workspace <name>`.
  - The evidence provides the specific command to describe a workspace.
- **PASS** You delete a workspace by running `ax delete workspace <name>`.
  - The evidence provides the specific command to delete a workspace.
- **PASS** `ax get gateways` displays columns for NAME, ATESPACE, and EGRESS-RULES.
  - The evidence shows the header row of the gateway list command.
- **PASS** You describe a gateway by running `ax describe gateway <name>`.
  - The evidence provides the specific command to describe a gateway.
- **PASS** You delete a gateway by running `ax delete gateway <name>`.
  - The evidence provides the specific command to delete a gateway.
- **PASS** `ax get models` displays columns for NAME, ATESPACE, PROVIDER, and MODEL.
  - The evidence shows the header row of the model list command.
- **PASS** You describe a model by running `ax describe model <name>`.
  - The evidence provides the specific command to describe a model.
- **PASS** You delete a model by running `ax delete model <name>`.
  - The evidence provides the specific command to delete a model.
- **PASS** `ax local start --server-image <img>` creates or resumes a local Kind + Substrate + AX cluster.
  - The evidence describes what the ax local start command does.
- **PASS** `ax local status` checks the local environment, Substrate, and AX health.
  - The evidence describes what the ax local status command does.
- **PASS** `ax local stop` stops the local environment while keeping state.
  - The evidence describes the action of the ax local stop command.
- **PASS** `ax local delete` destroys the local environment and cleans up the owned context.
  - The evidence describes the action of the ax local delete command.
- **PASS** `ax install` installs AX on the active Kubernetes cluster.
  - The evidence describes the function of the ax install command.
- **PASS** `ax uninstall` removes AX from the active Kubernetes cluster.
  - The evidence describes the function of the ax uninstall command.
- **PASS** `ax ctx` lists kube contexts and the active AX tunnel status.
  - The evidence describes the function of the ax ctx command.
- **PASS** `ax ctx <name>` switches the active Kubernetes context in kubeconfig.
  - The evidence describes the function of the ax ctx <name> command.
- **PASS** `ax tunnel list` lists background tunnels.
  - The evidence describes the function of the ax tunnel list command.
- **PASS** The state of background tunnels lives in `~/.ax/tunnels`.
  - The evidence specifies the location where tunnel state is stored.

**Missed**
- The `ax tunnel stop` command stops background tunnels.
- The `ax version` command shows the AX version.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** Ax follows the active Kubernetes context to determine which cluster to connect to.
  - The evidence states that ax follows the active context, and the claim correctly identifies the purpose of this behavior as described in the subsequent sentence.
- **PASS** When you switch clusters, ax resolves and tunnels to that cluster's control plane in the background.
  - The claim is a direct restatement of the evidence provided.
- **PASS** You can target a specific context with ax without switching your active Kubernetes context.
  - The evidence explicitly describes the ability to target a context without switching.

---

## README.md > README.md > CLI usage > Global flags

- **PASS** The `-a` / `--atespace` flag sets the atespace scope for the command.
  - The evidence provides the flag and its description, confirming it sets the atespace scope.
- **PASS** The default value of the `--atespace` flag is `default`.
  - The evidence explicitly states that the default value for the --atespace flag is 'default'.
- **PASS** The `-n` / `--namespace` flag specifies the Kubernetes namespace where AX is installed.
  - The evidence provides the flag and its description, confirming it specifies the Kubernetes namespace where AX is installed.
- **PASS** The default value of the `--namespace` flag is `ax-system`.
  - The evidence explicitly states that the default value for the --namespace flag is 'ax-system'.
- **PASS** The `--context` flag specifies the Kubernetes context to target.
  - The evidence provides the flag and its description, confirming it specifies the Kubernetes context to target.
- **PASS** The default value of the `--context` flag is the active `kubectx` / `current-context`.
  - The evidence explicitly states that the default value for the --context flag is the active kubectx / current-context.
- **PASS** The `--server` flag sets the control plane address, bypassing auto-detection.
  - The evidence provides the flag and its description, confirming it sets the control plane address and bypasses auto-detection.
- **PASS** The default value of the `--server` flag is derived from the kube context, or from `$AX_SERVER`.
  - The evidence explicitly states how the default value for the --server flag is derived.
- **PASS** The `--trace` flag traces the command and prints its trace ID to stderr.
  - The evidence provides the flag and its description, confirming it traces the command and prints the trace ID.
- **PASS** When the `--trace` flag is used, the command's RPCs send a sampled W3C `traceparent`.
  - The evidence states that the flag's RPCs send a sampled W3C traceparent.
- **PASS** When the `--trace` flag is used, CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
  - The evidence states that CLI spans are exported over OTLP if the endpoint is set, contextually within the description of the --trace flag.
- **PASS** Without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own.
  - The evidence explicitly describes the behavior when the --trace flag is not used.
- **PASS** The default state of the `--trace` flag is off.
  - The evidence explicitly states that the default for the --trace flag is 'off'.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer that AX relies on.
  - The evidence directly states that Agent Substrate is the compute runtime layer AX relies on, and the claim accurately reflects this.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes, and snapshots them.
  - The evidence describes the specific functions of Agent Substrate, which matches the claim's assertion of its behaviour.
- **PASS** Agent Substrate handles actors' networking, egress policies, and credential injection.
  - The claim accurately captures the additional responsibilities of Agent Substrate mentioned in the evidence.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The claim is a direct and faithful restatement of the evidence regarding Agent Substrate's nature.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The claim correctly states the relationship between AX and Agent Substrate as described in the evidence.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The claim accurately reflects AX's stated goals for future development as expressed in the evidence.
- **PASS** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.
  - The claim correctly describes the current development context and portability goals of AX according to the evidence.

---

## README.md > README.md > License

- **FAIL** The project is licensed under the Apache License 2.0. — wrong kind (should be Status)
  - The evidence specifies "Apache License 2.0", which directly supports the assertion that the project is licensed under it.

