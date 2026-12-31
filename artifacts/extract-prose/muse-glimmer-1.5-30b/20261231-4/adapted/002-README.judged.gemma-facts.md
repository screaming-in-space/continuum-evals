# Judgement — README.md

Extractor `muse-glimmer-1.5-30b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## README.md > README.md

- **PASS** AX and several features of AX are in heavy development.
  - The claim and the evidence are identical.
- **PASS** The AX project is actively refining its core concepts, protocols, and specifications.
  - The claim describes the current activity of the project mentioned in the evidence.
- **PASS** The AX project will likely introduce major breaking changes prior to a stable release.
  - The claim correctly identifies the future possibility mentioned in the evidence.
- **PASS** An agentic task is declared with workspaces and model specifications.
  - The claim transforms the imperative instruction in the evidence into a declarative statement of how tasks are declared.
- **PASS** AX sandboxes an agentic task.
  - The claim extracts one of the actions AX performs from the evidence.
- **PASS** AX wires up the workspace of an agentic task.
  - The claim extracts another action AX performs from the evidence.
- **PASS** AX helps run an agentic task at scale.
  - The claim extracts the third action AX performs from the evidence.
- **PASS** AX is a highly efficient, declarative orchestrator.
  - The claim identifies the definition of AX provided in the text.
- **PASS** AX runs millions of autonomous agent workloads in a cluster.
  - The claim identifies the purpose of AX as described in the evidence.
- **PASS** AX runs on top of Agent Substrate for sandboxed execution.
  - The claim describes the underlying architecture/dependency mentioned in the evidence.
- **PASS** AX is built to run millions of tasks per cluster.
  - The claim describes what AX is built for, as stated in the evidence.
- **FAIL** If you have used Kubernetes, `ax` will feel similar to Kubernetes. — wrong kind (should be Status)
  - The claim conveys the comparison to Kubernetes, adding the object of comparison for clarity/standalone status.

**Missed**
- The `ax ssh` command enables debugging.
- AX task definitions use the `ax.io/v1alpha1` API version.

---

## README.md > README.md > Why?

- **PASS** Agents are a new kind of workload.
  - The claim is a direct quote and correctly identifies the subject as a definition of agents.
- **PASS** Agents are neither stateless microservices nor run-to-completion batch jobs.
  - The claim is a direct quote and correctly describes what agents are not.
- **PASS** Agents accumulate state.
  - The claim is directly supported by the text and correctly identifies agent behavior.
- **PASS** Agents need strict isolation.
  - The claim is directly supported by the text and correctly identifies an agent requirement.
- **PASS** Agents call out to model APIs and tool servers.
  - The claim is directly supported by the text and correctly identifies an agent action.
- **PASS** Agents can burn money in a loop if nobody is watching.
  - The claim is a direct quote and accurately describes a potential agent behavior.
- **PASS** AX gives three small primitives that handle agent workloads declaratively.
  - The claim is a faithful summary of the text's assertion regarding the number and purpose of primitives.
- **PASS** Task is for running untrusted agent code in an isolated sandbox with CPU/memory limits.
  - The claim is a direct extraction from the table and correctly identifies the purpose of the Task primitive.
- **PASS** Workspace is for pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm.
  - The claim is a direct extraction from the table and correctly identifies the purpose of the Workspace primitive.
- **PASS** Model is for configuring which LLM the platform itself uses, with credentials from a Kubernetes secret.
  - The claim is a direct extraction from the table and correctly identifies the purpose of the Model primitive.
- **PASS** Gateway decides which hosts an agent can reach.
  - The claim correctly identifies one function of the Gateway primitive based on the table.
- **PASS** Gateway injects credentials without the agent ever seeing them.
  - The claim correctly identifies the second function of the Gateway primitive based on the table.
- **PASS** `ax suspend` pauses an idle agent.
  - The claim correctly identifies the action of the 'ax suspend' command based on the table.
- **PASS** `ax resume` resumes an agent later with its `/workspace` intact.
  - The claim correctly identifies the action and benefit of the 'ax resume' command based on the table.
- **PASS** `ax ssh` shells into a running agent to see what the agent is doing.
  - The claim correctly identifies the function of the 'ax ssh' command based on the table.
- **PASS** In AX, everything is expressed as `ax.io/v1alpha1` manifests.
  - The claim is a direct extraction from the text and correctly identifies the system design.
- **PASS** In AX, everything is created with a single command.
  - The claim is a direct extraction from the text and correctly identifies a system property.

---

## README.md > README.md > Quick start > 1. Install AX

- **PASS** On `v0.4.0`, users must use `ax apply` where the docs say `ax create`.
  - The evidence provides a specific instruction for version 0.4.0, which the claim correctly identifies as a rule.
- **FAIL** AX Studio can be used to set up AX on your computer. — wrong kind (should be Purpose)
  - The evidence suggests using AX Studio for the purpose of setting up AX, which the claim accurately reflects.
- **FAIL** AX Studio can be used to start tasks from a local app instead of using the CLI below. — not standalone, wrong kind (should be Purpose)
  - While the evidence supports the claim, the claim is not standalone because it relies on the relative reference 'the CLI below'.

**Missed**
- AX can be installed via a curl command.
- The directory $HOME/.ax/bin must be added to the PATH.

---

## README.md > README.md > Quick start > 2. Start AX

- **PASS** AX can also be started on an existing cluster with Agent Substrate.
  - The evidence describes an alternative method to start AX on a cluster using Agent Substrate, which directly supports the claim.

**Missed**
- AX can be started locally using the command `ax local start`.

---

## README.md > README.md > Quick start > Run your first task

- **PASS** The first resume also waits for the workspace to initialize by cloning the workspace's git repos.
  - The evidence explicitly states that the first resume waits for workspace initialization by cloning git repos, which the claim accurately reflects.
- **PASS** The first resume can take a while because the first resume waits for the workspace to initialize.
  - The evidence uses 'so' to establish a causal link between the initialization wait and the duration, which the claim captures by using 'because'.
- **PASS** If the CLI gives up first, the task keeps coming up in the background.
  - The evidence directly supports the statement regarding the task continuing in the background if the CLI gives up.
- **PASS** `ax get tasks` tells you where the task is.
  - The evidence states that `ax get tasks` is used to find the task's location.
- **PASS** Every Task runs an image pinned by digest.
  - The evidence explicitly states that every Task runs an image pinned by digest.
- **PASS** Every Task runs an image named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
  - The evidence provides the specific fields or sources used to name the task image.

**Missed**
- New tasks start in a Suspended state.
- Resuming a task schedules the actor and starts it.
- ax suspend task checkpoints and pauses a task.
- ax resume task restarts the command on the saved workspace.

---

## README.md > README.md > Quick start > Prebuilt agent images

- **PASS** Ready-to-run agent images are published from agentexecutor/images.
  - The evidence specifies the location where the images are published, which matches the claim.
- **PASS** Antigravity is a ready-to-run agent image.
  - The evidence uses Antigravity as an example of the agent images, supporting the claim's categorization.
- **PASS** Each ready-to-run agent image's README has a complete Gateway and Task manifest.
  - The evidence states the contents of the README for each image, which the claim correctly conveys.

---

## README.md > README.md > Documentation

- **PASS** The Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping the agent's Gemini API key outside the sandbox, and checking what the sandbox can see.
  - The evidence describes the purpose of the Quickstart guide, which matches the claim.
- **PASS** The Local Installer guide is for walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The evidence describes the purpose of the Local Installer guide, which matches the claim.
- **PASS** AX Studio is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
  - The evidence describes what AX Studio is for, which matches the claim.
- **PASS** The Concepts guide is for learning what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The evidence describes the purpose of the Concepts guide, which matches the claim.
- **PASS** The Manifests guide is for writing your own YAML, with an annotated example of every kind.
  - The evidence describes the purpose of the Manifests guide, which matches the claim.
- **PASS** The Sandbox guide is for seeing what the runner does on boot and what a command can rely on: metadata server, guest services, and environment.
  - The evidence describes the purpose of the Sandbox guide, which matches the claim.
- **PASS** The Runners guide is for understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
  - The evidence describes the purpose of the Runners guide, which matches the claim.
- **PASS** The Sessions guide is for associating multi-turn tasks with one `sessionId` and bringing your own session storage.
  - The evidence describes the purpose of the Sessions guide, which matches the claim.
- **PASS** The Networking guide is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
  - The evidence describes the purpose of the Networking guide, which matches the claim.
- **PASS** The Observability guide is for collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
  - The evidence describes the purpose of the Observability guide, which matches the claim.
- **PASS** The Architecture guide is for understanding how the control plane fits together, plus the API reference.
  - The evidence describes the purpose of the Architecture guide, which matches the claim.
- **PASS** The Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
  - The evidence describes the purpose of the Development guide, which matches the claim.
- **PASS** The Roadmap guide is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The evidence describes the purpose of the Roadmap guide, which matches the claim.

---

## README.md > README.md > CLI usage

- **PASS** `ax` talks to the control plane over gRPC.
  - The evidence directly states the communication protocol used by `ax`.
- **PASS** `ax` is deliberately `kubectl`-shaped.
  - The evidence states that `ax` is designed to follow the structure of `kubectl`.
- **PASS** `ax` provides `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
  - The evidence lists the specific verbs that constitute the `kubectl`-like interface of `ax`.

