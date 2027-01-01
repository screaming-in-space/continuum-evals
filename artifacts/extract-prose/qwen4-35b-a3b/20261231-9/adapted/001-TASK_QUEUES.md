# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/TASK_QUEUES.md

- **Run** `extract-prose-qwen4-35b-a3b-20261231-9-adapted` at 2027-01-01 06:26:34Z
- **Extractor** `qwen4-35b-a3b`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

145 facts from 7 sections, 17 rejected.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

1. **[Status]** The task-queues analysis was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Status]** The task-queues analysis was prompted by the fact-extraction dogfood run hitting the problem of task queues being blocked by slow activities twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
3. **[Status]** The user asked for an analysis of any other room for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities.
4. **[Status]** The user characterized the problem of task queues getting blocked by slow activities as a common recurrence.
   > This is a common recurrence that I wish you were proactive about like I am".
5. **[Status]** The user said that not everything needs to be a single worker.
   > and "Not everything needs to be a single worker".
6. **[Status]** The task-queues analysis is an analysis based on the code and one live run.
   > **Status:** an analysis from the code and one live run.
7. **[Status]** In the task-queues analysis, extraction and projection are fixed.
   > Extraction and projection are fixed (below); the rest are proposals.
8. **[Status]** In the task-queues analysis, the remaining items beyond extraction and projection are proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

1. **[Definition]** One of the three ways a queue blocks in Continuum Engine is when the runtime is oversubscribed.
   > **The runtime is oversubscribed.**
2. **[Design]** In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK's default.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Design]** In Continuum Engine, a model has only a few slots.
   > A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
4. **[Behaviour]** When the runtime is oversubscribed in Continuum Engine, the excess queues inside LM Studio.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Behaviour]** When the runtime is oversubscribed in Continuum Engine, the excess queues inside LM Studio where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
6. **[Rule]** In Continuum Engine, waiting belongs at Temporal, where no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Definition]** One of the three ways a queue blocks in Continuum Engine is a FIFO backlog.
   > **FIFO backlog.**
8. **[Behaviour]** In Continuum Engine, a task queue serves tasks in order.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
9. **[Behaviour]** In Continuum Engine, a fast task scheduled after a burst of slow ones waits for all of the slow ones because the task queue serves in order.
   > A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
10. **[Status]** Today in Continuum Engine, 760 fact records were queued behind 760 extractions, and no fact landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
11. **[Definition]** One of the three ways a queue blocks in Continuum Engine is slot starvation.
   > **Slot starvation.**
12. **[Behaviour]** In Continuum Engine, a slow activity holds one of the worker's slots for its whole run.
   > A slow activity holds one of the worker's slots for its whole run.
13. **[Behaviour]** In Continuum Engine, when there are enough slow activities on the same queue, the fast activities on that queue can't get a slot.
   > Enough of them, and the fast activities on the same queue can't get one.
14. **[Behaviour]** In Continuum Engine, queue blocking is found first through schedule-to-start latency per queue and the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
15. **[Status]** Nothing in Continuum reports schedule-to-start latency or queue backlog yet.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
16. **[Behaviour]** The dogfood run was watched through Temporal's HTTP API by hand.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

