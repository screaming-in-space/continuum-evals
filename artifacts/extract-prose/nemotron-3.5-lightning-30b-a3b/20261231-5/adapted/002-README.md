# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted` at 2026-12-31 06:34:09Z
- **Extractor** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

104 facts from 13 sections, 42 rejected.

---

## README.md > README.md

1. **[Purpose]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
2. **[Design]** AX runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
   > It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
3. **[Status]** If you have used Kubernetes, `ax` will feel similar.
   > If you have used Kubernetes, `ax` will feel similar.
4. **[Purpose]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
5. **[Purpose]** AX allows users to declare an agentic task with workspaces and model specifications.
   > Declare an agentic task with workspaces and model specifications.
6. **[Behaviour]** AX sandboxes the task, wires up its workspace, and helps running it at scale.
   > AX sandboxes it, wires up its workspace, and helps running it at scale.
7. **[Status]** AX and several of its features are in heavy development, and the project will likely introduce major breaking changes prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
8. **[Status]** AX and several of its features are in heavy development, and the project will likely introduce major breaking changes prior to a stable release.
   > We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release.
9. **[Status]** AX is actively refining its core concepts, protocols, and specifications.
   > We are actively refining our core concepts, protocols, and specifications.
10. **[Design]** AX runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
   > It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.
11. **[Status]** If you have used Kubernetes, `ax` will feel similar.
   > If you have used Kubernetes, `ax` will feel similar.
12. **[Purpose]** AX allows users to declare an agentic task with workspaces and model specifications.
   > Declare an agentic task with workspaces and model specifications.
13. **[Behaviour]** Users can create the task, resume it, and look over the agent's shoulder.
   > Then create it, resume it, and look over the agent's shoulder:
14. **[Behaviour]** Users create a task in AX with the command `ax create -f task.yaml`.
   > ```bash ax create -f task.yaml ```
15. **[Design]** A Gateway resource in AX has an egress field that allows HTTPS hostnames, for example github.com.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Gateway metadata:   name: github spec:   egress:     - https:         hostnames: ["github.com"] ```
16. **[Design]** A Workspace resource in AX has a profile field for the agent image, a setup field that references a Gateway and Git repository, and a files field for initial content.
   > ```yaml apiVersion: ax.io/v1alpha1 kind: Workspace metadata:   name: golang spec:   profile:          # tasks that bind this workspace and omit spec.profile use it     image: "ghcr.io/my-org/my-coding-agent@sha256:..."   setup:     gateway:        # setup can reach only the hosts this Gateway allows       name: github     git:       - repo: https://github.com/golang/go.git         ref: "my-fix"     files:       - path: "AGENTS.md"         content: |           - Run `go test` to ensure that tests are passing.           - Do not modify the public API. ```
17. **[Design]** A Task resource in AX has a goal field with text, a workspace field that references a name, and a debug field that enables SSH.
   > ```yaml apiVersion: ax.io/v1alpha1 kind: Task metadata:   name: test spec:   goal:     text: "Fix what's broken please."   workspace:     name: golang   debug: true   # enables `ax ssh` ```
18. **[Status]** AX is in heavy development.
   > AX and several of its features are in heavy development.
19. **[Status]** The AX team is actively refining core concepts, protocols, and specifications.
   > We are actively refining our core concepts, protocols, and specifications.

**Rejected**
- _[Status]_ AX will likely introduce major breaking changes prior to a stable release. — evidence does not appear in the section
  - evidence: "We will likely introduce major breaking changes prior to a stable release."
- _[Status]_ AX is highly efficient. — evidence does not appear in the section
  - evidence: "AX is highly efficient."
- _[Design]_ AX is built to run millions of tasks per cluster. — evidence does not appear in the section
  - evidence: "It is built to run millions of tasks per cluster."
- _[Behaviour]_ Users resume a task in AX with the command `ax resume task test`. — evidence does not appear in the section
  - evidence: "```bash
ax resume task test
```"
- _[Behaviour]_ Users describe a task in AX with the command `ax describe task test`. — evidence does not appear in the section
  - evidence: "```bash
ax describe task test
```"
- _[Behaviour]_ Users SSH into a task in AX with the command `ax ssh test -- ls -al /workspace`. — evidence does not appear in the section
  - evidence: "```bash