---

## README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** `ax` follows the active Kubernetes context.
  - The evidence directly states that `ax` follows the active Kubernetes context.
- **PASS** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence describes the automated behavior of `ax` when a user switches clusters.

**Missed**
- The `--context` flag can be used to target a specific Kubernetes context without switching the active context.

---

## README.md > README.md > CLI usage > Global flags

- **PASS** The `-a`, `--atespace` flag sets the Atespace scope for the command.
  - The evidence provides the description of the flag, which the claim correctly interprets as the flag's function.
- **PASS** The `-a`, `--atespace` flag defaults to `default`.
  - The evidence explicitly states 'default' as the default value for the flag.
- **PASS** The `-n`, `--namespace` flag specifies the Kubernetes namespace where AX is installed.
  - The evidence provides the description of the flag, which the claim correctly interprets as the flag's purpose.
- **PASS** The `-n`, `--namespace` flag defaults to `ax-system`.
  - The evidence explicitly states 'ax-system' as the default value for the flag.
- **PASS** The `--context` flag specifies the Kubernetes context to target.
  - The evidence provides the description of the flag, which the claim correctly interprets as its function.
- **PASS** The `--context` flag defaults to the active `kubectx` / `current-context`.
  - The evidence provides the default value for the flag.
- **PASS** The `--server` flag sets the control plane address, bypassing auto-detection.
  - The evidence provides the description of the flag, which the claim correctly interprets as its function.
