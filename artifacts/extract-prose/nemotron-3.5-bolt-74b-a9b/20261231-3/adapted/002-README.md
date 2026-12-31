# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/ax/README.md

- **Run** `extract-prose-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted` at 2026-12-31 01:52:54Z
- **Extractor** `nvidia-nemotron-3.5-bolt-74b-a9b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

114 facts from 13 sections, 16 rejected.

---

## README.md > README.md

1. **[Rule]** AX introduces major breaking changes prior to a stable release because AX is in heavy development and its core concepts, protocols, and specifications are being actively refined.
   > > [!WARNING] > AX and several of its features are in heavy development. We are actively > refining our core concepts, protocols, and specifications, and will likely > introduce major breaking changes prior to a stable release.
2. **[Behaviour]** AX sandboxes the agentic task, wires up its workspace, and helps run it at scale.
   > **Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**
3. **[Definition]** AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
   > AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.
4. **[Design]** AX runs on top of Agent Substrate for sandboxed execution.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
5. **[Intent]** AX is built to run millions of tasks per cluster.
   > It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster.
6. **[Status]** For someone who has used Kubernetes, `ax` will feel similar to Kubernetes.
   > If you have used Kubernetes, `ax` will feel similar.
7. **[Definition]** In AX, a Gateway is a resource that allows egress to specified hostnames.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Gateway metadata:   name: github spec:   egress:     - https:         hostnames: ["github.com"] ```
8. **[Definition]** In AX, a Workspace is a resource that holds a profile, a setup gateway, git repositories, and files.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Workspace metadata:   name: golang spec:   profile:          # tasks that bind this workspace and omit spec.profile use it     image: "ghcr.io/my-org/my-coding-agent@sha256:..."   setup:     gateway:        # setup can reach only the hosts this Gateway allows       name: github     git:       - repo: https://github.com/golang/go.git         ref: "my-fix"     files:       - path: "AGENTS.md"         content: |           - Run `go test` to ensure that tests are passing.           - Do not modify the public API. ```
9. **[Rule]** In a Workspace, tasks that bind this Workspace and omit spec.profile use the Workspace's profile.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Workspace metadata:   name: golang spec:   profile:          # tasks that bind this workspace and omit spec.profile use it     image: "ghcr.io/my-org/my-coding-agent@sha256:..."   setup:     gateway:        # setup can reach only the hosts this Gateway allows       name: github     git:       - repo: https://github.com/golang/go.git         ref: "my-fix"     files:       - path: "AGENTS.md"         content: |           - Run `go test` to ensure that tests are passing.           - Do not modify the public API. ```
10. **[Rule]** In a Workspace, setup can reach only the hosts the Workspace's gateway allows.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Workspace metadata:   name: golang spec:   profile:          # tasks that bind this workspace and omit spec.profile use it     image: "ghcr.io/my-org/my-coding-agent@sha256:..."   setup:     gateway:        # setup can reach only the hosts this Gateway allows       name: github     git:       - repo: https://github.com/golang/go.git         ref: "my-fix"     files:       - path: "AGENTS.md"         content: |           - Run `go test` to ensure that tests are passing.           - Do not modify the public API. ```
11. **[Definition]** In AX, a Task is a resource that declares a goal, binds to a workspace, and has a debug flag.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Task metadata:   name: test spec:   goal:     text: "Fix what's broken please."   workspace:     name: golang   debug: true   # enables `ax ssh` ```
12. **[Behaviour]** In a Task, the debug flag enables `ax ssh`.
   > ```yaml # task.yaml apiVersion: ax.io/v1alpha1 kind: Task metadata:   name: test spec:   goal:     text: "Fix what's broken please."   workspace:     name: golang   debug: true   # enables `ax ssh` ```
13. **[Behaviour]** A user creates a task in AX by running `ax create -f task.yaml`.
   > Then create it, resume it, and look over the agent's shoulder:
14. **[Behaviour]** A user resumes a task in AX by running `ax resume task test`.
   > Then create it, resume it, and look over the agent's shoulder:
15. **[Behaviour]** A user looks over the agent's shoulder in AX by running `ax describe task test` or `ax ssh test -- ls -al /workspace`.
   > Then create it, resume it, and look over the agent's shoulder:

---

## README.md > README.md > Why?

1. **[Definition]** An agent is a new kind of workload that is neither a stateless microservice nor a run-to-completion batch job.
   > Agents are a new kind of workload.
2. **[Behaviour]** An agent is meant to accumulate state, to call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
3. **[Design]** An agent needs strict isolation.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Purpose]** AX gives three small primitives that handle agent workloads declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
5. **[Behaviour]** For running untrusted agent code in an isolated sandbox with CPU/memory limits, AX gives Task.
   > | You want to... | AX gives you |
6. **[Behaviour]** For pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm, AX gives Workspace.
   > | You want to... | AX gives you |
7. **[Behaviour]** For configuring which LLM the platform itself uses, with credentials from a Kubernetes secret, AX gives Model.
   > | You want to... | AX gives you |
8. **[Behaviour]** For deciding which hosts an agent can reach and injecting credentials without the agent ever seeing them, AX gives Gateway.
   > | You want to... | AX gives you |
9. **[Behaviour]** ax suspend pauses an idle agent and resumes it later with its /workspace intact.
   > Pause an idle agent and resume it later with its /workspace intact
10. **[Behaviour]** ax resume resumes an idle agent paused by ax suspend with its /workspace intact.
   > ax suspend / ax resume
11. **[Behaviour]** ax ssh shells into a running agent to see what it is doing.
   > Shell into a running agent to see what it is doing
12. **[Design]** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.
   > Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.
13. **[Intent]** Task is meant to run untrusted agent code in an isolated sandbox with CPU and memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | Task |
14. **[Intent]** Workspace is meant to pre-wire Git repos, MCP servers, and skill packages so that every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | Workspace |
15. **[Intent]** Model is meant to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | Model |
16. **[Intent]** Gateway is meant to decide which hosts an agent can reach.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | Gateway |
17. **[Intent]** Gateway is meant to inject credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | Gateway |

---

