# lab/extract-facts/2-fable

- **Run** `extract-facts-2-fable-203411-run` at 2026-12-29 20:34:11Z
- **Extractor** `continuum/swift-qwen4-35b-a3b-effort`
- **Config** extract-facts/2-fable /  (config 0, `none`)

151 facts from 7 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

0. **[Status]** TASK_QUEUES.md was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
1. **[Behaviour]** The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
2. **[Behaviour]** The user says that task queues getting blocked by slow activities is a common recurrence.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Behaviour]** The user wishes for proactive behavior about the common recurrence, matching the user's own.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
4. **[Behaviour]** The user said that not everything needs to be a single worker.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
5. **[Status]** The Task queues section is an analysis from the code and one live run.
   > **Status:** an analysis from the code and one live run.
6. **[Status]** In Task queues, extraction and projection are fixed (below).
   > Extraction and projection are fixed (below); the rest are proposals.
7. **[Status]** In Task queues, the rest are proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

0. **[Behaviour]** In the task queues doc, the first of the three ways a queue blocks is that the runtime is oversubscribed.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
1. **[Design]** A worker runs up to 100 activities at once, which is the SDK's default.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Design]** A model has a few slots.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Design]** The excess activities queue inside LM Studio.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
4. **[Design]** Each activity's StartToClose is already running while the excess queues inside LM Studio.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Behaviour]** A burst times out and retries into the same queue.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
6. **[Rule]** In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Design]** No StartToClose runs at Temporal.
   > Waiting belongs at Temporal, where no StartToClose runs.
8. **[Behaviour]** In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog.
   > **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
9. **[Design]** A task queue serves in order.
   > **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
10. **[Behaviour]** A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.
   > **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
11. **[Status]** Today 760 fact records were found queued behind 760 extractions.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
12. **[Status]** Today no fact landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
13. **[Behaviour]** In the task queues doc, the third of the three ways a queue blocks is slot starvation.
   > **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
14. **[Behaviour]** A slow activity holds one of the worker's slots for its whole run.
   > **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
15. **[Behaviour]** When enough slow activities hold slots, the fast activities on the same queue can't get one of the worker's slots.
   > Enough of them, and the fast activities on the same queue can't get one.
16. **[Design]** In the task queues doc, a queue's blocking is found first by schedule-to-start latency per queue and the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
17. **[Status]** Continuum does not yet report schedule-to-start latency per queue or the queue's backlog.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
18. **[Design]** The dogfood run was watched through Temporal's HTTP API by hand.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

