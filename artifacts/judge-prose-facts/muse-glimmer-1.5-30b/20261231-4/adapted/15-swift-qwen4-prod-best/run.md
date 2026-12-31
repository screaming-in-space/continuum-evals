# lab/extract-facts/1

- **Run** `extract-facts-1-204308-run` at 2026-12-29 20:43:08Z
- **Extractor** `continuum/swift-qwen4-35b-a3b-effort`
- **Config** extract-facts/1 /  (config 0, `none`)

136 facts from 5 sections, 0 rejected.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work

0. **[Status]** The TASK_QUEUES.md document was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
1. **[Purpose]** The document was written after the fact-extraction dogfood run hit the problem of task queues getting blocked by slow activities twice in one morning.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Behaviour]** The user asked the assistant to analyze any other room for improvement on task queues getting blocked by slow activities.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
3. **[Rule]** The user wishes the assistant were proactive about task queues getting blocked by slow activities, which the user calls a common recurrence.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
4. **[Rule]** The user says not everything needs to be a single worker.
   > The user: "Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am", and "Not everything needs to be a single worker".
5. **[Status]** The document's analysis comes from the code and one live run.
   > **Status:** an analysis from the code and one live run.
6. **[Status]** Extraction and projection are fixed, with the details given below in the document.
   > Extraction and projection are fixed (below); the rest are proposals.
7. **[Status]** The rest of the document's analysis consists of proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

0. **[Design]** The `context` (extraction) queue runs on Swarm.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
1. **[Design]** The slow work on the `context` (extraction) queue is `ExtractFacts`, a Lightning call that takes 5-20 s and up to 5 min.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
2. **[Design]** The `context` (extraction) queue has no fast work now.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Status]** Today the `context` (extraction) queue has concurrency **2**, fixed today; the concurrency was 100 against 1 slot.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
4. **[Status]** The `context` (extraction) queue's risk is fixed.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
5. **[Design]** The `context-record` queue runs on Swarm.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
6. **[Design]** The `context-record` queue has no slow work.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
7. **[Design]** The fast work on the `context-record` queue is `RecordFacts`.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
8. **[Design]** The `context-record` queue's concurrency is 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
9. **[Status]** The `context-record` queue's risk is **fixed today**: records had queued behind extractions.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
10. **[Design]** The `projection` / `projection-embed` queue runs on Swarm.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
11. **[Design]** The slow work on the `projection` / `projection-embed` queue is `Embed` for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
12. **[Design]** The fast work on the `projection` / `projection-embed` queue is Qdrant and FalkorDB writes, marking projected, and the drift query.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
13. **[Status]** The `projection` / `projection-embed` queue's concurrency is **2 for embedding** (fixed today), and 100 for the rest.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
14. **[Status]** The `projection` / `projection-embed` queue's risk is **fixed today, found live**.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
15. **[Status]** The ingest started 761 entry projections and 77 fact projections on `projection` / `projection-embed` while the embedder was unloaded.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
16. **[Status]** The `projection` / `projection-embed` queue's risk includes 761 failed projections, and when the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
17. **[Behaviour]** In `projection` / `projection-embed`, the sweeps wait behind the bulk.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
18. **[Status]** Repair for the `projection` / `projection-embed` backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
19. **[Design]** The `inference` queue runs on Swarm.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
20. **[Design]** The slow work on the `inference` queue is `ExecuteInference` (the chat model, streamed, up to 5 min).
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
21. **[Design]** The `inference` queue has no fast work; the rest are local activities.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
22. **[Design]** The `inference` queue's concurrency is 100.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
23. **[Status]** The `inference` queue's risk is **1**: `chat-perf` has 4 slots, and a burst beyond 4 queues in LM Studio.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
24. **[Design]** The `chat` queue runs on Swarm.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
25. **[Design]** The slow work on the `chat` queue is `GenerateResponse` and the title (both model calls).
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
26. **[Design]** The fast work on the `chat` queue is purge activities.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
27. **[Design]** The `chat` queue's concurrency is 100.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
28. **[Status]** The `chat` queue's risk is **1 and 2**: the same 4 slots are used, and a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
29. **[Design]** The `agent` queue runs on Swarm.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
30. **[Design]** The slow work on the `agent` queue is `CallLlm` and tools that ingest documents.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
31. **[Design]** The fast work on the `agent` queue is other tools.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
32. **[Design]** The `agent` queue's concurrency is 100.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
33. **[Status]** The `agent` queue's risk is **1** for the model; tool calls are mixed.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
34. **[Design]** The `sessions` queue runs on Swarm.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
35. **[Design]** The slow work on the `sessions` queue is `RunTurn` (a Claude Code CLI turn, up to 20 min).
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
36. **[Design]** The fast work on the `sessions` queue is `Preflight`.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
37. **[Design]** The `sessions` queue's concurrency is 100.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
38. **[Status]** The `sessions` queue's risk is low today; the preflight can load models while a benchmark holds the card (the GPU lease, below).
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
39. **[Design]** The `recall` queue runs on Swarm (model).
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
40. **[Design]** The slow work on the `recall` queue is `RecallCommand`: the bot's `/recall`, one embedding call then the stores.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
41. **[Design]** The `recall` queue has no fast work.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
42. **[Design]** The `recall` queue's concurrency is **4**, sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
43. **[Status]** The `recall` queue was built with the capacity set on 2026-09-27.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
44. **[Design]** The `evaluation` queue runs on Swarm (model).
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
45. **[Design]** The slow work on the `evaluation` queue is an experiment's retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one `DELETE` batch per activity).
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
46. **[Design]** The fast work on the `evaluation` queue is the experiment workflow itself.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
47. **[Design]** The `evaluation` queue's concurrency is **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
48. **[Status]** The `evaluation` queue was built on 2026-09-28.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
49. **[Design]** The embedder's cap is shared, not set once: `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
50. **[Status]** The embedder's shared cap is measured nowhere.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
51. **[Decision]** The fix for the embedder's shared cap is one embedding queue or an embedder lease, not a cap per queue.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
52. **[Design]** The trace retention sweep sits on `evaluation` rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection`.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
53. **[Design]** The `ingest` queue runs on Swarm (ingest).
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
54. **[Design]** The slow work on the `ingest` queue is `IngestCommand`: the bot's `/ingest`, a download and a split.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
55. **[Design]** The fast work on the `ingest` queue is `RememberCommand`: a few Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
56. **[Design]** The `ingest` queue's concurrency is **4**.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
57. **[Status]** The `ingest` queue was built with the capacity set on 2026-09-27.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
58. **[Status]** The `ingest` queue has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
59. **[Design]** The `messaging` queue runs on Events.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
60. **[Design]** The slow work on the `messaging` queue is **`AwaitChatReply`** (polls Postgres every 500 ms, up to 15 min).
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
61. **[Design]** The fast work on the `messaging` queue is deliveries, catch-up, and `SendSessionReply`.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
62. **[Design]** The `messaging` queue's concurrency is 100.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
63. **[Status]** The `messaging` queue's risk is **3**: every chat turn on a channel holds a slot for its whole reply.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
64. **[Behaviour]** If a hundred concurrent chats occur, the chats would take every `messaging` slot, and agents' messages and catch-up would wait behind them.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
65. **[Status]** Workflow tasks aren't the problem anywhere because they are short, and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

0. **[Decision]** The Embed activity was put on its own queue, `projection-embed`, behind `Workflow.Patched`, done 2026-09-27.
   > **Projection** (it was live): ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
1. **[Design]** The projection-embed queue is capped at the embedder's capacity by `Continuum:Projection:MaxConcurrentEmbeddings`, set to 2.
   > **Projection** (it was live): ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
2. **[Design]** The projection-embed queue covers the Embed activities for entries and facts.
   > **Projection** (it was live): ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Rule]** The projection-embed queue has no schedule-to-close because it may wait behind a bulk.
   > **Projection** (it was live): ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Status]** Projection was live.
   > **Projection** (it was live): ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
5. **[Decision]** The context sweep's batch was raised to 2,000.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
6. **[Behaviour]** The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
7. **[Status]** The live context sweep schedule carries 2,000, checked.
   > ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
8. **[Decision]** The reconcile and orphan sweeps start on the `maintenance` queue, done 2026-09-27, read back from the live schedule.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
9. **[Design]** The reconcile and orphan sweeps start their repairs on `projection` by name.
   > ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
10. **[Intent]** Long term, step 1's ingestion workflow is meant to embed a source's sections in batches, not one workflow each.
   > long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
11. **[Decision]** `AwaitChatReply`'s poll was replaced with a signal: the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, behind `Workflow.Patched("chat-reply-by-signal")`; built 2026-09-27.
   > ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
12. **[Status]** The Messaging signal change was built 2026-09-27 but not yet run live.
   > ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
13. **[Design]** The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.
   > ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`.