1. **[Design]** The `context` (extraction) queue uses the Swarm worker.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
2. **[Behaviour]** The slow task on the `context` (extraction) queue is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Status]** The `context` (extraction) queue has no fast task today.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
4. **[Design]** The `context` (extraction) queue has a fixed concurrency of 2.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
5. **[Status]** The `context` (extraction) queue previously had a concurrency of 100 against 1 slot.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
6. **[Status]** The risk of the `context` (extraction) queue is fixed.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
7. **[Design]** The `context-record` queue uses the Swarm worker.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
8. **[Status]** The `context-record` queue has no slow task.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
9. **[Behaviour]** The fast task on the `context-record` queue is `RecordFacts`.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
10. **[Design]** The `context-record` queue has a concurrency of 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
11. **[Status]** The risk of the `context-record` queue is fixed today.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
12. **[Status]** Before the fix, `context-record` records had queued behind extractions.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
13. **[Design]** The `projection` and `projection-embed` queues use the Swarm worker.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
14. **[Behaviour]** The slow tasks on the `projection` / `projection-embed` queues are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
15. **[Behaviour]** The fast tasks on the `projection` / `projection-embed` queues are Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
16. **[Design]** The `projection` / `projection-embed` queues have a concurrency of 2 for embedding (fixed today) and 100 for the rest.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
17. **[Status]** The live risk on `projection` / `projection-embed` was that 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when the embedder loads the retries and sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
18. **[Status]** Repair of the `projection` / `projection-embed` backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for the backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
19. **[Design]** The `inference` queue uses the Swarm worker.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
20. **[Behaviour]** The slow task on the `inference` queue is `ExecuteInference`, a streamed chat model call that takes up to 5 min.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
21. **[Status]** The `inference` queue has no fast tasks; the rest are local activities.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
22. **[Design]** The `inference` queue has a concurrency of 100.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
23. **[Status]** The risk on the `inference` queue is that `chat-perf` has only 4 slots, so a burst beyond 4 queues in LM Studio.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
24. **[Design]** The `chat` queue uses the Swarm worker.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
25. **[Behaviour]** The slow tasks on the `chat` queue are `GenerateResponse` and the title, both model calls.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
26. **[Behaviour]** The fast tasks on the `chat` queue are purge activities.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
27. **[Design]** The `chat` queue has a concurrency of 100.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
28. **[Status]** The risk on the `chat` queue is that `chat` and `chat-perf` share the same 4 slots, so a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
29. **[Design]** The `agent` queue uses the Swarm worker.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
30. **[Behaviour]** The slow tasks on the `agent` queue are `CallLlm` and tools that ingest documents.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
31. **[Behaviour]** The fast tasks on the `agent` queue are the other tools.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
32. **[Design]** The `agent` queue has a concurrency of 100.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
33. **[Status]** The risk on the `agent` queue is risk 1 for the model; tool calls are mixed.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
34. **[Design]** The `sessions` queue uses the Swarm worker.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
35. **[Behaviour]** The slow task on the `sessions` queue is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
36. **[Behaviour]** The fast task on the `sessions` queue is `Preflight`.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
37. **[Design]** The `sessions` queue has a concurrency of 100.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
38. **[Status]** The risk on the `sessions` queue is low today; the preflight can load models while a benchmark holds the card (the GPU lease).
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
39. **[Design]** The `recall` queue uses the Swarm (model) worker.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
40. **[Behaviour]** The slow task on the `recall` queue is `RecallCommand`, the bot's `/recall`, which does one embedding call then queries the stores.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
41. **[Status]** The `recall` queue has no fast task.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
42. **[Design]** The `recall` queue has a concurrency of 4, sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
43. **[Status]** The `recall` queue was built with the capacity set on 2026-09-27.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
44. **[Design]** The `evaluation` queue uses the Swarm (model) worker.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28.
45. **[Behaviour]** The slow tasks on the `evaluation` queue are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28.
46. **[Behaviour]** The fast tasks on the `evaluation` queue are the experiment workflow itself.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28.
47. **[Design]** The `evaluation` queue has a concurrency of 2, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28.
48. **[Status]** The `evaluation` queue was built on 2026-09-28.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28.
49. **[Design]** The embedder's cap is shared, not set once.
   > **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own.
50. **[Design]** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own.
   > **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own.
51. **[Status]** The shared embedder cap has been measured nowhere.
   > Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue.
52. **[Intent]** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
   > Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue.
53. **[Decision]** The trace retention sweep sits on the `evaluation` queue rather than on `maintenance`, because the `maintenance` worker is built inside `Continuum.Workflows.Projection`.
   > The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
54. **[Design]** The `ingest` queue uses the Swarm (ingest) worker.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
55. **[Behaviour]** The slow task on the `ingest` queue is `IngestCommand`, the bot's `/ingest`, which does a download and a split.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
56. **[Behaviour]** The fast task on the `ingest` queue is `RememberCommand`, which does a few Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
57. **[Design]** The `ingest` queue has a concurrency of 4.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
58. **[Status]** The `ingest` queue was built with the capacity set on 2026-09-27.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
59. **[Status]** The `ingest` queue has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
60. **[Design]** The `messaging` queue uses the Events worker.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
61. **[Behaviour]** The slow task on the `messaging` queue is `AwaitChatReply`, which polls Postgres every 500 ms for up to 15 min.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
62. **[Behaviour]** The fast tasks on the `messaging` queue are deliveries, catch-up, and `SendSessionReply`.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
63. **[Design]** The `messaging` queue has a concurrency of 100.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
64. **[Status]** The risk on the `messaging` queue is that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and agents' messages and catch-up would wait behind them.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
65. **[Status]** Workflow tasks are not the problem on any queue, because they are short and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