0. **[Design]** In the task queues, the `context` (extraction) queue runs on the Swarm worker.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
1. **[Design]** The `context` (extraction) queue's slow activity is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
2. **[Status]** Today the `context` (extraction) queue has no fast activities.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Status]** The `context` (extraction) queue runs at a concurrency of 2, fixed today.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
4. **[Status]** Before it was fixed, the `context` (extraction) queue had a concurrency of 100 against 1 slot.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
5. **[Design]** The `context` (extraction) queue's risk is rated fixed.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
6. **[Design]** In the task queues, the `context-record` queue runs on the Swarm worker.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
7. **[Design]** The `context-record` queue has no slow activities.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
8. **[Design]** The `context-record` queue's fast activity is `RecordFacts`.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
9. **[Design]** The `context-record` queue runs at a concurrency of 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
10. **[Status]** The `context-record` queue's risk is fixed today, because records had queued behind extractions.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
11. **[Design]** In the task queues, the `projection` / `projection-embed` queue runs on the Swarm worker.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
12. **[Design]** The `projection` / `projection-embed` queue's slow activities are `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
13. **[Design]** The `projection` / `projection-embed` queue's fast activities are Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
14. **[Status]** The `projection` / `projection-embed` queue runs at a concurrency of 2 for embedding, fixed today, and 100 for the rest.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
15. **[Status]** Today the `projection` / `projection-embed` queue's risk is fixed after a live finding: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
16. **[Status]** Of the 761 entry projections and 77 fact projections started by the ingest while the embedder was unloaded, 761 have failed.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
17. **[Behaviour]** When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
18. **[Design]** The embedder gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
19. **[Behaviour]** On the `projection` / `projection-embed` queue, the sweeps wait behind the bulk.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
20. **[Design]** The context sweep takes 100 per 15 minutes.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
21. **[Behaviour]** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
22. **[Design]** In the task queues, the `inference` queue runs on the Swarm worker.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
23. **[Design]** The `inference` queue's slow activity is `ExecuteInference`, the chat model, streamed and up to 5 min.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
24. **[Design]** The `inference` queue has no fast activities, because the rest of its activities are local activities.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
25. **[Design]** The `inference` queue runs at a concurrency of 100.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
26. **[Design]** The `inference` queue's risk is rated 1, because `chat-perf` has 4 slots.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
27. **[Behaviour]** On the `inference` queue, a burst beyond 4 queues in LM Studio, which has 4 slots.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
28. **[Design]** In the task queues, the `chat` queue runs on the Swarm worker.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
29. **[Design]** The `chat` queue's slow activities are `GenerateResponse` and the title, both model calls.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
30. **[Design]** The `chat` queue's fast activities are purge activities.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
31. **[Design]** The `chat` queue runs at a concurrency of 100.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
32. **[Design]** The `chat` queue's risk is rated 1 and 2, because it uses the same 4 slots.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
33. **[Behaviour]** On the `chat` queue, a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
34. **[Design]** In the task queues, the `agent` queue runs on the Swarm worker.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
35. **[Design]** The `agent` queue's slow activities are `CallLlm` and tools that ingest documents.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
36. **[Design]** The `agent` queue's fast activities are other tools.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
37. **[Design]** The `agent` queue runs at a concurrency of 100.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
38. **[Design]** The `agent` queue's risk is rated 1 for the model, while tool calls are mixed.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
39. **[Design]** In the task queues, the `sessions` queue runs on the Swarm worker.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
40. **[Design]** The `sessions` queue's slow activity is `RunTurn`, a Claude Code CLI turn that takes up to 20 min.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
41. **[Design]** The `sessions` queue's fast activity is `Preflight`.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
42. **[Design]** The `sessions` queue runs at a concurrency of 100.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
43. **[Status]** Today the `sessions` queue's risk is low.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
44. **[Behaviour]** On the `sessions` queue, the preflight can load models while a benchmark holds the card, which is the GPU lease described below.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
45. **[Design]** In the task queues, the `recall` queue runs on the Swarm (model) worker.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
46. **[Design]** The `recall` queue's slow activity is `RecallCommand`, the bot's `/recall`: one embedding call then the stores.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
47. **[Design]** The `recall` queue has no fast activities.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
48. **[Design]** The `recall` queue runs at a concurrency of 4, sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
49. **[Status]** The `recall` queue was built with the capacity set on 2026-09-27.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
50. **[Design]** In the task queues, the `evaluation` queue runs on the Swarm (model) worker.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
51. **[Design]** The `evaluation` queue's slow activities are an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
52. **[Design]** The `evaluation` queue's fast activity is the experiment workflow itself.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
53. **[Design]** The `evaluation` queue runs at a concurrency of 2, sized to the embedder.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
54. **[Design]** Each trial's answer in the `evaluation` queue runs on `model-chat`, one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
55. **[Status]** The `evaluation` queue was built on 2026-09-28.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
56. **[Design]** The embedder's cap is shared, not set once.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
57. **[Design]** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach the embedder's cap together, beside every chat turn's recall, which has no cap of its own.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
58. **[Design]** The embedder's shared cap is measured nowhere.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
59. **[Intent]** The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
60. **[Design]** The retention sweep sits on `evaluation` rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
61. **[Design]** In the task queues, the `ingest` queue runs on the Swarm (ingest) worker.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
62. **[Design]** The `ingest` queue's slow activity is `IngestCommand`, the bot's `/ingest`: a download and a split.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
63. **[Design]** The `ingest` queue's fast activity is `RememberCommand`: a few Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
64. **[Design]** The `ingest` queue runs at a concurrency of 4.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
65. **[Status]** The `ingest` queue was built with the capacity set on 2026-09-27.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
66. **[Design]** The `ingest` queue has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
67. **[Design]** In the task queues, the `messaging` queue runs on the Events worker.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
68. **[Design]** The `messaging` queue's slow activity is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
69. **[Design]** The `messaging` queue's fast activities are deliveries, catch-up and `SendSessionReply`.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
70. **[Design]** The `messaging` queue runs at a concurrency of 100.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
71. **[Design]** The `messaging` queue's risk is rated 3, because every chat turn on a channel holds a slot for its whole reply.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
72. **[Behaviour]** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
73. **[Design]** Workflow tasks aren't the problem anywhere, because workflow tasks are short and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.
74. **[Design]** Each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

0. **[Behaviour]** In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc.
1. **[Behaviour]** From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.
   > This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Design]** The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Behaviour]** After the restart of the Workers, not one worker setup, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
5. **[Design]** Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat's activities need the model role's registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
6. **[Status]** Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
7. **[Behaviour]** Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Definition]** Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
9. **[Design]** Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
10. **[Behaviour]** Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
11. **[Status]** Today the dashboard, the health tree and the traces read all the workloads as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
12. **[Design]** Under One binary, many roles, the arrangement costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
13. **[Behaviour]** Under One binary, many roles, a role moves to another machine by starting that role there.
   > It costs no new project, and a role moves to another machine by starting it there.
14. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
15. **[Behaviour]** Queues already give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
16. **[Behaviour]** Processes give each workload its own failure, memory and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
17. **[Design]** In the split that follows the resources, model workers are one per model host, each running only the model-calling queues.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
18. **[Status]** In the split that follows the resources, the 5090 is a model host today and the laptop's GPU is one later.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
19. **[Rule]** In the split that follows the resources, each model worker is capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
20. **[Behaviour]** In the split that follows the resources, adding a GPU is adding a worker.
   > Adding a GPU is adding a worker.