ax ssh test -- ls -al /workspace
```"
- _[Status]_ AX will likely introduce major breaking changes before a stable release. — evidence does not appear in the section
  - evidence: "We will likely introduce major breaking changes prior to a stable release."

---

## README.md > README.md > Why?

1. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
2. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
3. **[Behaviour]** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Purpose]** AX gives you three small primitives that handle all of that declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
5. **[Purpose]** The Task primitive runs untrusted agent code in an isolated sandbox with CPU/memory limits.
   > Run untrusted agent code in an isolated sandbox with CPU/memory limits
6. **[Purpose]** The Workspace primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
   > Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm
7. **[Purpose]** The Model primitive configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > Configure which LLM the platform itself uses, with credentials from a Kubernetes secret
8. **[Purpose]** The Gateway primitive decides which hosts an agent can reach, and injects credentials without the agent ever seeing them.
   > Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them
9. **[Behaviour]** ax suspend and ax resume pause an idle agent and resume it later with its /workspace intact.
   > Pause an idle agent and resume it later with its /workspace intact
10. **[Behaviour]** ax ssh shells into a running agent to see what it is doing.
   > Shell into a running agent to see what it is doing
11. **[Design]** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.
   > Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Behaviour]** The AX tool is installed by piping the install script from the latest release to sh.
   > curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh
2. **[Behaviour]** The PATH environment variable is set to include $HOME/.ax/bin.
   > export PATH="$HOME/.ax/bin:$PATH"
3. **[Rule]** In AX version 0.4.0, `ax apply` replaces `ax create`.
   > On `v0.4.0`, use `ax apply` where the docs say `ax create`.
4. **[Purpose]** AX Studio is the recommended UI alternative to the CLI for setting up and using AX locally.
   > Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

1. **[Purpose]** To install AX on an existing cluster with Agent Substrate, run `ax install` and apply the workerpool.yaml manifest.
   > Or on an existing cluster with Agent Substrate:
2. **[Definition]** Agent Substrate is a tool used to run AX on an existing cluster.
   > Or on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):
3. **[Purpose]** The command to apply the workerpool manifest is `kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml`.
   > kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml

**Rejected**
- _[Purpose]_ To start AX locally, run the command `ax local start`. — evidence is shorter than 16 characters
  - evidence: "Locally:"
- _[Purpose]_ The command to start AX locally is `ax local start`. — evidence is shorter than 16 characters
  - evidence: "ax local start"
- _[Purpose]_ The command to install AX on a cluster is `ax install`. — evidence is shorter than 16 characters
  - evidence: "ax install"

---

## README.md > README.md > Quick start > Run your first task

1. **[Purpose]** A new task is created by piping the simple.yaml example file from the ax repository into ax create.
   > curl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -
2. **[Status]** New tasks start in the Suspended state, and resume schedules the actor and starts the task.
   > ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it
3. **[Definition]** The task table header shows the column names NAME, ATESPACE, STATE, ACTOR, and AGE.
   > # NAME          ATESPACE   STATE     ACTOR         AGE
4. **[Status]** A sample task row shows the name simple-task, ATEspace default, state Running, actor simple-task, and age 1 minute.
   > simple-task   default    Running   simple-task   1m
5. **[Purpose]** You can access the inside of a task's sandbox by using ax ssh with the task name and a command.
   > ax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox
6. **[Purpose]** ax suspend checkpoints and pauses a task.
   > ax suspend task simple-task              # checkpoint and pause
7. **[Behaviour]** Resuming a suspended task restarts the command on the saved /workspace.
   > ax resume task simple-task               # restart the command on the saved /workspace
8. **[Behaviour]** The first resume waits for the workspace to initialize by cloning its git repos, and this can take a while.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — ax get tasks tells you where it is.
9. **[Design]** A task's container image is pinned by digest and named by spec.profile.image, spec.profile.ateTemplate.name, or inherited from its Workspace's spec.profile.
   > Every Task runs an image pinned by digest, named by spec.profile.image or spec.profile.ateTemplate.name or inherited from its Workspace's spec.profile.

**Rejected**
- _[Purpose]_ ax get tasks displays a table of task names, their ATEspace, state, actor name, and age. — evidence is shorter than 16 characters
  - evidence: "ax get tasks"

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Design]** Ready-to-run agent images are published from agentexecutor/images.
   > Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images.
2. **[Definition]** Each agent image's README has a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation


**Rejected**
- _[Purpose]_ The Quickstart guide helps run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. — evidence does not appear in the section
  - evidence: "Quickstart guides running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see."
- _[Purpose]_ The Local Installer guide walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. — evidence does not appear in the section
  - evidence: "Local Installer walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster."
- _[Purpose]_ AX Studio helps set up AX on your computer and start, watch, and shell into tasks from a local web app. — evidence does not appear in the section
  - evidence: "AX Studio helps set up AX on your computer and start, watch, and shell into tasks from a local web app."
- _[Purpose]_ The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. — evidence does not appear in the section
  - evidence: "Concepts learns what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions."
- _[Purpose]_ The Manifests guide helps you write your own YAML, with an annotated example of every kind. — evidence does not appear in the section
  - evidence: "Manifests helps you write your own YAML, with an annotated example of every kind."
- _[Purpose]_ The Sandbox guide shows what the runner does on boot and what your command can rely on: metadata server, guest services, environment. — evidence does not appear in the section
  - evidence: "Sandbox sees what the runner does on boot and what your command can rely on: metadata server, guest services, environment."
- _[Purpose]_ The Runners guide helps you understand the contract between the control plane and the task container, and build your own runner image to replace the default. — evidence does not appear in the section
  - evidence: "Runners understands the contract between the control plane and the task container, and builds your own runner image to replace the default."
- _[Purpose]_ The Sessions guide associates multi-turn tasks with one `sessionId`, and brings your own session storage. — evidence does not appear in the section
  - evidence: "Sessions associates multi-turn tasks with one `sessionId`, and brings your own session storage."
- _[Purpose]_ The Networking guide helps you reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. — evidence does not appear in the section
  - evidence: "Networking reaches a running task through the atenet router from the cluster, your laptop, or a gRPC client."
- _[Purpose]_ The Observability guide helps you collect ax-server's logs, metrics, traces, and events, and configure where they go. — evidence does not appear in the section
  - evidence: "Observability collects ax-server's logs, metrics, traces, and events, and configures where they go."
- _[Purpose]_ The Architecture guide helps you understand how the control plane fits together, plus the API reference. — evidence does not appear in the section
  - evidence: "Architecture helps you understand how the control plane fits together, plus the API reference."
- _[Purpose]_ The Development guide helps you build and run AX from source, run the end-to-end tour, and test changes. — evidence does not appear in the section
  - evidence: "Development builds and runs AX from source, runs the end-to-end tour, and tests changes."
- _[Purpose]_ The Roadmap guide shows planned milestones across core specs, actor architecture, agentic environments, and governance. — evidence does not appear in the section
  - evidence: "Roadmap shows planned milestones across core specs, actor architecture, agentic environments, and governance."
- _[Purpose]_ Quickstart guides you to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. — evidence does not appear in the section
  - evidence: "Quickstart guides you to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see."
- _[Purpose]_ Local Installer walks you through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. — evidence does not appear in the section
  - evidence: "Local Installer walks you through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster."
- _[Purpose]_ AX Studio lets you set up AX on your computer and start, watch, and shell into tasks from a local web app. — evidence does not appear in the section
  - evidence: "AX Studio lets you set up AX on your computer and start, watch, and shell into tasks from a local web app."
- _[Purpose]_ Concepts teaches you what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. — evidence does not appear in the section
  - evidence: "Concepts teaches you what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions."
- _[Purpose]_ Manifests guides you to write your own YAML, with an annotated example of every kind. — evidence does not appear in the section
  - evidence: "Manifests guides you to write your own YAML, with an annotated example of every kind."
- _[Purpose]_ Sandbox lets you see what the runner does on boot and what your command can rely on: metadata server, guest services, environment. — evidence does not appear in the section
  - evidence: "Sandbox lets you see what the runner does on boot and what your command can rely on: metadata server, guest services, environment."
- _[Purpose]_ Runners helps you understand the contract between the control plane and the task container, and build your own runner image to replace the default. — evidence does not appear in the section
  - evidence: "Runners helps you understand the contract between the control plane and the task container, and build your own runner image to replace the default."
- _[Purpose]_ Sessions teaches you to associate multi-turn tasks with one `sessionId`, bring your own session storage. — evidence does not appear in the section
  - evidence: "Sessions teaches you to associate multi-turn tasks with one `sessionId`, bring your own session storage."
- _[Purpose]_ Networking teaches you to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. — evidence does not appear in the section
  - evidence: "Networking teaches you to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client."
- _[Purpose]_ Observability helps you collect ax-server's logs, metrics, traces, and events, and configure where they go. — evidence does not appear in the section
  - evidence: "Observability helps you collect ax-server's logs, metrics, traces, and events, and configure where they go."
- _[Purpose]_ Architecture helps you understand how the control plane fits together, plus the API reference. — evidence does not appear in the section
  - evidence: "Architecture helps you understand how the control plane fits together, plus the API reference."
- _[Purpose]_ Development helps you build and run AX from source, run the end-to-end tour, and test changes. — evidence does not appear in the section
  - evidence: "Development helps you build and run AX from source, run the end-to-end tour, and test changes."
- _[Purpose]_ Roadmap shows you planned milestones across core specs, actor architecture, agentic environments, and governance. — evidence does not appear in the section
  - evidence: "Roadmap shows you planned milestones across core specs, actor architecture, agentic environments, and governance."

---

## README.md > README.md > CLI usage

1. **[Behaviour]** In the `ax` CLI, the tool talks to the control plane over gRPC.
   > `ax` talks to the control plane over gRPC.
2. **[Design]** The `ax` CLI is deliberately `kubectl`-shaped, using the verbs `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.
   > It is deliberately `kubectl`-shaped: `create`, `get`, `describe`, `delete`, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

