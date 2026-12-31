# Judgement — README.md

Extractor `nvidia-nemotron-3-nano-4b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX and several of its features are in heavy development.
  - The evidence explicitly states that AX and its features are in heavy development.
- **FAIL** Major breaking changes will likely be introduced prior to a stable release. — wrong kind (should be Status)
  - The evidence states that major breaking changes will likely be introduced before a stable release.
- **FAIL** AX is actively refining its core concepts, protocols, and specifications. — wrong kind (should be Status)
  - The evidence states that the developers are actively refining core concepts, protocols, and specifications.
- **FAIL** AX is designed to run millions of autonomous agent workloads in a cluster. — wrong kind (should be Purpose)
  - The evidence describes AX as an orchestrator used to run millions of workloads.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence explicitly states that AX runs on top of Agent Substrate for sandboxed execution.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built to run millions of tasks per cluster.
- **FAIL** If you have used Kubernetes, `ax` will feel similar. — wrong kind (should be Status)
  - The evidence provides a comparison to Kubernetes for user experience.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built to run millions of tasks per cluster.
- **PASS** AX is a highly efficient, declarative orchestrator.
  - The evidence defines AX as a highly efficient, declarative orchestrator.
- **PASS** AX runs millions of autonomous agent workloads in a cluster.
  - The evidence describes AX as an orchestrator to run millions of agent workloads.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built to run millions of tasks per cluster.
- **FAIL** If you have used Kubernetes, `ax` will feel similar. — wrong kind (should be Status)
  - The evidence provides a comparison to Kubernetes for user experience.
- **PASS** AX is a highly efficient, declarative orchestrator.
  - The evidence defines AX as a highly efficient, declarative orchestrator.
- **PASS** AX runs millions of autonomous agent workloads in a cluster.
  - The evidence describes AX as an orchestrator to run millions of agent workloads.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The evidence explicitly states that AX runs on top of Agent Substrate for sandboxed execution.
- **PASS** AX is built to run millions of tasks per cluster.
  - The evidence states that AX is built to run millions of tasks per cluster.
- **FAIL** If you have used Kubernetes, `ax` will feel similar. — wrong kind (should be Status)
  - The evidence provides a comparison to Kubernetes for user experience.
- **PASS** AX is a highly efficient, declarative orchestrator.
  - The evidence defines AX as a highly efficient, declarative orchestrator.
- **FAIL** AX sandboxes it, wires up its workspace, and helps running it at scale. — not standalone, wrong kind (should be Behaviour)
  - The claim uses unresolved pronouns ('it') that make it unclear what AX is sandboxing or wiring.
- **PASS** Users can create, resume, and monitor the agentic task.
  - The evidence lists commands (create, resume) and commands to observe/inspect (describe, ssh) which support the claim.

**Missed**
- AX uses the `ax.io/v1alpha1` API version.
- The `ax ssh` command is used for debugging a task.
- AX workspaces can be configured with profiles, gateways, git repositories, and files.

---

## README.md > README.md > Why?

- **PASS** In Continuum Engine, an agent is a workload that accumulates state, needs strict isolation, calls out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
  - The evidence defines agents by these characteristics, and the claim asserts them exactly.
- **FAIL** In Continuum Engine, agents are neither stateless microservices nor run-to-completion batch jobs, so they require state, isolation, and external coordination. — unfaithful, wrong kind (should be Behaviour)
  - The claim adds a causal relationship ('so they require...') that is not present in the text.
- **FAIL** In Continuum Engine, AX provides three small primitives that handle agent isolation, state persistence, and configuration declaratively. — wrong kind (should be Purpose)
  - The claim provides a summary of the 'all of that' mentioned in the evidence, which refers to the agent characteristics.
- **FAIL** In Continuum Engine, AX pauses an idle agent and resumes it later with its `/workspace` intact using ax suspend and ax resume. — wrong kind (should be Behaviour)
  - The evidence explicitly links the action to the provided commands.
- **FAIL** In Continuum Engine, you can shell into a running agent to see what it is doing using ax ssh. — wrong kind (should be Behaviour)
  - The evidence links the action of shelling into an agent to the command `ax ssh`.
- **FAIL** In Continuum Engine, everything is expressed as `ax.io/v1alpha1` manifests and created with a single command. — wrong kind (should be Design)
  - The claim matches the evidence exactly.
- **PASS** In Continuum Engine, Task runs untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The evidence directly describes the functionality of the Task primitive.
- **FAIL** In Continuum Engine, Workspace pre-wires Git repos, MCP servers, and skill packages so every agent starts warm. — wrong kind (should be Behaviour)
  - The evidence directly describes the functionality of the Workspace primitive.
- **FAIL** In Continuum Engine, Model configures which LLM the platform uses, using credentials from a Kubernetes secret. — wrong kind (should be Behaviour)
  - The evidence directly describes the functionality of the Model primitive.
- **FAIL** In Continuum Engine, the Gateway never calls a model directly, instead it injects credentials without the agent seeing them. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence does not state that the Gateway 'never calls a model directly'.

**Missed**
- AX provides a Gateway to decide which hosts an agent can reach and to inject credentials without the agent seeing them.

---

## README.md > README.md > Quick start > 2. Start AX

- **FAIL** In Continuum Engine, locally you start AX with the command ax local start. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The claim introduces 'Continuum Engine', which is not mentioned in the provided evidence.
- **FAIL** In a running cluster, you install AX using ax install, which deploys the worker pool YAML. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The claim incorrectly asserts that the `ax install` command deploys the worker pool YAML, whereas the evidence shows these are two separate steps.
- **FAIL** In a running cluster, you apply the worker pool configuration from the Google Ax GitHub repository using kubectl apply. — wrong kind (should be Behaviour)
  - The evidence provides the `kubectl apply` command and the specific GitHub URL for the worker pool configuration.

**Missed**
- Starting AX on an existing cluster requires Agent Substrate.

---

## README.md > README.md > Quick start > Run your first task

- **FAIL** In the task, new tasks start Suspended. — unfaithful, wrong kind (should be Behaviour)
  - The evidence states that new tasks start in a Suspended state, but the claim adds the scope 'In the task' which is not in the evidence.
- **FAIL** In the task, the simple-task task is Running with age 1m. — unfaithful
  - The evidence shows the task simple-task is Running with an age of 1m, but the claim adds the scope 'In the task' which is not in the evidence.
- **FAIL** In the task, suspending a task checkpoint and pause it. — unfaithful, wrong kind (should be Behaviour)
  - The evidence indicates that suspending a task performs a checkpoint and pause, but the claim adds the scope 'In the task' which is not in the evidence.
- **FAIL** In the task, resuming a task restart the command on the saved /workspace. — unfaithful, wrong kind (should be Behaviour)
  - The claim adds the scope 'In the task' and uses the 'Intent' kind for a statement describing current behaviour.
- **FAIL** In the task, the image name is determined by spec.profile.image, spec.profile.ateTemplate.name, or inherited from its Workspace's spec.profile. — unfaithful
  - The evidence describes how task images are named, but the claim adds the scope 'In the task' which is not in the evidence.

**Missed**
- The first resume waits for the workspace to initialize by cloning git repos.
- If the CLI gives up during the first resume, the task continues to run in the background.
- Every task runs an image pinned by digest.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **FAIL** Agent images are published from agentexecutor/images. — wrong kind (should be Status)
  - The evidence specifies the publication repository for agent images, but the claim misidentifies this fact as a definition.
- **FAIL** Each agent image's README has a complete Gateway and Task manifest. — wrong kind (should be Design)
  - The evidence confirms that every agent image's README contains a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

- **FAIL** An Antigravity coding agent runs on a local cluster. — wrong kind (should be Purpose)
  - The evidence describes a guide task to run the agent on a local cluster, supporting the claim that it can run there.
- **PASS** A Gemini API key must be kept outside the sandbox.
  - The evidence instructs the user to keep the key outside the sandbox, which implies a rule.
- **FAIL** The sandbox can see what the Antigravity coding agent can see. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence says the guide allows checking what the sandbox can see, but it does not say the sandbox sees what the agent sees.
- **FAIL** Tasks are promoted from local Kind to a remote GKE cluster, unchanged. — wrong kind (should be Behaviour)
  - The evidence describes promoting tasks from local Kind to a remote GKE cluster unchanged, which supports the claim.
- **FAIL** AX Studio lets you set up AX on your computer and start, watch, and shell into tasks from a local web app. — not atomic, wrong kind (should be Purpose)
  - The evidence lists several capabilities of AX Studio, which supports the claim but combines multiple distinct actions.
- **FAIL** A Task is a runnable job, a Workspace is its container, and a Model is the logic that runs the Task. — unsupported, unfaithful, not atomic
  - The evidence states the guide teaches what these terms do, but it does not provide the definitions asserted.
- **FAIL** A task moves through phases and conditions as part of its lifecycle. — wrong kind (should be Behaviour)
  - The evidence mentions learning how a task moves through phases and conditions, supporting the claim.
- **FAIL** Users can write their own YAML for manifests. — wrong kind (should be Purpose)
  - The evidence suggests users can write their own YAML, supporting the claim.
- **FAIL** Every kind is annotated in the manifest. — unsupported, unfaithful
  - The evidence says the guide provides an annotated example of every kind, not that every kind is annotated in the user's manifest.
- **FAIL** The runner sees a metadata server, guest services, and environment on boot. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence states the command can rely on these items, but it does not state that the runner sees them.
- **FAIL** The command can rely on the metadata server, guest services, and environment. — wrong kind (should be Behaviour)
  - The evidence explicitly states that the command can rely on the metadata server, guest services, and environment.
- **FAIL** A client can reach a running task through the atenet router. — wrong kind (should be Behaviour)
  - The evidence mentions reaching a task through the atenet router, supporting the claim.
- **FAIL** A client can reach a running task from the cluster, your laptop, or a gRPC client. — wrong kind (should be Behaviour)
  - The evidence mentions reaching a task from several sources, supporting the claim.
- **FAIL** Observability can collect ax-server's logs, metrics, traces, and events. — wrong kind (should be Behaviour)
  - The evidence describes collecting logs, metrics, traces, and events under the Observability guide.
- **FAIL** Logs, metrics, traces, and events go where they are configured to. — wrong kind (should be Behaviour)
  - The evidence mentions configuring where logs, metrics, traces, and events go, supporting the claim.
- **FAIL** The Architecture section covers how the control plane fits together. — wrong kind (should be Purpose)
  - The evidence states the guide helps understand how the control plane fits together, supporting the claim.
- **FAIL** Development can build and run AX from source, run the end-to-end tour, and test changes. — not atomic, wrong kind (should be Purpose)
  - The evidence lists several actions available in the development guide, supporting the claim but combining multiple tasks.
- **FAIL** The Roadmap shows planned milestones across core specs, actor architecture, agentic environments, and governance. — wrong kind (should be Purpose)
  - The evidence states the roadmap shows planned milestones, supporting the claim.

**Missed**
- Multi-turn tasks can be associated with a single sessionId.
- Users can bring their own session storage.
- The runner documentation explains the contract between the control plane and the task container.
- Users can build their own runner image to replace the default.

---

## README.md > README.md > CLI usage

- **PASS** ax communicates with the control plane using gRPC.
  - The evidence directly confirms the communication protocol used by ax.
- **FAIL** ax supports the create, get, describe, delete commands, plus a few agent-specific verbs. — wrong kind (should be Behaviour)
  - The claim describes the available commands, which is a description of behavior, but the label "Intent" is incorrect because the text describes existing functionality rather than something not yet implemented.

**Missed**
- ax is designed to be similar to the kubectl interface.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **FAIL** In Continuum Engine, ax follows your active Kubernetes context. — unfaithful
  - The claim correctly identifies the behavior but adds 'In Continuum Engine', which is not in the provided section.
- **FAIL** In Continuum Engine, switch clusters and ax resolves and tunnels to that cluster's control plane in the background. — unfaithful, wrong kind (should be Behaviour)
  - The claim describes actual behavior but incorrectly labels it as intent and adds 'In Continuum Engine'.
- **FAIL** In Continuum Engine, kubectx staging-cluster followed by ax get tasks switches to staging-cluster and queries tasks. — unfaithful, wrong kind (should be Behaviour)
  - The claim interprets a code example as a definition and adds 'In Continuum Engine'.
- **FAIL** In Continuum Engine, ax --context=dev-cluster get tasks targets a context without switching clusters. — unfaithful, wrong kind (should be Behaviour)
  - The claim interprets a command's effect as a definition and adds 'In Continuum Engine'.

---

## README.md > README.md > CLI usage > Global flags

- **FAIL** In the ATESPACE scope for the command, the default value is default. — wrong kind (should be Behaviour)
  - The evidence provides the flag description and its default value, which the claim correctly identifies.
- **FAIL** The default Kubernetes namespace for AX installation is ax-system. — wrong kind (should be Behaviour)
  - The evidence specifies the default value for the Kubernetes namespace flag, which the claim correctly asserts.
- **FAIL** The default context for the AX command is the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The evidence shows the default value for the context flag, which the claim correctly asserts.
- **FAIL** The default control plane address for the AX command is derived from the kube context or $AX_SERVER. — wrong kind (should be Behaviour)
  - The evidence describes how the server address is derived by default, which the claim correctly asserts.
- **FAIL** The default trace behavior for the AX command is off. — wrong kind (should be Behaviour)
  - The evidence shows the default state for the trace flag, which the claim correctly asserts.

**Missed**
- The `--trace` flag prints its trace ID to stderr.
- When `--trace` is used, RPCs send a sampled W3C `traceparent`.
- CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
- Without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own.
- The `--server` flag allows bypassing auto-detection of the control plane address.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer AX relies on.
  - The evidence directly states that Agent Substrate is the compute runtime layer AX relies on.
- **PASS** Agent Substrate schedules actors onto workers, isolates them, suspends, resumes and snapshots them, and handles their networking, egress policies and credential injection.
  - The evidence lists all the specific behaviors mentioned in the claim.
- **PASS** Agent Substrate handles networking, egress policies and credential injection.
  - The evidence explicitly mentions these three handling responsibilities.
- **PASS** Agent Substrate is a low-opinion system in terms of agentic abstractions.
  - The evidence matches the claim's description of the system's design philosophy.
- **FAIL** AX and Agent Substrate are orthogonal to each other. — unfaithful
  - The claim asserts absolute orthogonality, but the evidence specifies an exception for task execution.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence matches the claim's description of AX's future goals.
- **FAIL** We are building it at Google as our portable agentic platform. — not standalone
  - The evidence supports the claim, but the claim uses pronouns ('We', 'it') that prevent it from being read independently.
- **PASS** AX runs the same way inside Google, on customer clusters, and on-prem.
  - The evidence confirms that the platform is designed to run in these specific environments.

**Missed**
- AX and Agent Substrate are orthogonal to each other except for task execution.

---

## README.md > README.md > License

- **FAIL** The project uses the Apache License 2.0. — wrong kind (should be Status)
  - The evidence specifies the Apache License 2.0, which supports the claim that the project uses this license.

**Missed**
- Details about the Apache License 2.0 can be found in the LICENSE file.