21. **[Behaviour]** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps.
22. **[Design]** In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.
   > CPU and I/O bound, uncapped.
23. **[Behaviour]** In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
24. **[Behaviour]** In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
25. **[Rule]** Each model worker then polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
26. **[Purpose]** Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

0. **[Behaviour]** In the Run your first task quick start, the first resume waits for the workspace to initialize, cloning the workspace's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
1. **[Design]** In the Run your first task quick start, the first resume can take a while because the first resume waits for the workspace to initialize, cloning the workspace's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** During the first resume in Run your first task, if the CLI gives up first, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** If the CLI gives up first during the first resume in Run your first task, `ax get tasks` tells you where the task is.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Behaviour]** In ax, every Task runs an image pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
5. **[Design]** In ax, the image that every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## _ref/ax/README.md > README.md > Documentation

0. **[Purpose]** In AX's documentation guide list, the Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
1. **[Purpose]** In AX's documentation guide list, the Local Installer guide is read to walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
2. **[Purpose]** In AX's documentation guide list, the AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
3. **[Purpose]** In AX's documentation guide list, the Concepts guide is read to learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
4. **[Purpose]** In AX's documentation guide list, the Manifests guide is read to write your own YAML, with an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
5. **[Purpose]** In AX's documentation guide list, the Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
6. **[Purpose]** In AX's documentation guide list, the Runners guide is read to understand the contract between the control plane and the task container, and to build your own runner image to replace the default.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
7. **[Purpose]** In AX's documentation guide list, the Sessions guide is read to associate multi-turn tasks with one `sessionId` and bring your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
8. **[Purpose]** In AX's documentation guide list, the Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
9. **[Purpose]** In AX's documentation guide list, the Observability guide is read to collect ax-server's logs, metrics, traces, and events, and to configure where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
10. **[Purpose]** In AX's documentation guide list, the Architecture guide is read to understand how the control plane fits together, plus the API reference.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
11. **[Purpose]** In AX's documentation guide list, the Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
12. **[Purpose]** In AX's documentation guide list, the Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

0. **[Behaviour]** `ax` follows the user's active Kubernetes context.
   > `ax` follows your active Kubernetes context.