14. **[Behaviour]** Under the Messaging signal change, no slot is held while a model writes.
   > No slot is held while a model writes.
15. **[Decision]** The chat turn stays in the chat workflow rather than a child workflow because it only had to tell its waiter.
   > The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
16. **[Design]** `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` run on the `model-chat` queue behind `Workflow.Patched`.
   > ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
17. **[Design]** The `model-chat` queue is capped at `chat-perf`'s 4 slots, configured by `ModelQueues` and `Continuum:Workers:ModelChatConcurrency`, 4.
   > ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
18. **[Status]** The chat-model calls change was done 2026-09-27 and proven live at 12:00.
   > ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
19. **[Status]** The chat-model calls change was proven live with four Gateway inferences, each history recording the patch and `ExecuteInference` on `model-chat`.
   > ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`.
20. **[Design]** The `model-chat` queue is served by one worker, composed by the Swarm Worker's host.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
21. **[Rule]** A queue's activities must all be registered on the worker that polls it.
   > One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it.
22. **[Behaviour]** Titles share the `model-chat` queue.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
23. **[Design]** A title is scheduled after its reply, so it waits behind replies on `model-chat`, never ahead.
   > Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
24. **[Behaviour]** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`.
   > ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
25. **[Behaviour]** `continuum ops queues` exits 1 when work waits with nobody polling.
   > ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
26. **[Behaviour]** `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps.
   > ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
27. **[Status]** The Visibility change was done 2026-09-27 and proven live.
   > ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now.
28. **[Decision]** `continuum ops queues` and `continuum ops sweep` replaced the hand-run polls.
   > They replaced the hand-run polls.
29. **[Design]** The SDK's metrics, including `temporal_activity_schedule_to_start_latency`, go through OpenTelemetry to the same place as the rest.
   > The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
30. **[Status]** `continuum lease take|release|list` (`lease_*` over MCP) provides the GPU lease, done 2026-09-27 and proven live.
   > ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
31. **[Rule]** A load, unload, or restart refuses while another owner holds `gpu`, and the session preflight reports the GPU busy.
   > ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## docs/performance/TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

0. **[Design]** Tristan mentions spinning up multiple workers with arguments for role etc.
   > **Tristan:** "Or spin up multiple workers with arguments for role etc.
1. **[Design]** Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because everything looks like one app externally.
   > This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally"
2. **[Status]** The three built worker roles are `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`).
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
3. **[Status]** After the restart, every queue showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
4. **[Design]** The live worker roles are coarser than the five below because `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
5. **[Design]** The AppHost starts the Swarm Worker several times, each start with a role naming the queues the role serves via `Continuum__Worker__Roles`, and each start is its own resource.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
6. **[Design]** In the one-binary, many-roles approach, each Swarm Worker role is its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
7. **[Design]** In the one-binary, many-roles approach, `Continuum__Worker__Roles` names the queues a Swarm Worker role serves.
   > The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
