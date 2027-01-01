# lab/extract-facts/2-fable

- **Run** `extract-facts-2-fable-212514-run` at 2026-12-29 21:25:15Z
- **Extractor** `continuum/qwen4-35b-a3b-effort`
- **Config** extract-facts/2-fable /  (config 0, `none`)

192 facts from 7 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

0. **[Status]** TASK_QUEUES.md was written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
1. **[Behaviour]** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities.
2. **[Behaviour]** The user says task queues getting blocked by slow activities is a common recurrence.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Behaviour]** The user wishes the assistant were proactive about task queues getting blocked by slow activities like the user is.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
4. **[Rule]** Not everything needs to be a single worker.
   > This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
5. **[Definition]** The status of the task-queue document is an analysis from the code and one live run.
   > **Status:** an analysis from the code and one live run.
6. **[Decision]** In the task-queue document, extraction and projection are fixed (below).
   > Extraction and projection are fixed (below); the rest are proposals.
7. **[Decision]** In the task-queue document, the rest are proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

0. **[Design]** In Continuum's task queues, the first of the three ways a queue blocks is that the runtime is oversubscribed.
   > 1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a    few slots.
1. **[Design]** In Continuum's task queues, a worker runs up to 100 activities at once, which is the SDK's default.
   > 1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a    few slots.
2. **[Design]** In Continuum's task queues, a model has only a few slots.
   > 1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a    few slots.
3. **[Behaviour]** In Continuum's task queues, when the runtime is oversubscribed the excess activities queue inside LM Studio, where each activity's StartToClose is already running.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst    times out and retries into the same queue.
4. **[Behaviour]** Because activities queued inside LM Studio each have StartToClose already running, a burst times out and retries into the same queue.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst    times out and retries into the same queue.
5. **[Decision]** In Continuum's task queues, waiting belongs at Temporal rather than inside LM Studio when the runtime is oversubscribed.
   > Waiting belongs at Temporal, where no StartToClose runs.
6. **[Design]** No StartToClose runs at Temporal.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Design]** In Continuum's task queues, a FIFO backlog is the second of the three ways a queue blocks.
   > 2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of    them.
8. **[Behaviour]** In Continuum's task queues, a task queue serves in order.
   > 2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of    them.
9. **[Behaviour]** Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of the slow ones.
   > 2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of    them.
10. **[Status]** Today, 760 fact records were found queued behind 760 extractions in Continuum's task queues.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
11. **[Status]** Today, during the FIFO backlog found in Continuum's task queues, no fact landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
12. **[Design]** In Continuum's task queues, slot starvation is the third of the three ways a queue blocks.
   > 3. **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
13. **[Behaviour]** In Continuum's task queues, a slow activity holds one of the worker's slots for its whole run.
   > 3. **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
14. **[Behaviour]** When enough slow activities hold slots, the fast activities on the same queue can't get a slot.
   > Enough of them, and the fast    activities on the same queue can't get one.
15. **[Behaviour]** In Continuum's task queues, queue blocking is found first in schedule-to-start latency per queue and the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
16. **[Status]** Nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog yet.
   > Nothing in Continuum reports    either yet; the dogfood run was watched through Temporal's HTTP API by hand.
17. **[Behaviour]** The dogfood run was watched through Temporal's HTTP API by hand.
   > Nothing in Continuum reports    either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

0. **[Design]** The `context` (extraction) queue's worker is Swarm.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
1. **[Design]** The `context` (extraction) queue's slow work is `ExtractFacts`, a Lightning call taking 5-20 s, up to 5 min.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
2. **[Status]** Today the `context` (extraction) queue has no fast work.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Status]** Today the `context` (extraction) queue's concurrency is fixed at 2.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
4. **[Status]** Before being fixed, the `context` (extraction) queue's concurrency was 100 against 1 slot.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
5. **[Status]** The `context` (extraction) queue's risk is fixed.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
6. **[Design]** The `context-record` queue's worker is Swarm.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
7. **[Design]** The `context-record` queue has no slow work.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
8. **[Design]** The `context-record` queue's fast work is `RecordFacts`.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
9. **[Design]** The `context-record` queue's concurrency is 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
10. **[Status]** The `context-record` queue's risk is fixed today: records had queued behind extractions.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
11. **[Design]** The `projection` / `projection-embed` queue's worker is Swarm.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
12. **[Design]** The `projection` / `projection-embed` queue's slow work is `Embed` for entries and facts, the embedder, which is compute-bound.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
13. **[Design]** The orphan sweep, which is slow work on the `projection` / `projection-embed` queue, takes up to 10 min.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
14. **[Design]** The `projection` / `projection-embed` queue's fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
15. **[Status]** The `projection` / `projection-embed` queue runs embedding at concurrency 2, fixed today, and the rest at 100.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
16. **[Status]** Found live on the `projection` / `projection-embed` queue: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
17. **[Status]** Of the 761 entry projections started while the embedder was unloaded, 761 have failed.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
18. **[Behaviour]** When the embedder loads, the retries and the sweeps on the `projection` / `projection-embed` queue all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
19. **[Behaviour]** The sweeps on the `projection` / `projection-embed` queue wait behind the bulk.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
20. **[Design]** The context sweep takes 100 per 15 minutes.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
21. **[Design]** Repairing the `projection` / `projection-embed` backlog is slow: at 100 per 15 minutes the context sweep needs about 2 hours for that backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
22. **[Design]** The `inference` queue's worker is Swarm.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
23. **[Design]** The `inference` queue's slow work is `ExecuteInference`, a streamed call to the chat model that can take up to 5 min.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
24. **[Design]** The `inference` queue has no fast work, because the rest of its activities are local.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
25. **[Design]** The `inference` queue's concurrency is 100.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
26. **[Design]** `chat-perf` has 4 slots, the limit behind risk 1 on the `inference` queue.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
27. **[Behaviour]** On the `inference` queue, a burst beyond 4 queues in LM Studio.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
28. **[Design]** The `chat` queue's worker is Swarm.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
29. **[Design]** The `chat` queue's slow work is `GenerateResponse` and the title, both model calls.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
30. **[Design]** The `chat` queue's fast work is purge activities.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
31. **[Design]** The `chat` queue's concurrency is 100.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
32. **[Behaviour]** The `chat` queue's risks 1 and 2 are the same 4 slots, and a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
33. **[Design]** The `agent` queue's worker is Swarm.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
34. **[Design]** The `agent` queue's slow work is `CallLlm`, and tools that ingest documents.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
35. **[Design]** The `agent` queue's fast work is other tools.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
36. **[Design]** The `agent` queue's concurrency is 100.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
37. **[Design]** The `agent` queue's risk 1 applies to the model, and the queue's tool calls are mixed.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
38. **[Design]** The `sessions` queue's worker is Swarm.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
39. **[Design]** The `sessions` queue's slow work is `RunTurn`, a Claude Code CLI turn that can take up to 20 min.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
40. **[Design]** The `sessions` queue's fast work is `Preflight`.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
41. **[Design]** The `sessions` queue's concurrency is 100.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
42. **[Status]** Today the `sessions` queue's risk is low.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
43. **[Behaviour]** On the `sessions` queue, the preflight can load models while a benchmark holds the card, which is the GPU lease.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
44. **[Design]** The `recall` queue's worker is Swarm (model).
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
45. **[Design]** The `recall` queue's slow work is `RecallCommand`, the bot's `/recall`, which makes one embedding call and then goes to the stores.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
46. **[Design]** The `recall` queue has no fast work.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
47. **[Design]** The `recall` queue's concurrency is 4, sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
48. **[Status]** The `recall` queue was built with the capacity set on 2026-09-27.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
49. **[Design]** The `evaluation` queue's worker is Swarm (model).
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
50. **[Design]** The `evaluation` queue's slow work is an experiment's retrieval per trial: one query embedding, then the stores.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
51. **[Design]** The `evaluation` queue's other slow work is the trace retention sweep, one `DELETE` batch per activity.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
52. **[Design]** The `evaluation` queue's fast work is the experiment workflow itself.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
53. **[Design]** The `evaluation` queue's concurrency is 2, sized to the embedder.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
54. **[Design]** On the `evaluation` queue, each trial's answer runs on `model-chat`, one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
55. **[Status]** The `evaluation` queue was built on 2026-09-28.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
56. **[Design]** The embedder's cap is shared, not set once.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
57. **[Design]** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's shared cap together.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
58. **[Design]** Every chat turn's recall has no cap of its own.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
59. **[Design]** The embedder's shared cap is measured nowhere.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
60. **[Decision]** The fix for the embedder's shared cap is one embedding queue or an embedder lease, not a cap per queue.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
61. **[Design]** The trace retention sweep sits on the `evaluation` queue rather than on `maintenance`.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
62. **[Design]** The `maintenance` queue's worker is built inside `Continuum.Workflows.Projection`.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
63. **[Design]** The `ingest` queue's worker is Swarm (ingest).
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
64. **[Design]** The `ingest` queue's slow work is `IngestCommand`, the bot's `/ingest`, which is a download and a split.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
65. **[Design]** The `ingest` queue's fast work is `RememberCommand`, a few Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
66. **[Design]** The `ingest` queue's concurrency is 4.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
67. **[Status]** The `ingest` queue was built with the capacity set on 2026-09-27.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
68. **[Design]** The `ingest` queue has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
69. **[Design]** The `messaging` queue's worker is Events.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
70. **[Design]** The `messaging` queue's slow work is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
71. **[Design]** The `messaging` queue's fast work is deliveries, catch-up and `SendSessionReply`.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
72. **[Design]** The `messaging` queue's concurrency is 100.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
73. **[Behaviour]** The `messaging` queue's risk 3 is that every chat turn on a channel holds a slot for its whole reply.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
74. **[Behaviour]** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
75. **[Design]** Workflow tasks aren't the problem anywhere on the task queues, because they're short and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