1. **[Behaviour]** When clusters are switched, `ax` resolves and tunnels to that cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.
2. **[Design]** `ax` resolves and tunnels to the active cluster's control plane in the background.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-2-fable-203411-run",
  "startedAt": "2026-12-29T20:34:11.5465447Z",
  "sourcePath": "lab/extract-facts/2-fable",
  "extractor": {
    "modelKey": "continuum/swift-qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/2-fable",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c382-afdb-7f3a-8d69-1f0aaf70729b",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-7aec-8918-a4c51372281d",
          "kind": "Status",
          "statement": "TASK_QUEUES.md was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-73c4-ac2e-574165df41a2",
          "kind": "Behaviour",
          "statement": "The user asked to analyze any other room for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-7af5-ab1b-93e5594ccc0c",
          "kind": "Behaviour",
          "statement": "The user says that task queues getting blocked by slow activities is a common recurrence.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "01a2c382-afdb-78c4-9854-01ddecc7ea4b",
          "kind": "Behaviour",
          "statement": "The user wishes for proactive behavior about the common recurrence, matching the user\u0027s own.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "01a2c382-afdb-78e3-994c-2b1151ec6db2",
          "kind": "Behaviour",
          "statement": "The user said that not everything needs to be a single worker.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 5,
          "factId": "01a2c382-afdb-7afb-b958-1bc2b0a8a078",
          "kind": "Status",
          "statement": "The Task queues section is an analysis from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 6,
          "factId": "01a2c382-afdb-7557-bb08-d89867e9c4e5",
          "kind": "Status",
          "statement": "In Task queues, extraction and projection are fixed (below).",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 7,
          "factId": "01a2c382-afdb-780e-a718-b7e16f379dd9",
          "kind": "Status",
          "statement": "In Task queues, the rest are proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c382-afdb-7133-98e8-7c5c2e0d5e59",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-730c-a142-d34309acff5a",
          "kind": "Behaviour",
          "statement": "In the task queues doc, the first of the three ways a queue blocks is that the runtime is oversubscribed.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-762f-8e13-c3561ad01426",
          "kind": "Design",
          "statement": "A worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-7dcd-8f82-9f4e47a21d6c",
          "kind": "Design",
          "statement": "A model has a few slots.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "01a2c382-afdb-7caf-9846-6334e99a05ab",
          "kind": "Design",
          "statement": "The excess activities queue inside LM Studio.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "01a2c382-afdb-72d7-9783-c5ddc6970dda",
          "kind": "Design",
          "statement": "Each activity\u0027s StartToClose is already running while the excess queues inside LM Studio.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "01a2c382-afdb-760f-af9e-31b54e1da132",
          "kind": "Behaviour",
          "statement": "A burst times out and retries into the same queue.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 6,
          "factId": "01a2c382-afdb-7984-a179-b7cf27c0ccd5",
          "kind": "Rule",
          "statement": "In the task queues doc, waiting belongs at Temporal, where no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "01a2c382-afdb-7ce9-a88b-d24a291b4b56",
          "kind": "Design",
          "statement": "No StartToClose runs at Temporal.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 8,
          "factId": "01a2c382-afdb-7827-8691-2dabaee445c5",
          "kind": "Behaviour",
          "statement": "In the task queues doc, the second of the three ways a queue blocks is a FIFO backlog.",
          "evidence": "**FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 9,
          "factId": "01a2c382-afdb-7c16-b7cf-b81fe15de290",
          "kind": "Design",
          "statement": "A task queue serves in order.",
          "evidence": "**FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 10,
          "factId": "01a2c382-afdb-77bc-a829-02fd3b8187e7",
          "kind": "Behaviour",
          "statement": "A fast task scheduled after a burst of slow ones waits for all of them, because a task queue serves in order.",
          "evidence": "**FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 11,
          "factId": "01a2c382-afdb-74ee-bbfc-c0de2835e6b4",
          "kind": "Status",
          "statement": "Today 760 fact records were found queued behind 760 extractions.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 12,
          "factId": "01a2c382-afdb-79b0-9897-5a1c2d75323e",
          "kind": "Status",
          "statement": "Today no fact landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 13,
          "factId": "01a2c382-afdb-72c5-b1f0-a2bd414cbfc0",
          "kind": "Behaviour",
          "statement": "In the task queues doc, the third of the three ways a queue blocks is slot starvation.",
          "evidence": "**Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 14,
          "factId": "01a2c382-afdb-793b-82b3-2b926ccbdfa5",
          "kind": "Behaviour",
          "statement": "A slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "**Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 15,
          "factId": "01a2c382-afdb-7a19-88c9-3ec05eca42b0",
          "kind": "Behaviour",
          "statement": "When enough slow activities hold slots, the fast activities on the same queue can\u0027t get one of the worker\u0027s slots.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 16,
          "factId": "01a2c382-afdb-7362-af50-a58cb0f9dd94",
          "kind": "Design",
          "statement": "In the task queues doc, a queue\u0027s blocking is found first by schedule-to-start latency per queue and the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 17,
          "factId": "01a2c382-afdb-7c75-b7dd-e9ddc7cd5631",
          "kind": "Status",
          "statement": "Continuum does not yet report schedule-to-start latency per queue or the queue\u0027s backlog.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 18,
          "factId": "01a2c382-afdb-7d22-aafb-5a09235fb53c",
          "kind": "Design",
          "statement": "The dogfood run was watched through Temporal\u0027s HTTP API by hand.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c382-afdb-7d4c-9ee4-dbd14ce6da22",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-750c-af14-9639678852df",
          "kind": "Design",
          "statement": "In the task queues, the \u0060context\u0060 (extraction) queue runs on the Swarm worker.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-70ea-9260-247242b266f1",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s slow activity is \u0060ExtractFacts\u0060, a Lightning call that takes 5-20 s and up to 5 min.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-7615-affc-6ad26c58733b",
          "kind": "Status",
          "statement": "Today the \u0060context\u0060 (extraction) queue has no fast activities.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c382-afdb-7216-a528-341c1a3858a6",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue runs at a concurrency of 2, fixed today.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c382-afdb-7db0-9cb8-27b52a5cca7d",
          "kind": "Status",
          "statement": "Before it was fixed, the \u0060context\u0060 (extraction) queue had a concurrency of 100 against 1 slot.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c382-afdb-7782-9146-0f6cd385cdff",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s risk is rated fixed.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c382-afdb-7381-9861-dad852613726",
          "kind": "Design",
          "statement": "In the task queues, the \u0060context-record\u0060 queue runs on the Swarm worker.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c382-afdb-7624-a8d3-b6c0f1ae597a",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue has no slow activities.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c382-afdb-7452-a547-93c94bdd9088",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue\u0027s fast activity is \u0060RecordFacts\u0060.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c382-afdb-7bf2-836d-11f75e74b4d9",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue runs at a concurrency of 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c382-afdb-7e1c-b88e-a33f2179ec9f",
          "kind": "Status",
          "statement": "The \u0060context-record\u0060 queue\u0027s risk is fixed today, because records had queued behind extractions.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c382-afdb-76df-91c0-e76cffed7b43",
          "kind": "Design",
          "statement": "In the task queues, the \u0060projection\u0060 / \u0060projection-embed\u0060 queue runs on the Swarm worker.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c382-afdb-7c4d-9e96-e5d5d2d3176a",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s slow activities are \u0060Embed\u0060 for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c382-afdb-775e-b5f4-c758dd51a942",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s fast activities are Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c382-afdb-745f-8836-8e4cefe90088",
          "kind": "Status",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue runs at a concurrency of 2 for embedding, fixed today, and 100 for the rest.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 15,
          "factId": "01a2c382-afdb-72cc-9288-10bc8e62574f",
          "kind": "Status",
          "statement": "Today the \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s risk is fixed after a live finding: the ingest started 761 entry projections and 77 fact projections while the embedder was unloaded.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 16,
          "factId": "01a2c382-afdb-7414-874f-8f2f486d6992",
          "kind": "Status",
          "statement": "Of the 761 entry projections and 77 fact projections started by the ingest while the embedder was unloaded, 761 have failed.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 17,
          "factId": "01a2c382-afdb-77d7-9ef2-8ae28078e7a2",
          "kind": "Behaviour",
          "statement": "When the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 18,
          "factId": "01a2c382-afdb-7d59-bfe9-bc7a0c2dd148",
          "kind": "Design",
          "statement": "The embedder gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 19,
          "factId": "01a2c382-afdb-7c5e-9535-b3a5a7403344",
          "kind": "Behaviour",
          "statement": "On the \u0060projection\u0060 / \u0060projection-embed\u0060 queue, the sweeps wait behind the bulk.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 20,
          "factId": "01a2c382-afdb-7db9-8b45-84745aad3729",
          "kind": "Design",
          "statement": "The context sweep takes 100 per 15 minutes.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 21,
          "factId": "01a2c382-afdb-7930-b0fe-a2b9c5297faa",
          "kind": "Behaviour",
          "statement": "Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 22,
          "factId": "01a2c382-afdb-7c26-97a4-19cc96e1d9c7",
          "kind": "Design",
          "statement": "In the task queues, the \u0060inference\u0060 queue runs on the Swarm worker.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 23,
          "factId": "01a2c382-afdb-7313-b3e1-a91c6d157a9c",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s slow activity is \u0060ExecuteInference\u0060, the chat model, streamed and up to 5 min.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 24,
          "factId": "01a2c382-afdb-7b7d-bdf8-e2e3b5f2dcff",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue has no fast activities, because the rest of its activities are local activities.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 25,
          "factId": "01a2c382-afdb-79c7-994e-7923dc50899e",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue runs at a concurrency of 100.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 26,
          "factId": "01a2c382-afdb-71a3-ac69-20a356731268",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s risk is rated 1, because \u0060chat-perf\u0060 has 4 slots.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 27,
          "factId": "01a2c382-afdb-7837-9bb0-a6675d06ef4b",
          "kind": "Behaviour",
          "statement": "On the \u0060inference\u0060 queue, a burst beyond 4 queues in LM Studio, which has 4 slots.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 28,
          "factId": "01a2c382-afdb-7a5f-9601-e6c43b8252ca",
          "kind": "Design",
          "statement": "In the task queues, the \u0060chat\u0060 queue runs on the Swarm worker.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 29,
          "factId": "01a2c382-afdb-7153-822f-8ee00c341a51",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s slow activities are \u0060GenerateResponse\u0060 and the title, both model calls.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 30,
          "factId": "01a2c382-afdb-7802-87be-8ca58ca5faa8",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s fast activities are purge activities.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 31,
          "factId": "01a2c382-afdb-7a06-9c9d-1a20b82809e4",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue runs at a concurrency of 100.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 32,
          "factId": "01a2c382-afdb-7f98-a684-5226a3e3456d",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s risk is rated 1 and 2, because it uses the same 4 slots.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 33,
          "factId": "01a2c382-afdb-7c71-9e59-3278c426bfa7",
          "kind": "Behaviour",
          "statement": "On the \u0060chat\u0060 queue, a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 34,
          "factId": "01a2c382-afdb-7cdd-9c05-4741108bd500",
          "kind": "Design",
          "statement": "In the task queues, the \u0060agent\u0060 queue runs on the Swarm worker.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 35,
          "factId": "01a2c382-afdb-71a2-8559-a8a2f767c19d",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s slow activities are \u0060CallLlm\u0060 and tools that ingest documents.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 36,
          "factId": "01a2c382-afdb-7ab5-b3a3-15c14717eaa3",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s fast activities are other tools.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 37,
          "factId": "01a2c382-afdb-7bf7-b4b5-7daf3d1e4380",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue runs at a concurrency of 100.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 38,
          "factId": "01a2c382-afdb-73f9-8297-8ec031a7f32f",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s risk is rated 1 for the model, while tool calls are mixed.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 39,
          "factId": "01a2c382-afdb-7065-a60d-1b63b8716799",
          "kind": "Design",
          "statement": "In the task queues, the \u0060sessions\u0060 queue runs on the Swarm worker.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 40,
          "factId": "01a2c382-afdb-7b87-baad-7e028e65bb13",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s slow activity is \u0060RunTurn\u0060, a Claude Code CLI turn that takes up to 20 min.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 41,
          "factId": "01a2c382-afdb-7d56-85cf-cae781461e78",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s fast activity is \u0060Preflight\u0060.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 42,
          "factId": "01a2c382-afdb-7f96-8edc-f7e55027851f",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue runs at a concurrency of 100.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 43,
          "factId": "01a2c382-afdb-7c4a-93d2-270f180ae528",
          "kind": "Status",
          "statement": "Today the \u0060sessions\u0060 queue\u0027s risk is low.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 44,
          "factId": "01a2c382-afdb-73fa-aa69-2ecb4580796c",
          "kind": "Behaviour",
          "statement": "On the \u0060sessions\u0060 queue, the preflight can load models while a benchmark holds the card, which is the GPU lease described below.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 45,
          "factId": "01a2c382-afdb-796a-b411-83daea7cf36e",
          "kind": "Design",
          "statement": "In the task queues, the \u0060recall\u0060 queue runs on the Swarm (model) worker.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 46,
          "factId": "01a2c382-afdb-7245-beee-076fde55b308",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue\u0027s slow activity is \u0060RecallCommand\u0060, the bot\u0027s \u0060/recall\u0060: one embedding call then the stores.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 47,
          "factId": "01a2c382-afdb-7394-8866-12762d95ae55",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue has no fast activities.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 48,
          "factId": "01a2c382-afdb-7c4e-934b-6743d82e4f9e",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue runs at a concurrency of 4, sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 49,
          "factId": "01a2c382-afdb-7ee7-b6bd-2a163a49ce21",
          "kind": "Status",
          "statement": "The \u0060recall\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 50,
          "factId": "01a2c382-afdb-7e47-a0d4-9d8e4149d25c",
          "kind": "Design",
          "statement": "In the task queues, the \u0060evaluation\u0060 queue runs on the Swarm (model) worker.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 51,
          "factId": "01a2c382-afdb-7310-98c1-4600861780af",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s slow activities are an experiment\u0027s retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one \u0060DELETE\u0060 batch per activity).",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 52,
          "factId": "01a2c382-afdb-7fbb-8c4c-6a73c2798fd6",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s fast activity is the experiment workflow itself.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 53,
          "factId": "01a2c382-afdb-713a-a14f-3e91e09d3f5b",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue runs at a concurrency of 2, sized to the embedder.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 54,
          "factId": "01a2c382-afdb-7fd4-ad86-b5bc91cd40f9",
          "kind": "Design",
          "statement": "Each trial\u0027s answer in the \u0060evaluation\u0060 queue runs on \u0060model-chat\u0060, one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 55,
          "factId": "01a2c382-afdb-7573-91ff-6e7e72e38936",
          "kind": "Status",
          "statement": "The \u0060evaluation\u0060 queue was built on 2026-09-28.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 56,
          "factId": "01a2c382-afdb-74ad-9e39-eb11d8615f2f",
          "kind": "Design",
          "statement": "The embedder\u0027s cap is shared, not set once.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 57,
          "factId": "01a2c382-afdb-7352-bbbf-a1acc0e4230e",
          "kind": "Design",
          "statement": "\u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach the embedder\u0027s cap together, beside every chat turn\u0027s recall, which has no cap of its own.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 58,
          "factId": "01a2c382-afdb-7069-98bb-11356e77a151",
          "kind": "Design",
          "statement": "The embedder\u0027s shared cap is measured nowhere.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 59,
          "factId": "01a2c382-afdb-718b-9d42-f61b28bf9f07",
          "kind": "Intent",
          "statement": "The fix for the shared embedder cap is one embedding queue or an embedder lease, not a cap per queue.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 60,
          "factId": "01a2c382-afdb-785b-a816-dea3fe31af1f",
          "kind": "Design",
          "statement": "The retention sweep sits on \u0060evaluation\u0060 rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 61,
          "factId": "01a2c382-afdb-7529-9fb7-a2102628b76c",
          "kind": "Design",
          "statement": "In the task queues, the \u0060ingest\u0060 queue runs on the Swarm (ingest) worker.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 62,
          "factId": "01a2c382-afdb-767b-b73c-b4be771880b7",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s slow activity is \u0060IngestCommand\u0060, the bot\u0027s \u0060/ingest\u0060: a download and a split.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 63,
          "factId": "01a2c382-afdb-7ee9-a905-c2003558aba0",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s fast activity is \u0060RememberCommand\u0060: a few Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 64,
          "factId": "01a2c382-afdb-7af1-9990-fb3d930eb99e",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue runs at a concurrency of 4.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 65,
          "factId": "01a2c382-afdb-7250-8d20-c8dae046a831",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 66,
          "factId": "01a2c382-afdb-7d3d-8baf-4ef54855148d",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 67,
          "factId": "01a2c382-afdb-7738-b90e-776281d60458",
          "kind": "Design",
          "statement": "In the task queues, the \u0060messaging\u0060 queue runs on the Events worker.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 68,
          "factId": "01a2c382-afdb-72fd-aced-a72f90c59361",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s slow activity is \u0060AwaitChatReply\u0060, which polls Postgres every 500 ms and can run up to 15 min.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 69,
          "factId": "01a2c382-afdb-7ba1-95c0-735af57c4fdf",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s fast activities are deliveries, catch-up and \u0060SendSessionReply\u0060.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 70,
          "factId": "01a2c382-afdb-78b7-8c1d-e422c059dd36",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue runs at a concurrency of 100.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 71,
          "factId": "01a2c382-afdb-7de0-9c83-2130125e6472",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s risk is rated 3, because every chat turn on a channel holds a slot for its whole reply.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 72,
          "factId": "01a2c382-afdb-7661-8b6c-b4c1d2f0ac8a",
          "kind": "Behaviour",
          "statement": "A hundred concurrent chats would take every slot on the \u0060messaging\u0060 queue, and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 73,
          "factId": "01a2c382-afdb-70c7-89ca-7094d8f2944d",
          "kind": "Design",
          "statement": "Workflow tasks aren\u0027t the problem anywhere, because workflow tasks are short and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        },
        {
          "ordinal": 74,
          "factId": "01a2c382-afdb-7150-94be-513adbeaf651",
          "kind": "Design",
          "statement": "Each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c382-afdb-7390-bffc-199f653679c4",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-79a6-bc86-77536aed2b79",
          "kind": "Behaviour",
          "statement": "In the Task queues section, Tristan suggested spinning up multiple workers with arguments for role etc.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc."
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-7235-90d3-e7647afe0968",
          "kind": "Behaviour",
          "statement": "From an infrastructure standpoint, spinning up multiple workers with arguments for role gives poor visibility because everything looks like one app externally.",
          "evidence": "This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-7a9c-be60-8e541f08c542",
          "kind": "Status",
          "statement": "The Workers, not one worker plan built three roles on 2026-09-27, proven live: model, ingest and sessions.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "01a2c382-afdb-7286-b97e-1ccb1a594937",
          "kind": "Design",
          "statement": "The model, ingest and sessions roles are implemented by continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "01a2c382-afdb-7a97-8d36-1b040632217a",
          "kind": "Behaviour",
          "statement": "After the restart of the Workers, not one worker setup, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 5,
          "factId": "01a2c382-afdb-71f5-b17a-4ab2910912de",
          "kind": "Design",
          "statement": "Under Workers, not one worker, the built split of roles is coarser than the five workers listed below because model-chat\u0027s activities need the model role\u0027s registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 6,
          "factId": "01a2c382-afdb-7170-b6a4-f235f6fc0eea",
          "kind": "Status",
          "statement": "Under Workers, not one worker, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 7,
          "factId": "01a2c382-afdb-776e-8ff7-e7b11e192ad4",
          "kind": "Behaviour",
          "statement": "Under One binary, many roles, the AppHost starts the Swarm Worker several times, each run with a role naming the queues it serves and each its own resource.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "01a2c382-afdb-78fe-86bb-5cb81d980d4e",
          "kind": "Definition",
          "statement": "Under One binary, many roles, the setting Continuum__Worker__Roles names the queues a Swarm Worker run serves.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 9,
          "factId": "01a2c382-afdb-720a-a20b-27c7f598e7a8",
          "kind": "Design",
          "statement": "Under One binary, many roles, the Swarm Worker runs are each their own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 10,
          "factId": "01a2c382-afdb-7d57-8933-c5863ca8ecfa",
          "kind": "Behaviour",
          "statement": "Under One binary, many roles, the dashboard, the health tree and the traces then show each workload apart, with its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 11,
          "factId": "01a2c382-afdb-7c15-8d3b-0c018d5cdc0c",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces read all the workloads as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 12,
          "factId": "01a2c382-afdb-7e18-8748-9fd0eab26f60",
          "kind": "Design",
          "statement": "Under One binary, many roles, the arrangement costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 13,
          "factId": "01a2c382-afdb-75c7-8215-e2cfbcbc6bc8",
          "kind": "Behaviour",
          "statement": "Under One binary, many roles, a role moves to another machine by starting that role there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 14,
          "factId": "01a2c382-afdb-7533-b08e-9db75380034d",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 15,
          "factId": "01a2c382-afdb-75ce-9e22-e72fea373bb3",
          "kind": "Behaviour",
          "statement": "Queues already give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 16,
          "factId": "01a2c382-afdb-79bf-9e3d-49dbb566506c",
          "kind": "Behaviour",
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 17,
          "factId": "01a2c382-afdb-7568-aefd-83052d5e7845",
          "kind": "Design",
          "statement": "In the split that follows the resources, model workers are one per model host, each running only the model-calling queues.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 18,
          "factId": "01a2c382-afdb-74b4-8c59-46cb65c73bbf",
          "kind": "Status",
          "statement": "In the split that follows the resources, the 5090 is a model host today and the laptop\u0027s GPU is one later.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 19,
          "factId": "01a2c382-afdb-79ab-94f0-5f53b03092df",
          "kind": "Rule",
          "statement": "In the split that follows the resources, each model worker is capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 20,
          "factId": "01a2c382-afdb-7367-a0d1-7ec190c79d9c",
          "kind": "Behaviour",
          "statement": "In the split that follows the resources, adding a GPU is adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 21,
          "factId": "01a2c382-afdb-7188-ac6a-5cf25af30fef",
          "kind": "Behaviour",
          "statement": "In the split that follows the resources, the store worker handles records, projections\u0027 writes, purges and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 22,
          "factId": "01a2c382-afdb-7a7f-ae08-1ca4555f4e44",
          "kind": "Design",
          "statement": "In the split that follows the resources, the store worker is CPU and I/O bound and uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 23,
          "factId": "01a2c382-afdb-7587-b34f-d28a6fe7264a",
          "kind": "Behaviour",
          "statement": "In the split that follows the resources, the Events Worker, which exists, handles signals and deliveries with no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 24,
          "factId": "01a2c382-afdb-7167-ae0a-363a2de67d7f",
          "kind": "Behaviour",
          "statement": "In the split that follows the resources, Sessions cover Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 25,
          "factId": "01a2c382-afdb-7efb-8256-1bffb5fa594a",
          "kind": "Rule",
          "statement": "Each model worker then polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 26,
          "factId": "01a2c382-afdb-768f-896e-7bedbde6912e",
          "kind": "Purpose",
          "statement": "Each model worker polls only the queues its model serves so that the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c382-afdb-7da1-a778-878d1d3ecd56",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-7ed7-bbae-0b1fa8517fa8",
          "kind": "Behaviour",
          "statement": "In the Run your first task quick start, the first resume waits for the workspace to initialize, cloning the workspace\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-7156-bf93-8570190dc29f",
          "kind": "Design",
          "statement": "In the Run your first task quick start, the first resume can take a while because the first resume waits for the workspace to initialize, cloning the workspace\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-7767-9133-0a6038088fd4",
          "kind": "Behaviour",
          "statement": "During the first resume in Run your first task, if the CLI gives up first, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "01a2c382-afdb-7020-ab89-0ba1796463a9",
          "kind": "Behaviour",
          "statement": "If the CLI gives up first during the first resume in Run your first task, \u0060ax get tasks\u0060 tells you where the task is.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 4,
          "factId": "01a2c382-afdb-711e-8946-e9674df23dd7",
          "kind": "Behaviour",
          "statement": "In ax, every Task runs an image pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 5,
          "factId": "01a2c382-afdb-76ed-8c39-8ef9d9b2f62b",
          "kind": "Design",
          "statement": "In ax, the image that every Task runs is named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060, or is inherited from the Task\u0027s Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c382-afdb-7131-9669-a5b086ec0922",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-74ff-9432-565e8182a265",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Quickstart guide is read to run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-7970-a586-1f69d7084e85",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Local Installer guide is read to walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-771d-843c-4665020f072a",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the AX Studio guide is read to set up AX on your computer and start, watch, and shell into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c382-afdb-71cc-aee7-7ad4fc7853e5",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Concepts guide is read to learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c382-afdb-79e9-afb1-ca33733d5590",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Manifests guide is read to write your own YAML, with an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c382-afdb-7d3c-80e6-db82c7404ed7",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Sandbox guide is read to see what the runner does on boot and what your command can rely on: metadata server, guest services, environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c382-afdb-7d71-8e0f-a53b3de6dd14",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Runners guide is read to understand the contract between the control plane and the task container, and to build your own runner image to replace the default.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c382-afdb-7346-a6d1-bb8cf8e03522",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Sessions guide is read to associate multi-turn tasks with one \u0060sessionId\u0060 and bring your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c382-afdb-71f9-82ea-7d83487b642b",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Networking guide is read to reach a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c382-afdb-759d-b959-3ad571fff577",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Observability guide is read to collect ax-server\u0027s logs, metrics, traces, and events, and to configure where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c382-afdb-727e-9985-b069bea56b5a",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Architecture guide is read to understand how the control plane fits together, plus the API reference.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c382-afdb-73ea-9f8a-ee77a8df4aa8",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Development guide is read to build and run AX from source, run the end-to-end tour, and test changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c382-afdb-74f5-9aed-7ce29a67f8e6",
          "kind": "Purpose",
          "statement": "In AX\u0027s documentation guide list, the Roadmap guide is read to see planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c382-afdb-7ea4-be91-2942e5dd5694",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c382-afdb-7491-bf05-d309eb6c93f6",
          "kind": "Behaviour",
          "statement": "\u0060ax\u0060 follows the user\u0027s active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 1,
          "factId": "01a2c382-afdb-7f14-8c53-d962e7a05d7f",
          "kind": "Behaviour",
          "statement": "When clusters are switched, \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        },
        {
          "ordinal": 2,
          "factId": "01a2c382-afdb-7e8f-a8b9-3c8e0f96ace1",
          "kind": "Design",
          "statement": "\u0060ax\u0060 resolves and tunnels to the active cluster\u0027s control plane in the background.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        }
      ],
      "rejected": []
    }
  ]
}
```