## README.md > README.md > Quick start > 1. Install AX

1. **[Behaviour]** AX is installed by downloading and executing the install script from the latest AX release on GitHub.
   > curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh
2. **[Behaviour]** The AX bin directory under the home directory is added to PATH so the ax command is available.
   > export PATH="$HOME/.ax/bin:$PATH"
3. **[Rule]** On v0.4.0 of AX, ax apply replaces ax create where the documentation says ax create.
   > On v0.4.0, use ax apply where the docs say ax create.
4. **[Purpose]** AX Studio is an alternative to the AX CLI for setting up AX on a computer and starting tasks from a local app.
   > Prefer a UI? See AX Studio to set up AX on your computer and start tasks from a local app instead of using the CLI below.

---

## README.md > README.md > Quick start > 2. Start AX

1. **[Behaviour]** On an existing cluster for AX, the worker pool definition at https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml is applied with kubectl apply -f.
   > kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml

**Rejected**
- _[Behaviour]_ Locally, AX is started with ax local start. — evidence is shorter than 16 characters
  - evidence: "ax local start"
- _[Behaviour]_ On an existing cluster, AX is installed with ax install. — evidence is shorter than 16 characters
  - evidence: "ax install"

---

## README.md > README.md > Quick start > Run your first task

1. **[Behaviour]** In AX, a task is created by piping the remote YAML manifest from https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml into the ax create command with the -f flag.
   > curl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -
2. **[Status]** In AX, a new task starts in the Suspended state.
   > ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it
3. **[Behaviour]** In AX, resuming a task schedules the actor and starts it.
   > ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it
4. **[Behaviour]** In AX, a reader pokes around inside a task's sandbox by running the ax ssh command for the task followed by a shell command.
   > ax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox
5. **[Behaviour]** In AX, suspending a task checkpoints and pauses it.
   > ax suspend task simple-task              # checkpoint and pause
6. **[Behaviour]** In AX, resuming a suspended task restarts the command on the saved /workspace.
   > ax resume task simple-task               # restart the command on the saved /workspace
7. **[Behaviour]** In AX, the first resume of a task waits for the workspace to initialize by cloning its git repos, so it can take a while.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
8. **[Status]** In AX, when the CLI gives up on a task, the task keeps coming up in the background, and `ax get tasks` tells the reader where it is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
9. **[Design]** In AX, every task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

**Rejected**
- _[Behaviour]_ In AX, a reader checks the state of tasks by running the ax get tasks command. — evidence is shorter than 16 characters
  - evidence: "ax get tasks"

---

## README.md > README.md > Quick start > Prebuilt agent images

1. **[Behaviour]** Ready-to-run agent images are published from the agentexecutor/images repository.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
2. **[Definition]** Antigravity is a ready-to-run agent image.
   > Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images).
3. **[Definition]** Each agent image's README contains a complete Gateway and Task manifest.
   > Each image's README has a complete Gateway and Task manifest.

---

## README.md > README.md > Documentation

1. **[Purpose]** In README.md > README.md > Documentation, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
   > | Guide | Read it to... | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
2. **[Purpose]** In README.md > README.md > Documentation, the Local Installer guide is for walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | Guide | Read it to... | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
3. **[Purpose]** In README.md > README.md > Documentation, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
   > | Guide | Read it to... | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
4. **[Purpose]** In README.md > README.md > Documentation, the Concepts guide is for learning what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | Guide | Read it to... | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
5. **[Purpose]** In README.md > README.md > Documentation, the Manifests guide is for writing your own YAML, with an annotated example of every kind.
   > | Guide | Read it to... | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
6. **[Purpose]** In README.md > README.md > Documentation, the Sandbox guide is for seeing what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
   > | Guide | Read it to... | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
7. **[Purpose]** In README.md > README.md > Documentation, the Runners guide is for understanding the contract between the control plane and the task container, and building your own runner image to replace the default.
   > | Guide | Read it to... | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Purpose]** In README.md > README.md > Documentation, the Sessions guide is for associating multi-turn tasks with one `sessionId` and bringing your own session storage.
   > | Guide | Read it to... | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Purpose]** In README.md > README.md > Documentation, the Networking guide is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | Guide | Read it to... | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Purpose]** In README.md > README.md > Documentation, the Observability guide is for collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
   > | Guide | Read it to... | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Purpose]** In README.md > README.md > Documentation, the Architecture guide is for understanding how the control plane fits together, plus the API reference.
   > | Guide | Read it to... | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Purpose]** In README.md > README.md > Documentation, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.
   > | Guide | Read it to... | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
13. **[Purpose]** In README.md > README.md > Documentation, the Roadmap guide is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | Guide | Read it to... | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## README.md > README.md > CLI usage

1. **[Design]** In README.md > README.md > CLI usage, ax talks to the control plane over gRPC.
   > ax talks to the control plane over gRPC.
2. **[Purpose]** ax is deliberately kubectl-shaped so that its create, get, describe, and delete verbs match kubectl.
   > It is deliberately kubectl-shaped: create, get, describe, delete, plus a few agent-specific verbs.
3. **[Behaviour]** ax has create, get, describe, delete, plus a few agent-specific verbs.
   > It is deliberately kubectl-shaped: create, get, describe, delete, plus a few agent-specific verbs.

---

## README.md > README.md > CLI usage > Everyday commands

1. **[Behaviour]** In the CLI usage of Everyday commands, ax create creates anything as multi-document YAML, a file, a URL, or stdin.
   > ax create -f examples/simple.yaml
2. **[Behaviour]** In the CLI usage of Everyday commands, ax get tasks lists tasks.
   > ax get tasks                          # list
3. **[Behaviour]** In the CLI usage of Everyday commands, ax get tasks -a my-atespace lists tasks in another atespace.
   > ax get tasks -a my-atespace           # list in another atespace
4. **[Behaviour]** In the CLI usage of Everyday commands, ax get task task123 returns the full spec and live status of the task as YAML.
   > ax get task task123                   # full spec + live status as YAML
5. **[Behaviour]** In the CLI usage of Everyday commands, ax describe task task123 returns human-readable details of the task.
   > ax describe task task123              # human-readable detail
