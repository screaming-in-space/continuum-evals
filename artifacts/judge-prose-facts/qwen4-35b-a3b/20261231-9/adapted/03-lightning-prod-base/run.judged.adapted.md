# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `qwen4-35b-a3b`, rubric judge-claims/4.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

- **PASS** In the context extraction queue, the concurrency is fixed at 2 today, having been 100 against 1 slot.
  - The table row gives context's concurrency as 2, 'fixed today; was 100 against 1 slot', and the claim states exactly that present value and its earlier state.
- **PASS** In the context-record queue, the concurrency is 100 today, having been fixed because records had queued behind extractions.
  - The row gives context-record's concurrency as 100 and the risk as 'fixed today (records had queued behind extractions)', which is the reason the claim reports.
- **PASS** In the projection queue, the concurrency for embedding is fixed at 2 today, while the rest have concurrency of 100.
  - The row states '**2 for embedding** (fixed today), 100 for the rest', and the claim says nothing more than that split for the projection / projection-embed queue.
- **FAIL** In the projection queue, 761 entry projections and 77 fact projections were started while the embedder was unloaded, 761 have failed, and when it loads, retries and sweeps arrive uncapped against an embedder that gains nothing from parallel requests. — not atomic
  - The numbers and the uncapped-arrival description come straight from the risk cell, but the claim drops 'found live' and 'started by the ingest' and bundles four separate assertions into one fact.
- **PASS** In the projection queue, repair of the backlog takes about 2 hours, as the context sweep processes 100 per 15 minutes.
  - The evidence says 'Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog', which is precisely the claim, reason included.
- **PASS** In the inference queue, the concurrency is 100, with `chat-perf` having 4 slots, and a burst beyond 4 queues in LM Studio.
  - The row gives concurrency 100, the risk '**1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio', all of which the claim restates without strengthening.
- **PASS** In the chat queue, the concurrency is 100, with the same 4 slots used for both GenerateResponse and title generation, so a title waits in the same line as a person's reply.
  - The row gives 100, 'the same 4 slots' shared by the model calls, and 'a title waits in the same line as a person's reply'; the claim keeps the same-4-slots condition and adds nothing.
- **PASS** In the agent queue, the concurrency is 100, with 1 slot for the model and tool calls mixed in.
  - The row states concurrency 100 and the risk '**1** for the model; tool calls are mixed', which is what the claim asserts, though the subject ('agent queue') is loose.
- **FAIL** In the sessions queue, the concurrency is 100, with low usage today because the preflight can load models while a benchmark holds the card. — unfaithful
  - The row says risk is 'low today; the preflight can load models while a benchmark holds the card', a stated risk, not the cause of low usage, so the claim's 'because' is a reason the text does not give.
- **PASS** In the recall queue, the concurrency is 4, sized to the embedder, built with the capacity set on 2026-09-27.
  - The row gives recall's concurrency as '**4**, sized to the embedder' and risk as 'built with the capacity set (2026-09-27)', which the claim reports accurately.
- **PASS** In the evaluation queue, the concurrency is 2, sized to the embedder, built on 2026-09-28.
  - The row gives evaluation's concurrency as '**2**, sized to the embedder' and 'built 2026-09-28'; the claim states only those two points and omits the rest, which is allowed.
- **FAIL** In the task queue system, the embedder's cap is shared across projection-embed (2, ingest role), recall (4) and evaluation (2), and every chat turn's recall with no cap of its own, measured nowhere, with the fix being one embedding queue or an embedder lease, not a cap per queue. — not atomic
  - Every element — the shared cap across projection-embed (2), recall (4) and evaluation (2), uncapped chat-turn recall, 'measured nowhere', and the one-queue-or-lease fix rather than a per-queue cap — appears verbatim in the note, though several distinct answers are bundled together.
- **PASS** In the ingest queue, the concurrency is 4, built with the capacity set on 2026-09-27, and no model call on it.
  - The row states ingest concurrency '**4**', 'built with the capacity set (2026-09-27); no model call on it', exactly as claimed.