0. **[Status]** In the in-order list of task-queue changes, the first item is the Projection change, which the list marks as having been live.
   > 1. **Projection** (it was live):
1. **[Status]** In the in-order list of task-queue changes, the change to put `Embed` on its own queue, capped at the embedder's capacity, is done as of 2026-09-27.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
2. **[Design]** `Embed` runs on its own queue, named `projection-embed`.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** The `projection-embed` queue is capped by `Continuum:Projection:MaxConcurrentEmbeddings` at 2, the embedder's capacity.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Design]** The `projection-embed` queue is for entries and facts.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
5. **[Design]** The change putting `Embed` on its own `projection-embed` queue sits behind `Workflow.Patched`.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
6. **[Design]** The `projection-embed` queue carries no schedule-to-close, because work on it may wait behind a bulk.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
7. **[Design]** In the in-order list of task-queue changes, the context sweep's batch is 2,000.
   > - ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
8. **[Behaviour]** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so that a changed sweep reaches it.
   > - ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
9. **[Design]** The live schedule for the context sweep carries the batch of 2,000, checked against the live schedule.
   > - ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
10. **[Status]** In the in-order list of task-queue changes, the move of the reconcile and orphan sweeps to a `maintenance` queue is done as of 2026-09-27.
   > - ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
11. **[Behaviour]** Both the reconcile and orphan schedules start their sweeps on the `maintenance` queue, read back from the live schedule.
   > - ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
12. **[Behaviour]** The reconcile and orphan sweeps start their repairs on `projection` by name.
   > - ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
13. **[Intent]** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
   > - long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
14. **[Status]** In the in-order list of task-queue changes, the Messaging change that replaces `AwaitChatReply`'s poll with a signal was built on 2026-09-27 and has not yet been run live.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
15. **[Behaviour]** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
16. **[Design]** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
17. **[Behaviour]** The conversation workflow records the reply in one short activity.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
18. **[Design]** The chat-reply-by-signal change sits behind `Workflow.Patched("chat-reply-by-signal")`.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
19. **[Behaviour]** In the in-order list of task-queue changes, no slot is held while a model writes.
   > No slot is held while a model writes.
20. **[Decision]** The chat turn stays in the chat workflow rather than a child, because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
21. **[Status]** In the in-order list of task-queue changes, the move of chat-model calls onto a `model-chat` queue capped at `chat-perf`'s 4 slots is done as of 2026-09-27 and was proven live at 12:00.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
22. **[Status]** The `model-chat` change was proven live with four Gateway inferences, and each history records the patch and `ExecuteInference` on `model-chat`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
23. **[Behaviour]** `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` run on the `model-chat` queue.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
24. **[Design]** The `model-chat` queue is configured by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, at 4.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
25. **[Design]** The chat-model calls change sits behind `Workflow.Patched`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
26. **[Design]** One worker serves the `model-chat` queue, and that worker is composed by the Swarm Worker's host.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
27. **[Rule]** All of a queue's activities must be registered on the worker that polls it.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
28. **[Design]** Titles share the `model-chat` queue.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
29. **[Behaviour]** A title is scheduled after its reply, so the title waits behind replies and never ahead of them.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
30. **[Status]** In the in-order list of task-queue changes, the Visibility item is done as of 2026-09-27 and proven live.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
31. **[Behaviour]** `continuum ops queues` reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
32. **[Behaviour]** `continuum ops queues` exits 1 when work waits with nobody polling.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
33. **[Behaviour]** MCP `ops_status`'s `queues` scope reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
34. **[Behaviour]** `continuum ops sweep`, called `ops_sweep` over MCP, runs the reconcile sweeps now.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
35. **[Status]** The `continuum ops queues` and `continuum ops sweep` commands replaced the hand-run polls.
   > They replaced the hand-run polls.