6. **[Behaviour]** In the CLI usage of Everyday commands, ax suspend task task123 checkpoints actor state and pauses the task.
   > ax suspend task task123               # checkpoint actor state and pause
7. **[Behaviour]** In the CLI usage of Everyday commands, ax resume task task123 resumes a suspended task.
   > ax resume task task123                # resume a suspended task
8. **[Behaviour]** In the CLI usage of Everyday commands, ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there.
   > ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there
9. **[Behaviour]** In the CLI usage of Everyday commands, ax delete task task123 deletes the task.
   > ax delete task task123
10. **[Behaviour]** In the CLI usage of Everyday commands, ax ssh task123 opens an interactive shell into the running sandbox of the task.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
11. **[Rule]** In the CLI usage of Everyday commands, ax ssh task123 requires the task to have spec.debug set to true.
   > ax ssh task123                        # interactive shell (task needs spec.debug: true)
12. **[Behaviour]** In the CLI usage of Everyday commands, ax ssh task123 -- ls -la /workspace runs the one-off command ls -la /workspace into the running sandbox of the task.
   > ax ssh task123 -- ls -la /workspace   # one-off command
13. **[Behaviour]** In the CLI usage of Everyday commands, ax ssh task123 -- python3 main.py runs the command python3 main.py into the running sandbox of the task.
   > ax ssh task123 -- python3 main.py
14. **[Behaviour]** In the CLI usage of Everyday commands, ax logs task123 -f follows a running task's output.
   > ax logs task123 -f
15. **[Behaviour]** In the CLI usage of Everyday commands, ax get workspaces lists workspaces.
   > ax get workspaces
16. **[Definition]** In the CLI usage of Everyday commands, the default workspace is named default-workspace, belongs to atespace default, has 1 git-repository, and has 1 MCP-server.
   > # NAME                ATESPACE   GIT-REPOS   MCP-SERVERS # default-workspace   default    1           1
17. **[Behaviour]** In the CLI usage of Everyday commands, ax describe workspace default-workspace returns details of the default-workspace.
   > ax describe workspace default-workspace
18. **[Behaviour]** In the CLI usage of Everyday commands, ax delete workspace default-workspace deletes the default-workspace.
   > ax delete workspace default-workspace
19. **[Definition]** In the CLI usage of Everyday commands, the review-bot-gw gateway is named review-bot-gw, belongs to atespace default, and has 3 egress-rules.
   > # NAME            ATESPACE   EGRESS-RULES # review-bot-gw   default    3
20. **[Behaviour]** In the CLI usage of Everyday commands, ax describe gateway review-bot-gw returns details of the review-bot-gw gateway.
   > ax describe gateway review-bot-gw
21. **[Behaviour]** In the CLI usage of Everyday commands, ax delete gateway review-bot-gw deletes the review-bot-gw gateway.
   > ax delete gateway review-bot-gw
22. **[Definition]** In the CLI usage of Everyday commands, the default-model is named default-model, belongs to atespace default, is provided by google, and has model gemini-3.8-flash.
   > # NAME            ATESPACE   PROVIDER   MODEL # default-model   default    google     gemini-3.8-flash
23. **[Behaviour]** In the CLI usage of Everyday commands, ax describe model default-model returns details of the default-model.
   > ax describe model default-model
24. **[Behaviour]** In the CLI usage of Everyday commands, ax delete model default-model deletes the default-model.
   > ax delete model default-model
25. **[Behaviour]** In the CLI usage of Everyday commands, ax local status checks the local environment, Substrate, and AX health.
   > ax local status                       # check local environment, Substrate, and AX health
26. **[Behaviour]** In the CLI usage of Everyday commands, ax local stop stops the local environment while keeping its state.
   > ax local stop                         # stop local environment while keeping state
27. **[Behaviour]** In the CLI usage of Everyday commands, ax local delete destroys the local environment and cleans up its owned context.
   > ax local delete                       # destroy local environment and clean up owned context
28. **[Behaviour]** In the CLI usage of Everyday commands, ax install installs AX on the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
29. **[Behaviour]** In the CLI usage of Everyday commands, ax uninstall removes AX from the active Kubernetes cluster.
   > ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster
30. **[Behaviour]** In the CLI usage of Everyday commands, ax ctx lists the kube contexts and the active AX tunnel status.
   > ax ctx                                # list kube contexts and active AX tunnel status
31. **[Behaviour]** In the CLI usage of Everyday commands, ax ctx <name> switches the active Kubernetes context in kubeconfig to the named context.
   > ax ctx <name>                         # switch active Kubernetes context in kubeconfig
32. **[Behaviour]** In the CLI usage of Everyday commands, ax tunnel list lists background tunnels whose state lives in ~/.ax/tunnels.
   > ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)

**Rejected**
- _[Behaviour]_ In the CLI usage of Everyday commands, ax get gateways lists gateways. — evidence is shorter than 16 characters
  - evidence: "ax get gateways"
- _[Behaviour]_ In the CLI usage of Everyday commands, ax get models lists models. — evidence is shorter than 16 characters
  - evidence: "ax get models"
- _[Behaviour]_ In the CLI usage of Everyday commands, ax local start --server-image 图标 creates or resumes the local Kind, Substrate, and AX cluster. — evidence does not appear in the section
  - evidence: "ax local start --server-image 图标"
- _[Behaviour]_ In the CLI usage of Everyday commands, ax tunnel stop stops background tunnels. — evidence is shorter than 16 characters
  - evidence: "ax tunnel stop"
- _[Behaviour]_ In the CLI usage of Everyday commands, ax version reports the AX version. — evidence is shorter than 16 characters
  - evidence: "ax version"

---

## README.md > README.md > CLI usage > Works with `kubectx`

1. **[Behaviour]** ax follows the active Kubernetes context.
   > ax follows your active Kubernetes context.
2. **[Behaviour]** When the Kubernetes context changes, ax resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and ax resolves and tunnels to that cluster's control plane in the background.

---

## README.md > README.md > CLI usage > Global flags