1. **[Rule]** In task queues, a bounded resource sets its worker's concurrency to match that resource's capacity.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
2. **[Rule]** In task queues, fast work never shares a queue with slow work.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
3. **[Rule]** In task queues, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is set to that model's slots.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Status]** In the runtime table, `chat-perf` has 4 slots, extraction has 1 slot, and one extra slot is kept to keep the next request ready.
   > Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
5. **[Rule]** In task queues, writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
   > Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
6. **[Rule]** In task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
   > Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

1. **[Status]** The Projection change was already live before the listed sub-items were applied.
   > **Projection** (it was live):
2. **[Decision]** The `projection-embed` queue was created for embedding work on 2026-09-27.
   > **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** The `Continuum:Projection:MaxConcurrentEmbeddings` setting caps embedding concurrency at 2.
   > **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Design]** The projection-embed queue handles embedding work for both entries and facts.
   > **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
5. **[Design]** The projection-embed queue is behind `Workflow.Patched`.
   > **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
6. **[Design]** The projection-embed queue has no schedule-to-close on it.
   > **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
7. **[Rule]** The projection-embed queue has no schedule-to-close because it may wait behind a bulk operation.
   > **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
8. **[Decision]** The context sweep's batch size was raised to 2,000.
   > **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
9. **[Behaviour]** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.
   > **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
10. **[Status]** The live context sweep schedule carries a batch size of 2,000.
   > **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
11. **[Decision]** Both the reconcile and orphan sweeps start on the `maintenance` queue, as read back from the live schedule.
   > **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
12. **[Design]** The reconcile and orphan sweeps start their repairs on `projection` by name.
   > **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
13. **[Intent]** In the long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
14. **[Design]** In the Messaging signal-based chat reply design, no slot is held while a model writes.
   > No slot is held while a model writes.
15. **[Design]** The chat turn stays in the chat workflow rather than running as a child workflow, because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
16. **[Design]** One worker serves the model-chat queue, composed by the Swarm Worker's host.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
17. **[Rule]** A queue's activities must all be registered on the worker that polls the queue.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
18. **[Design]** Titles share the `model-chat` queue with other chat-model calls.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
19. **[Design]** A title is scheduled after its reply, so it waits behind replies on the model-chat queue, never ahead of them.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
20. **[Behaviour]** `continuum ops sweep` (and `ops_sweep` over MCP) runs the reconcile sweeps.
   > `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
21. **[Decision]** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
   > They replaced the hand-run polls.
22. **[Design]** The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest of the metrics.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.

**Rejected**
- _[Decision]_ The Messaging change replaces `AwaitChatReply`'s poll with a signal. — evidence does not appear in the section
  - evidence: "**Messaging:** replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Status]_ The Messaging change was built on 2026-09-27 but was not yet run live. — evidence does not appear in the section
  - evidence: "**Messaging:** replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt. — evidence does not appear in the section
  - evidence: "**Messaging:** replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity. — evidence does not appear in the section
  - evidence: "**Messaging:** replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Design]_ The Messaging signal-based chat reply change is behind `Workflow.Patched("chat-reply-by-signal")`. — evidence does not appear in the section
  - evidence: "**Messaging:** replace `AwaitChatReply`'s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`."
- _[Decision]_ Chat-model calls (`ExecuteInference`, `GenerateResponse`, the title, and `CallLlm`) are placed on the `model-chat` queue. — evidence does not appear in the section
  - evidence: "**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Design]_ The `model-chat` queue is capped at 4 slots via `Continuum:Workers:ModelChatConcurrency`, matching `chat-perf`'s 4 slots. — evidence does not appear in the section
  - evidence: "**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Status]_ The chat-model calls on the `model-chat` queue change was done on 2026-09-27 and proven live at 12:00 with four Gateway inferences, each history recording the patch and `ExecuteInference` on `model-chat`. — evidence does not appear in the section
  - evidence: "**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Design]_ The chat-model calls on the `model-chat` queue are behind `Workflow.Patched`. — evidence does not appear in the section
  - evidence: "**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Design]_ The `ModelQueues` configuration key controls the model-chat queue. — evidence does not appear in the section
  - evidence: "**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`."