8. **[Behaviour]** The dashboard, the health tree and the traces show each workload apart, including each workload's restarts and load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
9. **[Status]** Today the dashboard, the health tree and the traces read all workloads as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
10. **[Design]** The one-binary, many-roles approach costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
11. **[Design]** A role moves to another machine by starting the role there.
   > It costs no new project, and a role moves to another machine by starting it there.
12. **[Behaviour]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
13. **[Design]** Queues give each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
14. **[Design]** Processes give each workload its own failure, memory and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
15. **[Design]** Under Workers, not one worker, the split follows the resources.
   > The split that follows the resources:
16. **[Design]** Model workers are one per model host—the 5090 today, the laptop's GPU later—running only the model-calling queues and each capped at the model's slots.
   > **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
17. **[Design]** For model workers, adding a GPU is adding a worker.
   > Adding a GPU is adding a worker.
18. **[Design]** The store worker handles records, projections' writes, purges, and sweeps.
   > **The store worker:** records, projections' writes, purges, sweeps.
19. **[Design]** The store worker is CPU and I/O bound and uncapped.
   > CPU and I/O bound, uncapped.
20. **[Status]** The Events Worker exists.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
21. **[Behaviour]** The Events Worker handles signals and deliveries, with no model code.
   > **The Events Worker** (exists): signals and deliveries, with no model code.
22. **[Design]** Sessions handles Claude Code turns.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
23. **[Behaviour]** Claude Code turns run for minutes and spawn processes.
   > **Sessions:** Claude Code turns, which run for minutes and spawn processes.
24. **[Rule]** Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.

---

## _ref/ax/README.md > README.md > Quick start > Run your first task

0. **[Behaviour]** In the AX quick start, the first resume also waits for the workspace to initialize, cloning its git repos, so it can take a while.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
1. **[Behaviour]** In the AX quick start, if the CLI gives up first during the first resume, the task keeps coming up in the background.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
2. **[Behaviour]** In the AX quick start, `ax get tasks` tells you where the task is if the CLI gives up first during the first resume.
   > The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background — `ax get tasks` tells you where it is.