1. **[Behaviour]** In the CLI, the `-n` or `--namespace` flag selects the Kubernetes namespace where AX is installed, defaulting to `ax-system`.
   > | `-n`, `--namespace` | Kubernetes namespace where AX is installed | `ax-system` |
2. **[Behaviour]** In the CLI, the `--context` flag targets the active `kubectx` or the `current-context`.
   > | `--context` | Kubernetes context to target | active `kubectx` / `current-context` |
3. **[Behaviour]** In the CLI, the `--server` flag uses the control-plane address derived from the kube context or `$AX_SERVER`, bypassing auto-detection.
   > | `--server` | Control plane address, bypassing auto-detection | derived from kube context, or `$AX_SERVER` |
4. **[Behaviour]** In the CLI, when `--trace` is set, tracing traces the command and prints its trace ID to stderr; the CLI's RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |
5. **[Behaviour]** In the CLI, when `--trace` is not set, the CLI sends no trace context and ax-server samples on its own.
   > | `--trace` | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C `traceparent`, and CLI spans are exported over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |

**Rejected**
- _[Behaviour]_ The `-a` or `--atespace` flag sets the Atespace scope for the command, defaulting to `default`. — evidence does not appear in the section
  - evidence: "The `-a` or `--atespace` flag sets the Atespace scope for the command, defaulting to `default`."
- _[Behaviour]_ The `-n` or `--namespace` flag targets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — evidence does not appear in the section
  - evidence: "The `-n` or `--namespace` flag targets the Kubernetes namespace where AX is installed, defaulting to `ax-system`."
- _[Behaviour]_ The `--context` flag targets the Kubernetes context, which is the active kubectx or the current context. — evidence does not appear in the section
  - evidence: "The `--context` flag targets the Kubernetes context, which is the active `kubectx` or the current context."
- _[Behaviour]_ The `--server` flag sets the control plane address, bypassing auto-detection derived from the kube context or `$AX_SERVER`. — evidence does not appear in the section
  - evidence: "The `--server` flag sets the control plane address, bypassing auto-detection, which is derived from the kube context or `$AX_SERVER`."
- _[Behaviour]_ The `--trace` flag traces the command and prints its trace ID to stderr, sends a sampled W3C traceparent in its RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set. — evidence does not appear in the section
  - evidence: "The `--trace` flag traces the command and prints its trace ID to stderr, sending a sampled W3C `traceparent` in its RPCs and exporting CLI spans over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set."
- _[Behaviour]_ Without the `--trace` flag, the CLI sends no trace context and ax-server samples on its own. — evidence does not appear in the section
  - evidence: "The `--trace` flag traces the command and prints its trace ID to stderr, sending a sampled W3C `traceparent` in its RPCs and exporting CLI spans over OTLP when `OTEL_EXPORTER_OTLP_ENDPOINT` is set."
- _[Purpose]_ More information about CLI traces can be found at docs/observability.md#cli-traces. — evidence does not appear in the section
  - evidence: "See [CLI traces](docs/observability.md#cli-traces) for more information about CLI traces."
- _[Behaviour]_ In the CLI, the `-a` or `--atespace` flag sets the Atespace scope for the command to `default`. — evidence does not appear in the section
  - evidence: "| Flag | Description | Default |

| `-a`, `--atespace` | Atespace scope for the command | `default` |"

---

## README.md > README.md > AX and Agent Substrate

1. **[Design]** Agent Substrate is the compute runtime layer that AX relies on.
   > Agent Substrate is the compute runtime layer AX relies on.
2. **[Behaviour]** Agent Substrate schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
   > It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them.
3. **[Behaviour]** Agent Substrate handles actors' networking, egress policies and credential injection.
   > It also handles their networking, egress policies and credential injection.
4. **[Design]** Agent Substrate is a low-opinion system in terms of agentic abstractions.
   > Agent Substrate is a low-opinion system in terms of agentic abstractions.
5. **[Rule]** Besides task execution, AX and Agent Substrate are orthogonal to each other.
   > Besides task execution, AX and Agent Substrate are orthogonal to each other.
6. **[Intent]** AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
   > AX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection.
7. **[Intent]** We are building AX at Google as our portable agentic platform.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.
8. **[Intent]** AX is meant to run the same way inside Google, on customer clusters, and on-prem.
   > We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.

---

## README.md > README.md > License

1. **[Definition]** The README's project uses the Apache License 2.0.
   > Apache License 2.0.