- **PASS** In the messaging queue, the concurrency is 100, with every chat turn on a channel holding a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
  - The row gives messaging concurrency 100 and the risk that every chat turn holds a slot for its whole reply so a hundred concurrent chats would take every slot with agents' messages and catch-up waiting behind; the claim keeps the hypothetical wording.

**Missed**
- Workflow tasks are not a problem on any queue: they are short, and each worker has its own pool.
- The orphan sweep on projection/projection-embed can run up to 10 minutes, and the sweeps wait behind the bulk of the failed projections.
- The context sweep is capped at 100 per 15 minutes as a rate, separate from the queue's concurrency of 2.
- Each evaluation trial's answer runs on `model-chat`, one at a time per experiment.
- The trace retention sweep sits on `evaluation` rather than `maintenance` because `maintenance`'s worker is built inside `Continuum.Workflows.Projection`.
- The evaluation queue's slow work is an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity), with the experiment workflow itself as the fast work.
- The ingest queue's slow work is `IngestCommand` (the bot's `/ingest`, a download and a split) and its fast work is `RememberCommand` (a few Postgres writes).
- The messaging queue is the only one whose worker is Events rather than Swarm, and its slow work is `AwaitChatReply`, which polls Postgres every 500 ms for up to 15 minutes.
- The sessions queue's slow work is `RunTurn`, a Claude Code CLI turn of up to 20 minutes, with `Preflight` as the fast work.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

- **FAIL** In Continuum Engine, projection embeddings use the queue projection-embed, capped at the embedder's capacity, with Continuum:Projection:MaxConcurrentEmbeddings set to 2. — unsupported, unfaithful
  - The evidence says only that projection embeddings are on their own queue capped at the embedder's capacity; the claim additionally names the queue `projection-embed` and the setting `Continuum:Projection:MaxConcurrentEmbeddings = 2`, neither of which the quote states.
- **FAIL** In Continuum Engine, the projection embeddings queue is capped at Continuum:Projection:MaxConcurrentEmbeddings (2) for entries and facts. — unsupported, unfaithful
  - The quote gives no config key, no value 2 and no 'entries and facts' scope, so all three specifics are added beyond 'capped at the embedder's capacity'.
- **FAIL** In Continuum Engine, the projection embeddings queue is triggered behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — unsupported, unfaithful, not atomic
  - The quote says nothing about Workflow.Patched, about omitting schedule-to-close, or about waiting behind a bulk, and the claim bundles those three assertions anyway.
- **PASS** In Continuum Engine, the context sweep's batch size is 2,000.
  - The evidence states the context sweep's batch size is 2,000, which is exactly what the claim asserts.
- **FAIL** In Continuum Engine, the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — wrong kind (should be Behaviour)
  - The evidence states the scheduler now updates an existing schedule to the current definition instead of leaving it alone, and the claim keeps the stated purpose.
- **FAIL** In Continuum Engine, both reconcile and orphan sweeps start on the maintenance queue, and the sweeps start their repairs on projection by name. — unsupported, unfaithful, not atomic
  - The quote only says the reconcile and orphan sweeps run on a maintenance queue; it says nothing about repairs starting on `projection` by name, which is a second assertion.
- **FAIL** In Continuum Engine, AwaitChatReply's poll has been replaced with a signal that sends ChatReplyReady to the conversation workflow named in its prompt. — unsupported, unfaithful
  - The quote states the poll was replaced with a signal (to reduce model-chat load) but never names `ChatReplyReady` or the conversation workflow named in the prompt.
- **FAIL** In Continuum Engine, the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity behind Workflow.Patched("chat-reply-by-signal"). — unsupported, unfaithful, not atomic
  - The single quoted line about the poll-to-signal replacement contains none of the durable timers, the 10-second typing activity, the recording activity or the `chat-reply-by-signal` patch key, and the claim bundles several assertions.
