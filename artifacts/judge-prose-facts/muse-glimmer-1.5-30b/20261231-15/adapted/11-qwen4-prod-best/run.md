# lab/extract-facts/1

- **Run** `extract-facts-1-213249-run` at 2026-12-29 21:32:49Z
- **Extractor** `continuum/qwen4-35b-a3b-effort`
- **Config** extract-facts/1 /  (config 0, `none`)

189 facts from 8 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

0. **[Definition]** In Continuum's task queues, the first way a queue blocks is that the runtime is oversubscribed: a worker runs up to 100 activities at once while a model has only a few slots.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
1. **[Behaviour]** In Continuum, a worker runs up to 100 activities at once, which is the SDK's default.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Design]** In Continuum, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.
   > **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
3. **[Behaviour]** In Continuum, the excess activities beyond a model's few slots queue inside LM Studio, where each activity's StartToClose is already running.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
4. **[Behaviour]** In Continuum, when a burst queues inside LM Studio it times out and retries into the same queue, because each activity's StartToClose is already running there.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
5. **[Decision]** In Continuum, waiting belongs at Temporal, because no StartToClose timer runs at Temporal.
   > Waiting belongs at Temporal, where no StartToClose runs.
6. **[Design]** In Continuum, Temporal runs no StartToClose timer.
   > Waiting belongs at Temporal, where no StartToClose runs.
7. **[Definition]** In Continuum, FIFO backlog is a way a task queue blocks: the task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
   > **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
8. **[Status]** Today in Continuum, 760 fact records were found queued behind 760 extractions.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
9. **[Status]** Today in Continuum, no fact record landed for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
10. **[Definition]** In Continuum, slot starvation is a way a queue blocks: a slow activity holds one of the worker's slots for its whole run.
   > **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
11. **[Behaviour]** In Continuum, a slow activity holds one of the worker's slots for the whole duration of its run.
   > **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
12. **[Behaviour]** In Continuum, when enough slow activities run, the fast activities on the same queue can't get one of the worker's slots.
   > Enough of them, and the fast activities on the same queue can't get one.
13. **[Behaviour]** In Continuum, queue blocking is found first in schedule-to-start latency per queue and in the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
14. **[Status]** Today nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
15. **[Design]** The Continuum dogfood run was watched through Temporal's HTTP API by hand.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

0. **[Design]** The worker for the `context` (extraction) queue is Swarm.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
1. **[Design]** The `context` (extraction) queue's slow work is `ExtractFacts`, a Lightning call taking 5-20 s and up to 5 min.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
2. **[Status]** The `context` (extraction) queue carries no fast work now.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Design]** The `context` (extraction) queue runs at concurrency 2, fixed today; it was 100 against 1 slot.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
4. **[Status]** The `context` (extraction) queue's risk is fixed.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
5. **[Design]** The worker for the `context-record` queue is Swarm.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
6. **[Design]** The `context-record` queue carries no slow work.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
7. **[Design]** The `context-record` queue's fast work is `RecordFacts`.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
8. **[Design]** The `context-record` queue runs at concurrency 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
9. **[Status]** The `context-record` queue's risk is fixed today; records had queued behind extractions.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
10. **[Design]** The worker for the `projection` / `projection-embed` queue is Swarm.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
11. **[Design]** The slow work on the `projection` / `projection-embed` queue is `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep, which takes up to 10 min.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
12. **[Design]** The fast work on the `projection` / `projection-embed` queue is Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
13. **[Design]** The `projection` / `projection-embed` queues run at concurrency 2 for embedding, fixed today, and 100 for the rest.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
14. **[Status]** The `projection` / `projection-embed` queues' risk is fixed today, and was found live.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
15. **[Status]** On the `projection` queues, 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, and 761 have failed.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
16. **[Behaviour]** On the `projection` queues, when the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
17. **[Behaviour]** On the `projection` queues, the sweeps wait behind the bulk.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
18. **[Status]** Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
19. **[Design]** The worker for the `inference` queue is Swarm.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
20. **[Design]** The `inference` queue's slow work is `ExecuteInference`, a streamed chat model call taking up to 5 min.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
21. **[Design]** The `inference` queue has no fast work; the rest of its activities are local activities.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
22. **[Design]** The `inference` queue runs at concurrency 100.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
23. **[Status]** The `inference` queue's risk is 1: `chat-perf` has 4 slots, and a burst beyond 4 queues in LM Studio.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
24. **[Design]** The worker for the `chat` queue is Swarm.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
25. **[Design]** The `chat` queue's slow work is `GenerateResponse` and the title, both model calls.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
26. **[Design]** The `chat` queue's fast work is purge activities.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
27. **[Design]** The `chat` queue runs at concurrency 100.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
28. **[Status]** The `chat` queue's risk is 1 and 2: the same 4 slots, and a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
29. **[Design]** The worker for the `agent` queue is Swarm.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
30. **[Design]** The `agent` queue's slow work is `CallLlm` and tools that ingest documents.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
31. **[Design]** The `agent` queue's fast work is the other tools.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
32. **[Design]** The `agent` queue runs at concurrency 100.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
33. **[Status]** The `agent` queue's risk is 1 for the model, and tool calls are mixed.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
34. **[Design]** The worker for the `sessions` queue is Swarm.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
35. **[Design]** The `sessions` queue's slow work is `RunTurn`, a Claude Code CLI turn taking up to 20 min.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
36. **[Design]** The `sessions` queue's fast work is `Preflight`.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
37. **[Design]** The `sessions` queue runs at concurrency 100.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
38. **[Status]** The `sessions` queue's risk is low today; the preflight can load models while a benchmark holds the card (the GPU lease).
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
39. **[Design]** The worker for the `recall` queue is Swarm (model).
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
40. **[Design]** The `recall` queue's slow work is `RecallCommand`: the bot's `/recall`, one embedding call then the stores.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
41. **[Design]** The `recall` queue carries no fast work.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
42. **[Design]** The `recall` queue runs at concurrency 4, sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
43. **[Status]** The `recall` queue was built with the capacity set on 2026-09-27.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
44. **[Design]** The worker for the `evaluation` queue is Swarm (model).
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
45. **[Design]** The `evaluation` queue's slow work is an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep, one `DELETE` batch per activity.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
46. **[Design]** The `evaluation` queue's fast work is the experiment workflow itself.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
47. **[Design]** The `evaluation` queue runs at concurrency 2, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
48. **[Status]** The `evaluation` queue was built on 2026-09-28.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
49. **[Design]** No: the embedder's cap is shared, not set once, and `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
50. **[Design]** No: every chat turn's recall reaches the embedder with no cap of its own.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
51. **[Status]** The embedder's shared cap is measured nowhere.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
52. **[Decision]** The fix for the embedder's shared cap is one embedding queue or an embedder lease, not a cap per queue.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
53. **[Decision]** The trace retention sweep sits on the `evaluation` queue rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
54. **[Design]** The worker for the `ingest` queue is Swarm (ingest).
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
55. **[Design]** The `ingest` queue's slow work is `IngestCommand`: the bot's `/ingest`, a download and a split.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
56. **[Design]** The `ingest` queue's fast work is `RememberCommand`: a few Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
57. **[Design]** The `ingest` queue runs at concurrency 4.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
58. **[Status]** The `ingest` queue was built with the capacity set on 2026-09-27.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
59. **[Status]** No: the `ingest` queue has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
60. **[Design]** The worker for the `messaging` queue is Events.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
61. **[Design]** The `messaging` queue's slow work is `AwaitChatReply`, which polls Postgres every 500 ms and can run up to 15 min.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
62. **[Design]** The `messaging` queue's fast work is deliveries, catch-up, and `SendSessionReply`.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
63. **[Design]** The `messaging` queue runs at concurrency 100.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
64. **[Status]** The `messaging` queue's risk is 3: every chat turn on a channel holds a slot for its whole reply.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
65. **[Behaviour]** A hundred concurrent chats would take every slot on the `messaging` queue, and agents' messages and catch-up would wait behind them.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
66. **[Design]** Workflow tasks aren't the problem anywhere because they are short, and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