2. **[Definition]** In the README, the details of the Apache License 2.0 are found in LICENSE.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-nemotron-3.5-bolt-74b-a9b-20261231-3-adapted",
  "startedAt": "2026-12-31T01:52:54.623862Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/ax/README.md",
  "extractor": {
    "modelKey": "nvidia-nemotron-3.5-bolt-74b-a9b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2c9cc-d761-7c3e-b370-f1173e3edb7e",
      "sectionPath": "README.md \u003E README.md",
      "content": "\u003Ch1\u003E\n  \u003Cimg src=\u0022assets/axel.svg\u0022 width=\u002270\u0022 align=\u0022absmiddle\u0022 alt=\u0022AX axolotl\u0022\u003E\n  AX\n\u003C/h1\u003E\n\n\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release.\n\n**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**\n\nAX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster. It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster. If you have used Kubernetes, \u0060ax\u0060 will feel similar.\n\n\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n---\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n---\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060\n\nThen create it, resume it, and look over the agent\u0027s shoulder:\n\n\u0060\u0060\u0060bash\nax create -f task.yaml\nax resume task test\nax describe task test\nax ssh test -- ls -al /workspace\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "AX introduces major breaking changes prior to a stable release because AX is in heavy development and its core concepts, protocols, and specifications are being actively refined.",
          "evidence": "\u003E [!WARNING]\n\u003E AX and several of its features are in heavy development. We are actively\n\u003E refining our core concepts, protocols, and specifications, and will likely\n\u003E introduce major breaking changes prior to a stable release."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX sandboxes the agentic task, wires up its workspace, and helps run it at scale.",
          "evidence": "**Declare an agentic task with workspaces and model specifications. AX sandboxes it, wires up its workspace, and helps running it at scale.**"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster.",
          "evidence": "AX is a highly efficient, declarative orchestrator to run millions of autonomous agent workloads in a cluster."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "AX runs on top of Agent Substrate for sandboxed execution.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is built to run millions of tasks per cluster.",
          "evidence": "It runs on top of [Agent Substrate](https://github.com/agent-substrate/substrate) for sandboxed execution and is built to run millions of tasks per cluster."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "For someone who has used Kubernetes, \u0060ax\u0060 will feel similar to Kubernetes.",
          "evidence": "If you have used Kubernetes, \u0060ax\u0060 will feel similar."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In AX, a Gateway is a resource that allows egress to specified hostnames.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Gateway\nmetadata:\n  name: github\nspec:\n  egress:\n    - https:\n        hostnames: [\u0022github.com\u0022]\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In AX, a Workspace is a resource that holds a profile, a setup gateway, git repositories, and files.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In a Workspace, tasks that bind this Workspace and omit spec.profile use the Workspace\u0027s profile.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In a Workspace, setup can reach only the hosts the Workspace\u0027s gateway allows.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Workspace\nmetadata:\n  name: golang\nspec:\n  profile:          # tasks that bind this workspace and omit spec.profile use it\n    image: \u0022ghcr.io/my-org/my-coding-agent@sha256:...\u0022\n  setup:\n    gateway:        # setup can reach only the hosts this Gateway allows\n      name: github\n    git:\n      - repo: https://github.com/golang/go.git\n        ref: \u0022my-fix\u0022\n    files:\n      - path: \u0022AGENTS.md\u0022\n        content: |\n          - Run \u0060go test\u0060 to ensure that tests are passing.\n          - Do not modify the public API.\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In AX, a Task is a resource that declares a goal, binds to a workspace, and has a debug flag.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In a Task, the debug flag enables \u0060ax ssh\u0060.",
          "evidence": "\u0060\u0060\u0060yaml\n# task.yaml\napiVersion: ax.io/v1alpha1\nkind: Task\nmetadata:\n  name: test\nspec:\n  goal:\n    text: \u0022Fix what\u0027s broken please.\u0022\n  workspace:\n    name: golang\n  debug: true   # enables \u0060ax ssh\u0060\n\u0060\u0060\u0060"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A user creates a task in AX by running \u0060ax create -f task.yaml\u0060.",
          "evidence": "Then create it, resume it, and look over the agent\u0027s shoulder:"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A user resumes a task in AX by running \u0060ax resume task test\u0060.",
          "evidence": "Then create it, resume it, and look over the agent\u0027s shoulder:"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "A user looks over the agent\u0027s shoulder in AX by running \u0060ax describe task test\u0060 or \u0060ax ssh test -- ls -al /workspace\u0060.",
          "evidence": "Then create it, resume it, and look over the agent\u0027s shoulder:"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7e15-9901-e8b4fbb65317",
      "sectionPath": "README.md \u003E README.md \u003E Why?",
      "content": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs. They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. AX gives you three small primitives that handle all of that declaratively:\n\n| You want to... | AX gives you |\n|---|---|\n| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |\n| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |\n| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |\n| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |\n| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |\n| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |\n\nEverything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "An agent is a new kind of workload that is neither a stateless microservice nor a run-to-completion batch job.",
          "evidence": "Agents are a new kind of workload."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "An agent is meant to accumulate state, to call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "An agent needs strict isolation.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX gives three small primitives that handle agent workloads declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "For running untrusted agent code in an isolated sandbox with CPU/memory limits, AX gives Task.",
          "evidence": "| You want to... | AX gives you |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "For pre-wiring Git repos, MCP servers, and skill packages so every agent starts warm, AX gives Workspace.",
          "evidence": "| You want to... | AX gives you |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "For configuring which LLM the platform itself uses, with credentials from a Kubernetes secret, AX gives Model.",
          "evidence": "| You want to... | AX gives you |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "For deciding which hosts an agent can reach and injecting credentials without the agent ever seeing them, AX gives Gateway.",
          "evidence": "| You want to... | AX gives you |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax suspend pauses an idle agent and resumes it later with its /workspace intact.",
          "evidence": "Pause an idle agent and resume it later with its /workspace intact"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax resume resumes an idle agent paused by ax suspend with its /workspace intact.",
          "evidence": "ax suspend / ax resume"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax ssh shells into a running agent to see what it is doing.",
          "evidence": "Shell into a running agent to see what it is doing"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Everything is expressed as ax.io/v1alpha1 manifests and created with a single command.",
          "evidence": "Everything is expressed as ax.io/v1alpha1 manifests and created with a single command."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Task is meant to run untrusted agent code in an isolated sandbox with CPU and memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | Task |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Workspace is meant to pre-wire Git repos, MCP servers, and skill packages so that every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | Workspace |"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Model is meant to configure which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | Model |"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Gateway is meant to decide which hosts an agent can reach.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | Gateway |"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "Gateway is meant to inject credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | Gateway |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7729-800e-089db4c60151",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 1. Install AX",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh\nexport PATH=\u0022$HOME/.ax/bin:$PATH\u0022\n\u0060\u0060\u0060\n\n\u003E [!NOTE]\n\u003E On \u0060v0.4.0\u0060, use \u0060ax apply\u0060 where the docs say \u0060ax create\u0060.\n\n\u003E [!TIP]\n\u003E Prefer a UI? See [AX Studio](https://github.com/agentexecutor/studio) to set up AX on your computer and start tasks from a local app instead of using the CLI below.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "AX is installed by downloading and executing the install script from the latest AX release on GitHub.",
          "evidence": "curl -fsSL https://github.com/google/ax/releases/latest/download/install.sh | sh"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The AX bin directory under the home directory is added to PATH so the ax command is available.",
          "evidence": "export PATH=\u0022$HOME/.ax/bin:$PATH\u0022"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "On v0.4.0 of AX, ax apply replaces ax create where the documentation says ax create.",
          "evidence": "On v0.4.0, use ax apply where the docs say ax create."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "AX Studio is an alternative to the AX CLI for setting up AX on a computer and starting tasks from a local app.",
          "evidence": "Prefer a UI? See AX Studio to set up AX on your computer and start tasks from a local app instead of using the CLI below."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7823-9161-3fc518ec46c4",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E 2. Start AX",
      "content": "Locally:\n\n\u0060\u0060\u0060bash\nax local start\n\u0060\u0060\u0060\n\nOr on an existing cluster with [Agent Substrate](https://github.com/agent-substrate/substrate):\n\n\u0060\u0060\u0060bash\nax install\nkubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "On an existing cluster for AX, the worker pool definition at https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml is applied with kubectl apply -f.",
          "evidence": "kubectl apply -f https://raw.githubusercontent.com/google/ax/main/examples/workerpool.yaml"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "Locally, AX is started with ax local start.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax local start"
        },
        {
          "kind": "Behaviour",
          "statement": "On an existing cluster, AX is installed with ax install.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax install"
        }
      ]
    },
    {
      "entryId": "01a2c9cc-d761-73b6-b2cb-18ca00570119",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, a task is created by piping the remote YAML manifest from https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml into the ax create command with the -f flag.",
          "evidence": "curl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In AX, a new task starts in the Suspended state.",
          "evidence": "ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, resuming a task schedules the actor and starts it.",
          "evidence": "ax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, a reader pokes around inside a task\u0027s sandbox by running the ax ssh command for the task followed by a shell command.",
          "evidence": "ax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, suspending a task checkpoints and pauses it.",
          "evidence": "ax suspend task simple-task              # checkpoint and pause"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, resuming a suspended task restarts the command on the saved /workspace.",
          "evidence": "ax resume task simple-task               # restart the command on the saved /workspace"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In AX, the first resume of a task waits for the workspace to initialize by cloning its git repos, so it can take a while.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In AX, when the CLI gives up on a task, the task keeps coming up in the background, and \u0060ax get tasks\u0060 tells the reader where it is.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In AX, every task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "In AX, a reader checks the state of tasks by running the ax get tasks command.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get tasks"
        }
      ]
    },
    {
      "entryId": "01a2c9cc-d761-7eff-95ad-1e9a1c68c87d",
      "sectionPath": "README.md \u003E README.md \u003E Quick start \u003E Prebuilt agent images",
      "content": "Ready-to-run agent images, such as Antigravity, are published from [agentexecutor/images](https://github.com/agentexecutor/images). Each image\u0027s README has a complete Gateway and Task manifest.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Ready-to-run agent images are published from the agentexecutor/images repository.",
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
          "kind": "Definition",
          "statement": "Each agent image\u0027s README contains a complete Gateway and Task manifest.",
          "evidence": "Each image\u0027s README has a complete Gateway and Task manifest."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-70b8-8388-546338380ffb",
      "sectionPath": "README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Quickstart guide is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.",
          "evidence": "| Guide | Read it to... | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Local Installer guide is for walking through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| Guide | Read it to... | [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the AX Studio guide is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| Guide | Read it to... | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Concepts guide is for learning what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| Guide | Read it to... | [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Manifests guide is for writing your own YAML, with an annotated example of every kind.",
          "evidence": "| Guide | Read it to... | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Sandbox guide is for seeing what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.",
          "evidence": "| Guide | Read it to... | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Runners guide is for understanding the contract between the control plane and the task container, and building your own runner image to replace the default.",
          "evidence": "| Guide | Read it to... | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Sessions guide is for associating multi-turn tasks with one \u0060sessionId\u0060 and bringing your own session storage.",
          "evidence": "| Guide | Read it to... | [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Networking guide is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| Guide | Read it to... | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Observability guide is for collecting ax-server\u0027s logs, metrics, traces, and events, and configuring where they go.",
          "evidence": "| Guide | Read it to... | [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Architecture guide is for understanding how the control plane fits together, plus the API reference.",
          "evidence": "| Guide | Read it to... | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Development guide is for building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| Guide | Read it to... | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "In README.md \u003E README.md \u003E Documentation, the Roadmap guide is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| Guide | Read it to... | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7777-90b0-0b1d793db9ca",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage",
      "content": "\u0060ax\u0060 talks to the control plane over gRPC. It is deliberately \u0060kubectl\u0060-shaped: \u0060create\u0060, \u0060get\u0060, \u0060describe\u0060, \u0060delete\u0060, plus a few agent-specific verbs.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In README.md \u003E README.md \u003E CLI usage, ax talks to the control plane over gRPC.",
          "evidence": "ax talks to the control plane over gRPC."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "ax is deliberately kubectl-shaped so that its create, get, describe, and delete verbs match kubectl.",
          "evidence": "It is deliberately kubectl-shaped: create, get, describe, delete, plus a few agent-specific verbs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax has create, get, describe, delete, plus a few agent-specific verbs.",
          "evidence": "It is deliberately kubectl-shaped: create, get, describe, delete, plus a few agent-specific verbs."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7567-9231-dc1b3dac3da4",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Everyday commands",
      "content": "\u0060\u0060\u0060bash\n# Create anything (multi-document YAML, file, URL, or stdin)\nax create -f examples/simple.yaml\n\n# Tasks\nax get tasks                          # list\nax get tasks -a my-atespace           # list in another atespace\nax get task task123                   # full spec \u002B live status as YAML\nax describe task task123              # human-readable detail\nax suspend task task123               # checkpoint actor state and pause\nax resume task task123                # resume a suspended task\nax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there\nax delete task task123\n\n# Shell into the running sandbox\nax ssh task123                        # interactive shell (task needs spec.debug: true)\nax ssh task123 -- ls -la /workspace   # one-off command\nax ssh task123 -- python3 main.py\n\n# Follow a running task\u0027s output (experimental: ax-server must run with --enable-task-logs)\nax logs task123 -f\n\n# Workspaces, gateways, and models follow the same pattern\n\nax get workspaces\n# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1\nax describe workspace default-workspace\nax delete workspace default-workspace\n\nax get gateways\n# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3\nax describe gateway review-bot-gw\nax delete gateway review-bot-gw\n\nax get models\n# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash\nax describe model default-model\nax delete model default-model\n\n# Environment \u0026 connection plumbing\nax local start --server-image \u003Cimg\u003E   # create/resume local Kind \u002B Substrate \u002B AX cluster\nax local status                       # check local environment, Substrate, and AX health\nax local stop                         # stop local environment while keeping state\nax local delete                       # destroy local environment and clean up owned context\nax install / ax uninstall             # install or remove AX on the active Kubernetes cluster\nax ctx                                # list kube contexts and active AX tunnel status\nax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig\nax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)\nax tunnel stop\nax version\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax create creates anything as multi-document YAML, a file, a URL, or stdin.",
          "evidence": "ax create -f examples/simple.yaml"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax get tasks lists tasks.",
          "evidence": "ax get tasks                          # list"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax get tasks -a my-atespace lists tasks in another atespace.",
          "evidence": "ax get tasks -a my-atespace           # list in another atespace"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax get task task123 returns the full spec and live status of the task as YAML.",
          "evidence": "ax get task task123                   # full spec \u002B live status as YAML"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax describe task task123 returns human-readable details of the task.",
          "evidence": "ax describe task task123              # human-readable detail"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax suspend task task123 checkpoints actor state and pauses the task.",
          "evidence": "ax suspend task task123               # checkpoint actor state and pause"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax resume task task123 resumes a suspended task.",
          "evidence": "ax resume task task123                # resume a suspended task"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there.",
          "evidence": "ax promote task task123 --to prod     # copy the task and what it binds to the cluster of kube context prod, and resume it there"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax delete task task123 deletes the task.",
          "evidence": "ax delete task task123"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax ssh task123 opens an interactive shell into the running sandbox of the task.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In the CLI usage of Everyday commands, ax ssh task123 requires the task to have spec.debug set to true.",
          "evidence": "ax ssh task123                        # interactive shell (task needs spec.debug: true)"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax ssh task123 -- ls -la /workspace runs the one-off command ls -la /workspace into the running sandbox of the task.",
          "evidence": "ax ssh task123 -- ls -la /workspace   # one-off command"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax ssh task123 -- python3 main.py runs the command python3 main.py into the running sandbox of the task.",
          "evidence": "ax ssh task123 -- python3 main.py"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax logs task123 -f follows a running task\u0027s output.",
          "evidence": "ax logs task123 -f"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax get workspaces lists workspaces.",
          "evidence": "ax get workspaces"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI usage of Everyday commands, the default workspace is named default-workspace, belongs to atespace default, has 1 git-repository, and has 1 MCP-server.",
          "evidence": "# NAME                ATESPACE   GIT-REPOS   MCP-SERVERS\n# default-workspace   default    1           1"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax describe workspace default-workspace returns details of the default-workspace.",
          "evidence": "ax describe workspace default-workspace"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax delete workspace default-workspace deletes the default-workspace.",
          "evidence": "ax delete workspace default-workspace"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI usage of Everyday commands, the review-bot-gw gateway is named review-bot-gw, belongs to atespace default, and has 3 egress-rules.",
          "evidence": "# NAME            ATESPACE   EGRESS-RULES\n# review-bot-gw   default    3"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax describe gateway review-bot-gw returns details of the review-bot-gw gateway.",
          "evidence": "ax describe gateway review-bot-gw"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax delete gateway review-bot-gw deletes the review-bot-gw gateway.",
          "evidence": "ax delete gateway review-bot-gw"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the CLI usage of Everyday commands, the default-model is named default-model, belongs to atespace default, is provided by google, and has model gemini-3.8-flash.",
          "evidence": "# NAME            ATESPACE   PROVIDER   MODEL\n# default-model   default    google     gemini-3.8-flash"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax describe model default-model returns details of the default-model.",
          "evidence": "ax describe model default-model"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax delete model default-model deletes the default-model.",
          "evidence": "ax delete model default-model"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax local status checks the local environment, Substrate, and AX health.",
          "evidence": "ax local status                       # check local environment, Substrate, and AX health"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax local stop stops the local environment while keeping its state.",
          "evidence": "ax local stop                         # stop local environment while keeping state"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax local delete destroys the local environment and cleans up its owned context.",
          "evidence": "ax local delete                       # destroy local environment and clean up owned context"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax install installs AX on the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax uninstall removes AX from the active Kubernetes cluster.",
          "evidence": "ax install / ax uninstall             # install or remove AX on the active Kubernetes cluster"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax ctx lists the kube contexts and the active AX tunnel status.",
          "evidence": "ax ctx                                # list kube contexts and active AX tunnel status"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax ctx \u003Cname\u003E switches the active Kubernetes context in kubeconfig to the named context.",
          "evidence": "ax ctx \u003Cname\u003E                         # switch active Kubernetes context in kubeconfig"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax tunnel list lists background tunnels whose state lives in ~/.ax/tunnels.",
          "evidence": "ax tunnel list                        # background tunnels (state lives in ~/.ax/tunnels)"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax get gateways lists gateways.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get gateways"
        },
        {
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax get models lists models.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax get models"
        },
        {
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax local start --server-image \u56FE\u6807 creates or resumes the local Kind, Substrate, and AX cluster.",
          "reason": "evidence does not appear in the section",
          "evidence": "ax local start --server-image \u56FE\u6807"
        },
        {
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax tunnel stop stops background tunnels.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax tunnel stop"
        },
        {
          "kind": "Behaviour",
          "statement": "In the CLI usage of Everyday commands, ax version reports the AX version.",
          "reason": "evidence is shorter than 16 characters",
          "evidence": "ax version"
        }
      ]
    },
    {
      "entryId": "01a2c9cc-d761-7ee9-9b71-fedfb9cf30df",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "ax follows the active Kubernetes context.",
          "evidence": "ax follows your active Kubernetes context."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the Kubernetes context changes, ax resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and ax resolves and tunnels to that cluster\u0027s control plane in the background."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7d09-8193-5b311fb0f0a6",
      "sectionPath": "README.md \u003E README.md \u003E CLI usage \u003E Global flags",
      "content": "| Flag | Description | Default |\n|---|---|---|\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |\n| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |\n| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |\n| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |\n| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, the \u0060-n\u0060 or \u0060--namespace\u0060 flag selects the Kubernetes namespace where AX is installed, defaulting to \u0060ax-system\u0060.",
          "evidence": "| \u0060-n\u0060, \u0060--namespace\u0060 | Kubernetes namespace where AX is installed | \u0060ax-system\u0060 |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, the \u0060--context\u0060 flag targets the active \u0060kubectx\u0060 or the \u0060current-context\u0060.",
          "evidence": "| \u0060--context\u0060 | Kubernetes context to target | active \u0060kubectx\u0060 / \u0060current-context\u0060 |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, the \u0060--server\u0060 flag uses the control-plane address derived from the kube context or \u0060$AX_SERVER\u0060, bypassing auto-detection.",
          "evidence": "| \u0060--server\u0060 | Control plane address, bypassing auto-detection | derived from kube context, or \u0060$AX_SERVER\u0060 |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, when \u0060--trace\u0060 is set, tracing traces the command and prints its trace ID to stderr; the CLI\u0027s RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the CLI, when \u0060--trace\u0060 is not set, the CLI sends no trace context and ax-server samples on its own.",
          "evidence": "| \u0060--trace\u0060 | Trace the command and print its trace ID to stderr. Its RPCs send a sampled W3C \u0060traceparent\u0060, and CLI spans are exported over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set. Without it, the CLI sends no trace context and ax-server samples on its own. See [CLI traces](docs/observability.md#cli-traces) | off |"
        }
      ],
      "rejected": [
        {
          "kind": "Behaviour",
          "statement": "The \u0060-a\u0060 or \u0060--atespace\u0060 flag sets the Atespace scope for the command, defaulting to \u0060default\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "The \u0060-a\u0060 or \u0060--atespace\u0060 flag sets the Atespace scope for the command, defaulting to \u0060default\u0060."
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060-n\u0060 or \u0060--namespace\u0060 flag targets the Kubernetes namespace where AX is installed, defaulting to \u0060ax-system\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "The \u0060-n\u0060 or \u0060--namespace\u0060 flag targets the Kubernetes namespace where AX is installed, defaulting to \u0060ax-system\u0060."
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060--context\u0060 flag targets the Kubernetes context, which is the active kubectx or the current context.",
          "reason": "evidence does not appear in the section",
          "evidence": "The \u0060--context\u0060 flag targets the Kubernetes context, which is the active \u0060kubectx\u0060 or the current context."
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060--server\u0060 flag sets the control plane address, bypassing auto-detection derived from the kube context or \u0060$AX_SERVER\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "The \u0060--server\u0060 flag sets the control plane address, bypassing auto-detection, which is derived from the kube context or \u0060$AX_SERVER\u0060."
        },
        {
          "kind": "Behaviour",
          "statement": "The \u0060--trace\u0060 flag traces the command and prints its trace ID to stderr, sends a sampled W3C traceparent in its RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set.",
          "reason": "evidence does not appear in the section",
          "evidence": "The \u0060--trace\u0060 flag traces the command and prints its trace ID to stderr, sending a sampled W3C \u0060traceparent\u0060 in its RPCs and exporting CLI spans over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set."
        },
        {
          "kind": "Behaviour",
          "statement": "Without the \u0060--trace\u0060 flag, the CLI sends no trace context and ax-server samples on its own.",
          "reason": "evidence does not appear in the section",
          "evidence": "The \u0060--trace\u0060 flag traces the command and prints its trace ID to stderr, sending a sampled W3C \u0060traceparent\u0060 in its RPCs and exporting CLI spans over OTLP when \u0060OTEL_EXPORTER_OTLP_ENDPOINT\u0060 is set."
        },
        {
          "kind": "Purpose",
          "statement": "More information about CLI traces can be found at docs/observability.md#cli-traces.",
          "reason": "evidence does not appear in the section",
          "evidence": "See [CLI traces](docs/observability.md#cli-traces) for more information about CLI traces."
        },
        {
          "kind": "Behaviour",
          "statement": "In the CLI, the \u0060-a\u0060 or \u0060--atespace\u0060 flag sets the Atespace scope for the command to \u0060default\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "| Flag | Description | Default |\n\n| \u0060-a\u0060, \u0060--atespace\u0060 | Atespace scope for the command | \u0060default\u0060 |"
        }
      ]
    },
    {
      "entryId": "01a2c9cc-d761-7463-ad1c-6815c69a02d5",
      "sectionPath": "README.md \u003E README.md \u003E AX and Agent Substrate",
      "content": "[Agent Substrate](https://github.com/agent-substrate/substrate) is the compute runtime layer AX relies on. It schedules actors onto workers, isolates them, and suspends, resumes and snapshots them. It also handles their networking, egress policies and credential injection.\n\nAgent Substrate is a low-opinion system in terms of agentic abstractions.\nBesides task execution, AX and Agent Substrate are orthogonal to each other.\n\nAX is aiming to grow into an agentic platform that covers session management, memory, multi-task coordination, input steering, registries, models, and trajectory collection. We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Agent Substrate is the compute runtime layer that AX relies on.",
          "evidence": "Agent Substrate is the compute runtime layer AX relies on."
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
          "statement": "Agent Substrate handles actors\u0027 networking, egress policies and credential injection.",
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
          "kind": "Rule",
          "statement": "Besides task execution, AX and Agent Substrate are orthogonal to each other.",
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
          "kind": "Intent",
          "statement": "We are building AX at Google as our portable agentic platform.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "AX is meant to run the same way inside Google, on customer clusters, and on-prem.",
          "evidence": "We are building it at Google as our portable agentic platform, one that runs the same way inside Google, on customer clusters, and on-prem."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c9cc-d761-7882-8f37-75158c616474",
      "sectionPath": "README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The README\u0027s project uses the Apache License 2.0.",
          "evidence": "Apache License 2.0."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In the README, the details of the Apache License 2.0 are found in LICENSE.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