36. **[Design]** The SDK's metrics, such as `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
37. **[Status]** In the in-order list of task-queue changes, the GPU lease item is done as of 2026-09-27 and proven live.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
38. **[Behaviour]** The GPU lease is provided by `continuum lease take|release|list`, with `lease_*` tools over MCP.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
39. **[Behaviour]** A load, unload or restart refuses while another owner holds `gpu`.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
40. **[Behaviour]** The session preflight reports `gpu` busy.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

0. **[Decision]** Tristan suggests spinning up multiple workers with arguments for role and so on.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc.
1. **[Design]** Spinning up multiple workers with arguments for role and so on makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.
   > This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** The model, ingest and sessions roles were built on 2026-09-27 and are proven live.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Design]** The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Status]** After the restart, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
5. **[Design]** The built roles are coarser than the five below because model-chat's activities need the model role's registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Design]** Extraction shares the ingest role, together with extraction's records and embedding, until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
7. **[Design]** The AppHost starts the Swarm Worker several times, each start given a role naming the queues that start serves.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Design]** Continuum__Worker__Roles gives each started Swarm Worker a role that names the queues that Swarm Worker serves.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
9. **[Design]** The AppHost starts the Swarm Worker as its own resource per role: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
10. **[Behaviour]** The dashboard, the health tree and the traces show each workload apart, along with that workload's restarts and load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
11. **[Status]** Today the dashboard, the health tree and the traces show all the workloads reading as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
12. **[Design]** The one binary, many roles arrangement costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
13. **[Design]** A role moves to another machine by starting that role there.
   > It costs no new project, and a role moves to another machine by starting it there.
14. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
15. **[Design]** Queues already give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
16. **[Design]** Processes give each workload its own failure, memory and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
17. **[Design]** The split of queues into workers follows the resources.
   > The split that follows the resources:
18. **[Design]** Under the resource-following split there is one model worker per model host: the 5090 today and the laptop's GPU later.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
19. **[Rule]** The model workers run only the model-calling queues.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
20. **[Rule]** Each model worker is capped at that model worker's model's slots.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
21. **[Design]** Adding a GPU means adding a worker.
   > Adding a GPU is adding a worker.
22. **[Design]** The store worker handles records, projections' writes, purges and sweeps.
   > **The store worker:** records, projections' writes, purges, sweeps.
23. **[Design]** The store worker is CPU and I/O bound.
   > CPU and I/O bound, uncapped.
24. **[Design]** The store worker is uncapped.
   > CPU and I/O bound, uncapped.
25. **[Behaviour]** The Events Worker handles signals and deliveries.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
26. **[Design]** The Events Worker contains no model code.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
27. **[Design]** Sessions covers Claude Code turns.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
28. **[Design]** Claude Code turns run for minutes and spawn processes.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
29. **[Rule]** Each model worker polls only the queues that model worker's model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
30. **[Rule]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## _ref/ax/README.md > README.md > Why?

0. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
1. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
2. **[Behaviour]** Agents accumulate state.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
3. **[Design]** Agents need strict isolation.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Behaviour]** Agents call out to model APIs and tool servers.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
5. **[Behaviour]** Agents can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
6. **[Behaviour]** AX gives you three small primitives that handle the characteristics of agents declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
7. **[Behaviour]** In AX, `Task` is the primitive that lets you run untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
8. **[Behaviour]** In AX, `Workspace` is the primitive that pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
9. **[Behaviour]** In AX, `Model` is the primitive that configures which LLM the platform itself uses, with credentials from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
10. **[Behaviour]** In AX, `Gateway` is the primitive you use to decide which hosts an agent can reach.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
11. **[Rule]** In AX, `Gateway` injects credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
12. **[Behaviour]** In AX, `ax suspend` and `ax resume` are what you use to pause an idle agent and resume it later with its `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
13. **[Behaviour]** In AX, `ax ssh` is what you use to shell into a running agent to see what it is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
14. **[Design]** Everything in AX is expressed as `ax.io/v1alpha1` manifests.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
15. **[Design]** Everything in AX is created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## _ref/ax/README.md > README.md > License

0. **[Design]** _ref/ax is released under the Apache License 2.0.
   > Apache License 2.0.
1. **[Rule]** For details of the _ref/ax Apache License 2.0, a reader must consult the LICENSE file.
   > See [LICENSE](LICENSE) for details.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-2-fable-212514-run",
  "startedAt": "2026-12-29T21:25:15.0413132Z",
  "sourcePath": "lab/extract-facts/2-fable",
  "extractor": {
    "modelKey": "continuum/qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/2-fable",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c3b1-6ea1-7be0-b383-c8e1c68eb8a1",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea1-7fa2-a254-b3e891469f0b",
          "kind": "Status",
          "statement": "TASK_QUEUES.md was written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea1-70e7-9330-9c44732765eb",
          "kind": "Behaviour",
          "statement": "The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b1-6ea1-7600-bf88-3f27ac5a820d",
          "kind": "Behaviour",
          "statement": "The user says task queues getting blocked by slow activities is a common recurrence.",
          "evidence": "This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b1-6ea1-729d-81f0-1d83be1f31ec",
          "kind": "Behaviour",
          "statement": "The user wishes the assistant were proactive about task queues getting blocked by slow activities like the user is.",
          "evidence": "This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b1-6ea1-7779-97a6-58f3297ad70e",
          "kind": "Rule",
          "statement": "Not everything needs to be a single worker.",
          "evidence": "This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b1-6ea1-7c20-b1f4-b8727ec33e13",
          "kind": "Definition",
          "statement": "The status of the task-queue document is an analysis from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b1-6ea1-72d1-b0c0-a7bb8ea26084",
          "kind": "Decision",
          "statement": "In the task-queue document, extraction and projection are fixed (below).",
          "evidence": "Extraction and projection are fixed (below); the rest are\nproposals."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b1-6ea1-7366-b760-f52fe4020fa6",
          "kind": "Decision",
          "statement": "In the task-queue document, the rest are proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are\nproposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b1-6ea1-7398-855a-50b1971a5f1f",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea1-7568-a12d-f8d1ddd93f5a",
          "kind": "Design",
          "statement": "In Continuum\u0027s task queues, the first of the three ways a queue blocks is that the runtime is oversubscribed.",
          "evidence": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea1-79a4-9d54-7933aa17c7a4",
          "kind": "Design",
          "statement": "In Continuum\u0027s task queues, a worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b1-6ea1-7aef-94af-343eaa5c2949",
          "kind": "Design",
          "statement": "In Continuum\u0027s task queues, a model has only a few slots.",
          "evidence": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b1-6ea1-7f31-909d-1449d3d6fb0f",
          "kind": "Behaviour",
          "statement": "In Continuum\u0027s task queues, when the runtime is oversubscribed the excess activities queue inside LM Studio, where each activity\u0027s StartToClose is already running.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b1-6ea1-75cc-bdf1-d46d7eaaefb2",
          "kind": "Behaviour",
          "statement": "Because activities queued inside LM Studio each have StartToClose already running, a burst times out and retries into the same queue.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b1-6ea1-7a52-845f-8f661b9455a2",
          "kind": "Decision",
          "statement": "In Continuum\u0027s task queues, waiting belongs at Temporal rather than inside LM Studio when the runtime is oversubscribed.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b1-6ea1-725f-aadc-ac7ad95a9357",
          "kind": "Design",
          "statement": "No StartToClose runs at Temporal.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b1-6ea1-7b14-b850-c75b4da5f1db",
          "kind": "Design",
          "statement": "In Continuum\u0027s task queues, a FIFO backlog is the second of the three ways a queue blocks.",
          "evidence": "2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b1-6ea1-71cc-841e-c2bd8b6fe4de",
          "kind": "Behaviour",
          "statement": "In Continuum\u0027s task queues, a task queue serves in order.",
          "evidence": "2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b1-6ea1-73e7-8db6-6e3bbb852385",
          "kind": "Behaviour",
          "statement": "Because a task queue serves in order, a fast task scheduled after a burst of slow ones waits for all of the slow ones.",
          "evidence": "2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b1-6ea1-74ef-9d19-e0ed96a16ef6",
          "kind": "Status",
          "statement": "Today, 760 fact records were found queued behind 760 extractions in Continuum\u0027s task queues.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b1-6ea1-707d-95bc-1942b342df67",
          "kind": "Status",
          "statement": "Today, during the FIFO backlog found in Continuum\u0027s task queues, no fact landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b1-6ea1-7b06-97fb-fb7bf8014469",
          "kind": "Design",
          "statement": "In Continuum\u0027s task queues, slot starvation is the third of the three ways a queue blocks.",
          "evidence": "3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b1-6ea1-75c7-b4d3-49880c57603b",
          "kind": "Behaviour",
          "statement": "In Continuum\u0027s task queues, a slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b1-6ea1-73ff-a3f5-eca228d9d398",
          "kind": "Behaviour",
          "statement": "When enough slow activities hold slots, the fast activities on the same queue can\u0027t get a slot.",
          "evidence": "Enough of them, and the fast\n   activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b1-6ea1-7a25-9586-2d66cb3e24d4",
          "kind": "Behaviour",
          "statement": "In Continuum\u0027s task queues, queue blocking is found first in schedule-to-start latency per queue and the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b1-6ea1-799f-9c61-63263178f728",
          "kind": "Status",
          "statement": "Nothing in Continuum reports schedule-to-start latency per queue or the queue\u0027s backlog yet.",
          "evidence": "Nothing in Continuum reports\n   either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b1-6ea1-7198-8d23-ca209396fbc1",
          "kind": "Behaviour",
          "statement": "The dogfood run was watched through Temporal\u0027s HTTP API by hand.",
          "evidence": "Nothing in Continuum reports\n   either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b1-6ea1-74fa-943a-82fe79ad2345",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea1-7df2-8fa0-61edb11873e7",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s worker is Swarm.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea1-7894-8791-b5e119504620",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s slow work is \u0060ExtractFacts\u0060, a Lightning call taking 5-20 s, up to 5 min.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b1-6ea1-7651-a08f-d836a335f495",
          "kind": "Status",
          "statement": "Today the \u0060context\u0060 (extraction) queue has no fast work.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b1-6ea1-7406-a919-6296f72e88f4",
          "kind": "Status",
          "statement": "Today the \u0060context\u0060 (extraction) queue\u0027s concurrency is fixed at 2.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b1-6ea1-7ae3-9337-58cb63165352",
          "kind": "Status",
          "statement": "Before being fixed, the \u0060context\u0060 (extraction) queue\u0027s concurrency was 100 against 1 slot.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b1-6ea1-7bda-9e9a-fa428c40ade8",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s risk is fixed.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b1-6ea1-70f5-b023-57c7e8fa273d",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue\u0027s worker is Swarm.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b1-6ea1-7cd2-a3d7-d84a442748c1",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue has no slow work.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b1-6ea1-7321-bdfb-0dc4d1833adf",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue\u0027s fast work is \u0060RecordFacts\u0060.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b1-6ea1-7aee-9cba-f6cfc8eb9d66",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b1-6ea1-736a-b5ed-c46b27276168",
          "kind": "Status",
          "statement": "The \u0060context-record\u0060 queue\u0027s risk is fixed today: records had queued behind extractions.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b1-6ea1-7302-bf4c-3002f05cb486",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s worker is Swarm.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b1-6ea1-746e-9cf5-e57d244116f3",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s slow work is \u0060Embed\u0060 for entries and facts, the embedder, which is compute-bound.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b1-6ea1-75cb-b828-d1d623e6c81a",
          "kind": "Design",
          "statement": "The orphan sweep, which is slow work on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue, takes up to 10 min.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b1-6ea1-7ab2-8c9d-72ba4d3ed7c8",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s fast work is Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b1-6ea1-7317-ba99-dfd0b212a371",
          "kind": "Status",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue runs embedding at concurrency 2, fixed today, and the rest at 100.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b1-6ea1-7fdf-9ed4-49dfb815d85e",
          "kind": "Status",
          "statement": "Found live on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b1-6ea1-7f1d-817c-7d7acc5f5264",
          "kind": "Status",
          "statement": "Of the 761 entry projections started while the embedder was unloaded, 761 have failed.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 18,
          "factId": "01a2c3b1-6ea1-73e8-9255-d63459e165d0",
          "kind": "Behaviour",
          "statement": "When the embedder loads, the retries and the sweeps on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 19,
          "factId": "01a2c3b1-6ea1-77dd-90e5-dbcb738ff3eb",
          "kind": "Behaviour",
          "statement": "The sweeps on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue wait behind the bulk.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 20,
          "factId": "01a2c3b1-6ea1-70fa-976b-207bcd956808",
          "kind": "Design",
          "statement": "The context sweep takes 100 per 15 minutes.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 21,
          "factId": "01a2c3b1-6ea1-7817-adfd-bbc4cad50c10",
          "kind": "Design",
          "statement": "Repairing the \u0060projection\u0060 / \u0060projection-embed\u0060 backlog is slow: at 100 per 15 minutes the context sweep needs about 2 hours for that backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 22,
          "factId": "01a2c3b1-6ea1-73e1-a962-4396b1bee769",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s worker is Swarm.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 23,
          "factId": "01a2c3b1-6ea1-7f2f-bf7e-c4188f8d2d6a",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s slow work is \u0060ExecuteInference\u0060, a streamed call to the chat model that can take up to 5 min.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 24,
          "factId": "01a2c3b1-6ea1-73ed-ab7f-b03a188f3768",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue has no fast work, because the rest of its activities are local.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 25,
          "factId": "01a2c3b1-6ea1-7d6f-9a21-e2e977e42ce0",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 26,
          "factId": "01a2c3b1-6ea1-75ce-86e1-5e60faa5e13f",
          "kind": "Design",
          "statement": "\u0060chat-perf\u0060 has 4 slots, the limit behind risk 1 on the \u0060inference\u0060 queue.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 27,
          "factId": "01a2c3b1-6ea1-7472-9037-bf17ba36fba6",
          "kind": "Behaviour",
          "statement": "On the \u0060inference\u0060 queue, a burst beyond 4 queues in LM Studio.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 28,
          "factId": "01a2c3b1-6ea1-72f8-b571-1823e733e1e7",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s worker is Swarm.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 29,
          "factId": "01a2c3b1-6ea1-7954-90ef-1861585a0a66",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s slow work is \u0060GenerateResponse\u0060 and the title, both model calls.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 30,
          "factId": "01a2c3b1-6ea1-7258-b98a-04301c1a0be1",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s fast work is purge activities.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 31,
          "factId": "01a2c3b1-6ea1-751b-aad3-8ed5dece485d",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 32,
          "factId": "01a2c3b1-6ea1-7cea-8eb4-aa075d523b20",
          "kind": "Behaviour",
          "statement": "The \u0060chat\u0060 queue\u0027s risks 1 and 2 are the same 4 slots, and a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 33,
          "factId": "01a2c3b1-6ea1-7bd6-8493-64c4aa309212",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s worker is Swarm.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 34,
          "factId": "01a2c3b1-6ea1-7f4a-89f6-8c1b6b3ebb3b",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s slow work is \u0060CallLlm\u0060, and tools that ingest documents.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 35,
          "factId": "01a2c3b1-6ea1-7001-8240-cedd79163016",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s fast work is other tools.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 36,
          "factId": "01a2c3b1-6ea1-7868-9556-2c14457fcc94",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 37,
          "factId": "01a2c3b1-6ea1-7cf2-97b9-2f2b9569776c",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s risk 1 applies to the model, and the queue\u0027s tool calls are mixed.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 38,
          "factId": "01a2c3b1-6ea1-765c-8266-190d14db3393",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s worker is Swarm.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 39,
          "factId": "01a2c3b1-6ea1-7e20-8024-22e752d3c455",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s slow work is \u0060RunTurn\u0060, a Claude Code CLI turn that can take up to 20 min.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 40,
          "factId": "01a2c3b1-6ea1-7d37-9ca8-f2878f72119d",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s fast work is \u0060Preflight\u0060.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 41,
          "factId": "01a2c3b1-6ea1-7a90-a556-0278cf7612dc",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 42,
          "factId": "01a2c3b1-6ea1-73d8-91e3-2ae67776ebbe",
          "kind": "Status",
          "statement": "Today the \u0060sessions\u0060 queue\u0027s risk is low.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 43,
          "factId": "01a2c3b1-6ea1-7115-9a49-e020af9ce28a",
          "kind": "Behaviour",
          "statement": "On the \u0060sessions\u0060 queue, the preflight can load models while a benchmark holds the card, which is the GPU lease.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 44,
          "factId": "01a2c3b1-6ea1-7e7e-9a24-10502cdf5e20",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue\u0027s worker is Swarm (model).",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 45,
          "factId": "01a2c3b1-6ea1-753f-8127-eb0adbd883f8",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue\u0027s slow work is \u0060RecallCommand\u0060, the bot\u0027s \u0060/recall\u0060, which makes one embedding call and then goes to the stores.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 46,
          "factId": "01a2c3b1-6ea1-752e-8127-b7710bb8f25a",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue has no fast work.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 47,
          "factId": "01a2c3b1-6ea1-7dcb-afbd-0125c41e8af8",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue\u0027s concurrency is 4, sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 48,
          "factId": "01a2c3b1-6ea1-790a-815e-3c5cecabf050",
          "kind": "Status",
          "statement": "The \u0060recall\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 49,
          "factId": "01a2c3b1-6ea1-798d-9ceb-03b762e94bed",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s worker is Swarm (model).",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 50,
          "factId": "01a2c3b1-6ea1-7d33-89e4-b378fd36cc07",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s slow work is an experiment\u0027s retrieval per trial: one query embedding, then the stores.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 51,
          "factId": "01a2c3b1-6ea1-74c1-b54e-36c7190aebce",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s other slow work is the trace retention sweep, one \u0060DELETE\u0060 batch per activity.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 52,
          "factId": "01a2c3b1-6ea1-712b-8d99-c86c7622519b",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s fast work is the experiment workflow itself.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 53,
          "factId": "01a2c3b1-6ea1-757c-9341-b65e7aff887c",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s concurrency is 2, sized to the embedder.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 54,
          "factId": "01a2c3b1-6ea1-7879-9b4c-38e46a3f4e96",
          "kind": "Design",
          "statement": "On the \u0060evaluation\u0060 queue, each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 55,
          "factId": "01a2c3b1-6ea1-7782-8ed5-1977560e279d",
          "kind": "Status",
          "statement": "The \u0060evaluation\u0060 queue was built on 2026-09-28.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 56,
          "factId": "01a2c3b1-6ea1-74a3-a79c-868f74d583f9",
          "kind": "Design",
          "statement": "The embedder\u0027s cap is shared, not set once.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 57,
          "factId": "01a2c3b1-6ea1-70be-bff5-fc27e2f6abd8",
          "kind": "Design",
          "statement": "\u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach the embedder\u0027s shared cap together.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 58,
          "factId": "01a2c3b1-6ea1-7c9e-86e7-bfc056c441d0",
          "kind": "Design",
          "statement": "Every chat turn\u0027s recall has no cap of its own.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 59,
          "factId": "01a2c3b1-6ea1-7e57-9bed-629edb81d272",
          "kind": "Design",
          "statement": "The embedder\u0027s shared cap is measured nowhere.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 60,
          "factId": "01a2c3b1-6ea1-706f-a9cb-a03a578da087",
          "kind": "Decision",
          "statement": "The fix for the embedder\u0027s shared cap is one embedding queue or an embedder lease, not a cap per queue.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 61,
          "factId": "01a2c3b1-6ea1-71a7-8f26-71d9a186c6de",
          "kind": "Design",
          "statement": "The trace retention sweep sits on the \u0060evaluation\u0060 queue rather than on \u0060maintenance\u0060.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 62,
          "factId": "01a2c3b1-6ea1-7ea7-a9c0-23d58fbf380c",
          "kind": "Design",
          "statement": "The \u0060maintenance\u0060 queue\u0027s worker is built inside \u0060Continuum.Workflows.Projection\u0060.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 63,
          "factId": "01a2c3b1-6ea1-77f3-9f8f-19cccea03f9b",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s worker is Swarm (ingest).",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 64,
          "factId": "01a2c3b1-6ea1-777c-a3c3-7a0e7d273637",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s slow work is \u0060IngestCommand\u0060, the bot\u0027s \u0060/ingest\u0060, which is a download and a split.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 65,
          "factId": "01a2c3b1-6ea1-7262-800a-6f39995b6148",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s fast work is \u0060RememberCommand\u0060, a few Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 66,
          "factId": "01a2c3b1-6ea1-70b1-8bf3-c9bb12614916",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s concurrency is 4.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 67,
          "factId": "01a2c3b1-6ea1-7d01-b718-74fbfe6372f9",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 68,
          "factId": "01a2c3b1-6ea1-772d-a774-56d1f2b54a1e",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 69,
          "factId": "01a2c3b1-6ea1-7ba4-a2be-ac47beb04f44",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s worker is Events.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 70,
          "factId": "01a2c3b1-6ea1-7d15-9929-558958391591",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s slow work is \u0060AwaitChatReply\u0060, which polls Postgres every 500 ms and can run up to 15 min.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 71,
          "factId": "01a2c3b1-6ea1-77d8-a0f2-911b1b62972b",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s fast work is deliveries, catch-up and \u0060SendSessionReply\u0060.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 72,
          "factId": "01a2c3b1-6ea1-72f3-bb8e-71949ca241d7",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 73,
          "factId": "01a2c3b1-6ea1-7957-bb7d-a6fa86a66381",
          "kind": "Behaviour",
          "statement": "The \u0060messaging\u0060 queue\u0027s risk 3 is that every chat turn on a channel holds a slot for its whole reply.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 74,
          "factId": "01a2c3b1-6ea1-7d94-920f-4c3224d8131d",
          "kind": "Behaviour",
          "statement": "A hundred concurrent chats would take every slot on the \u0060messaging\u0060 queue, and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 75,
          "factId": "01a2c3b1-6ea1-788e-adbc-d7679dae8538",
          "kind": "Design",
          "statement": "Workflow tasks aren\u0027t the problem anywhere on the task queues, because they\u0027re short and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b1-6ea2-75b2-98bf-c7de9d7d9701",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea2-72a3-a6fc-ec51563aa135",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the first item is the Projection change, which the list marks as having been live.",
          "evidence": "1. **Projection** (it was live):"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea2-7047-b0e8-5f02d8f32570",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the change to put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity, is done as of 2026-09-27.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b1-6ea2-7fcb-bc24-0f60f4740621",
          "kind": "Design",
          "statement": "\u0060Embed\u0060 runs on its own queue, named \u0060projection-embed\u0060.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b1-6ea2-7f31-ab76-e2ed58c69a0d",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue is capped by \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 at 2, the embedder\u0027s capacity.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b1-6ea2-758a-a2db-e44c329d79c1",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue is for entries and facts.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b1-6ea2-728e-8603-50ac32cf78b1",
          "kind": "Design",
          "statement": "The change putting \u0060Embed\u0060 on its own \u0060projection-embed\u0060 queue sits behind \u0060Workflow.Patched\u0060.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b1-6ea2-732b-9d02-cd19e302f9d9",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue carries no schedule-to-close, because work on it may wait behind a bulk.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b1-6ea2-7b6a-990e-8882a0962b2f",
          "kind": "Design",
          "statement": "In the in-order list of task-queue changes, the context sweep\u0027s batch is 2,000.",
          "evidence": "- ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b1-6ea2-73d2-bb49-9462c1e173c3",
          "kind": "Behaviour",
          "statement": "The scheduler updates an existing schedule to the current definition instead of leaving it alone, so that a changed sweep reaches it.",
          "evidence": "- ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b1-6ea2-7732-b2e0-73e01a4ff1fa",
          "kind": "Design",
          "statement": "The live schedule for the context sweep carries the batch of 2,000, checked against the live schedule.",
          "evidence": "- ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b1-6ea2-7482-9325-1eb681484e87",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the move of the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue is done as of 2026-09-27.",
          "evidence": "- ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b1-6ea2-73b9-8b0b-aeaa7bfe7838",
          "kind": "Behaviour",
          "statement": "Both the reconcile and orphan schedules start their sweeps on the \u0060maintenance\u0060 queue, read back from the live schedule.",
          "evidence": "- ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b1-6ea2-734f-b666-a65885853068",
          "kind": "Behaviour",
          "statement": "The reconcile and orphan sweeps start their repairs on \u0060projection\u0060 by name.",
          "evidence": "- ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b1-6ea2-7d25-a089-c92ea59ad9dd",
          "kind": "Intent",
          "statement": "Long term, step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches, not one workflow each.",
          "evidence": "- long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b1-6ea2-703f-a8d1-9e23b944f67c",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the Messaging change that replaces \u0060AwaitChatReply\u0060\u0027s poll with a signal was built on 2026-09-27 and has not yet been run live.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b1-6ea2-7d21-8b57-abedab23bb74",
          "kind": "Behaviour",
          "statement": "The chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b1-6ea2-7646-9811-8dfad7f78830",
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers, with a 10-second typing activity between ticks.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b1-6ea2-7d36-afb0-56926698cbd4",
          "kind": "Behaviour",
          "statement": "The conversation workflow records the reply in one short activity.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 18,
          "factId": "01a2c3b1-6ea2-74d6-bf72-8a3655d4bf66",
          "kind": "Design",
          "statement": "The chat-reply-by-signal change sits behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3b1-6ea2-72a3-96e8-b0cc5c7e5f71",
          "kind": "Behaviour",
          "statement": "In the in-order list of task-queue changes, no slot is held while a model writes.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3b1-6ea2-7dd0-ad7b-9f8321add4f8",
          "kind": "Decision",
          "statement": "The chat turn stays in the chat workflow rather than a child, because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3b1-6ea2-7d10-aac5-0a3ff0d95cd0",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the move of chat-model calls onto a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots is done as of 2026-09-27 and was proven live at 12:00.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 22,
          "factId": "01a2c3b1-6ea2-7640-a137-33a1bf321855",
          "kind": "Status",
          "statement": "The \u0060model-chat\u0060 change was proven live with four Gateway inferences, and each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 23,
          "factId": "01a2c3b1-6ea2-7d9f-bbe8-d3803bcd838c",
          "kind": "Behaviour",
          "statement": "\u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 run on the \u0060model-chat\u0060 queue.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 24,
          "factId": "01a2c3b1-6ea2-72c2-ad2e-09d5283649f2",
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is configured by \u0060ModelQueues\u0060 and \u0060Continuum:Workers:ModelChatConcurrency\u0060, at 4.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 25,
          "factId": "01a2c3b1-6ea2-7cf4-965f-c2a1a672f504",
          "kind": "Design",
          "statement": "The chat-model calls change sits behind \u0060Workflow.Patched\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 26,
          "factId": "01a2c3b1-6ea2-7b56-a15f-5dd2c2e1c563",
          "kind": "Design",
          "statement": "One worker serves the \u0060model-chat\u0060 queue, and that worker is composed by the Swarm Worker\u0027s host.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 27,
          "factId": "01a2c3b1-6ea2-7f59-9d24-6dba0356a6a9",
          "kind": "Rule",
          "statement": "All of a queue\u0027s activities must be registered on the worker that polls it.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 28,
          "factId": "01a2c3b1-6ea2-707a-bde3-009ebab255bf",
          "kind": "Design",
          "statement": "Titles share the \u0060model-chat\u0060 queue.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 29,
          "factId": "01a2c3b1-6ea2-7da4-8bcc-ae70e6a8d1ec",
          "kind": "Behaviour",
          "statement": "A title is scheduled after its reply, so the title waits behind replies and never ahead of them.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 30,
          "factId": "01a2c3b1-6ea2-7c3a-8c70-753310ec1835",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the Visibility item is done as of 2026-09-27 and proven live.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 31,
          "factId": "01a2c3b1-6ea2-7a2e-a2e1-3f07c034694d",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 32,
          "factId": "01a2c3b1-6ea2-76ae-9e9d-e348e6851402",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 33,
          "factId": "01a2c3b1-6ea2-76a8-b3fe-d8f0b80a2eed",
          "kind": "Behaviour",
          "statement": "MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 34,
          "factId": "01a2c3b1-6ea2-7e8a-af39-196bb09c780f",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops sweep\u0060, called \u0060ops_sweep\u0060 over MCP, runs the reconcile sweeps now.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 35,
          "factId": "01a2c3b1-6ea2-7ad4-8b41-b84f20de531a",
          "kind": "Status",
          "statement": "The \u0060continuum ops queues\u0060 and \u0060continuum ops sweep\u0060 commands replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 36,
          "factId": "01a2c3b1-6ea2-78e3-83f7-5b1258022876",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics, such as \u0060temporal_activity_schedule_to_start_latency\u0060, go through OpenTelemetry to the same place as the rest.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 37,
          "factId": "01a2c3b1-6ea2-7d61-922d-dacc57671416",
          "kind": "Status",
          "statement": "In the in-order list of task-queue changes, the GPU lease item is done as of 2026-09-27 and proven live.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 38,
          "factId": "01a2c3b1-6ea2-7ac0-b01b-7ae24cbe1197",
          "kind": "Behaviour",
          "statement": "The GPU lease is provided by \u0060continuum lease take|release|list\u0060, with \u0060lease_*\u0060 tools over MCP.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 39,
          "factId": "01a2c3b1-6ea2-7ecb-96ce-77cb02238933",
          "kind": "Behaviour",
          "statement": "A load, unload or restart refuses while another owner holds \u0060gpu\u0060.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 40,
          "factId": "01a2c3b1-6ea2-7e15-b47e-ae3f0506dc75",
          "kind": "Behaviour",
          "statement": "The session preflight reports \u0060gpu\u0060 busy.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b1-6ea2-7c43-8f62-043b2865b43d",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea2-7b9a-8f1e-761e12ad97da",
          "kind": "Decision",
          "statement": "Tristan suggests spinning up multiple workers with arguments for role and so on.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea2-7c89-9930-b1444f69a035",
          "kind": "Design",
          "statement": "Spinning up multiple workers with arguments for role and so on makes for poor visibility from an infrastructure standpoint, because it all looks like one app externally.",
          "evidence": "This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b1-6ea2-70fc-b73b-23fce95ddc67",
          "kind": "Status",
          "statement": "The model, ingest and sessions roles were built on 2026-09-27 and are proven live.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b1-6ea2-7fbe-ac8a-b31bcc07fb3b",
          "kind": "Design",
          "statement": "The model, ingest and sessions roles are served by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b1-6ea2-7602-b93b-b104bcfdaa88",
          "kind": "Status",
          "statement": "After the restart, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b1-6ea2-7294-9cb9-94cb93b8bbeb",
          "kind": "Design",
          "statement": "The built roles are coarser than the five below because model-chat\u0027s activities need the model role\u0027s registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b1-6ea2-7370-985a-7f8b77a5f08e",
          "kind": "Design",
          "statement": "Extraction shares the ingest role, together with extraction\u0027s records and embedding, until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b1-6ea2-7754-9b10-97fc816068fd",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each start given a role naming the queues that start serves.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b1-6ea2-76f0-94bb-58252503c936",
          "kind": "Design",
          "statement": "Continuum__Worker__Roles gives each started Swarm Worker a role that names the queues that Swarm Worker serves.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b1-6ea2-7722-8ba5-4774f7c9203d",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker as its own resource per role: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b1-6ea2-7a1a-9da4-8b2b159b942b",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree and the traces show each workload apart, along with that workload\u0027s restarts and load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b1-6ea2-71db-978f-4702621b04c3",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces show all the workloads reading as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b1-6ea2-74f0-be0f-b6dabc7d74d3",
          "kind": "Design",
          "statement": "The one binary, many roles arrangement costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b1-6ea2-790f-a5e6-201a337011cc",
          "kind": "Design",
          "statement": "A role moves to another machine by starting that role there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b1-6ea2-7eeb-ab06-03c7147b43f3",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b1-6ea2-78c8-961d-4086c8b8a8cc",
          "kind": "Design",
          "statement": "Queues already give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b1-6ea2-713a-a01d-332a1d0fd882",
          "kind": "Design",
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b1-6ea2-7cb6-80b3-6c0eca51ae5c",
          "kind": "Design",
          "statement": "The split of queues into workers follows the resources.",
          "evidence": "The split that follows the resources:"
        },
        {
          "ordinal": 18,
          "factId": "01a2c3b1-6ea2-7351-9270-32552f1ac2d7",
          "kind": "Design",
          "statement": "Under the resource-following split there is one model worker per model host: the 5090 today and the laptop\u0027s GPU later.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3b1-6ea2-71d0-965c-19720a3007c9",
          "kind": "Rule",
          "statement": "The model workers run only the model-calling queues.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3b1-6ea2-76bd-9054-53ebf1c6234b",
          "kind": "Rule",
          "statement": "Each model worker is capped at that model worker\u0027s model\u0027s slots.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3b1-6ea2-745e-946a-89e97681826f",
          "kind": "Design",
          "statement": "Adding a GPU means adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 22,
          "factId": "01a2c3b1-6ea2-7d76-8d12-d4c6d844e62b",
          "kind": "Design",
          "statement": "The store worker handles records, projections\u0027 writes, purges and sweeps.",
          "evidence": "**The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 23,
          "factId": "01a2c3b1-6ea2-79d7-ad77-1ca57e710534",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 24,
          "factId": "01a2c3b1-6ea2-77f3-85c2-561e8e65219a",
          "kind": "Design",
          "statement": "The store worker is uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 25,
          "factId": "01a2c3b1-6ea2-7016-a2ad-cd162d40bfdf",
          "kind": "Behaviour",
          "statement": "The Events Worker handles signals and deliveries.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 26,
          "factId": "01a2c3b1-6ea2-71a4-becd-c723ce46b0a9",
          "kind": "Design",
          "statement": "The Events Worker contains no model code.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 27,
          "factId": "01a2c3b1-6ea2-76e5-b703-090ed3e6db5b",
          "kind": "Design",
          "statement": "Sessions covers Claude Code turns.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 28,
          "factId": "01a2c3b1-6ea2-7d9d-b12c-4820a595a843",
          "kind": "Design",
          "statement": "Claude Code turns run for minutes and spawn processes.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 29,
          "factId": "01a2c3b1-6ea2-74ea-996e-e9b71cef15c1",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues that model worker\u0027s model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 30,
          "factId": "01a2c3b1-6ea2-73e2-9a62-4dea8012af65",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b1-6ea2-71bd-aed2-fb429abdcd99",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Why?",
      "content": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs. They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. AX gives you three small primitives that handle all of that declaratively:\n\n| You want to... | AX gives you |\n|---|---|\n| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |\n| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |\n| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |\n| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |\n| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |\n| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |\n\nEverything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea2-7f33-a40b-3faaaae9f598",
          "kind": "Definition",
          "statement": "Agents are a new kind of workload.",
          "evidence": "Agents are a new kind of workload."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea2-7e10-bb9e-4774b8691096",
          "kind": "Definition",
          "statement": "Agents are neither stateless microservices nor run-to-completion batch jobs.",
          "evidence": "They are neither stateless microservices nor run-to-completion batch jobs."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b1-6ea2-75c9-ac58-1d61519555be",
          "kind": "Behaviour",
          "statement": "Agents accumulate state.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b1-6ea2-7d05-a2ed-dddd93826ebc",
          "kind": "Design",
          "statement": "Agents need strict isolation.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b1-6ea2-7011-8fe0-10bfd3b769bd",
          "kind": "Behaviour",
          "statement": "Agents call out to model APIs and tool servers.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b1-6ea2-77b5-aeda-eb268beeedce",
          "kind": "Behaviour",
          "statement": "Agents can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b1-6ea2-72a2-bac3-d9fab060d4b8",
          "kind": "Behaviour",
          "statement": "AX gives you three small primitives that handle the characteristics of agents declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b1-6ea2-7b65-a7ca-ed1b5f68fb9e",
          "kind": "Behaviour",
          "statement": "In AX, \u0060Task\u0060 is the primitive that lets you run untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b1-6ea2-71c9-b1ee-a3daaa064932",
          "kind": "Behaviour",
          "statement": "In AX, \u0060Workspace\u0060 is the primitive that pre-wires Git repos, MCP servers, and skill packages so every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b1-6ea2-73a2-b5af-2e37f1938291",
          "kind": "Behaviour",
          "statement": "In AX, \u0060Model\u0060 is the primitive that configures which LLM the platform itself uses, with credentials from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b1-6ea2-76fc-b10b-54def1704536",
          "kind": "Behaviour",
          "statement": "In AX, \u0060Gateway\u0060 is the primitive you use to decide which hosts an agent can reach.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b1-6ea2-7ecf-8d90-ac31211a43ef",
          "kind": "Rule",
          "statement": "In AX, \u0060Gateway\u0060 injects credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b1-6ea2-7159-8d8b-04df03619172",
          "kind": "Behaviour",
          "statement": "In AX, \u0060ax suspend\u0060 and \u0060ax resume\u0060 are what you use to pause an idle agent and resume it later with its \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b1-6ea2-7e73-9857-5b59a126ddfc",
          "kind": "Behaviour",
          "statement": "In AX, \u0060ax ssh\u0060 is what you use to shell into a running agent to see what it is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b1-6ea2-744b-8041-592b98b5d970",
          "kind": "Design",
          "statement": "Everything in AX is expressed as \u0060ax.io/v1alpha1\u0060 manifests.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b1-6ea2-7e1f-b881-343ad837b4d6",
          "kind": "Design",
          "statement": "Everything in AX is created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b1-6ea2-7e40-963c-8363a4aa551c",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E License",
      "content": "Apache License 2.0. See [LICENSE](LICENSE) for details.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b1-6ea2-78f4-ae6d-e7b5e234ebb2",
          "kind": "Design",
          "statement": "_ref/ax is released under the Apache License 2.0.",
          "evidence": "Apache License 2.0."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b1-6ea2-7dfe-8b8f-29a9954205b7",
          "kind": "Rule",
          "statement": "For details of the _ref/ax Apache License 2.0, a reader must consult the LICENSE file.",
          "evidence": "See [LICENSE](LICENSE) for details."
        }
      ],
      "rejected": []
    }
  ]
}
```