- _[Status]_ The Visibility change was done on 2026-09-27 and proven live. — evidence does not appear in the section
  - evidence: "**Visibility** **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling;"
- _[Behaviour]_ `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`. — evidence does not appear in the section
  - evidence: "**Visibility** **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling;"
- _[Behaviour]_ `continuum ops queues` exits 1 when work waits with nobody polling. — evidence does not appear in the section
  - evidence: "**Visibility** **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling;"
- _[Status]_ The GPU lease change was done on 2026-09-27 and proven live. — evidence does not appear in the section
  - evidence: "**A GPU lease** **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."
- _[Design]_ The GPU lease is managed by `continuum lease take|release|list` (and `lease_*` over MCP). — evidence does not appear in the section
  - evidence: "**A GPU lease** **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."
- _[Rule]_ A load, unload or restart refuses while another owner holds `gpu`. — evidence does not appear in the section
  - evidence: "**A GPU lease** **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."
- _[Behaviour]_ The session preflight reports the GPU busy when another owner holds it. — evidence does not appear in the section
  - evidence: "**A GPU lease** **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy."

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

1. **[Behaviour]** Running multiple workers with arguments for role etc. creates poor visibility from an infrastructure standpoint, because it all looks like one app externally.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** Three worker roles were built and proven live on 2026-09-27: model (continuum-swarm-worker), ingest (continuum-ingest-worker), and sessions (continuum-sessions-worker).
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Status]** After the restart of the three worker roles, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Decision]** The three-role split is coarser than the five-role split because model-chat's activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
5. **[Design]** The design principle for worker deployment is one binary with many roles.
   > **One binary, many roles.**
6. **[Design]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via Continuum__Worker__Roles, each its own resource.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
7. **[Design]** The five Swarm Worker resources are continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store, and continuum-worker-sessions.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Behaviour]** The one-binary-many-roles design enables the dashboard, the health tree, and the traces to show each workload apart, including its restarts and its load, where today they all read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
9. **[Design]** The one-binary-many-roles design costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
10. **[Behaviour]** In the one-binary-many-roles design, a role moves to another machine by starting it there.
   > It costs no new project, and a role moves to another machine by starting it there.
11. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
12. **[Behaviour]** Queues give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
13. **[Behaviour]** Processes give each workload its own failure, memory, and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
14. **[Design]** The worker split follows the resources.
   > The split that follows the resources:
15. **[Design]** Model workers are one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
16. **[Status]** The 5090 is the model host today.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
17. **[Design]** Adding a GPU means adding a worker.
   > Adding a GPU is adding a worker.
18. **[Design]** The store worker handles records, projections' writes, purges, and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps.
19. **[Design]** The store worker is CPU and I/O bound, and uncapped.
   > CPU and I/O bound, uncapped.
20. **[Design]** The Events Worker handles signals and deliveries, with no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
21. **[Status]** The Events Worker exists.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
22. **[Design]** The Sessions worker handles Claude Code turns, which run for minutes and spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
23. **[Behaviour]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
24. **[Purpose]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

1. **[Definition]** Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
2. **[Status]** Task queue priority is available in newer Temporal servers and SDKs.
   > **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs.