0. **[Status]** The Projection change in the Task queues change order was already live.
   > **Projection** (it was live):
1. **[Status]** Putting `Embed` on its own queue, capped at the embedder's capacity, is done as of 2026-09-27.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
2. **[Design]** In Continuum Engine, `Embed` runs on its own queue, `projection-embed`, capped at the embedder's capacity.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** `Continuum:Projection:MaxConcurrentEmbeddings` caps `Embed` at 2 concurrent embeddings, for entries and facts.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Design]** The `projection-embed` change is behind `Workflow.Patched`.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
5. **[Design]** The `projection-embed` queue carries no schedule-to-close, since embedding may wait behind a bulk.
   > ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
6. **[Status]** Raising the context sweep's batch is done, at 2,000.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
7. **[Behaviour]** The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
8. **[Status]** The live context sweep schedule carries a batch of 2,000, checked.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
9. **[Status]** Moving the reconcile and orphan sweeps to a `maintenance` queue is done as of 2026-09-27.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
10. **[Behaviour]** The reconcile and orphan sweep schedules start their sweeps on the `maintenance` queue, read back from the live schedule.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
11. **[Behaviour]** The reconcile and orphan sweeps start their repairs on the `projection` queue by name.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
12. **[Intent]** In the long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
13. **[Status]** The Messaging change, replacing `AwaitChatReply`'s poll with a signal, was built on 2026-09-27 and is not yet run live.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
14. **[Behaviour]** The chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, replacing `AwaitChatReply`'s poll.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
15. **[Design]** The conversation workflow waits on durable timers, with a 10-second typing activity between ticks.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
16. **[Behaviour]** The conversation workflow records the chat reply in one short activity.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
17. **[Design]** The Messaging signal change is behind `Workflow.Patched("chat-reply-by-signal")`.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
18. **[Behaviour]** In the Messaging signal design, no slot is held while a model writes.
   > No slot is held while a model writes.