3. **[Behaviour]** In AX, every Task runs an image pinned by digest.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.
4. **[Design]** In AX, the image every Task runs is named by `spec.profile.image` or `spec.profile.ateTemplate.name`, or inherited from the Task's Workspace's `spec.profile`.
   > Every Task runs an image pinned by digest, named by `spec.profile.image` or `spec.profile.ateTemplate.name` or inherited from its Workspace's `spec.profile`.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-facts-1-204308-run",
  "startedAt": "2026-12-29T20:43:08.7213469Z",
  "sourcePath": "lab/extract-facts/1",
  "extractor": {
    "modelKey": "continuum/swift-qwen4-35b-a3b-effort",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": null
  },
  "sections": [
    {
      "entryId": "01a2c38a-e231-724c-9a90-3c732909dd2f",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38a-e232-7b2c-9975-c3a6112ec247",
          "kind": "Status",
          "statement": "The TASK_QUEUES.md document was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 1,
          "factId": "01a2c38a-e232-7d9e-b15b-c38a04eeffb9",
          "kind": "Purpose",
          "statement": "The document was written after the fact-extraction dogfood run hit the problem of task queues getting blocked by slow activities twice in one morning.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "01a2c38a-e232-7870-a938-770f791c5158",
          "kind": "Behaviour",
          "statement": "The user asked the assistant to analyze any other room for improvement on task queues getting blocked by slow activities.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 3,
          "factId": "01a2c38a-e232-79a5-9c7c-5999e0f90c43",
          "kind": "Rule",
          "statement": "The user wishes the assistant were proactive about task queues getting blocked by slow activities, which the user calls a common recurrence.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 4,
          "factId": "01a2c38a-e232-75ae-9c40-b1b00238e7e6",
          "kind": "Rule",
          "statement": "The user says not everything needs to be a single worker.",
          "evidence": "The user: \u0022Analyze any other room for improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were proactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022."
        },
        {
          "ordinal": 5,
          "factId": "01a2c38a-e232-778c-bbfd-e0664f4170c0",
          "kind": "Status",
          "statement": "The document\u0027s analysis comes from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 6,
          "factId": "01a2c38a-e232-7fd3-8aa3-95578c6d927a",
          "kind": "Status",
          "statement": "Extraction and projection are fixed, with the details given below in the document.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 7,
          "factId": "01a2c38a-e232-7b85-b6ba-1255a3bab57a",
          "kind": "Status",
          "statement": "The rest of the document\u0027s analysis consists of proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38a-e232-7232-ae1e-674ea7e9b409",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38a-e232-7507-8643-47043f89e673",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue runs on Swarm.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 1,
          "factId": "01a2c38a-e232-7aef-a150-60da22d3eb67",
          "kind": "Design",
          "statement": "The slow work on the \u0060context\u0060 (extraction) queue is \u0060ExtractFacts\u0060, a Lightning call that takes 5-20 s and up to 5 min.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38a-e232-75b2-8220-1d1caa0ec5d0",
          "kind": "Design",
          "statement": "The \u0060context\u0060 (extraction) queue has no fast work now.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "01a2c38a-e232-750f-89f6-104080b5f393",
          "kind": "Status",
          "statement": "Today the \u0060context\u0060 (extraction) queue has concurrency **2**, fixed today; the concurrency was 100 against 1 slot.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 4,
          "factId": "01a2c38a-e232-7ddb-b45a-fdbb67425b64",
          "kind": "Status",
          "statement": "The \u0060context\u0060 (extraction) queue\u0027s risk is fixed.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 5,
          "factId": "01a2c38a-e232-74de-90a4-2f51aac9063a",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue runs on Swarm.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 6,
          "factId": "01a2c38a-e232-7dfd-9631-aed750c5d954",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue has no slow work.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 7,
          "factId": "01a2c38a-e232-7583-81e9-019688d0bcd8",
          "kind": "Design",
          "statement": "The fast work on the \u0060context-record\u0060 queue is \u0060RecordFacts\u0060.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 8,
          "factId": "01a2c38a-e232-75b3-99af-bfd8fc5ac92e",
          "kind": "Design",
          "statement": "The \u0060context-record\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 9,
          "factId": "01a2c38a-e232-7425-814e-5e78ad63963b",
          "kind": "Status",
          "statement": "The \u0060context-record\u0060 queue\u0027s risk is **fixed today**: records had queued behind extractions.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 10,
          "factId": "01a2c38a-e232-728c-b3b6-898ed431386b",
          "kind": "Design",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue runs on Swarm.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 11,
          "factId": "01a2c38a-e232-7e08-bd83-36ab39a16e7e",
          "kind": "Design",
          "statement": "The slow work on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue is \u0060Embed\u0060 for entries and facts (the embedder, compute-bound) and the orphan sweep (up to 10 min).",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 12,
          "factId": "01a2c38a-e232-7458-9566-14db1fa94855",
          "kind": "Design",
          "statement": "The fast work on the \u0060projection\u0060 / \u0060projection-embed\u0060 queue is Qdrant and FalkorDB writes, marking projected, and the drift query.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 13,
          "factId": "01a2c38a-e232-76b9-8c1f-f80c5a7d6528",
          "kind": "Status",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s concurrency is **2 for embedding** (fixed today), and 100 for the rest.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 14,
          "factId": "01a2c38a-e232-7351-9c3a-aa1eb1247dea",
          "kind": "Status",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s risk is **fixed today, found live**.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 15,
          "factId": "01a2c38a-e232-7316-a3d1-e305a8620c4b",
          "kind": "Status",
          "statement": "The ingest started 761 entry projections and 77 fact projections on \u0060projection\u0060 / \u0060projection-embed\u0060 while the embedder was unloaded.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 16,
          "factId": "01a2c38a-e232-76ac-9a6a-db0fa3e2c28b",
          "kind": "Status",
          "statement": "The \u0060projection\u0060 / \u0060projection-embed\u0060 queue\u0027s risk includes 761 failed projections, and when the embedder loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 17,
          "factId": "01a2c38a-e232-7e6b-9da8-c2f385a8893d",
          "kind": "Behaviour",
          "statement": "In \u0060projection\u0060 / \u0060projection-embed\u0060, the sweeps wait behind the bulk.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 18,
          "factId": "01a2c38a-e232-744a-8bb6-52719ca00634",
          "kind": "Status",
          "statement": "Repair for the \u0060projection\u0060 / \u0060projection-embed\u0060 backlog is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 19,
          "factId": "01a2c38a-e232-70bf-b21a-7cceb0d3b493",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue runs on Swarm.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 20,
          "factId": "01a2c38a-e232-7166-99e4-d95d5f35eb9e",
          "kind": "Design",
          "statement": "The slow work on the \u0060inference\u0060 queue is \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min).",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 21,
          "factId": "01a2c38a-e232-7d26-8222-113529393cdd",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue has no fast work; the rest are local activities.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 22,
          "factId": "01a2c38a-e232-7621-94e8-882fd61c6eca",
          "kind": "Design",
          "statement": "The \u0060inference\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 23,
          "factId": "01a2c38a-e232-740e-8e26-6734750c7d89",
          "kind": "Status",
          "statement": "The \u0060inference\u0060 queue\u0027s risk is **1**: \u0060chat-perf\u0060 has 4 slots, and a burst beyond 4 queues in LM Studio.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 24,
          "factId": "01a2c38a-e232-7f81-9e51-4a79dba3105f",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue runs on Swarm.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 25,
          "factId": "01a2c38a-e232-79fd-bb5f-1acefcb3f776",
          "kind": "Design",
          "statement": "The slow work on the \u0060chat\u0060 queue is \u0060GenerateResponse\u0060 and the title (both model calls).",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 26,
          "factId": "01a2c38a-e232-728f-b959-eb8efe2e3ba3",
          "kind": "Design",
          "statement": "The fast work on the \u0060chat\u0060 queue is purge activities.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 27,
          "factId": "01a2c38a-e232-7855-8db2-3727b98322dd",
          "kind": "Design",
          "statement": "The \u0060chat\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 28,
          "factId": "01a2c38a-e232-7847-a09a-f2973d194a2a",
          "kind": "Status",
          "statement": "The \u0060chat\u0060 queue\u0027s risk is **1 and 2**: the same 4 slots are used, and a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 29,
          "factId": "01a2c38a-e232-7e47-afca-84c50972fd98",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue runs on Swarm.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 30,
          "factId": "01a2c38a-e232-76ca-b352-05086ef3f7a3",
          "kind": "Design",
          "statement": "The slow work on the \u0060agent\u0060 queue is \u0060CallLlm\u0060 and tools that ingest documents.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 31,
          "factId": "01a2c38a-e232-7245-a29f-40a97bd39550",
          "kind": "Design",
          "statement": "The fast work on the \u0060agent\u0060 queue is other tools.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 32,
          "factId": "01a2c38a-e232-7d7a-a8a7-b60bcf03e71c",
          "kind": "Design",
          "statement": "The \u0060agent\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 33,
          "factId": "01a2c38a-e232-7477-9ab7-cd7cc5bf6718",
          "kind": "Status",
          "statement": "The \u0060agent\u0060 queue\u0027s risk is **1** for the model; tool calls are mixed.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 34,
          "factId": "01a2c38a-e232-751b-ad8a-4c66376d271a",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue runs on Swarm.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 35,
          "factId": "01a2c38a-e232-7aa8-b67b-b14931512e49",
          "kind": "Design",
          "statement": "The slow work on the \u0060sessions\u0060 queue is \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min).",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 36,
          "factId": "01a2c38a-e232-7ae1-8a9e-58cd8bd61fc1",
          "kind": "Design",
          "statement": "The fast work on the \u0060sessions\u0060 queue is \u0060Preflight\u0060.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 37,
          "factId": "01a2c38a-e232-7e30-9c03-3420c5d1d39c",
          "kind": "Design",
          "statement": "The \u0060sessions\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 38,
          "factId": "01a2c38a-e232-7b6e-90e4-e43ae31ba32f",
          "kind": "Status",
          "statement": "The \u0060sessions\u0060 queue\u0027s risk is low today; the preflight can load models while a benchmark holds the card (the GPU lease, below).",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 39,
          "factId": "01a2c38a-e232-71be-9774-f6531706dd35",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue runs on Swarm (model).",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 40,
          "factId": "01a2c38a-e232-725b-b044-3cbb866f6a18",
          "kind": "Design",
          "statement": "The slow work on the \u0060recall\u0060 queue is \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 41,
          "factId": "01a2c38a-e232-74e3-8ca6-49a52c52e64b",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue has no fast work.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 42,
          "factId": "01a2c38a-e232-74a5-8fba-7db0199e0c76",
          "kind": "Design",
          "statement": "The \u0060recall\u0060 queue\u0027s concurrency is **4**, sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 43,
          "factId": "01a2c38a-e232-7ad6-b498-6a1c9cce9e38",
          "kind": "Status",
          "statement": "The \u0060recall\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 44,
          "factId": "01a2c38a-e232-76f9-8bd9-2a0fbf53939b",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue runs on Swarm (model).",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 45,
          "factId": "01a2c38a-e232-7f08-8a07-57a44fa0e979",
          "kind": "Design",
          "statement": "The slow work on the \u0060evaluation\u0060 queue is an experiment\u0027s retrieval per trial (one query embedding, then the stores) and the trace retention sweep (one \u0060DELETE\u0060 batch per activity).",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 46,
          "factId": "01a2c38a-e232-7b63-8b7a-6febfe3bbc69",
          "kind": "Design",
          "statement": "The fast work on the \u0060evaluation\u0060 queue is the experiment workflow itself.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 47,
          "factId": "01a2c38a-e232-7c1e-8282-9ebadfda360c",
          "kind": "Design",
          "statement": "The \u0060evaluation\u0060 queue\u0027s concurrency is **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 48,
          "factId": "01a2c38a-e232-7aea-9daa-b2b2a9b51406",
          "kind": "Status",
          "statement": "The \u0060evaluation\u0060 queue was built on 2026-09-28.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 49,
          "factId": "01a2c38a-e232-780f-9495-a2e4e589b5b5",
          "kind": "Design",
          "statement": "The embedder\u0027s cap is shared, not set once: \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 50,
          "factId": "01a2c38a-e232-7a93-9edb-fc07dfd90237",
          "kind": "Status",
          "statement": "The embedder\u0027s shared cap is measured nowhere.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 51,
          "factId": "01a2c38a-e232-77af-8eef-96903a23c592",
          "kind": "Decision",
          "statement": "The fix for the embedder\u0027s shared cap is one embedding queue or an embedder lease, not a cap per queue.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 52,
          "factId": "01a2c38a-e232-7415-86b9-9609661a4369",
          "kind": "Design",
          "statement": "The trace retention sweep sits on \u0060evaluation\u0060 rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 53,
          "factId": "01a2c38a-e232-7880-9c9a-be55ef498690",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue runs on Swarm (ingest).",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 54,
          "factId": "01a2c38a-e232-76d8-b933-b5c1cfbb7590",
          "kind": "Design",
          "statement": "The slow work on the \u0060ingest\u0060 queue is \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 55,
          "factId": "01a2c38a-e232-7383-945d-9647873965e8",
          "kind": "Design",
          "statement": "The fast work on the \u0060ingest\u0060 queue is \u0060RememberCommand\u0060: a few Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 56,
          "factId": "01a2c38a-e232-7357-a498-3d0ab4b1722c",
          "kind": "Design",
          "statement": "The \u0060ingest\u0060 queue\u0027s concurrency is **4**.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 57,
          "factId": "01a2c38a-e232-714e-88f8-77cff219b92c",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue was built with the capacity set on 2026-09-27.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 58,
          "factId": "01a2c38a-e232-77e2-b98d-92d5ccd7015d",
          "kind": "Status",
          "statement": "The \u0060ingest\u0060 queue has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 59,
          "factId": "01a2c38a-e232-733c-9196-0f7d07d1783d",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue runs on Events.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 60,
          "factId": "01a2c38a-e232-7bee-806a-ec03324c09fe",
          "kind": "Design",
          "statement": "The slow work on the \u0060messaging\u0060 queue is **\u0060AwaitChatReply\u0060** (polls Postgres every 500 ms, up to 15 min).",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 61,
          "factId": "01a2c38a-e232-7efe-bb04-108b303758b4",
          "kind": "Design",
          "statement": "The fast work on the \u0060messaging\u0060 queue is deliveries, catch-up, and \u0060SendSessionReply\u0060.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 62,
          "factId": "01a2c38a-e232-7c36-8e85-d57d8612c7fd",
          "kind": "Design",
          "statement": "The \u0060messaging\u0060 queue\u0027s concurrency is 100.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 63,
          "factId": "01a2c38a-e232-7a7f-a771-8b7e1ed7ad26",
          "kind": "Status",
          "statement": "The \u0060messaging\u0060 queue\u0027s risk is **3**: every chat turn on a channel holds a slot for its whole reply.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 64,
          "factId": "01a2c38a-e232-7d8a-8f95-364eacd84a1a",
          "kind": "Behaviour",
          "statement": "If a hundred concurrent chats occur, the chats would take every \u0060messaging\u0060 slot, and agents\u0027 messages and catch-up would wait behind them.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 65,
          "factId": "01a2c38a-e232-76d0-9ffe-bfe52484daa7",
          "kind": "Status",
          "statement": "Workflow tasks aren\u0027t the problem anywhere because they are short, and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38a-e232-7ffb-92f6-53763c6c0c3e",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38a-e232-7807-b25b-7e5e2a214f28",
          "kind": "Decision",
          "statement": "The Embed activity was put on its own queue, \u0060projection-embed\u0060, behind \u0060Workflow.Patched\u0060, done 2026-09-27.",
          "evidence": "**Projection** (it was live): ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 1,
          "factId": "01a2c38a-e232-7bb1-af26-cee9a7355608",
          "kind": "Design",
          "statement": "The projection-embed queue is capped at the embedder\u0027s capacity by \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060, set to 2.",
          "evidence": "**Projection** (it was live): ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38a-e232-74de-b032-09d13b1db051",
          "kind": "Design",
          "statement": "The projection-embed queue covers the Embed activities for entries and facts.",
          "evidence": "**Projection** (it was live): ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "01a2c38a-e232-7b81-adee-52939bfd8cb5",
          "kind": "Rule",
          "statement": "The projection-embed queue has no schedule-to-close because it may wait behind a bulk.",
          "evidence": "**Projection** (it was live): ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "01a2c38a-e232-7f49-a071-08e0fb21fc5e",
          "kind": "Status",
          "statement": "Projection was live.",
          "evidence": "**Projection** (it was live): ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 5,
          "factId": "01a2c38a-e232-7cd6-be15-2ea91bc7a22c",
          "kind": "Decision",
          "statement": "The context sweep\u0027s batch was raised to 2,000.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 6,
          "factId": "01a2c38a-e232-707e-a387-f5e9bda13cb3",
          "kind": "Behaviour",
          "statement": "The scheduler updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 7,
          "factId": "01a2c38a-e232-7ddb-b23d-b10aa36bad1d",
          "kind": "Status",
          "statement": "The live context sweep schedule carries 2,000, checked.",
          "evidence": "~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 8,
          "factId": "01a2c38a-e232-7cc0-8c00-f62272c9b915",
          "kind": "Decision",
          "statement": "The reconcile and orphan sweeps start on the \u0060maintenance\u0060 queue, done 2026-09-27, read back from the live schedule.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 9,
          "factId": "01a2c38a-e232-7d9f-9de5-2fb625c49b54",
          "kind": "Design",
          "statement": "The reconcile and orphan sweeps start their repairs on \u0060projection\u0060 by name.",
          "evidence": "~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 10,
          "factId": "01a2c38a-e232-77b3-bed4-e12a616b1f94",
          "kind": "Intent",
          "statement": "Long term, step 1\u0027s ingestion workflow is meant to embed a source\u0027s sections in batches, not one workflow each.",
          "evidence": "long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 11,
          "factId": "01a2c38a-e232-7ecf-a364-ab68d2081c85",
          "kind": "Decision",
          "statement": "\u0060AwaitChatReply\u0060\u0027s poll was replaced with a signal: the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060; built 2026-09-27.",
          "evidence": "~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 12,
          "factId": "01a2c38a-e232-7f60-b1de-2641b5aeb298",
          "kind": "Status",
          "statement": "The Messaging signal change was built 2026-09-27 but not yet run live.",
          "evidence": "~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 13,
          "factId": "01a2c38a-e232-7aad-9384-ec410594e3e7",
          "kind": "Design",
          "statement": "The conversation workflow waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity.",
          "evidence": "~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060."
        },
        {
          "ordinal": 14,
          "factId": "01a2c38a-e232-78dc-bd41-535459af9efd",
          "kind": "Behaviour",
          "statement": "Under the Messaging signal change, no slot is held while a model writes.",
          "evidence": "No slot is held while a model writes."
        },
        {
          "ordinal": 15,
          "factId": "01a2c38a-e232-763d-82b4-2f494cf5930e",
          "kind": "Decision",
          "statement": "The chat turn stays in the chat workflow rather than a child workflow because it only had to tell its waiter.",
          "evidence": "The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 16,
          "factId": "01a2c38a-e232-7193-91bd-f84d48b374ca",
          "kind": "Design",
          "statement": "\u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title, and \u0060CallLlm\u0060 run on the \u0060model-chat\u0060 queue behind \u0060Workflow.Patched\u0060.",
          "evidence": "~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 17,
          "factId": "01a2c38a-e232-7082-8cce-2a7358c95844",
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is capped at \u0060chat-perf\u0060\u0027s 4 slots, configured by \u0060ModelQueues\u0060 and \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4.",
          "evidence": "~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 18,
          "factId": "01a2c38a-e232-7d9f-87f0-a1457c867a6f",
          "kind": "Status",
          "statement": "The chat-model calls change was done 2026-09-27 and proven live at 12:00.",
          "evidence": "~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 19,
          "factId": "01a2c38a-e232-76a2-bf9f-fd007b31d316",
          "kind": "Status",
          "statement": "The chat-model calls change was proven live with four Gateway inferences, each history recording the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060.",
          "evidence": "~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060."
        },
        {
          "ordinal": 20,
          "factId": "01a2c38a-e232-7aab-8317-4c318207eed1",
          "kind": "Design",
          "statement": "The \u0060model-chat\u0060 queue is served by one worker, composed by the Swarm Worker\u0027s host.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 21,
          "factId": "01a2c38a-e232-7971-8432-96b420c748d5",
          "kind": "Rule",
          "statement": "A queue\u0027s activities must all be registered on the worker that polls it.",
          "evidence": "One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it."
        },
        {
          "ordinal": 22,
          "factId": "01a2c38a-e232-76d5-a6d9-a519cb1dfcb8",
          "kind": "Behaviour",
          "statement": "Titles share the \u0060model-chat\u0060 queue.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 23,
          "factId": "01a2c38a-e232-7653-a2d8-04371c18d657",
          "kind": "Design",
          "statement": "A title is scheduled after its reply, so it waits behind replies on \u0060model-chat\u0060, never ahead.",
          "evidence": "Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 24,
          "factId": "01a2c38a-e232-78d6-a315-7b5db9fa9013",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait, and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 25,
          "factId": "01a2c38a-e232-7842-9301-eacda44b58d0",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 26,
          "factId": "01a2c38a-e232-7093-9623-f5018233052d",
          "kind": "Behaviour",
          "statement": "\u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps.",
          "evidence": "~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 27,
          "factId": "01a2c38a-e232-75b4-ac55-c7939f50d7dd",
          "kind": "Status",
          "statement": "The Visibility change was done 2026-09-27 and proven live.",
          "evidence": "~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now."
        },
        {
          "ordinal": 28,
          "factId": "01a2c38a-e232-7f2f-a697-629493c034db",
          "kind": "Decision",
          "statement": "\u0060continuum ops queues\u0060 and \u0060continuum ops sweep\u0060 replaced the hand-run polls.",
          "evidence": "They replaced the hand-run polls."
        },
        {
          "ordinal": 29,
          "factId": "01a2c38a-e232-7d3a-80e2-d24d2d3a95b9",
          "kind": "Design",
          "statement": "The SDK\u0027s metrics, including \u0060temporal_activity_schedule_to_start_latency\u0060, go through OpenTelemetry to the same place as the rest.",
          "evidence": "The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 30,
          "factId": "01a2c38a-e232-7720-8cf9-dc0171e50f5e",
          "kind": "Status",
          "statement": "\u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP) provides the GPU lease, done 2026-09-27 and proven live.",
          "evidence": "~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 31,
          "factId": "01a2c38a-e232-7904-88df-7bbe520ebabe",
          "kind": "Rule",
          "statement": "A load, unload, or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports the GPU busy.",
          "evidence": "~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38a-e232-7733-b87a-c5523f9e9d95",
      "sectionPath": "docs/performance/TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38a-e232-7f35-a2f7-1d3842632008",
          "kind": "Design",
          "statement": "Tristan mentions spinning up multiple workers with arguments for role etc.",
          "evidence": "**Tristan:** \u0022Or spin up multiple workers with arguments for role etc."
        },
        {
          "ordinal": 1,
          "factId": "01a2c38a-e232-7f35-8882-a4af9222ca20",
          "kind": "Design",
          "statement": "Spinning up multiple workers with arguments for role etc. makes for poor visibility from an infrastructure standpoint because everything looks like one app externally.",
          "evidence": "This makes for poor visibility from an infrastructure standpoint, it all looks like one app externally\u0022"
        },
        {
          "ordinal": 2,
          "factId": "01a2c38a-e232-7a4d-804f-c840300efd00",
          "kind": "Status",
          "statement": "The three built worker roles are \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060).",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 3,
          "factId": "01a2c38a-e232-7ff3-b381-d855230a8c17",
          "kind": "Status",
          "statement": "After the restart, every queue showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 4,
          "factId": "01a2c38a-e232-708d-aa20-cb56e2f8eb66",
          "kind": "Design",
          "statement": "The live worker roles are coarser than the five below because \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 5,
          "factId": "01a2c38a-e232-7c4a-affa-ddd16751f93b",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each start with a role naming the queues the role serves via \u0060Continuum__Worker__Roles\u0060, and each start is its own resource.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 6,
          "factId": "01a2c38a-e232-7d31-875e-a627b7de4f9e",
          "kind": "Design",
          "statement": "In the one-binary, many-roles approach, each Swarm Worker role is its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 7,
          "factId": "01a2c38a-e232-7401-b230-f2166dcd8035",
          "kind": "Design",
          "statement": "In the one-binary, many-roles approach, \u0060Continuum__Worker__Roles\u0060 names the queues a Swarm Worker role serves.",
          "evidence": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 8,
          "factId": "01a2c38a-e232-734e-b4d9-1633c4ee1bfd",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree and the traces show each workload apart, including each workload\u0027s restarts and load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 9,
          "factId": "01a2c38a-e232-794d-b660-d50e9a7f1d57",
          "kind": "Status",
          "statement": "Today the dashboard, the health tree and the traces read all workloads as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 10,
          "factId": "01a2c38a-e232-700a-8e5a-d3615d813e79",
          "kind": "Design",
          "statement": "The one-binary, many-roles approach costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 11,
          "factId": "01a2c38a-e232-708f-a875-1f5ce92f5439",
          "kind": "Design",
          "statement": "A role moves to another machine by starting the role there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 12,
          "factId": "01a2c38a-e232-7906-a7af-d7001bcc4a26",
          "kind": "Behaviour",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 13,
          "factId": "01a2c38a-e232-7f14-8fa4-b90fe57a34cd",
          "kind": "Design",
          "statement": "Queues give each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 14,
          "factId": "01a2c38a-e232-7857-8d83-e726e3405e4e",
          "kind": "Design",
          "statement": "Processes give each workload its own failure, memory and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 15,
          "factId": "01a2c38a-e232-743c-b9b6-a9c75531d289",
          "kind": "Design",
          "statement": "Under Workers, not one worker, the split follows the resources.",
          "evidence": "The split that follows the resources:"
        },
        {
          "ordinal": 16,
          "factId": "01a2c38a-e232-7815-b78c-f530a860a76c",
          "kind": "Design",
          "statement": "Model workers are one per model host\u2014the 5090 today, the laptop\u0027s GPU later\u2014running only the model-calling queues and each capped at the model\u0027s slots.",
          "evidence": "**Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 17,
          "factId": "01a2c38a-e232-7d9a-afa9-5a5135ab658e",
          "kind": "Design",
          "statement": "For model workers, adding a GPU is adding a worker.",
          "evidence": "Adding a GPU is adding a worker."
        },
        {
          "ordinal": 18,
          "factId": "01a2c38a-e232-7c6e-9783-0a6daca7fb46",
          "kind": "Design",
          "statement": "The store worker handles records, projections\u0027 writes, purges, and sweeps.",
          "evidence": "**The store worker:** records, projections\u0027 writes, purges, sweeps."
        },
        {
          "ordinal": 19,
          "factId": "01a2c38a-e232-7eb3-8be8-e6beb3b418d0",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound and uncapped.",
          "evidence": "CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 20,
          "factId": "01a2c38a-e232-739c-bd34-3c8fdb21c8e7",
          "kind": "Status",
          "statement": "The Events Worker exists.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 21,
          "factId": "01a2c38a-e232-7415-b77c-3420bda2d2b7",
          "kind": "Behaviour",
          "statement": "The Events Worker handles signals and deliveries, with no model code.",
          "evidence": "**The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 22,
          "factId": "01a2c38a-e232-70ba-90f0-6b6235526a13",
          "kind": "Design",
          "statement": "Sessions handles Claude Code turns.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 23,
          "factId": "01a2c38a-e232-724a-96d0-0ade9631c686",
          "kind": "Behaviour",
          "statement": "Claude Code turns run for minutes and spawn processes.",
          "evidence": "**Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 24,
          "factId": "01a2c38a-e232-795e-af2d-a8dc7e5c2ef4",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2c38a-e232-7c53-b72d-3b1f6f038344",
      "sectionPath": "_ref/ax/README.md \u003E README.md \u003E Quick start \u003E Run your first task",
      "content": "\u0060\u0060\u0060bash\ncurl -fsSL https://raw.githubusercontent.com/google/ax/main/examples/simple.yaml | ax create -f -\nax resume task simple-task               # new tasks start Suspended; resume schedules the actor and starts it\nax get tasks\n# NAME          ATESPACE   STATE     ACTOR         AGE\n# simple-task   default    Running   simple-task   1m\n\nax ssh simple-task -- ls -la /workspace  # poke around inside the sandbox\nax suspend task simple-task              # checkpoint and pause\nax resume task simple-task               # restart the command on the saved /workspace\n\u0060\u0060\u0060\n\nThe first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is.\n\nEvery Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060.",
      "facts": [
        {
          "ordinal": 0,
          "factId": "01a2c38a-e232-7d61-9f26-bd8886f9e7db",
          "kind": "Behaviour",
          "statement": "In the AX quick start, the first resume also waits for the workspace to initialize, cloning its git repos, so it can take a while.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 1,
          "factId": "01a2c38a-e232-77c7-8e4a-fefcde615816",
          "kind": "Behaviour",
          "statement": "In the AX quick start, if the CLI gives up first during the first resume, the task keeps coming up in the background.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 2,
          "factId": "01a2c38a-e232-7391-97fb-887be3390080",
          "kind": "Behaviour",
          "statement": "In the AX quick start, \u0060ax get tasks\u0060 tells you where the task is if the CLI gives up first during the first resume.",
          "evidence": "The first resume also waits for the workspace to initialize (cloning its git repos), so it can take a while; if the CLI gives up first, the task keeps coming up in the background \u2014 \u0060ax get tasks\u0060 tells you where it is."
        },
        {
          "ordinal": 3,
          "factId": "01a2c38a-e232-73ff-9335-57d9e52b3519",
          "kind": "Behaviour",
          "statement": "In AX, every Task runs an image pinned by digest.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        },
        {
          "ordinal": 4,
          "factId": "01a2c38a-e232-7028-9ce7-a1972c53c401",
          "kind": "Design",
          "statement": "In AX, the image every Task runs is named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060, or inherited from the Task\u0027s Workspace\u0027s \u0060spec.profile\u0060.",
          "evidence": "Every Task runs an image pinned by digest, named by \u0060spec.profile.image\u0060 or \u0060spec.profile.ateTemplate.name\u0060 or inherited from its Workspace\u0027s \u0060spec.profile\u0060."
        }
      ],
      "rejected": []
    }
  ]
}
```