3. **[Status]** Whether the dev server and Temporalio support task queue priority is unchecked.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
4. **[Status]** Separate queues work today regardless of whether the dev server and Temporalio support task queue priority.
   > Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-qwen4-35b-a3b-20261231-9-adapted",
  "startedAt": "2027-01-01T06:26:34.1776928Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/TASK_QUEUES.md",
  "extractor": {
    "modelKey": "qwen4-35b-a3b",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cfed-be44-768d-bbca-9f9c4a78f0fc",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The task-queues analysis was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The task-queues analysis was prompted by the fact-extraction dogfood run hitting the problem of task queues being blocked by slow activities twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The user asked for an analysis of any other room for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The user characterized the problem of task queues getting blocked by slow activities as a common recurrence.",
          "evidence": "This is a common recurrence that I wish you were proactive about like I am\u0022."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The user said that not everything needs to be a single worker.",
          "evidence": "and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The task-queues analysis is an analysis based on the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the task-queues analysis, extraction and projection are fixed.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the task-queues analysis, the remaining items beyond extraction and projection are proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfed-be45-7eb5-bbab-f4dd57646b4a",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "One of the three ways a queue blocks in Continuum Engine is when the runtime is oversubscribed.",
          "evidence": "**The runtime is oversubscribed.**"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum Engine, a worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In Continuum Engine, a model has only a few slots.",
          "evidence": "A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed in Continuum Engine, the excess queues inside LM Studio.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed in Continuum Engine, the excess queues inside LM Studio where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In Continuum Engine, waiting belongs at Temporal, where no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "One of the three ways a queue blocks in Continuum Engine is a FIFO backlog.",
          "evidence": "**FIFO backlog.**"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a task queue serves tasks in order.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a fast task scheduled after a burst of slow ones waits for all of the slow ones because the task queue serves in order.",
          "evidence": "A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today in Continuum Engine, 760 fact records were queued behind 760 extractions, and no fact landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "One of the three ways a queue blocks in Continuum Engine is slot starvation.",
          "evidence": "**Slot starvation.**"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, a slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, when there are enough slow activities on the same queue, the fast activities on that queue can\u0027t get a slot.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Continuum Engine, queue blocking is found first through schedule-to-start latency per queue and the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Nothing in Continuum reports schedule-to-start latency or queue backlog yet.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The dogfood run was watched through Temporal\u0027s HTTP API by hand.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfed-be45-7e61-a3f4-c68bc4935612",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue uses the Swarm worker.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow task on the \u0060context\u0060 (extraction) queue is \u0060ExtractFacts\u0060, a Lightning call that takes 5-20 s and up to 5 min.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue has no fast task today.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue has a fixed concurrency of 2.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue previously had a concurrency of 100 against 1 slot.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk of the \u0060context\u0060 (extraction) queue is fixed.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue uses the Swarm worker.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060context-record\u0060 queue has no slow task.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast task on the \u0060context-record\u0060 queue is \u0060RecordFacts\u0060.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue has a concurrency of 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk of the \u0060context-record\u0060 queue is fixed today.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Before the fix, \u0060context-record\u0060 records had queued behind extractions.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 and \u0060projection-embed\u0060 queues use the Swarm worker.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow tasks on the \u0060projection\u0060 / \u0060projection-embed\u0060 queues are \u0060Embed\u0060 for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast tasks on the \u0060projection\u0060 / \u0060projection-embed\u0060 queues are Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queues have a concurrency of 2 for embedding (fixed today) and 100 for the rest.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The live risk on \u0060projection\u0060 / \u0060projection-embed\u0060 was that 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when the embedder loads the retries and sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Repair of the \u0060projection\u0060 / \u0060projection-embed\u0060 backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for the backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue uses the Swarm worker.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow task on the \u0060inference\u0060 queue is \u0060ExecuteInference\u0060, a streamed chat model call that takes up to 5 min.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060inference\u0060 queue has no fast tasks; the rest are local activities.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue has a concurrency of 100.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk on the \u0060inference\u0060 queue is that \u0060chat-perf\u0060 has only 4 slots, so a burst beyond 4 queues in LM Studio.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue uses the Swarm worker.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow tasks on the \u0060chat\u0060 queue are \u0060GenerateResponse\u0060 and the title, both model calls.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast tasks on the \u0060chat\u0060 queue are purge activities.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue has a concurrency of 100.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk on the \u0060chat\u0060 queue is that \u0060chat\u0060 and \u0060chat-perf\u0060 share the same 4 slots, so a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue uses the Swarm worker.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow tasks on the \u0060agent\u0060 queue are \u0060CallLlm\u0060 and tools that ingest documents.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast tasks on the \u0060agent\u0060 queue are the other tools.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue has a concurrency of 100.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 33,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk on the \u0060agent\u0060 queue is risk 1 for the model; tool calls are mixed.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 34,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue uses the Swarm worker.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 35,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow task on the \u0060sessions\u0060 queue is \u0060RunTurn\u0060, a Claude Code CLI turn that takes up to 20 min.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 36,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast task on the \u0060sessions\u0060 queue is \u0060Preflight\u0060.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 37,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue has a concurrency of 100.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 38,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk on the \u0060sessions\u0060 queue is low today; the preflight can load models while a benchmark holds the card (the GPU lease).",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 39,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue uses the Swarm (model) worker.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 40,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow task on the \u0060recall\u0060 queue is \u0060RecallCommand\u0060, the bot\u0027s \u0060/recall\u0060, which does one embedding call then queries the stores.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 41,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060recall\u0060 queue has no fast task.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 42,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue has a concurrency of 4, sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 43,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060recall\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 44,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue uses the Swarm (model) worker.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28."
        },
        {
          "ordinal": 45,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow tasks on the \u0060evaluation\u0060 queue are an experiment\u0027s retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one \u0060DELETE\u0060 batch per activity).",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28."
        },
        {
          "ordinal": 46,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast tasks on the \u0060evaluation\u0060 queue are the experiment workflow itself.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28."
        },
        {
          "ordinal": 47,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue has a concurrency of 2, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28."
        },
        {
          "ordinal": 48,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060evaluation\u0060 queue was built on 2026-09-28.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28."
        },
        {
          "ordinal": 49,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The embedder\u0027s cap is shared, not set once.",
          "evidence": "**The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own."
        },
        {
          "ordinal": 50,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "\u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach the embedder\u0027s cap together, beside every chat turn\u0027s recall, which has no cap of its own.",
          "evidence": "**The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own."
        },
        {
          "ordinal": 51,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The shared embedder cap has been measured nowhere.",
          "evidence": "Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue."
        },
        {
          "ordinal": 52,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.",
          "evidence": "Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue."
        },
        {
          "ordinal": 53,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "The trace retention sweep sits on the \u0060evaluation\u0060 queue rather than on \u0060maintenance\u0060, because the \u0060maintenance\u0060 worker is built inside \u0060Continuum.Workflows.Projection\u0060.",
          "evidence": "The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 54,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue uses the Swarm (ingest) worker.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 55,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow task on the \u0060ingest\u0060 queue is \u0060IngestCommand\u0060, the bot\u0027s \u0060/ingest\u0060, which does a download and a split.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 56,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast task on the \u0060ingest\u0060 queue is \u0060RememberCommand\u0060, which does a few Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 57,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue has a concurrency of 4.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 58,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 59,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 60,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue uses the Events worker.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 61,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The slow task on the \u0060messaging\u0060 queue is \u0060AwaitChatReply\u0060, which polls Postgres every 500 ms for up to 15 min.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 62,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The fast tasks on the \u0060messaging\u0060 queue are deliveries, catch-up, and \u0060SendSessionReply\u0060.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 63,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue has a concurrency of 100.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 64,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk on the \u0060messaging\u0060 queue is that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 65,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Workflow tasks are not the problem on any queue, because they are short and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfed-be45-7cf8-912f-251354ab26a2",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In task queues, a bounded resource sets its worker\u0027s concurrency to match that resource\u0027s capacity.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In task queues, fast work never shares a queue with slow work.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In task queues, every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is set to that model\u0027s slots.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In the runtime table, \u0060chat-perf\u0060 has 4 slots, extraction has 1 slot, and one extra slot is kept to keep the next request ready.",
          "evidence": "Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In task queues, writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.",
          "evidence": "Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In task queues, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.",
          "evidence": "Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfed-be45-7444-81e4-eb684ca551f7",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Projection change was already live before the listed sub-items were applied.",
          "evidence": "**Projection** (it was live):"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "The \u0060projection-embed\u0060 queue was created for embedding work on 2026-09-27.",
          "evidence": "**done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 setting caps embedding concurrency at 2.",
          "evidence": "**done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The projection-embed queue handles embedding work for both entries and facts.",
          "evidence": "**done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The projection-embed queue is behind \u0060Workflow.Patched\u0060.",
          "evidence": "**done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The projection-embed queue has no schedule-to-close on it.",
          "evidence": "**done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The projection-embed queue has no schedule-to-close because it may wait behind a bulk operation.",
          "evidence": "**done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "The context sweep\u0027s batch size was raised to 2,000.",
          "evidence": "**done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches the schedule.",
          "evidence": "**done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The live context sweep schedule carries a batch size of 2,000.",
          "evidence": "**done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "Both the reconcile and orphan sweeps start on the \u0060maintenance\u0060 queue, as read back from the live schedule.",
          "evidence": "**done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps start their repairs on \u0060projection\u0060 by name.",
          "evidence": "**done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "In the long term, step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches, not one workflow each.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the Messaging signal-based chat reply design, no slot is held while a model writes.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The chat turn stays in the chat workflow rather than running as a child workflow, because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "One worker serves the model-chat queue, composed by the Swarm Worker\u0027s host.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "A queue\u0027s activities must all be registered on the worker that polls the queue.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Titles share the \u0060model-chat\u0060 queue with other chat-model calls.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "A title is scheduled after its reply, so it waits behind replies on the model-chat queue, never ahead of them.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops sweep\u0060 (and \u0060ops_sweep\u0060 over MCP) runs the reconcile sweeps.",
          "evidence": "\u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "\u0060continuum ops queues\u0060 and \u0060continuum ops sweep\u0060 replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest of the metrics.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        }
      ],
      "rejected": [
        {
          "kind": "Decision",
          "statement": "The Messaging change replaces \u0060AwaitChatReply\u0060\u0027s poll with a signal.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Status",
          "statement": "The Messaging change was built on 2026-09-27 but was not yet run live.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "The chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Design",
          "statement": "The Messaging signal-based chat reply change is behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "kind": "Decision",
          "statement": "Chat-model calls (\u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title, and \u0060CallLlm\u0060) are placed on the \u0060model-chat\u0060 queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is capped at 4 slots via \u0060Continuum:Workers:ModelChatConcurrency\u0060, matching \u0060chat-perf\u0060\u0027s 4 slots.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Status",
          "statement": "The chat-model calls on the \u0060model-chat\u0060 queue change was done on 2026-09-27 and proven live at 12:00 with four Gateway inferences, each history recording the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Design",
          "statement": "The chat-model calls on the \u0060model-chat\u0060 queue are behind \u0060Workflow.Patched\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Design",
          "statement": "The \u0060ModelQueues\u0060 configuration key controls the model-chat queue.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "kind": "Status",
          "statement": "The Visibility change was done on 2026-09-27 and proven live.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Visibility** **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling;"
        },
        {
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Visibility** **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling;"
        },
        {
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "reason": "evidence does not appear in the section",
          "evidence": "**Visibility** **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling;"
        },
        {
          "kind": "Status",
          "statement": "The GPU lease change was done on 2026-09-27 and proven live.",
          "reason": "evidence does not appear in the section",
          "evidence": "**A GPU lease** **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "kind": "Design",
          "statement": "The GPU lease is managed by \u0060continuum lease take|release|list\u0060 (and \u0060lease_*\u0060 over MCP).",
          "reason": "evidence does not appear in the section",
          "evidence": "**A GPU lease** **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "kind": "Rule",
          "statement": "A load, unload or restart refuses while another owner holds \u0060gpu\u0060.",
          "reason": "evidence does not appear in the section",
          "evidence": "**A GPU lease** **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "kind": "Behaviour",
          "statement": "The session preflight reports the GPU busy when another owner holds it.",
          "reason": "evidence does not appear in the section",
          "evidence": "**A GPU lease** **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ]
    },
    {
      "entryId": "01a2cfed-be45-7792-b942-cedea7589513",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Running multiple workers with arguments for role etc. creates poor visibility from an infrastructure standpoint, because it all looks like one app externally.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Three worker roles were built and proven live on 2026-09-27: model (continuum-swarm-worker), ingest (continuum-ingest-worker), and sessions (continuum-sessions-worker).",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "After the restart of the three worker roles, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "The three-role split is coarser than the five-role split because model-chat\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The design principle for worker deployment is one binary with many roles.",
          "evidence": "**One binary, many roles.**"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via Continuum__Worker__Roles, each its own resource.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The five Swarm Worker resources are continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store, and continuum-worker-sessions.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The one-binary-many-roles design enables the dashboard, the health tree, and the traces to show each workload apart, including its restarts and its load, where today they all read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The one-binary-many-roles design costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In the one-binary-many-roles design, a role moves to another machine by starting it there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Queues give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Processes give each workload its own failure, memory, and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The worker split follows the resources.",
          "evidence": "The split that follows the resources:"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Model workers are one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The 5090 is the model host today.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Adding a GPU means adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker handles records, projections\u0027 writes, purges, and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound, and uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Events Worker handles signals and deliveries, with no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Events Worker exists.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Sessions worker handles Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cfed-be45-7b06-adc5-aa1fedeba340",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Task queue priority is a priority key on an activity, so a record or a title jumps ahead in one queue.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Task queue priority is available in newer Temporal servers and SDKs.",
          "evidence": "**Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Whether the dev server and Temporalio support task queue priority is unchecked.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Separate queues work today regardless of whether the dev server and Temporalio support task queue priority.",
          "evidence": "Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    }
  ]
}
```