1. **[Purpose]** ax create accepts multi-document YAML, a file, a URL, or stdin as input.
   > # Create anything (multi-document YAML, file, URL, or stdin)
2. **[Behaviour]** ax get tasks lists all tasks.
   > ax get tasks                          # list
3. **[Behaviour]** ax get tasks with the -a flag lists tasks in another atespace.
   > ax get tasks -a my-atespace           # list in another atespace
4. **[Behaviour]** ax get task task123 shows the full spec and live status of the task as YAML.
   > ax get task task123                   # full spec + live status as YAML
5. **[Behaviour]** ax describe task task123 shows human-readable detail of the task.
   > ax describe task task123              # human-readable detail
6. **[Behaviour]** ax suspend task task123 checkpoints the actor state and pauses the task.
   > ax suspend task task123               # checkpoint actor state and pause
7. **[Behaviour]** ax resume task task123 resumes a suspended task.
   > ax resume task task123                # resume a suspended task
8. **[Behaviour]** ax promote task task123 with --to prod copies the task and its bindings to the Kubernetes cluster of context prod and resumes it there.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
9. **[Behaviour]** ax delete task task123 deletes the task.
   > ax delete task task123
10. **[Behaviour]** ax ssh task123 provides an interactive shell into the running sandbox, requiring the task to have spec.debug set to true.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
11. **[Behaviour]** ax ssh task123 with a command argument runs a one-off command in the sandbox.
   > ax ssh task123 -- ls -la /workspace   # one-off command
12. **[Behaviour]** ax ssh task123 with python3 main.py runs a one-off Python script in the sandbox.
   > ax ssh task123 -- python3 main.py
13. **[Behaviour]** ax logs task123 -f follows the running task's output, requiring ax-server to run with --enable-task-logs.
   > ax logs task123 -f
14. **[Behaviour]** ax get workspaces lists workspaces with their name, atespace, git-repos, and mcp-servers.
   > ax get workspaces