19. **[Decision]** The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
20. **[Status]** The chat-model calls change, moving chat-model calls onto a `model-chat` queue capped at `chat-perf`'s 4 slots, is done as of 2026-09-27.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
21. **[Status]** The chat-model calls change was proven live at 12:00 by four Gateway inferences, each history recording the patch and `ExecuteInference` on `model-chat`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
22. **[Design]** `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` run on the `model-chat` queue.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
23. **[Design]** `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, set at 4, cap the `model-chat` queue at `chat-perf`'s 4 slots.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
24. **[Design]** The chat-model calls change is behind `Workflow.Patched`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
25. **[Design]** One worker serves the `model-chat` queue, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
26. **[Rule]** In Continuum Engine, all of a queue's activities must be registered on the worker that polls that queue.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
27. **[Behaviour]** On the `model-chat` queue, titles share the queue with chat replies: a title is scheduled after its reply, so it waits behind replies, never ahead.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
28. **[Status]** The Visibility change is done as of 2026-09-27 and proven live.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
29. **[Behaviour]** `continuum ops queues`, and MCP `ops_status`'s `queues` scope, reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
30. **[Behaviour]** `continuum ops queues` exits 1 when work waits with nobody polling.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
31. **[Behaviour]** `continuum ops sweep`, exposed over MCP as `ops_sweep`, now runs the reconcile sweeps.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
32. **[Status]** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
   > They replaced the hand-run polls.
33. **[Design]** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
34. **[Status]** The GPU lease change is done as of 2026-09-27 and proven live.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
35. **[Behaviour]** `continuum lease take|release|list` manages the GPU lease, exposed over MCP as `lease_*`.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
36. **[Rule]** Under the GPU lease, a load, unload or restart refuses while another owner holds `gpu`.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
37. **[Behaviour]** The session preflight reports `gpu` as busy while another owner holds it.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

0. **[Design]** Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because externally it all looks like one app.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
1. **[Status]** Three worker roles were built and proven live on 2026-09-27: model, ingest and sessions, running as continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
2. **[Status]** After the restart, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Design]** The model role runs model-chat's activities because those activities need the model role's registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
4. **[Design]** Extraction shares the ingest role with its records and embedding until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
5. **[Design]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves, set by Continuum__Worker__Roles.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
6. **[Design]** Each Swarm Worker role the AppHost starts is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
7. **[Behaviour]** The dashboard, the health tree and the traces show each workload apart, including its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
8. **[Status]** Today the dashboard, the health tree and the traces read all the workloads as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
9. **[Design]** The one binary, many roles change costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
10. **[Behaviour]** A worker role moves to another machine by starting it on that machine.
   > It costs no new project, and a role moves to another machine by starting it there.
11. **[Behaviour]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
12. **[Status]** Queues already give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
13. **[Design]** Processes give each workload its own failure, memory and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
14. **[Design]** In the split that follows the resources there is one model worker per model host.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
15. **[Status]** The model hosts named for the model workers are the 5090 today and the laptop's GPU later.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
16. **[Rule]** In the split that follows the resources, model workers run only the model-calling queues.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
17. **[Rule]** In the split that follows the resources, each model worker is capped at its model's slots.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
18. **[Design]** Under the split that follows the resources, adding a GPU means adding a worker.
   > Adding a GPU is adding a worker.
19. **[Design]** In the split that follows the resources, the store worker handles records, projections' writes, purges and sweeps.
   > **The store worker:** records, projections' writes, purges, sweeps.
20. **[Design]** In the split that follows the resources, the store worker is CPU and I/O bound.
   > CPU and I/O bound, uncapped.
21. **[Design]** In the split that follows the resources, the store worker is uncapped.
   > CPU and I/O bound, uncapped.
22. **[Design]** In the split that follows the resources, the Events Worker handles signals and deliveries, with no model code.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
23. **[Status]** The Events Worker exists.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
24. **[Design]** In the split that follows the resources, the Sessions worker handles Claude Code turns.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
25. **[Behaviour]** Claude Code turns run for minutes and spawn processes.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
26. **[Rule]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
27. **[Rule]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## _ref/ax/README.md > README.md > Why?

0. **[Definition]** Agents are a new kind of workload.
   > Agents are a new kind of workload.
1. **[Definition]** Agents are neither stateless microservices nor run-to-completion batch jobs.
   > They are neither stateless microservices nor run-to-completion batch jobs.
2. **[Behaviour]** Agents accumulate state.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
3. **[Behaviour]** Agents need strict isolation.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
4. **[Behaviour]** Agents call out to model APIs and tool servers.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
5. **[Behaviour]** Agents can burn money in a loop if nobody is watching.
   > They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching.
6. **[Design]** AX gives three small primitives that handle agents' workload characteristics declaratively.
   > AX gives you three small primitives that handle all of that declaratively:
7. **[Behaviour]** `Task` is the AX primitive that runs untrusted agent code in an isolated sandbox with CPU/memory limits.
   > | Run untrusted agent code in an isolated sandbox with CPU/memory limits | **`Task`** |
8. **[Purpose]** AX's `Workspace` pre-wires Git repos, MCP servers, and skill packages so that every agent starts warm.
   > | Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **`Workspace`** |
9. **[Behaviour]** `Model` is the AX primitive for configuring which LLM the platform itself uses.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
10. **[Design]** `Model` takes the credentials for the LLM the platform itself uses from a Kubernetes secret.
   > | Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **`Model`** |
11. **[Behaviour]** `Gateway` is the AX primitive that decides which hosts an agent can reach.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
12. **[Design]** The `Gateway` injects credentials without the agent ever seeing them.
   > | Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **`Gateway`** |
13. **[Behaviour]** `ax suspend` and `ax resume` are the AX commands that pause an idle agent and resume it later with its `/workspace` intact.
   > | Pause an idle agent and resume it later with its `/workspace` intact | `ax suspend` / `ax resume` |
14. **[Behaviour]** `ax ssh` is the AX command for shelling into a running agent to see what it is doing.
   > | Shell into a running agent to see what it is doing | `ax ssh` |
15. **[Design]** Everything in AX is expressed as `ax.io/v1alpha1` manifests.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.
16. **[Design]** Everything in AX is created with a single command.
   > Everything is expressed as `ax.io/v1alpha1` manifests and created with a single command.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

0. **[Behaviour]** The first resume of a task also waits for the workspace to initialize, which clones the task's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
1. **[Behaviour]** The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task's git repos.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** If the CLI gives up first, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** `ax get tasks` tells you where the task is while the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
4. **[Rule]** Every Task runs an image that is pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
5. **[Design]** The image a Task runs is named by `spec.profile.image`, or by `spec.profile.ateTemplate.name`, or is inherited from the Task's Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

## _ref/ax/README.md > README.md > Documentation

0. **[Purpose]** The Quickstart guide at docs/quickstart.md is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.
   > | [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |
1. **[Purpose]** The Local Installer guide at docs/local_installer.md is for walking through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.
   > | [Local Installer](docs/local_installer.md) | Walk through `ax local`, `ax ctx`, `ax install`, and promoting tasks unchanged from local Kind to a remote GKE cluster. |
2. **[Purpose]** The AX Studio guide, hosted at github.com/agentexecutor/studio, is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.
   > | [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |
3. **[Purpose]** The Concepts guide at docs/concepts.md is for learning what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions.
   > | [Concepts](docs/concepts.md) | Learn what a `Task`, `Workspace`, and `Model` each do, and how a task moves through phases and conditions. |
4. **[Purpose]** The Manifests guide at docs/manifests.md is for writing your own YAML, and provides an annotated example of every kind.
   > | [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |
5. **[Purpose]** The Sandbox guide at docs/sandbox.md is for seeing what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.
   > | [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |
6. **[Purpose]** The Runners guide at docs/runner.md is for understanding the contract between the control plane and the task container.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
7. **[Purpose]** The Runners guide is for building your own runner image to replace the default runner image.
   > | [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |
8. **[Purpose]** The Sessions guide at docs/session.md is for associating multi-turn tasks with one `sessionId` and bringing your own session storage.
   > | [Sessions](docs/session.md) | Associate multi-turn tasks with one `sessionId`, bring your own session storage. |
9. **[Purpose]** The Networking guide at docs/networking.md is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.
   > | [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |
10. **[Purpose]** The Observability guide at docs/observability.md is for collecting ax-server's logs, metrics, traces, and events, and configuring where they go.
   > | [Observability](docs/observability.md) | Collect ax-server's logs, metrics, traces, and events, and configure where they go. |
11. **[Purpose]** The Architecture guide, in DESIGN.md, is for understanding how the control plane fits together.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
12. **[Design]** The API reference is documented in DESIGN.md, linked from the Architecture guide.
   > | [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |
13. **[Purpose]** The Development guide at docs/development.md is for building and running AX from source, running the end-to-end tour, and testing changes.
   > | [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |
14. **[Purpose]** The Roadmap guide at docs/roadmap.md is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.
   > | [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |

---

## _ref/ax/README.md > README.md > CLI usage > Works with `kubectx`

0. **[Behaviour]** `ax` follows the user's active Kubernetes context.
   > `ax` follows your active Kubernetes context.
1. **[Behaviour]** When a cluster is switched, `ax` resolves and tunnels in the background to the control plane of the switched-to cluster.
   > Switch clusters and `ax` resolves and tunnels to that cluster's control plane in the background.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-1-213249-run",
  "startedAt": "2026-12-29T21:32:49.6067121Z",
  "sourcePath": "lab/extract-facts/1",
  "extractor": {
    "modelKey": "continuum/qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c3b8-5e47-76af-bd7d-ba3210ca7ea4",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e47-797e-a6dc-2b7a7b2da326",
          "kind": "Definition",
          "statement": "In Continuum\u0027s task queues, the first way a queue blocks is that the runtime is oversubscribed: a worker runs up to 100 activities at once while a model has only a few slots.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e47-7d5d-a0e0-d15b3d28d807",
          "kind": "Behaviour",
          "statement": "In Continuum, a worker runs up to 100 activities at once, which is the SDK\u0027s default.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e47-7c83-b92c-8189f22f01cb",
          "kind": "Design",
          "statement": "In Continuum, a model has only a few slots, far fewer than the up to 100 activities a worker runs at once.",
          "evidence": "**The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e47-77b9-a167-77d778a2fa29",
          "kind": "Behaviour",
          "statement": "In Continuum, the excess activities beyond a model\u0027s few slots queue inside LM Studio, where each activity\u0027s StartToClose is already running.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e47-7fb1-9172-84f61025997b",
          "kind": "Behaviour",
          "statement": "In Continuum, when a burst queues inside LM Studio it times out and retries into the same queue, because each activity\u0027s StartToClose is already running there.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e47-7979-bdbf-f20081873024",
          "kind": "Decision",
          "statement": "In Continuum, waiting belongs at Temporal, because no StartToClose timer runs at Temporal.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b8-5e47-7bdb-87ba-800a6f18ef0e",
          "kind": "Design",
          "statement": "In Continuum, Temporal runs no StartToClose timer.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b8-5e47-72b7-9320-e7268a9ef3d4",
          "kind": "Definition",
          "statement": "In Continuum, FIFO backlog is a way a task queue blocks: the task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.",
          "evidence": "**FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b8-5e47-7192-912a-ea22408a7813",
          "kind": "Status",
          "statement": "Today in Continuum, 760 fact records were found queued behind 760 extractions.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b8-5e47-74c9-b34f-69731d1230c0",
          "kind": "Status",
          "statement": "Today in Continuum, no fact record landed for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b8-5e47-7f0c-94ae-bd9bff7bd5e5",
          "kind": "Definition",
          "statement": "In Continuum, slot starvation is a way a queue blocks: a slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "**Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b8-5e47-7a90-b184-d907d9b94218",
          "kind": "Behaviour",
          "statement": "In Continuum, a slow activity holds one of the worker\u0027s slots for the whole duration of its run.",
          "evidence": "**Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b8-5e47-75ff-9038-9bf1dee15f52",
          "kind": "Behaviour",
          "statement": "In Continuum, when enough slow activities run, the fast activities on the same queue can\u0027t get one of the worker\u0027s slots.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b8-5e47-771f-8bea-623952ac8dd0",
          "kind": "Behaviour",
          "statement": "In Continuum, queue blocking is found first in schedule-to-start latency per queue and in the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b8-5e47-7f02-89e2-baeaf1eed55e",
          "kind": "Status",
          "statement": "Today nothing in Continuum reports schedule-to-start latency per queue or the queue\u0027s backlog.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b8-5e47-7f06-b760-2e3b6f89c6c4",
          "kind": "Design",
          "statement": "The Continuum dogfood run was watched through Temporal\u0027s HTTP API by hand.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e47-7714-a58a-89ad8911225f",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e47-7f22-96b9-6827ce08dd6e",
          "kind": "Design",
          "statement": "The worker for the \u0060context\u0060 (extraction) queue is Swarm.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e47-7556-9b5a-3032051c2f39",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s slow work is \u0060ExtractFacts\u0060, a Lightning call taking 5-20 s and up to 5 min.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e47-7e73-b517-91715286bdd6",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue carries no fast work now.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e47-7780-87a0-734dc470db59",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue runs at concurrency 2, fixed today; it was 100 against 1 slot.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e47-79c9-8e1e-6655efcb6ef4",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s risk is fixed.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e47-729d-95af-9c0776391207",
          "kind": "Design",
          "statement": "The worker for the \u0060context-record\u0060 queue is Swarm.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b8-5e47-7319-9ad1-ac9b6e44e8f5",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue carries no slow work.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b8-5e47-7963-bdf7-acf15cde7b01",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue\u0027s fast work is \u0060RecordFacts\u0060.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b8-5e47-7302-b920-3c24a1a216fe",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue runs at concurrency 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b8-5e47-7b4b-be63-ef8e9c4c9945",
          "kind": "Status",
          "statement": "The \u0060context-record\u0060 queue\u0027s risk is fixed today; records had queued behind extractions.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b8-5e47-72a0-9370-1449c90bf741",
          "kind": "Design",
          "statement": "The worker for the \u0060projection\u0060 / \u0060projection-embed\u0060 queue is Swarm.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b8-5e47-727c-b76a-c55fd3b2d22b",
          "kind": "Design",
          "statement": "The slow work on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue is \u0060Embed\u0060 for entries and facts (the embedder, compute-bound) and the orphan sweep, which takes up to 10 min.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b8-5e47-782b-85bf-a3ab7a163089",
          "kind": "Design",
          "statement": "The fast work on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue is Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b8-5e47-7cf6-8dbe-04e755d2f2b0",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queues run at concurrency 2 for embedding, fixed today, and 100 for the rest.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b8-5e47-7c6e-86da-28678b660463",
          "kind": "Status",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queues\u0027 risk is fixed today, and was found live.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b8-5e47-7a21-868c-91e1aa6bc18f",
          "kind": "Status",
          "statement": "On the \u0060projection\u0060 queues, 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded, and 761 have failed.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b8-5e47-72de-bd36-d6ef6a65fdf7",
          "kind": "Behaviour",
          "statement": "On the \u0060projection\u0060 queues, when the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b8-5e47-787e-aae6-26293c4ae9be",
          "kind": "Behaviour",
          "statement": "On the \u0060projection\u0060 queues, the sweeps wait behind the bulk.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 18,
          "factId": "01a2c3b8-5e47-7662-9622-16c75fa9e46e",
          "kind": "Status",
          "statement": "Repair of the projection backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 19,
          "factId": "01a2c3b8-5e47-77c3-8524-736045c4f2fc",
          "kind": "Design",
          "statement": "The worker for the \u0060inference\u0060 queue is Swarm.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 20,
          "factId": "01a2c3b8-5e47-761e-843a-dc982541a75b",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s slow work is \u0060ExecuteInference\u0060, a streamed chat model call taking up to 5 min.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 21,
          "factId": "01a2c3b8-5e47-7b9b-92eb-6c75fb7b1fd0",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue has no fast work; the rest of its activities are local activities.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 22,
          "factId": "01a2c3b8-5e47-733b-9f90-f5d3fe1a8f7a",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue runs at concurrency 100.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 23,
          "factId": "01a2c3b8-5e47-76f7-86bc-3d5946661abc",
          "kind": "Status",
          "statement": "The \u0060inference\u0060 queue\u0027s risk is 1: \u0060chat-perf\u0060 has 4 slots, and a burst beyond 4 queues in LM Studio.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 24,
          "factId": "01a2c3b8-5e47-72b8-b896-b2b0d67321c2",
          "kind": "Design",
          "statement": "The worker for the \u0060chat\u0060 queue is Swarm.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 25,
          "factId": "01a2c3b8-5e47-7f24-a548-ee7246c7ab33",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s slow work is \u0060GenerateResponse\u0060 and the title, both model calls.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 26,
          "factId": "01a2c3b8-5e47-7b4c-ab17-a4d8108f336f",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s fast work is purge activities.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 27,
          "factId": "01a2c3b8-5e47-7bfe-96ee-f68dce7ba0ba",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue runs at concurrency 100.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 28,
          "factId": "01a2c3b8-5e47-7034-989d-94e76ca08294",
          "kind": "Status",
          "statement": "The \u0060chat\u0060 queue\u0027s risk is 1 and 2: the same 4 slots, and a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 29,
          "factId": "01a2c3b8-5e47-79dc-bff3-8f2b4513e908",
          "kind": "Design",
          "statement": "The worker for the \u0060agent\u0060 queue is Swarm.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 30,
          "factId": "01a2c3b8-5e47-74c4-af49-2a3b650e88fb",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s slow work is \u0060CallLlm\u0060 and tools that ingest documents.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 31,
          "factId": "01a2c3b8-5e47-70df-b2bd-913aa4046c14",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s fast work is the other tools.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 32,
          "factId": "01a2c3b8-5e47-76d1-b1ba-a1614ff3fde3",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue runs at concurrency 100.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 33,
          "factId": "01a2c3b8-5e47-74c3-9368-3c4508c8b2de",
          "kind": "Status",
          "statement": "The \u0060agent\u0060 queue\u0027s risk is 1 for the model, and tool calls are mixed.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 34,
          "factId": "01a2c3b8-5e47-7b23-89e9-186842f19607",
          "kind": "Design",
          "statement": "The worker for the \u0060sessions\u0060 queue is Swarm.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 35,
          "factId": "01a2c3b8-5e47-71df-b86c-f0b7621a7766",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s slow work is \u0060RunTurn\u0060, a Claude Code CLI turn taking up to 20 min.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 36,
          "factId": "01a2c3b8-5e47-743d-9e5b-504ec9bd3631",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s fast work is \u0060Preflight\u0060.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 37,
          "factId": "01a2c3b8-5e47-77d7-b90e-0a27b55a9f6b",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue runs at concurrency 100.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 38,
          "factId": "01a2c3b8-5e47-7d34-8895-8d5cefce50b1",
          "kind": "Status",
          "statement": "The \u0060sessions\u0060 queue\u0027s risk is low today; the preflight can load models while a benchmark holds the card (the GPU lease).",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 39,
          "factId": "01a2c3b8-5e47-7eff-bdf7-6e82c6baf4aa",
          "kind": "Design",
          "statement": "The worker for the \u0060recall\u0060 queue is Swarm (model).",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 40,
          "factId": "01a2c3b8-5e47-7c60-8c6c-de4753f6ae57",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue\u0027s slow work is \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 41,
          "factId": "01a2c3b8-5e47-7621-86ce-d5b62df76262",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue carries no fast work.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 42,
          "factId": "01a2c3b8-5e47-7de8-9a50-424dc1c30dea",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue runs at concurrency 4, sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 43,
          "factId": "01a2c3b8-5e47-7b57-8e12-b854d8861952",
          "kind": "Status",
          "statement": "The \u0060recall\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 44,
          "factId": "01a2c3b8-5e47-77b6-9df9-9ae954bf88af",
          "kind": "Design",
          "statement": "The worker for the \u0060evaluation\u0060 queue is Swarm (model).",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 45,
          "factId": "01a2c3b8-5e47-77a3-9c44-1f71be3789a3",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s slow work is an experiment\u0027s retrieval per trial (one query embedding, then the stores) and the trace retention sweep, one \u0060DELETE\u0060 batch per activity.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 46,
          "factId": "01a2c3b8-5e47-7a47-8b35-d7ed94de8152",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s fast work is the experiment workflow itself.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 47,
          "factId": "01a2c3b8-5e47-75ab-8dbb-4f47d2952c55",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue runs at concurrency 2, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 48,
          "factId": "01a2c3b8-5e47-7898-ac02-0414607c8c03",
          "kind": "Status",
          "statement": "The \u0060evaluation\u0060 queue was built on 2026-09-28.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 49,
          "factId": "01a2c3b8-5e47-7cb7-bb08-3b1e15d98425",
          "kind": "Design",
          "statement": "No: the embedder\u0027s cap is shared, not set once, and \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 50,
          "factId": "01a2c3b8-5e47-73fe-8353-f1f524060d23",
          "kind": "Design",
          "statement": "No: every chat turn\u0027s recall reaches the embedder with no cap of its own.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 51,
          "factId": "01a2c3b8-5e47-7c63-b7dc-15adf90b5a83",
          "kind": "Status",
          "statement": "The embedder\u0027s shared cap is measured nowhere.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 52,
          "factId": "01a2c3b8-5e47-7a01-bd82-14786377d150",
          "kind": "Decision",
          "statement": "The fix for the embedder\u0027s shared cap is one embedding queue or an embedder lease, not a cap per queue.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 53,
          "factId": "01a2c3b8-5e47-7dd5-9941-ad6b0d506d2f",
          "kind": "Decision",
          "statement": "The trace retention sweep sits on the \u0060evaluation\u0060 queue rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 54,
          "factId": "01a2c3b8-5e47-715e-b154-acd9b98ece70",
          "kind": "Design",
          "statement": "The worker for the \u0060ingest\u0060 queue is Swarm (ingest).",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 55,
          "factId": "01a2c3b8-5e47-7001-a0f5-066839fd1d73",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s slow work is \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 56,
          "factId": "01a2c3b8-5e47-7169-8e22-a0eaca67398f",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s fast work is \u0060RememberCommand\u0060: a few Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 57,
          "factId": "01a2c3b8-5e47-7bef-b117-c28ca0153cfc",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue runs at concurrency 4.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 58,
          "factId": "01a2c3b8-5e47-78f4-a987-2c2cba49998e",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 59,
          "factId": "01a2c3b8-5e47-7738-bd0e-3758e1e9a8f8",
          "kind": "Status",
          "statement": "No: the \u0060ingest\u0060 queue has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 60,
          "factId": "01a2c3b8-5e47-76dd-b2c2-7aded16ceb16",
          "kind": "Design",
          "statement": "The worker for the \u0060messaging\u0060 queue is Events.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 61,
          "factId": "01a2c3b8-5e47-7f5a-91e7-5b2a9d0bbacf",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s slow work is \u0060AwaitChatReply\u0060, which polls Postgres every 500 ms and can run up to 15 min.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 62,
          "factId": "01a2c3b8-5e47-7149-a28d-3813da76c683",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s fast work is deliveries, catch-up, and \u0060SendSessionReply\u0060.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 63,
          "factId": "01a2c3b8-5e47-75bd-8d31-5c3025b41558",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue runs at concurrency 100.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 64,
          "factId": "01a2c3b8-5e47-7b4e-9357-4acdf78f315e",
          "kind": "Status",
          "statement": "The \u0060messaging\u0060 queue\u0027s risk is 3: every chat turn on a channel holds a slot for its whole reply.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 65,
          "factId": "01a2c3b8-5e47-72c2-bed3-79f7813895b8",
          "kind": "Behaviour",
          "statement": "A hundred concurrent chats would take every slot on the \u0060messaging\u0060 queue, and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 66,
          "factId": "01a2c3b8-5e47-7128-9a47-cc66c3ae6c6b",
          "kind": "Design",
          "statement": "Workflow tasks aren\u0027t the problem anywhere because they are short, and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e47-7cf3-8992-df5960895db8",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e47-7ed5-a270-5059c2f44bfc",
          "kind": "Status",
          "statement": "The Projection change in the Task queues change order was already live.",
          "evidence": "**Projection** (it was live):"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e47-7f83-8b0b-d7b98e9b5c60",
          "kind": "Status",
          "statement": "Putting \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity, is done as of 2026-09-27.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e47-74de-b760-bd39da9589a4",
          "kind": "Design",
          "statement": "In Continuum Engine, \u0060Embed\u0060 runs on its own queue, \u0060projection-embed\u0060, capped at the embedder\u0027s capacity.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e47-775c-8201-c15784de70c5",
          "kind": "Design",
          "statement": "\u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 caps \u0060Embed\u0060 at 2 concurrent embeddings, for entries and facts.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e47-78a0-bc7b-a84a06d5b40a",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 change is behind \u0060Workflow.Patched\u0060.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e47-75c8-9b7c-3d6038e26da5",
          "kind": "Design",
          "statement": "The \u0060projection-embed\u0060 queue carries no schedule-to-close, since embedding may wait behind a bulk.",
          "evidence": "~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b8-5e47-7df7-8b5f-e77d48fff3f1",
          "kind": "Status",
          "statement": "Raising the context sweep\u0027s batch is done, at 2,000.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b8-5e47-7598-b6ad-16864e0ee75e",
          "kind": "Behaviour",
          "statement": "The scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b8-5e47-7453-916b-c2fdac7e75fc",
          "kind": "Status",
          "statement": "The live context sweep schedule carries a batch of 2,000, checked.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b8-5e47-731b-97cd-748f7b5adf2a",
          "kind": "Status",
          "statement": "Moving the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue is done as of 2026-09-27.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b8-5e47-70ac-8f29-51f604d1a835",
          "kind": "Behaviour",
          "statement": "The reconcile and orphan sweep schedules start their sweeps on the \u0060maintenance\u0060 queue, read back from the live schedule.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b8-5e47-7aa8-89fc-36ad50444dba",
          "kind": "Behaviour",
          "statement": "The reconcile and orphan sweeps start their repairs on the \u0060projection\u0060 queue by name.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b8-5e47-7faa-a325-df2adb4e96bb",
          "kind": "Intent",
          "statement": "In the long term, step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches, not one workflow each.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b8-5e47-7348-bb67-5e9240372859",
          "kind": "Status",
          "statement": "The Messaging change, replacing \u0060AwaitChatReply\u0060\u0027s poll with a signal, was built on 2026-09-27 and is not yet run live.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b8-5e47-799a-aabc-5bb90a3c93b2",
          "kind": "Behaviour",
          "statement": "The chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, replacing \u0060AwaitChatReply\u0060\u0027s poll.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b8-5e47-7b70-afa1-2afb80be7848",
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers, with a 10-second typing activity between ticks.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b8-5e47-79cd-87cb-c191e0e56024",
          "kind": "Behaviour",
          "statement": "The conversation workflow records the chat reply in one short activity.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b8-5e47-77d9-b630-ea16e819d018",
          "kind": "Design",
          "statement": "The Messaging signal change is behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 18,
          "factId": "01a2c3b8-5e47-7f18-a335-76a8b14ebbaf",
          "kind": "Behaviour",
          "statement": "In the Messaging signal design, no slot is held while a model writes.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3b8-5e47-736f-87e8-f8c7b7fa39b4",
          "kind": "Decision",
          "statement": "The chat turn stays in the chat workflow rather than a child workflow, because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3b8-5e47-7866-aaca-1283108231d8",
          "kind": "Status",
          "statement": "The chat-model calls change, moving chat-model calls onto a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots, is done as of 2026-09-27.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3b8-5e47-7638-8390-84b0f4ee95e2",
          "kind": "Status",
          "statement": "The chat-model calls change was proven live at 12:00 by four Gateway inferences, each history recording the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 22,
          "factId": "01a2c3b8-5e47-76c9-8cf0-e3166aa73fdf",
          "kind": "Design",
          "statement": "\u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title, and \u0060CallLlm\u0060 run on the \u0060model-chat\u0060 queue.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 23,
          "factId": "01a2c3b8-5e47-79fa-af1b-1dc371590d55",
          "kind": "Design",
          "statement": "\u0060ModelQueues\u0060 and \u0060Continuum:Workers:ModelChatConcurrency\u0060, set at 4, cap the \u0060model-chat\u0060 queue at \u0060chat-perf\u0060\u0027s 4 slots.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 24,
          "factId": "01a2c3b8-5e47-799e-82be-3b910e455423",
          "kind": "Design",
          "statement": "The chat-model calls change is behind \u0060Workflow.Patched\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 25,
          "factId": "01a2c3b8-5e47-7b38-a86a-5164c39d41ab",
          "kind": "Design",
          "statement": "One worker serves the \u0060model-chat\u0060 queue, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 26,
          "factId": "01a2c3b8-5e47-754f-a305-f17a3ad5e064",
          "kind": "Rule",
          "statement": "In Continuum Engine, all of a queue\u0027s activities must be registered on the worker that polls that queue.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 27,
          "factId": "01a2c3b8-5e47-7310-b919-36f101aec789",
          "kind": "Behaviour",
          "statement": "On the \u0060model-chat\u0060 queue, titles share the queue with chat replies: a title is scheduled after its reply, so it waits behind replies, never ahead.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 28,
          "factId": "01a2c3b8-5e47-7d9f-93aa-b37376c81e16",
          "kind": "Status",
          "statement": "The Visibility change is done as of 2026-09-27 and proven live.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 29,
          "factId": "01a2c3b8-5e47-72a0-9126-28f69cbadb89",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060, and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope, reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 30,
          "factId": "01a2c3b8-5e47-78a0-835f-52b6191de9bf",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 31,
          "factId": "01a2c3b8-5e47-73f3-a725-a474fabb9048",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops sweep\u0060, exposed over MCP as \u0060ops_sweep\u0060, now runs the reconcile sweeps.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 32,
          "factId": "01a2c3b8-5e47-7d42-aa5e-6dfc93a43b5f",
          "kind": "Status",
          "statement": "\u0060continuum ops queues\u0060 and \u0060continuum ops sweep\u0060 replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 33,
          "factId": "01a2c3b8-5e47-7ba1-be24-8d32c05a447b",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics, including \u0060temporal_activity_schedule_to_start_latency\u0060, go through OpenTelemetry to the same place as the rest.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 34,
          "factId": "01a2c3b8-5e47-7377-bc3d-f9f78d5d92e0",
          "kind": "Status",
          "statement": "The GPU lease change is done as of 2026-09-27 and proven live.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 35,
          "factId": "01a2c3b8-5e47-78cd-bde7-5e42f3d2129a",
          "kind": "Behaviour",
          "statement": "\u0060continuum lease take|release|list\u0060 manages the GPU lease, exposed over MCP as \u0060lease_*\u0060.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 36,
          "factId": "01a2c3b8-5e47-74c2-a622-cae9ac280de1",
          "kind": "Rule",
          "statement": "Under the GPU lease, a load, unload or restart refuses while another owner holds \u0060gpu\u0060.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 37,
          "factId": "01a2c3b8-5e47-7238-bc9c-b4e516a0d174",
          "kind": "Behaviour",
          "statement": "The session preflight reports \u0060gpu\u0060 as busy while another owner holds it.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e47-706c-9d32-a06d4f5ae39c",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e47-7012-b0c6-704335f1a69f",
          "kind": "Design",
          "statement": "Spinning up multiple workers with arguments for role makes for poor visibility from an infrastructure standpoint, because externally it all looks like one app.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e47-7aeb-a027-8ee3695aa00a",
          "kind": "Status",
          "statement": "Three worker roles were built and proven live on 2026-09-27: model, ingest and sessions, running as continuum-swarm-worker, continuum-ingest-worker and continuum-sessions-worker.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e47-7e1b-b615-fdd1ce56ee39",
          "kind": "Status",
          "statement": "After the restart, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e47-71dd-972b-f6f126f2aba0",
          "kind": "Design",
          "statement": "The model role runs model-chat\u0027s activities because those activities need the model role\u0027s registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e47-7415-a79a-b33b59a179a7",
          "kind": "Design",
          "statement": "Extraction shares the ingest role with its records and embedding until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e47-711a-953e-6adc8887f025",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves, set by Continuum__Worker__Roles.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b8-5e47-76fc-8380-3dd2fb6a7d5f",
          "kind": "Design",
          "statement": "Each Swarm Worker role the AppHost starts is its own resource: continuum-worker-model-chat, continuum-worker-extraction, continuum-worker-embedding, continuum-worker-store and continuum-worker-sessions.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b8-5e47-7199-a83d-f4081f02e1cc",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree and the traces show each workload apart, including its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b8-5e47-7534-8267-b8163f810e45",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces read all the workloads as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b8-5e47-7a20-9f22-9a998124cbb3",
          "kind": "Design",
          "statement": "The one binary, many roles change costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b8-5e47-7eb1-8972-e40e671ea1fb",
          "kind": "Behaviour",
          "statement": "A worker role moves to another machine by starting it on that machine.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b8-5e47-7ff2-a928-1e0d92822005",
          "kind": "Behaviour",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b8-5e47-7031-8375-02efbd0bc47f",
          "kind": "Status",
          "statement": "Queues already give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b8-5e47-7c12-a550-ae0b1fddcc42",
          "kind": "Design",
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b8-5e47-7a92-9155-3d6808b68ce5",
          "kind": "Design",
          "statement": "In the split that follows the resources there is one model worker per model host.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b8-5e47-7b4b-a88f-eb65fbb53a0b",
          "kind": "Status",
          "statement": "The model hosts named for the model workers are the 5090 today and the laptop\u0027s GPU later.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b8-5e47-7476-bd3d-197d5a55c532",
          "kind": "Rule",
          "statement": "In the split that follows the resources, model workers run only the model-calling queues.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 17,
          "factId": "01a2c3b8-5e47-7e74-b52e-397b7fbbcda3",
          "kind": "Rule",
          "statement": "In the split that follows the resources, each model worker is capped at its model\u0027s slots.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 18,
          "factId": "01a2c3b8-5e47-70a9-9bb3-a3390117aee6",
          "kind": "Design",
          "statement": "Under the split that follows the resources, adding a GPU means adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 19,
          "factId": "01a2c3b8-5e47-701f-a38c-368161de5be7",
          "kind": "Design",
          "statement": "In the split that follows the resources, the store worker handles records, projections\u0027 writes, purges and sweeps.",
          "evidence": "**The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 20,
          "factId": "01a2c3b8-5e47-71b4-820b-a7fb43456afc",
          "kind": "Design",
          "statement": "In the split that follows the resources, the store worker is CPU and I/O bound.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 21,
          "factId": "01a2c3b8-5e47-7344-a146-940b24e69220",
          "kind": "Design",
          "statement": "In the split that follows the resources, the store worker is uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 22,
          "factId": "01a2c3b8-5e47-7047-9f7f-6031b9c5dba3",
          "kind": "Design",
          "statement": "In the split that follows the resources, the Events Worker handles signals and deliveries, with no model code.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 23,
          "factId": "01a2c3b8-5e47-747f-a40e-dfe86fb3d5c6",
          "kind": "Status",
          "statement": "The Events Worker exists.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 24,
          "factId": "01a2c3b8-5e47-7552-8b00-a5015b1fb301",
          "kind": "Design",
          "statement": "In the split that follows the resources, the Sessions worker handles Claude Code turns.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 25,
          "factId": "01a2c3b8-5e47-70a0-b1d2-ad2d7a3f4785",
          "kind": "Behaviour",
          "statement": "Claude Code turns run for minutes and spawn processes.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 26,
          "factId": "01a2c3b8-5e47-7a8f-ab17-8c2ec5367ea2",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 27,
          "factId": "01a2c3b8-5e48-794e-961c-c78b846f7941",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e48-79d6-b7cc-dca819546974",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Why?",
      "content": "Agents are a new kind of workload. They are neither stateless microservices nor run-to-completion batch jobs. They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching. AX gives you three small primitives that handle all of that declaratively:\n\n| You want to... | AX gives you |\n|---|---|\n| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |\n| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |\n| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |\n| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |\n| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |\n| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |\n\nEverything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e48-753e-9518-e226089d5867",
          "kind": "Definition",
          "statement": "Agents are a new kind of workload.",
          "evidence": "Agents are a new kind of workload."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e48-73e7-94ff-697d08d74538",
          "kind": "Definition",
          "statement": "Agents are neither stateless microservices nor run-to-completion batch jobs.",
          "evidence": "They are neither stateless microservices nor run-to-completion batch jobs."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e48-72fb-8d16-cc6f2641698b",
          "kind": "Behaviour",
          "statement": "Agents accumulate state.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e48-7d5c-a421-8ca882dec022",
          "kind": "Behaviour",
          "statement": "Agents need strict isolation.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e48-7346-8795-3ff8642c6c32",
          "kind": "Behaviour",
          "statement": "Agents call out to model APIs and tool servers.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e48-7b2e-a13d-4d9ec37715fa",
          "kind": "Behaviour",
          "statement": "Agents can burn money in a loop if nobody is watching.",
          "evidence": "They accumulate state, need strict isolation, call out to model APIs and tool servers, and can burn money in a loop if nobody is watching."
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b8-5e48-7603-b386-2ae47949d0f2",
          "kind": "Design",
          "statement": "AX gives three small primitives that handle agents\u0027 workload characteristics declaratively.",
          "evidence": "AX gives you three small primitives that handle all of that declaratively:"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b8-5e48-7db4-b359-e34a7302a00c",
          "kind": "Behaviour",
          "statement": "\u0060Task\u0060 is the AX primitive that runs untrusted agent code in an isolated sandbox with CPU/memory limits.",
          "evidence": "| Run untrusted agent code in an isolated sandbox with CPU/memory limits | **\u0060Task\u0060** |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b8-5e48-7fcd-ba7f-83a3c098857b",
          "kind": "Purpose",
          "statement": "AX\u0027s \u0060Workspace\u0060 pre-wires Git repos, MCP servers, and skill packages so that every agent starts warm.",
          "evidence": "| Pre-wire Git repos, MCP servers, and skill packages so every agent starts warm | **\u0060Workspace\u0060** |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b8-5e48-71da-9d53-ca483d51bd5d",
          "kind": "Behaviour",
          "statement": "\u0060Model\u0060 is the AX primitive for configuring which LLM the platform itself uses.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b8-5e48-7907-a728-d8868aa7cc39",
          "kind": "Design",
          "statement": "\u0060Model\u0060 takes the credentials for the LLM the platform itself uses from a Kubernetes secret.",
          "evidence": "| Configure which LLM the platform itself uses, with credentials from a Kubernetes secret | **\u0060Model\u0060** |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b8-5e48-7aac-99da-66c9dc2efe8d",
          "kind": "Behaviour",
          "statement": "\u0060Gateway\u0060 is the AX primitive that decides which hosts an agent can reach.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b8-5e48-78bd-ab4f-060988c5b972",
          "kind": "Design",
          "statement": "The \u0060Gateway\u0060 injects credentials without the agent ever seeing them.",
          "evidence": "| Decide which hosts an agent can reach, and inject credentials without the agent ever seeing them | **\u0060Gateway\u0060** |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b8-5e48-76e2-98cf-6c13aa6cfff5",
          "kind": "Behaviour",
          "statement": "\u0060ax suspend\u0060 and \u0060ax resume\u0060 are the AX commands that pause an idle agent and resume it later with its \u0060/workspace\u0060 intact.",
          "evidence": "| Pause an idle agent and resume it later with its \u0060/workspace\u0060 intact | \u0060ax suspend\u0060 / \u0060ax resume\u0060 |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b8-5e48-7f29-b407-46259572e3c4",
          "kind": "Behaviour",
          "statement": "\u0060ax ssh\u0060 is the AX command for shelling into a running agent to see what it is doing.",
          "evidence": "| Shell into a running agent to see what it is doing | \u0060ax ssh\u0060 |"
        },
        {
          "ordinal": 15,
          "factId": "01a2c3b8-5e48-7bb0-81dd-83350e100189",
          "kind": "Design",
          "statement": "Everything in AX is expressed as \u0060ax.io/v1alpha1\u0060 manifests.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        },
        {
          "ordinal": 16,
          "factId": "01a2c3b8-5e48-7dfc-b21b-425e6236a412",
          "kind": "Design",
          "statement": "Everything in AX is created with a single command.",
          "evidence": "Everything is expressed as \u0060ax.io/v1alpha1\u0060 manifests and created with a single command."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e48-7803-842e-da7ed9ca3e23",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e48-76ce-8221-060a1e7a6907",
          "kind": "Behaviour",
          "statement": "The first resume of a task also waits for the workspace to initialize, which clones the task\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e48-7066-b2c9-6e464af59c68",
          "kind": "Behaviour",
          "statement": "The first resume of a task can take a while because the resume also waits for the workspace to initialize, cloning the task\u0027s git repos.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e48-70a5-9775-84a162d63288",
          "kind": "Behaviour",
          "statement": "If the CLI gives up first, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e48-7519-9ff8-ac842d2f6bd8",
          "kind": "Behaviour",
          "statement": "\u0060ax get tasks\u0060 tells you where the task is while the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e48-7882-b320-614647f39594",
          "kind": "Rule",
          "statement": "Every Task runs an image that is pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e48-763e-8af6-6e05982514a7",
          "kind": "Design",
          "statement": "The image a Task runs is named by \u0060spec.profile.image\u0060, or by \u0060spec.profile.ateTemplate.name\u0060, or is inherited from the Task\u0027s Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e48-7bcc-a1b1-6a6a5760bb15",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Documentation",
      "content": "| Guide | Read it to... |\n|---|---|\n| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |\n| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |\n| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |\n| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |\n| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |\n| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |\n| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |\n| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |\n| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |\n| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |\n| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |\n| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |\n| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e48-7d60-b9b8-69380fbe4143",
          "kind": "Purpose",
          "statement": "The Quickstart guide at docs/quickstart.md is for running an Antigravity coding agent on a local cluster, keeping its Gemini API key outside the sandbox, and checking what the sandbox can see.",
          "evidence": "| [Quickstart](docs/quickstart.md) | Run an Antigravity coding agent on a local cluster, keep its Gemini API key outside the sandbox, and check what the sandbox can see. |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e48-71f7-9495-b3099ff0b36b",
          "kind": "Purpose",
          "statement": "The Local Installer guide at docs/local_installer.md is for walking through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from a local Kind cluster to a remote GKE cluster.",
          "evidence": "| [Local Installer](docs/local_installer.md) | Walk through \u0060ax local\u0060, \u0060ax ctx\u0060, \u0060ax install\u0060, and promoting tasks unchanged from local Kind to a remote GKE cluster. |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c3b8-5e48-7706-9558-bbd0ac226ade",
          "kind": "Purpose",
          "statement": "The AX Studio guide, hosted at github.com/agentexecutor/studio, is for setting up AX on your computer and starting, watching, and shelling into tasks from a local web app.",
          "evidence": "| [AX Studio](https://github.com/agentexecutor/studio) | Set up AX on your computer and start, watch, and shell into tasks from a local web app. |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c3b8-5e48-7521-b990-6d69f4be1bfe",
          "kind": "Purpose",
          "statement": "The Concepts guide at docs/concepts.md is for learning what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions.",
          "evidence": "| [Concepts](docs/concepts.md) | Learn what a \u0060Task\u0060, \u0060Workspace\u0060, and \u0060Model\u0060 each do, and how a task moves through phases and conditions. |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c3b8-5e48-77fd-b0a3-08cdce429ec2",
          "kind": "Purpose",
          "statement": "The Manifests guide at docs/manifests.md is for writing your own YAML, and provides an annotated example of every kind.",
          "evidence": "| [Manifests](docs/manifests.md) | Write your own YAML, with an annotated example of every kind. |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c3b8-5e48-7f89-91d2-a1ba92bc48bd",
          "kind": "Purpose",
          "statement": "The Sandbox guide at docs/sandbox.md is for seeing what the runner does on boot and what your command can rely on: metadata server, guest services, and environment.",
          "evidence": "| [Sandbox](docs/sandbox.md) | See what the runner does on boot and what your command can rely on: metadata server, guest services, environment. |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c3b8-5e48-701e-a746-0c1a73a422b4",
          "kind": "Purpose",
          "statement": "The Runners guide at docs/runner.md is for understanding the contract between the control plane and the task container.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c3b8-5e48-7a42-845d-0b70217af2aa",
          "kind": "Purpose",
          "statement": "The Runners guide is for building your own runner image to replace the default runner image.",
          "evidence": "| [Runners](docs/runner.md) | Understand the contract between the control plane and the task container, and build your own runner image to replace the default. |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c3b8-5e48-780a-a976-adcbc650b1ad",
          "kind": "Purpose",
          "statement": "The Sessions guide at docs/session.md is for associating multi-turn tasks with one \u0060sessionId\u0060 and bringing your own session storage.",
          "evidence": "| [Sessions](docs/session.md) | Associate multi-turn tasks with one \u0060sessionId\u0060, bring your own session storage. |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c3b8-5e48-708d-9c05-baa8faac0be0",
          "kind": "Purpose",
          "statement": "The Networking guide at docs/networking.md is for reaching a running task through the atenet router from the cluster, your laptop, or a gRPC client.",
          "evidence": "| [Networking](docs/networking.md) | Reach a running task through the atenet router from the cluster, your laptop, or a gRPC client. |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c3b8-5e48-7653-a12c-ee197151fc49",
          "kind": "Purpose",
          "statement": "The Observability guide at docs/observability.md is for collecting ax-server\u0027s logs, metrics, traces, and events, and configuring where they go.",
          "evidence": "| [Observability](docs/observability.md) | Collect ax-server\u0027s logs, metrics, traces, and events, and configure where they go. |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c3b8-5e48-7a4f-957e-a4589428f4c6",
          "kind": "Purpose",
          "statement": "The Architecture guide, in DESIGN.md, is for understanding how the control plane fits together.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c3b8-5e48-7d11-9ad5-ed2f9e517a95",
          "kind": "Design",
          "statement": "The API reference is documented in DESIGN.md, linked from the Architecture guide.",
          "evidence": "| [Architecture](DESIGN.md) | Understand how the control plane fits together, plus the [API reference](DESIGN.md#api-reference). |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c3b8-5e48-728c-af6c-0d50dd12117a",
          "kind": "Purpose",
          "statement": "The Development guide at docs/development.md is for building and running AX from source, running the end-to-end tour, and testing changes.",
          "evidence": "| [Development](docs/development.md) | Build and run AX from source, run the end-to-end tour, and test changes. |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c3b8-5e48-7fbc-98d6-5bec27d493e2",
          "kind": "Purpose",
          "statement": "The Roadmap guide at docs/roadmap.md is for seeing planned milestones across core specs, actor architecture, agentic environments, and governance.",
          "evidence": "| [Roadmap](docs/roadmap.md) | See planned milestones across core specs, actor architecture, agentic environments, and governance. |"
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c3b8-5e48-796c-9795-b824526a1f9e",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E CLI usage \u003E Works with \u0060kubectx\u0060",
      "content": "\u0060ax\u0060 follows your active Kubernetes context. Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background.\n\n\u0060\u0060\u0060bash\nkubectx staging-cluster\nax get tasks\n\nkubectx prod-cluster\nax get tasks\n\n# Or target a context without switching\nax --context=dev-cluster get tasks\n\u0060\u0060\u0060",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c3b8-5e48-72c1-b6d2-1dfb6ed483a9",
          "kind": "Behaviour",
          "statement": "\u0060ax\u0060 follows the user\u0027s active Kubernetes context.",
          "evidence": "\u0060ax\u0060 follows your active Kubernetes context."
        },
        {
          "ordinal": 1,
          "factId": "01a2c3b8-5e48-728d-9ce0-41332279be06",
          "kind": "Behaviour",
          "statement": "When a cluster is switched, \u0060ax\u0060 resolves and tunnels in the background to the control plane of the switched-to cluster.",
          "evidence": "Switch clusters and \u0060ax\u0060 resolves and tunnels to that cluster\u0027s control plane in the background."
        }
      ],
      "rejected": []
    }
  ]
}
```