- **PASS** The `--server` flag defaults to the value derived from the kube context, or `$AX_SERVER`.
  - The evidence provides the default value for the flag.
- **PASS** The `--trace` flag traces the command and prints the command's trace ID to stderr.
  - The evidence provides the core description of the flag's functionality.
- **PASS** The `--trace` flag's RPCs send a sampled W3C `traceparent`.
  - The evidence contains the specific detail regarding RPCs and traceparents.
- **PASS** With the `--trace` flag, CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
  - The evidence describes the conditional export of spans over OTLP.
- **PASS** Without the `--trace` flag, the CLI sends no trace context.
  - The evidence describes what happens regarding trace context when the flag is absent.
- **PASS** Without the `--trace` flag, ax-server samples on its own.
  - The evidence describes the behavior of the server when the flag is absent.
- **PASS** The `--trace` flag defaults to off.
  - The evidence provides the default value for the flag.

---

## README.md > README.md > AX and Agent Substrate

- **PASS** Agent Substrate is the compute runtime layer AX relies on.
  - The evidence directly defines the relationship between Agent Substrate and AX as a compute runtime layer.
- **PASS** Agent Substrate schedules actors onto workers.
  - The evidence explicitly states that Agent Substrate performs the action of scheduling actors onto workers.
- **PASS** Agent Substrate isolates actors.
  - The evidence explicitly states that Agent Substrate isolates actors.
- **PASS** Agent Substrate suspends, resumes and snapshots actors.
  - The evidence explicitly states that Agent Substrate performs the actions of suspending, resuming, and snapshotting actors.
- **PASS** Agent Substrate also handles actors' networking, egress policies and credential injection.
  - The evidence states that Agent Substrate handles networking, egress policies, and credential injection for actors.
- **FAIL** Agent Substrate is a low-opinion system in terms of agentic abstractions. — wrong kind (should be Design)
  - The evidence describes the design philosophy of Agent Substrate, which is better categorized as Design than Definition.
- **PASS** Besides task execution, AX and Agent Substrate are orthogonal to each other.
  - The evidence describes the relationship between AX and Agent Substrate.
- **PASS** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
  - The evidence describes the future goals and intended scope of AX.
- **FAIL** AX is being built at Google as a portable agentic platform. — wrong kind (should be Status)
  - The evidence describes the current development context of AX, which is a status rather than a design property.
- **FAIL** AX runs the same way inside Google, on customer clusters, and on-prem. — wrong kind (should be Behaviour)
  - The evidence describes how and where AX operates, which describes its behaviour or design.

---

## README.md > README.md > License

- **PASS** The project is licensed under Apache License 2.0.
  - The evidence names the specific license, which supports the claim that this is the license chosen for the project.
- **PASS** The details of Apache License 2.0 are in the LICENSE file.
  - The evidence directs the reader to the LICENSE file for more information, supporting the claim that the details are located there.