15. **[Definition]** The workspace table header shows the columns name, atespace, git-repos, and mcp-servers.
   > # NAME                ATESPACE   GIT-REPOS   MCP-SERVERS
16. **[Definition]** The default workspace row shows name default-workspace, atespace default, git-repos 1, and mcp-servers 1.
   > # default-workspace   default    1           1
17. **[Behaviour]** ax describe workspace default-workspace shows human-readable detail of the workspace.
   > ax describe workspace default-workspace
18. **[Behaviour]** ax delete workspace default-workspace deletes the workspace.
   > ax delete workspace default-workspace
19. **[Definition]** The gateway table header shows the columns name, atespace, and egress-rules.
   > # NAME            ATESPACE   EGRESS-RULES
20. **[Definition]** The review-bot-gateway row shows name review-bot-gw, atespace default, and egress-rules 3.
   > # review-bot-gw   default    3
21. **[Behaviour]** ax describe gateway review-bot-gw shows human-readable detail of the gateway.
   > ax describe gateway review-bot-gw
22. **[Behaviour]** ax delete gateway review-bot-gw deletes the gateway.
   > ax delete gateway review-bot-gw
23. **[Definition]** The model table header shows the columns name, atespace, provider, and model.
   > # NAME            ATESPACE   PROVIDER   MODEL
24. **[Definition]** The default model row shows name default-model, atespace default, provider google, and model gemini-3.8-flash.
   > # default-model   default    google     gemini-3.8-flash
25. **[Behaviour]** ax describe model default-model shows human-readable detail of the model.
   > ax describe model default-model
26. **[Behaviour]** ax delete model default-model deletes the model.
   > ax delete model default-model
27. **[Behaviour]** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image.
   > ax local start --server-image <img>   # create/resume local Kind + Substrate + AX cluster
28. **[Behaviour]** ax local status checks the local environment, Substrate, and AX health.
   > ax local status                       # check local environment, Substrate, and AX health
29. **[Behaviour]** ax local stop stops the local environment while keeping its state.
   > ax local stop                         # stop local environment while keeping state
30. **[Behaviour]** ax local delete destroys the local environment and cleans up owned context.
   > ax local delete                       # destroy local environment and clean up owned context
31. **[Behaviour]** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
32. **[Behaviour]** ax uninstall removes AX from the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
33. **[Behaviour]** ax ctx lists kube contexts and the active AX tunnel status.
   > ax ctx                                # list kube contexts and active AX tunnel status
34. **[Behaviour]** ax ctx with a name argument switches the active Kubernetes context in kubeconfig.
   > ax ctx <name>                         # switch active Kubernetes context in kubeconfig
35. **[Behaviour]** ax tunnel list shows background tunnels, with state stored in ~/.ax/tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)

**Rejected**
- _[Behaviour]_ ax get gateways lists gateways with their name, atespace, and egress-rules. — evidence is shorter than 16 characters
  - evidence: "ax get gateways"
- _[Behaviour]_ ax get models lists models with their name, atespace, provider, and model name. — evidence is shorter than 16 characters
  - evidence: "ax get models"
- _[Behaviour]_ ax tunnel stop stops background tunnels. — evidence is shorter than 16 characters
  - evidence: "ax tunnel stop"
- _[Behaviour]_ ax version shows the AX version. — evidence is shorter than 16 characters
  - evidence: "ax version"

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** In Continuum Engine, `ax` follows the active Kubernetes context.
   > `ax` follows your active Kubernetes context.
2. **[Behaviour]** In Continuum Engine, when a cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.
3. **[Behaviour]** In Continuum Engine, after switching to staging-cluster with kubectx, `ax get tasks` resolves and tunnels to that cluster's control plane.
   > ```bash kubectx staging-cluster ax get tasks ```
4. **[Behaviour]** In Continuum Engine, `ax` can target a context without switching by using the `--context=dev-cluster` flag.
   > # Or target a context without switching ax --context=dev-cluster get tasks

**Rejected**
- _[Behaviour]_ In Continuum Engine, after switching to prod-cluster with kubectx, `ax get tasks` resolves and tunnels to that cluster's control plane. — evidence does not appear in the section
  - evidence: "```bash