- **FAIL** In Continuum Engine, chat-model calls use the queue model-chat, capped at chat-perf's 4 slots, with ModelQueues.Continuum:Workers:ModelChatConcurrency set to 4. — unsupported, unfaithful
  - The quote supports 'model-chat queue capped at 4 slots' but not the `chat-perf` comparison nor a setting spelled 'ModelQueues.Continuum:Workers:ModelChatConcurrency', which mangles two separate identifiers.
- **FAIL** In Continuum Engine, one worker serves the model-chat queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. — unsupported, unfaithful
  - The quote supports only that one worker serves all activities; the composition by the Swarm Worker's host and the registration reason are not in the evidence.
- **FAIL** In Continuum Engine, on the model-chat queue, a title is scheduled after its reply, so it waits behind replies, never ahead. — unsupported, unfaithful
  - The quote says nothing about titles at all, so the ordering claim (scheduled after its reply, never ahead) is unsupported.
- **FAIL** In Continuum Engine, continuum ops queues (and MCP ops_status's queues scope) reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now. — unsupported, unfaithful, not atomic, wrong kind (should be Behaviour)
  - The quote only says visibility comes through ops queues and ops_sweep replacing hand-run polls; DescribeTaskQueue, the fields read, the exit-1 behaviour and the reconcile-sweep detail are all added.
- **FAIL** In Continuum Engine, continuum ops queues and ops_sweep replaced the hand-run polls for queue visibility. — wrong kind (should be Behaviour)
  - The evidence says exactly that queue visibility is provided through ops queues and ops_sweep, replacing the hand-run polls.
- **FAIL** In Continuum Engine, continuum lease take|release|list (lease_* over MCP) is available for GPU leasing. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quote supports that GPU lease commands are available over MCP, but the specific subcommands `take|release|list` and the `lease_*` MCP names are not in the evidence.
- **FAIL** In Continuum Engine, a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — unsupported, unfaithful, not atomic
  - 'Ownership enforcement' does not state which operations refuse, the `gpu` resource name, or a session preflight reporting busy, and the refusal rule plus the preflight behaviour are two assertions.
- **FAIL** Projection was put on its own queue, projection-embed, capped at Continuum:Projection:MaxConcurrentEmbeddings (2), for entries and facts, behind Workflow.Patched, with no schedule-to-close on it, since it may wait behind a bulk. — not atomic
  - The evidence matches the claim closely (queue name, cap setting, entries and facts, patch gate, no schedule-to-close, and the reason), though it bundles several distinct assertions and duplicates the split claims 0-2.
- **FAIL** The context sweep's batch was raised to 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it. — not atomic
  - The claim repeats the evidence verbatim, but it answers two different questions (the batch size, and how the scheduler treats an existing schedule) and duplicates claims 3 and 4.
- **FAIL** The reconcile and orphan sweeps were moved to a maintenance queue, both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on projection by name. — not atomic
  - The evidence supports the claim's content, but it joins two assertions (both schedules start their sweeps on maintenance; repairs start on projection by name) and duplicates claim 5.
- **FAIL** AwaitChatReply's poll was replaced with a signal: the chat turn signals ChatReplyReady to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind Workflow.Patched("chat-reply-by-signal"). No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter. — not atomic
  - The claim reproduces the evidence nearly verbatim, but it is a bundle of the mechanism, the timers, the patch key, the no-slot-held effect and the stay-in-chat-workflow choice.
- **FAIL** Chat-model calls are on a model-chat queue capped at Continuum:Workers:ModelChatConcurrency (4), behind Workflow.Patched, with ExecuteInference, GenerateResponse, the title and CallLlm on model-chat, one worker serves it composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it, and a title is scheduled after its reply, so it waits behind replies, never ahead. — not atomic
  - The evidence supports every element the claim states, but the claim fuses queue membership, cap, patch gate, the four activities, the worker composition and the title ordering into one fact.
- **FAIL** Queue visibility is achieved via continuum ops queues and MCP ops_status's queues scope, which reads each queue's pollers, backlog, oldest wait and rates from DescribeTaskQueue, and exits 1 when work waits with nobody polling; continuum ops sweep (ops_sweep) runs the reconcile sweeps now, replacing the hand-run polls, and the SDK's metrics (temporal_activity_schedule_to_start_latency) go through OpenTelemetry to the same place as the rest. — not atomic, wrong kind (should be Behaviour)
  - The claim restates the evidence faithfully, but it combines the queues command's output and exit code, the sweep command, and the OpenTelemetry metrics into a single assertion.
- **FAIL** A GPU lease was implemented via continuum lease take|release|list (lease_* over MCP), a load, unload or restart refuses while another owner holds gpu, and the session preflight reports it busy. — not atomic
  - The evidence matches the claim, but it merges how the lease is exposed, the refusal rule while `gpu` is held, and the preflight report into one fact.

**Missed**
- Long term, step 1's ingestion workflow is meant to embed a source's sections in batches instead of running one workflow per section (an Intent not yet done, absent from every claim).
- The signal-based chat reply is built (2026-09-27) but not yet run live.
- The chat-model queue change was proven live at 12:00 via four Gateway inferences, each history recording the patch and ExecuteInference on model-chat.
- The live context-sweep schedule was checked/read back and carries a batch of 2,000.

---

## _ref/ax/README.md > README.md > Why?

- **PASS** Agents are a new kind of workload that are neither stateless microservices nor run-to-completion batch jobs.
  - The quote states agents are a new kind of workload that is neither stateless microservices nor run-to-completion batch jobs, and the claim reproduces exactly that characterisation.
- **PASS** Agents accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
  - The quote lists the four traits of agent workloads (state accumulation, isolation needs, outbound model/tool calls, runaway spend) and the claim repeats them verbatim as a single characterisation.
- **PASS** AX provides three small primitives that handle agent workloads declaratively.
  - The quote says AX gives three small primitives that handle 'all of that' declaratively, and the claim only resolves 'all of that' to agent workloads, though it reproduces the text's own count rather than the four primitives the table actually lists.
- **FAIL** AX gives you the Task primitive to run untrusted agent code in an isolated sandbox with CPU/memory limits. — unsupported, unfaithful
  - The quoted evidence is only the 'You want to...' cell about running untrusted code in a sandbox with CPU/memory limits; the claim additionally attributes this to the `Task` primitive, and that name does not appear in the quote.
- **FAIL** AX gives you the Workspace primitive to pre-wire Git repos, MCP servers, and skill packages so every agent starts warm. — unsupported, unfaithful
  - The quote is only the goal cell ('pre-wire Git repos, MCP servers, and skill packages so every agent starts warm'); the claim's attribution of this to the `Workspace` primitive is not in the quoted evidence.
- **FAIL** AX gives you the Model primitive to configure which LLM the platform itself uses, with credentials from a Kubernetes secret. — unsupported, unfaithful
  - The quote is only the goal cell about configuring which LLM the platform uses with credentials from a Kubernetes secret; the claim's naming of `Model` as the primitive comes from a table cell the evidence does not include.
- **FAIL** AX gives you the Gateway primitive to decide which hosts an agent can reach and inject credentials without the agent ever seeing them. — unsupported, unfaithful
  - The quote is only the goal cell about deciding reachable hosts and injecting unseen credentials; the claim's identification of `Gateway` as the primitive delivering this is absent from the quoted evidence.
- **FAIL** AX provides the ax suspend and ax resume primitives to pause an idle agent and resume it later with its /workspace intact. — unsupported, unfaithful
  - The quote gives only the goal of pausing an idle agent and resuming it with `/workspace` intact; the claim also supplies the names `ax suspend`/`ax resume` and labels them 'primitives', neither of which the evidence states (the text calls only three things primitives).
- **FAIL** AX provides the ax ssh primitive to shell into a running agent to see what it is doing. — unsupported, unfaithful
  - The quote gives only the goal of shelling into a running agent to see what it is doing; the name `ax ssh` and the labelling of it as a 'primitive' are not in the quoted evidence.
- **FAIL** Everything is expressed as ax.io/v1alpha1 manifests and created with a single command. — not standalone
  - The quote says everything is expressed as ax.io/v1alpha1 manifests and created with a single command, and the claim repeats it, but it keeps the unspecified pronoun-subject 'Everything' rather than naming what is expressed (AX resources).

---

## _ref/ax/README.md > README.md > Documentation

- **PASS** The Quickstart guide helps a user run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
  - The evidence is the Quickstart row's "Read it to..." cell, and the claim restates that purpose (run an Antigravity coding agent locally, keep the Gemini API key outside the sandbox, check what the sandbox can see) without adding or strengthening anything.
- **PASS** The Local Installer guide walks a user through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
  - The Local Installer row says it walks through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to remote GKE, which is exactly what the claim asserts.
- **FAIL** AX Studio is used to set up AX on your computer and start, watch, and shell into tasks from a local web app. — unsupported, unfaithful
  - The evidence is a documentation-table row stating what you can do by reading the AX Studio entry ("Set up AX on your computer and start, watch, and shell into tasks from a local web app"), but the claim drops that framing and asserts that the AX Studio tool itself is used for those things.
- **PASS** The Concepts guide teaches what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
  - The Concepts row states it teaches what a `Task`, `Workspace`, and `Model` do and how a task moves through phases and conditions, which the claim reproduces as-is.
- **PASS** The Manifests guide helps a user write their own YAML, with an annotated example of every kind.
  - The Manifests row says it is for writing your own YAML with an annotated example of every kind, and the claim says no more than that.
- **PASS** The Sandbox guide helps a user see what the runner does on boot and what their command can rely on: metadata server, guest services, environment.
  - The Sandbox row lists what the runner does on boot and what a command can rely on (metadata server, guest services, environment), matching the claim's restatement including the enumerated items.
- **PASS** The Runners guide helps a user understand the contract between the control plane and the task container, and build their own runner image to replace the default.
  - The Runners row gives exactly two purposes — understanding the control plane/task container contract and building a replacement runner image — and the claim states both without extra conditions.
- **PASS** The Sessions guide helps a user associate multi-turn tasks with one `sessionId` and bring their own session storage.
  - The Sessions row says to associate multi-turn tasks with one `sessionId` and bring your own session storage, which is precisely the claim's content.
- **PASS** The Networking guide helps a user reach a running task through the atenet router from the cluster, their laptop, or a gRPC client.
  - The Networking row states reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client, which the claim reproduces faithfully.
- **PASS** The Observability guide helps a user collect ax-server's logs, metrics, traces, and events, and configure where they go.
  - The Observability row lists collecting ax-server's logs, metrics, traces, and events and configuring where they go, matching the claim exactly.
- **PASS** The Architecture guide helps a user understand how the control plane fits together, plus the API reference.
  - The Architecture row says to understand how the control plane fits together plus the API reference, and the claim carries that over, though the trailing "plus the API reference" is an unanchored fragment that states nothing about the reference itself.
- **PASS** The Development guide helps a user build and run AX from source, run the end-to-end tour, and test changes.
  - The Development row's purposes are building and running AX from source, running the end-to-end tour, and testing changes, all of which the claim states and nothing more.
- **PASS** The Roadmap guide shows a user planned milestones across core specs, actor architecture, agentic environments, and governance.
  - The Roadmap row says it shows planned milestones across core specs, actor architecture, agentic environments, and governance, which is what the claim asserts.

---

## _ref/ax/README.md > README.md > CLI usage > Everyday commands

- **FAIL** ax create accepts multi-document YAML, a file, a URL, or stdin as input. — wrong kind (should be Behaviour)
  - The quoted comment lists exactly the input forms the claim names, but the claim tells what ax create accepts (behaviour) rather than why it exists.
- **FAIL** ax get tasks lists all tasks. — unsupported, unfaithful
  - The evidence is the bare heading "# Tasks", which says nothing about ax get tasks, and the claim additionally asserts "all" tasks.
- **FAIL** ax get tasks -a my-atespace lists tasks in another atespace. — unsupported, unfaithful
  - The heading "# Tasks" contains no mention of the -a flag or atespace selection that the claim describes.
- **FAIL** ax get task task123 shows the full spec and live status of the task as YAML. — unsupported, unfaithful
  - The quoted heading does not mention ax get task, its YAML output, or live status.
- **FAIL** ax describe task task123 shows human-readable detail of the task. — unsupported, unfaithful
  - The quoted heading says nothing about ax describe task or human-readable output.
- **FAIL** ax suspend task task123 checkpoints actor state and pauses the task. — unsupported, unfaithful
  - The quoted heading does not mention ax suspend or the checkpointing of actor state.
- **FAIL** ax resume task task123 resumes a suspended task. — unsupported, unfaithful
  - The quoted heading does not mention ax resume or the suspended-task condition.
- **FAIL** ax promote task task123 --to prod copies the task and what it binds to the cluster of the kube context prod and resumes it there. — unsupported, unfaithful
  - The quoted heading does not mention ax promote, the --to flag, or copying bindings to another kube context.
- **FAIL** ax delete task task123 deletes the task. — unsupported, unfaithful
  - The quoted heading does not mention ax delete task.
- **FAIL** ax ssh task123 opens an interactive shell into the running sandbox, requiring the task to have spec.debug set to true. — unsupported, unfaithful
  - The quoted heading supports only "shell into the running sandbox"; it does not state the interactive shell, nor the spec.debug: true precondition the claim asserts.
- **FAIL** ax ssh task123 -- ls -la /workspace runs a one-off command in the sandbox instead of opening an interactive shell. — unsupported, unfaithful
  - The quoted heading does not show the "-- command" one-off form, and the contrast "instead of opening an interactive shell" is not stated in it.
- **FAIL** ax ssh task123 -- python3 main.py runs a one-off Python script in the sandbox. — unsupported, unfaithful
  - The quoted heading says nothing about running a one-off Python script, and the fact duplicates the previous claim about the one-off form.
- **FAIL** Workspaces, gateways, and models follow the same get/describe/delete pattern as tasks. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quote says the three kinds "follow the same pattern" without naming that pattern or that it is the tasks get/describe/delete set, and it describes command structure rather than internal design.
- **FAIL** ax get workspaces lists workspaces with columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — unsupported, unfaithful
  - The quote is only the command line "ax get workspaces"; the four column names come from a header line quoted separately, making this a duplicate of claim 14.
- **FAIL** The workspace table header shows columns NAME, ATESPACE, GIT-REPOS, and MCP-SERVERS. — wrong kind (should be Behaviour)
  - The quoted header line lists exactly the four columns claimed, though it is a description of command output rather than a definition of a term, and it restates claim 13.
- **PASS** ax describe workspace default-workspace shows the detail of the workspace named default-workspace.
  - The claim merely restates the quoted command, which names both the describe operation and the workspace.
- **PASS** ax delete workspace default-workspace deletes the workspace named default-workspace.
  - The claim merely restates the quoted command, which names both the delete operation and the workspace.
- **FAIL** ax get gateways lists gateways with columns NAME and EGRESS-RULES. — unsupported, unfaithful
  - The quoted command line contains no column list, and the claim omits the ATESPACE column that the gateway header actually shows.
- **FAIL** The gateway table header shows columns NAME, ATESPACE, and EGRESS-RULES. — wrong kind (should be Behaviour)
  - The quoted header line lists exactly NAME, ATESPACE and EGRESS-RULES as claimed, though this describes output rather than defining a term and restates claim 17.
- **PASS** ax describe gateway review-bot-gw shows the detail of the gateway named review-bot-gw.
  - The claim merely restates the quoted command, which names both the describe operation and the gateway.
- **PASS** ax delete gateway review-bot-gw deletes the gateway named review-bot-gw.
  - The claim merely restates the quoted command, which names both the delete operation and the gateway.
- **FAIL** ax get models lists models with columns NAME, ATESPACE, PROVIDER, and MODEL. — unsupported, unfaithful
  - The quoted command line contains no column list; the four columns come from a header line quoted separately in claim 22.
- **FAIL** The model table header shows columns NAME, ATESPACE, PROVIDER, and MODEL. — wrong kind (should be Behaviour)
  - The quoted header line lists exactly NAME, ATESPACE, PROVIDER and MODEL as claimed, though it is a description of output rather than a definition and restates claim 21.
- **PASS** ax describe model default-model shows the detail of the model named default-model.
  - The claim merely restates the quoted command, which names both the describe operation and the model.
- **PASS** ax delete model default-model deletes the model named default-model.
  - The claim merely restates the quoted command, which names both the delete operation and the model.
- **FAIL** The following commands handle environment and connection plumbing for AX. — not standalone, wrong kind (should be Behaviour)
  - The quote is the grouping heading the claim echoes (adding only "for AX" from document context), but "the following commands" cannot be read outside the section and the heading states what the commands cover rather than a purpose.
- **FAIL** ax local start creates or resumes a local Kind cluster, Substrate, and AX cluster using the provided server image. — unsupported, unfaithful
  - The quote is the bare command with its flag; the described Kind/Substrate/AX components and the "or resumes" alternative are not in it.
- **FAIL** ax local status checks the local environment, Substrate, and AX health. — unsupported, unfaithful
  - The quote is the bare command "ax local status"; the specific check of Substrate and AX health is not stated in it.
- **FAIL** ax local stop stops the local environment while keeping its state. — unsupported, unfaithful
  - The quote gives only the command; the condition "while keeping its state" is not stated anywhere in it.
- **FAIL** ax local delete destroys the local environment and cleans up owned context. — unsupported, unfaithful
  - The quote gives only the command; the extra assertion that it cleans up an owned context is not stated in it.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - The quote is just "ax install / ax uninstall" with no statement about the active Kubernetes cluster, and it bundles two commands' behaviours into one claim.
- **FAIL** ax install installs AX on the active Kubernetes cluster, and ax uninstall removes AX from the active Kubernetes cluster. — unsupported, unfaithful, not atomic
  - This is verbatim identical to claim 30 and rests on the same quote, which mentions neither the active cluster nor both commands.
- **FAIL** ax ctx lists kube contexts and active AX tunnel status. — unsupported, unfaithful
  - The quote is the bare command "ax ctx"; neither the listing of kube contexts nor the active AX tunnel status appears in it.
- **FAIL** ax ctx <name> switches the active Kubernetes context in kubeconfig to the specified name. — unsupported, unfaithful
  - The quote is only "ax ctx <name>"; that it switches the active context in kubeconfig is not stated in it.
- **FAIL** ax tunnel list shows background tunnels, with state living in ~/.ax/tunnels. — unsupported, unfaithful, not atomic
  - The quote is only the command line, so neither that it lists background tunnels nor that state lives in ~/.ax/tunnels is established, and the two together answer different questions.
- **FAIL** ax tunnel stop stops background tunnels. — unsupported, unfaithful
  - The quote "ax tunnel stop" supports stopping tunnels, but the qualifier that they are background tunnels is not in it.
- **PASS** ax version shows the AX version.
  - The command name itself states the behaviour the claim asserts, so the quote carries the claim, though it adds nothing beyond the command name.

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

- **PASS** The `ax` tool follows the active Kubernetes context.
  - The evidence is the section's opening sentence and the claim restates it verbatim as what ax does.
- **PASS** When the cluster is switched, `ax` resolves and tunnels to that cluster's control plane in the background.
  - The evidence says that when you switch clusters, ax resolves and tunnels to that cluster's control plane in the background, which is exactly what the claim states with the switch as the condition.
- **FAIL** Running `kubectx staging-cluster` sets the active Kubernetes context to staging-cluster. — unsupported, unfaithful
  - The evidence is only the bare command line `kubectx staging-cluster`, which asserts nothing about what kubectx does; the claim's assertion that it sets the active context is inferred, not stated.
- **FAIL** The `ax get tasks` command retrieves tasks from the currently targeted cluster. — unsupported, unfaithful
  - The evidence is only the bare command `ax get tasks`, which does not say that it retrieves tasks or from the currently targeted cluster.
- **FAIL** Running `kubectx prod-cluster` sets the active Kubernetes context to prod-cluster. — unsupported, unfaithful
  - The evidence is only the bare command line `kubectx prod-cluster`, which states no behaviour for kubectx; the claim adds an interpretation the quote does not carry.
- **PASS** The `ax --context=dev-cluster get tasks` command targets the dev-cluster context without switching the active context.
  - The adjacent comment in the same example block states 'Or target a context without switching' directly above the `ax --context=dev-cluster get tasks` command, which is what the claim asserts.

---

## _ref/ax/README.md > README.md > CLI usage > Global flags

- **FAIL** The --atespace flag sets the Atespace scope for the command, defaulting to `default`. — wrong kind (should be Behaviour)
  - The table row gives the flag's purpose ('Atespace scope for the command') and its default (`default`), which is exactly what the claim states; only the kind is off, since a flag's function and default is behaviour, not a must/must-not rule.
- **FAIL** The --namespace flag sets the Kubernetes namespace where AX is installed, defaulting to `ax-system`. — wrong kind (should be Behaviour)
  - The row states the namespace flag targets the Kubernetes namespace where AX is installed with default `ax-system`, matching the claim verbatim, though it is descriptive behaviour rather than a rule.
- **FAIL** The --context flag sets the Kubernetes context to target, defaulting to the active kubectx or current-context. — wrong kind (should be Behaviour)
  - The row says the flag targets a Kubernetes context and defaults to the active `kubectx` / `current-context`, which the claim restates (reading the '/' as 'or') without adding anything.
- **FAIL** The --server flag sets the control plane address, bypassing auto-detection and defaulting to the derived kube context or the $AX_SERVER environment variable. — wrong kind (should be Behaviour)
  - The row says the flag supplies the control plane address, bypassing auto-detection, defaulting to a value derived from the kube context or `$AX_SERVER`, which is what the claim asserts.
- **FAIL** The --trace flag traces the command, prints its trace ID to stderr, sends sampled W3C traceparent RPCs, and exports CLI spans over OTLP when OTEL_EXPORTER_OTLP_ENDPOINT is set; otherwise the CLI sends no trace context and ax-server samples on its own. — not atomic
  - The evidence states every part of this claim about --trace, but it packs several distinct facts (what the flag does, the traceparent it sends, the OTLP export condition, and the behaviour when absent) into one answer, and the last part repeats claim 5.
- **FAIL** When --trace is not set, the CLI sends no trace context and ax-server samples on its own. — wrong kind (should be Behaviour)
  - The sentence 'Without it, the CLI sends no trace context and ax-server samples on its own' supports this claim exactly, but it is a description of behaviour rather than a must/must-not rule, and it duplicates the tail of claim 4.

**Missed**
- `-a` is the short form of `--atespace`, and `-n` is the short form of `--namespace`.
- The `--trace` flag is off by default.
- The flags in this table are global flags, i.e. they apply across commands rather than to a single subcommand (per the section heading 'Global flags').