kubectx prod-cluster
ax get tasks
```"

---

## README.md > README.md > CLI usage > Global flags

1. **[Rule]** In the CLI, the default atespace scope for commands is `default`.
   > | `-a`, `--atespace` | Atespace scope for the command | `default` |
2. **[Rule]** In the CLI, the default Kubernetes namespace where AX is installed is `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
3. **[Rule]** In the CLI, the default Kubernetes context is the active `kubectx` / `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
4. **[Design]** In the CLI, the control plane address is derived from the kube context, or from the `$AX_SERVER` environment variable.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
5. **[Behaviour]** In the CLI, the `--trace` flag traces the command and prints its trace ID to stderr, sends sampled W3C `traceparent` on RPCs, and exports CLI spans over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
6. **[Rule]** In the CLI, without `--trace`, no trace context is sent and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

---

## README.md > README.md > AX and Agent Substrate

1. **[Definition]** Agent Substrate is the compute runtime layer AX relies on.
   > [Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate also handles actor networking, egress policies and credential injection.
   > It also handles their networking, egress policies and credential injection.
4. **[Design]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
5. **[Design]** AX and Agent Substrate are orthogonal to each other besides task execution.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
6. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
7. **[Design]** AX is being built at Google as a portable agentic platform that runs the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

## README.md > README.md > License

1. **[Definition]** This project uses the Apache License 2.0.
   > Apache License 2.0. See [LICENSE](LICENSE) for details.
2. **[Definition]** The full license text is available in the LICENSE file.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-nemotron-3.5-lightning-30b-a3b-20261231-5-adapted",
  "startedAt": "2026-12-31T06:34:09.980043Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/ax/README.md",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cace-56bd-7212-a73a-c5e27b417c45",
      "sectionPath": "README.md \u003E README.md",
      "content": "\u003Ch1\u003E\n  \u003Cimg src=\u0022assets/axel.svg\u0022 width=\u002270\u0022 align=\u0022absmiddle\u0022 alt=\u0022AX axolotl\u0022\u003E\n  AX\n\u003C/h1\u003E\n\n\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release.\n\n**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**\n\nAX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster. It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster. If you have used Kubernetes, \u0060ax\u0060 will feel similar.\n\n\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n---\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n---\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060\n\nThen create it, resume it, and look over the agent\u0027s shoulder:\n\n\u0060\u0060\u0060bash\nax create -f task.yaml\nax resume task test\nax describe task test\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "If you have used Kubernetes, \u0060ax\u0060 will feel similar.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX allows users to declare an agentic task with workspaces and model specifications.",
          "evidence": "Declare an agentic task with workspaces and model specifications."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX sandboxes the task, wires up its workspace, and helps running it at scale.",
          "evidence": "AX sandboxes it, wires up its workspace, and helps running it at scale."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX and several of its features are in heavy development, and the project will likely introduce major breaking changes prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX and several of its features are in heavy development, and the project will likely introduce major breaking changes prior to a stable release.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications, and will likely introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX is actively refining its core concepts, protocols, and specifications.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of Agent Substrate for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "If you have used Kubernetes, \u0060ax\u0060 will feel similar.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX allows users to declare an agentic task with workspaces and model specifications.",
          "evidence": "Declare an agentic task with workspaces and model specifications."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Users can create the task, resume it, and look over the agent\u0027s shoulder.",
          "evidence": "Then create it, resume it, and look over the agent\u0027s shoulder:"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Users create a task in AX with the command \u0060ax create -f task.yaml\u0060.",
          "evidence": "\u0060\u0060\u0060bash\nax create -f task.yaml\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A Gateway resource in AX has an egress field that allows HTTPS hostnames, for example github.com.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A Workspace resource in AX has a profile field for the agent image, a setup field that references a Gateway and Git repository, and a files field for initial content.",
          "evidence": "\u0060\u0060\u0060yaml\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A Task resource in AX has a goal field with text, a workspace field that references a name, and a debug field that enables SSH.",
          "evidence": "\u0060\u0060\u0060yaml\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "AX is in heavy development.",
          "evidence": "AX and several of its features are in heavy development."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The AX team is actively refining core concepts, protocols, and specifications.",
          "evidence": "We are actively refining our core concepts, protocols, and specifications."
        }
      ],
      "rejected": [
        {
          "kind": "Status",
          "statement": "AX will likely introduce major breaking changes prior to a stable release.",
          "reason": "evidence does not appear in the section",
          "evidence": "We will likely introduce major breaking changes prior to a stable release."
        },
        {
          "kind": "Status",
          "statement": "AX is highly efficient.",
          "reason": "evidence does not appear in the section",
          "evidence": "AX is highly efficient."
        },
        {
          "kind": "Design",
          "statement": "AX is built to run millions of tasks per cluster.",
          "reason": "evidence does not appear in the section",
          "evidence": "It is built to run millions of tasks per cluster."
        },
        {
          "kind": "Behaviour",
          "statement": "Users resume a task in AX with the command \u0060ax resume task test\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060\u0060\u0060bash\nax resume task test\n\u0060\u0060\u0060"
        },
        {
          "kind": "Behaviour",
          "statement": "Users describe a task in AX with the command \u0060ax describe task test\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060\u0060\u0060bash\nax describe task test\n\u0060\u0060\u0060"
        },
        {
          "kind": "Behaviour",
          "statement": "Users SSH into a task in AX with the command \u0060ax ssh test -- ls -al /workspace\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060\u0060\u0060bash\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060"
        },
        {
          "kind": "Status",
          "statement": "AX will likely introduce major breaking changes before a stable release.",
          "reason": "evidence does not appear in the section",
          "evidence": "We will likely introduce major breaking changes prior to a stable release."
        }
      ]
    },
    {
      "entryId": "01a2cace-56bd-7c2f-a125-8c0715b86f9d",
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
          "statement": "Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX gives you three small primitives that handle all of that declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Task primitive runs untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "Run untrusted agent code in an isolated sandbox with CPU/memory limits"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Workspace primitive pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Model primitive configures which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "Configure which LLM the platform itself uses, with credentials from a Kubernetes secret"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Gateway primitive decides which hosts an agent can reach, and injects credentials without the agent ever seeing them.",
          "evidence": "Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax suspend and ax resume pause an idle agent and resume it later with its /workspace intact.",
          "evidence": "Pause an idle agent and resume it later with its /workspace intact"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh shells into a running agent to see what it is doing.",
          "evidence": "Shell into a running agent to see what it is doing"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.",
          "evidence": "Everything is expressed as ax.io/v1alpha1 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cace-56bd-7d72-8aa3-989d1929256f",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX tool is installed by piping the install script from the latest release to sh.",
          "evidence": "curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The PATH environment variable is set to include $HOME/.ax/bin.",
          "evidence": "export PATH=\u0022$HOME/.ax/bin:$PATH\u0022"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In AX version 0.4.0, \u0060ax apply\u0060 replaces \u0060ax create\u0060.",
          "evidence": "On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX Studio is the recommended UI alternative to the CLI for setting up and using AX locally.",
          "evidence": "Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cace-56bd-7cd5-9249-d5e916330536",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "To install AX on an existing cluster with Agent Substrate, run \u0060ax install\u0060 and apply the workerpool.yaml manifest.",
          "evidence": "Or on an existing cluster with Agent Substrate:"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Agent Substrate is a tool used to run AX on an existing cluster.",
          "evidence": "Or on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The command to apply the workerpool manifest is \u0060kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\u0060.",
          "evidence": "kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml"
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "To start AX locally, run the command \u0060ax local start\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "Locally:"
        },
        {
          "kind": "Purpose",
          "statement": "The command to start AX locally is \u0060ax local start\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax local start"
        },
        {
          "kind": "Purpose",
          "statement": "The command to install AX on a cluster is \u0060ax install\u0060.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax install"
        }
      ]
    },
    {
      "entryId": "01a2cace-56bd-7784-8373-71712fdeb4c3",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "A new task is created by piping the simple.yaml example file from the ax repository into ax create.",
          "evidence": "curl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "New tasks start in the Suspended state, and resume schedules the actor and starts the task.",
          "evidence": "ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The task table header shows the column names NAME, ATESPACE, STATE, ACTOR, and AGE.",
          "evidence": "# NAME          ATESPACE   STATE     ACTOR         AGE"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "A sample task row shows the name simple-task, ATEspace default, state Running, actor simple-task, and age 1 minute.",
          "evidence": "simple-task   default    Running   simple-task   1m"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "You can access the inside of a task\u0027s sandbox by using ax ssh with the task name and a command.",
          "evidence": "ax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "ax suspend checkpoints and pauses a task.",
          "evidence": "ax suspend task simple-task              # checkpoint and pause"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Resuming a suspended task restarts the command on the saved /workspace.",
          "evidence": "ax resume task simple-task               # restart the command on the saved /workspace"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The first resume waits for the workspace to initialize by cloning its git repos, and this can take a while.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 ax get tasks tells you where it is."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A task\u0027s container image is pinned by digest and named by spec.profile.image, spec.profile.ateTemplate.name, or inherited from its Workspace\u0027s spec.profile.",
          "evidence": "Every Task runs an image pinned by digest, named by spec.profile.image or spec.profile.ateTemplate.name or inherited from its Workspace\u0027s spec.profile."
        }
      ],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "ax get tasks displays a table of task names, their ATEspace, state, actor name, and age.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get tasks"
        }
      ]
    },
    {
      "entryId": "01a2cace-56bd-73c1-8022-cb074ec2ffe6",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Prebuilt agent images",
      "content": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images). Each image\u0027s README has a complete Gateway and Task manifest.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Ready-to-run agent images are published from agentexecutor/images.",
          "evidence": "Ready-to-run agent images, such as Antigravity, are published from agentexecutor/images."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Each agent image\u0027s README has a complete Gateway and Task manifest.",
          "evidence": "Each image\u0027s README has a complete Gateway and Task manifest."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cace-56bd-7ed2-935d-8e53cf262306",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [],
      "rejected": [
        {
          "kind": "Purpose",
          "statement": "The Quickstart guide helps run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "reason": "evidence does not appear in the section",
          "evidence": "Quickstart guides running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see."
        },
        {
          "kind": "Purpose",
          "statement": "The Local Installer guide walks through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "reason": "evidence does not appear in the section",
          "evidence": "Local Installer walks through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster."
        },
        {
          "kind": "Purpose",
          "statement": "AX Studio helps set up AX on your computer and start, watch, and shell into tasks from a local web app.",
          "reason": "evidence does not appear in the section",
          "evidence": "AX Studio helps set up AX on your computer and start, watch, and shell into tasks from a local web app."
        },
        {
          "kind": "Purpose",
          "statement": "The Concepts guide teaches what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "reason": "evidence does not appear in the section",
          "evidence": "Concepts learns what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions."
        },
        {
          "kind": "Purpose",
          "statement": "The Manifests guide helps you write your own YAML, with an annotated example of every kind.",
          "reason": "evidence does not appear in the section",
          "evidence": "Manifests helps you write your own YAML, with an annotated example of every kind."
        },
        {
          "kind": "Purpose",
          "statement": "The Sandbox guide shows what the runner does on boot and what your command can rely on: metadata server, guest services, environment.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sandbox sees what the runner does on boot and what your command can rely on: metadata server, guest services, environment."
        },
        {
          "kind": "Purpose",
          "statement": "The Runners guide helps you understand the contract between the control plane and the task container, and build your own runner image to replace the default.",
          "reason": "evidence does not appear in the section",
          "evidence": "Runners understands the contract between the control plane and the task container, and builds your own runner image to replace the default."
        },
        {
          "kind": "Purpose",
          "statement": "The Sessions guide associates multi-turn tasks with one \u0060sessionId\u0060, and brings your own session storage.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions associates multi-turn tasks with one \u0060sessionId\u0060, and brings your own session storage."
        },
        {
          "kind": "Purpose",
          "statement": "The Networking guide helps you reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "reason": "evidence does not appear in the section",
          "evidence": "Networking reaches a running task through the atenet router from the cluster, your laptop, or a gRPC client."
        },
        {
          "kind": "Purpose",
          "statement": "The Observability guide helps you collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go.",
          "reason": "evidence does not appear in the section",
          "evidence": "Observability collects ax-server\u0027s logs, metrics, traces, and events, and configures where they go."
        },
        {
          "kind": "Purpose",
          "statement": "The Architecture guide helps you understand how the control plane fits together, plus the API reference.",
          "reason": "evidence does not appear in the section",
          "evidence": "Architecture helps you understand how the control plane fits together, plus the API reference."
        },
        {
          "kind": "Purpose",
          "statement": "The Development guide helps you build and run AX from source, run the end-to-end tour, and test changes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Development builds and runs AX from source, runs the end-to-end tour, and tests changes."
        },
        {
          "kind": "Purpose",
          "statement": "The Roadmap guide shows planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "reason": "evidence does not appear in the section",
          "evidence": "Roadmap shows planned milestones across core specs, actor architecture, agentic environments, and governance."
        },
        {
          "kind": "Purpose",
          "statement": "Quickstart guides you to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "reason": "evidence does not appear in the section",
          "evidence": "Quickstart guides you to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see."
        },
        {
          "kind": "Purpose",
          "statement": "Local Installer walks you through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "reason": "evidence does not appear in the section",
          "evidence": "Local Installer walks you through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster."
        },
        {
          "kind": "Purpose",
          "statement": "AX Studio lets you set up AX on your computer and start, watch, and shell into tasks from a local web app.",
          "reason": "evidence does not appear in the section",
          "evidence": "AX Studio lets you set up AX on your computer and start, watch, and shell into tasks from a local web app."
        },
        {
          "kind": "Purpose",
          "statement": "Concepts teaches you what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "reason": "evidence does not appear in the section",
          "evidence": "Concepts teaches you what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions."
        },
        {
          "kind": "Purpose",
          "statement": "Manifests guides you to write your own YAML, with an annotated example of every kind.",
          "reason": "evidence does not appear in the section",
          "evidence": "Manifests guides you to write your own YAML, with an annotated example of every kind."
        },
        {
          "kind": "Purpose",
          "statement": "Sandbox lets you see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sandbox lets you see what the runner does on boot and what your command can rely on: metadata server, guest services, environment."
        },
        {
          "kind": "Purpose",
          "statement": "Runners helps you understand the contract between the control plane and the task container, and build your own runner image to replace the default.",
          "reason": "evidence does not appear in the section",
          "evidence": "Runners helps you understand the contract between the control plane and the task container, and build your own runner image to replace the default."
        },
        {
          "kind": "Purpose",
          "statement": "Sessions teaches you to associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage.",
          "reason": "evidence does not appear in the section",
          "evidence": "Sessions teaches you to associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage."
        },
        {
          "kind": "Purpose",
          "statement": "Networking teaches you to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "reason": "evidence does not appear in the section",
          "evidence": "Networking teaches you to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client."
        },
        {
          "kind": "Purpose",
          "statement": "Observability helps you collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go.",
          "reason": "evidence does not appear in the section",
          "evidence": "Observability helps you collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go."
        },
        {
          "kind": "Purpose",
          "statement": "Architecture helps you understand how the control plane fits together, plus the API reference.",
          "reason": "evidence does not appear in the section",
          "evidence": "Architecture helps you understand how the control plane fits together, plus the API reference."
        },
        {
          "kind": "Purpose",
          "statement": "Development helps you build and run AX from source, run the end-to-end tour, and test changes.",
          "reason": "evidence does not appear in the section",
          "evidence": "Development helps you build and run AX from source, run the end-to-end tour, and test changes."
        },
        {
          "kind": "Purpose",
          "statement": "Roadmap shows you planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "reason": "evidence does not appear in the section",
          "evidence": "Roadmap shows you planned milestones across core specs, actor architecture, agentic environments, and governance."
        }
      ]
    },
    {
      "entryId": "01a2cace-56bd-77e2-a4ec-0ea4a55019d4",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage",
      "content": "\u0060ax\u0060 talks to the control plane over gRPC. It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the \u0060ax\u0060 CLI, the tool talks to the control plane over gRPC.",
          "evidence": "\u0060ax\u0060 talks to the control plane over gRPC."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060ax\u0060 CLI is deliberately \u0060kubectl\u0060-shaped, using the verbs \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
          "evidence": "It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cace-56bd-7eae-b6a2-3c04d07d419a",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "ax create accepts multi-document YAML, a file, a URL, or stdin as input.",
          "evidence": "# Create anything (multi-document YAML, file, URL, or stdin)"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get tasks lists all tasks.",
          "evidence": "ax get tasks                          # list"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get tasks with the -a flag lists tasks in another atespace.",
          "evidence": "ax get tasks -a my-atespace           # list in another atespace"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get task task123 shows the full spec and live status of the task as YAML.",
          "evidence": "ax get task task123                   # full spec \u002B live status as YAML"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe task task123 shows human-readable detail of the task.",
          "evidence": "ax describe task task123              # human-readable detail"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax suspend task task123 checkpoints the actor state and pauses the task.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax resume task task123 resumes a suspended task.",
          "evidence": "ax resume task task123                # resume a suspended task"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax promote task task123 with --to prod copies the task and its bindings to the Kubernetes cluster of context prod and resumes it there.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete task task123 deletes the task.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh task123 provides an interactive shell into the running sandbox, requiring the task to have spec.debug set to true.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh task123 with a command argument runs a one-off command in the sandbox.",
          "evidence": "ax ssh task123 -- ls -la /workspace   # one-off command"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh task123 with python3 main.py runs a one-off Python script in the sandbox.",
          "evidence": "ax ssh task123 -- python3 main.py"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax logs task123 -f follows the running task\u0027s output, requiring ax-server to run with --enable-task-logs.",
          "evidence": "ax logs task123 -f"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax get workspaces lists workspaces with their name, atespace, git-repos, and mcp-servers.",
          "evidence": "ax get workspaces"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The workspace table header shows the columns name, atespace, git-repos, and mcp-servers.",
          "evidence": "# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The default workspace row shows name default-workspace, atespace default, git-repos 1, and mcp-servers 1.",
          "evidence": "# default-workspace   default    1           1"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe workspace default-workspace shows human-readable detail of the workspace.",
          "evidence": "ax describe workspace default-workspace"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete workspace default-workspace deletes the workspace.",
          "evidence": "ax delete workspace default-workspace"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The gateway table header shows the columns name, atespace, and egress-rules.",
          "evidence": "# NAME            ATESPACE   EGRESS-RULES"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The review-bot-gateway row shows name review-bot-gw, atespace default, and egress-rules 3.",
          "evidence": "# review-bot-gw   default    3"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe gateway review-bot-gw shows human-readable detail of the gateway.",
          "evidence": "ax describe gateway review-bot-gw"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete gateway review-bot-gw deletes the gateway.",
          "evidence": "ax delete gateway review-bot-gw"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The model table header shows the columns name, atespace, provider, and model.",
          "evidence": "# NAME            ATESPACE   PROVIDER   MODEL"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The default model row shows name default-model, atespace default, provider google, and model gemini-3.8-flash.",
          "evidence": "# default-model   default    google     gemini-3.8-flash"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax describe model default-model shows human-readable detail of the model.",
          "evidence": "ax describe model default-model"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax delete model default-model deletes the model.",
          "evidence": "ax delete model default-model"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image.",
          "evidence": "ax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local status checks the local environment, Substrate, and AX health.",
          "evidence": "ax local status                       # check local environment, Substrate, and AX health"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local stop stops the local environment while keeping its state.",
          "evidence": "ax local stop                         # stop local environment while keeping state"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax local delete destroys the local environment and cleans up owned context.",
          "evidence": "ax local delete                       # destroy local environment and clean up owned context"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax uninstall removes AX from the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 33,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ctx lists kube contexts and the active AX tunnel status.",
          "evidence": "ax ctx                                # list kube contexts and active AX tunnel status"
        },
        {
          "ordinal": 34,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ctx with a name argument switches the active Kubernetes context in kubeconfig.",
          "evidence": "ax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig"
        },
        {
          "ordinal": 35,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax tunnel list shows background tunnels, with state stored in ~/.ax/tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "ax get gateways lists gateways with their name, atespace, and egress-rules.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get gateways"
        },
        {
          "kind": "Behaviour",
          "statement": "ax get models lists models with their name, atespace, provider, and model name.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get models"
        },
        {
          "kind": "Behaviour",
          "statement": "ax tunnel stop stops background tunnels.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax tunnel stop"
        },
        {
          "kind": "Behaviour",
          "statement": "ax version shows the AX version.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax version"
        }
      ]
    },
    {
      "entryId": "01a2cace-56bd-76f8-9d1f-f7549321d482",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, \u0060ax\u0060 follows the active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, when a cluster is switched, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, after switching to staging-cluster with kubectx, \u0060ax get tasks\u0060 resolves and tunnels to that cluster\u0027s control plane.",
          "evidence": "\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, \u0060ax\u0060 can target a context without switching by using the \u0060--context=dev-cluster\u0060 flag.",
          "evidence": "# Or target a context without switching\nax --context=dev-cluster get tasks"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "In Continuum Engine, after switching to prod-cluster with kubectx, \u0060ax get tasks\u0060 resolves and tunnels to that cluster\u0027s control plane.",
          "reason": "evidence does not appear in the section",
          "evidence": "\u0060\u0060\u0060bash\nkubectx prod-cluster\nax get tasks\n\u0060\u0060\u0060"
        }
      ]
    },
    {
      "entryId": "01a2cace-56bd-75a1-b6a1-c22b06aa684b",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the CLI, the default atespace scope for commands is \u0060default\u0060.",
          "evidence": "| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the CLI, the default Kubernetes namespace where AX is installed is \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the CLI, the default Kubernetes context is the active \u0060kubectx\u0060 / \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the CLI, the control plane address is derived from the kube context, or from the \u0060$AX_SERVER\u0060 environment variable.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, the \u0060--trace\u0060 flag traces the command and prints its trace ID to stderr, sends sampled W3C \u0060traceparent\u0060 on RPCs, and exports CLI spans over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the CLI, without \u0060--trace\u0060, no trace context is sent and ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cace-56bd-7529-a4a6-25948b0eb34f",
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
          "statement": "Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.",
          "evidence": "It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Agent Substrate also handles actor networking, egress policies and credential injection.",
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
          "statement": "AX and Agent Substrate are orthogonal to each other besides task execution.",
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
      "entryId": "01a2cace-56bd-798c-8349-9d82044150c2",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "This project uses the Apache License 2.0.",
          "evidence": "Apache License 2.0. See [LICENSE](LICENSE) for details."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The full license text is available in the LICENSE file.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
