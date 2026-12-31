# C:\GitHub\screaming-in-space\continuum-engine\context/models/suites/data/unseen-prose/TASK_QUEUES.md

- **Run** `extract-prose-gemma-4-26b-a4b-it-20261231-6-adapted` at 2026-12-31 07:42:09Z
- **Extractor** `gemma-4-26b-a4b-it`
- **Config** extract-facts/1 / fact/1 (config 0, `none`)

111 facts from 7 sections, 0 rejected.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work

1. **[Status]** The TASK_QUEUES.md document was written on 2026-09-27.
   > Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning.
2. **[Status]** The status of the TASK_QUEUES.md document is an analysis from the code and one live run.
   > **Status:** an analysis from the code and one live run.
3. **[Status]** In TASK_QUEUES.md, extraction and projection are fixed.
   > Extraction and projection are fixed (below); the rest are proposals.
4. **[Status]** In TASK_QUEUES.md, the items other than extraction and projection are proposals.
   > Extraction and projection are fixed (below); the rest are proposals.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > The three ways a queue blocks

1. **[Definition]** The runtime is oversubscribed when a worker runs up to 100 activities at once, which is the SDK's default, but a model has only a few slots.
   > 1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK's default), but a model has a few slots.
2. **[Behaviour]** When the runtime is oversubscribed, excess activities queue inside LM Studio where each activity's StartToClose is already running, causing a burst to time out and retry into the same queue.
   > The excess queues inside LM Studio, where each activity's StartToClose is already running, so a burst times out and retries into the same queue.
3. **[Rule]** Waiting belongs at Temporal, where no StartToClose runs.
   > Waiting belongs at Temporal, where no StartToClose runs.
4. **[Definition]** A FIFO backlog occurs because a task queue serves in order, causing a fast task scheduled after a burst of slow ones to wait for all of them.
   > 2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them.
5. **[Status]** Today, a FIFO backlog was found where 760 fact records were queued behind 760 extractions, resulting in no facts landing for 13 minutes.
   > Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.
6. **[Definition]** Slot starvation is when a slow activity holds one of the worker's slots for its whole run.
   > 3. **Slot starvation.** A slow activity holds one of the worker's slots for its whole run.
7. **[Behaviour]** If enough slow activities hold worker slots, fast activities on the same queue cannot get a slot.
   > Enough of them, and the fast activities on the same queue can't get one.
8. **[Design]** The ways a queue blocks are found first by looking at schedule-to-start latency per queue and the queue's backlog.
   > **Where it's found first:** schedule-to-start latency per queue, and the queue's backlog.
9. **[Status]** Today, nothing in Continuum reports schedule-to-start latency per queue or the queue's backlog.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.
10. **[Status]** The dogfood run was watched through Temporal's HTTP API by hand because Continuum does not yet report latency or backlog.
   > Nothing in Continuum reports either yet; the dogfood run was watched through Temporal's HTTP API by hand.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > Every queue, as built

1. **[Definition]** In TASK_QUEUES.md, the 'context' (extraction) queue uses Swarm as a worker and contains slow 'ExtractFacts' Lightning calls lasting 5-20 seconds or up to 5 minutes.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
2. **[Status]** Today the concurrency for the 'context' (extraction) queue is fixed at 2, whereas it was previously 100 against 1 slot.
   > | `context` (extraction) | Swarm | `ExtractFacts` (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |
3. **[Definition]** In TASK_QUEUES.md, the 'context-record' queue uses Swarm as a worker and features 'RecordFacts' as a fast task with a concurrency of 100.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
4. **[Status]** The risk for the 'context-record' queue was that records had queued behind extractions, a problem that is fixed today.
   > | `context-record` | Swarm | none | `RecordFacts` | 100 | **fixed today** (records had queued behind extractions) |
5. **[Definition]** In TASK_QUEUES.md, the 'projection' / 'projection-embed' queue uses Swarm and includes slow 'Embed' tasks and an orphan sweep of up to 10 minutes.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
6. **[Status]** The concurrency for the 'projection' / 'projection-embed' queue is 2 for embedding and 100 for the rest, which is a fix implemented today.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
7. **[Status]** While the embedder was unloaded, the ingest started 761 entry projections and 77 fact projections that subsequently failed.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
8. **[Behaviour]** When the embedder loads, retries and sweeps arrive at once and uncapped against an embedder that gains nothing from parallel requests.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
9. **[Behaviour]** Repairing the projection backlog is slow because the context sweep takes 100 per 15 minutes, requiring about 2 hours for this backlog.
   > | `projection` / `projection-embed` | Swarm | `Embed` for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |
10. **[Definition]** In TASK_QUEUES.md, the 'inference' queue uses Swarm and includes slow, streamed 'ExecuteInference' chat model calls lasting up to 5 minutes.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
11. **[Rule]** The risk for the 'inference' queue is that 'chat-perf' has only 4 slots, so a burst beyond 4 queues in LM Studio causes issues.
   > | `inference` | Swarm | `ExecuteInference` (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: `chat-perf` has 4 slots. A burst beyond 4 queues in LM Studio |
12. **[Definition]** In TASK_QUEUES.md, the 'chat' queue uses Swarm and contains slow 'GenerateResponse' and title model calls.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
13. **[Rule]** The 'chat' queue shares the same 4 slots as inference, meaning a title waits in the same line as a person's reply.
   > | `chat` | Swarm | `GenerateResponse`, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person's reply |
14. **[Definition]** In TASK_QUEUES.md, the 'agent' queue uses Swarm and includes slow 'CallLlm' tasks and tools that ingest documents.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
15. **[Rule]** The risk for the 'agent' queue is that tool calls are mixed and there is a limit of 1 for the model.
   > | `agent` | Swarm | `CallLlm`, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |
16. **[Definition]** In TASK_QUEUES.md, the 'sessions' queue uses Swarm and includes slow 'RunTurn' Claude Code CLI turns lasting up to 20 minutes.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
17. **[Status]** Today, the risk for the 'sessions' queue is low, though the preflight can load models while a benchmark holds the GPU lease.
   > | `sessions` | Swarm | `RunTurn` (a Claude Code CLI turn, up to 20 min) | `Preflight` | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |
18. **[Definition]** In TASK_QUEUES.md, the 'recall' queue uses Swarm (model) and includes slow 'RecallCommand' tasks which perform one embedding call and then access the stores.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
19. **[Design]** The 'recall' queue has a concurrency of 4, which is sized to the embedder.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
20. **[Status]** The capacity for the 'recall' queue was set on 2026-09-27.
   > | `recall` | Swarm (model) | `RecallCommand`: the bot's `/recall`, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |
21. **[Definition]** In TASK_QUEUES.md, the 'evaluation' queue uses Swarm (model) and includes slow experiment retrieval per trial and trace retention sweeps.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
22. **[Design]** The 'evaluation' queue has a concurrency of 2, sized to the embedder, and each trial's answer runs on 'model-chat' one at a time per experiment.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
23. **[Status]** The 'evaluation' queue was built on 2026-09-28.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
24. **[Design]** The embedder's cap is shared among 'projection-embed' (2), 'recall' (4), and 'evaluation' (2), in addition to every chat turn's recall which has no cap.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
25. **[Decision]** The fix for the shared embedder cap is one embedding queue or an embedder lease, rather than a cap per queue.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
26. **[Design]** The trace retention sweep resides in the 'evaluation' queue rather than on 'maintenance'.
   > | `evaluation` | Swarm (model) | an experiment's retrieval per trial (one query embedding, then the stores), the trace retention sweep (one `DELETE` batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial's answer runs on `model-chat`, one at a time per experiment | built 2026-09-28. **The embedder's cap is shared, not set once:** `projection-embed` (2, ingest role), `recall` (4) and `evaluation` (2) can reach it together, beside every chat turn's recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on `maintenance`, whose worker is built inside `Continuum.Workflows.Projection` |
27. **[Definition]** In TASK_QUEUES.md, the 'ingest' queue uses Swarm (ingest) and includes slow 'IngestCommand' tasks and fast 'RememberCommand' Postgres writes.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
28. **[Design]** The 'ingest' queue has a concurrency of 4.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
29. **[Status]** The 'ingest' queue capacity was set on 2026-09-27.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
30. **[Status]** The 'ingest' queue has no model call on it.
   > | `ingest` | Swarm (ingest) | `IngestCommand`: the bot's `/ingest`, a download and a split | `RememberCommand`: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |
31. **[Definition]** In TASK_QUEUES.md, the 'messaging' queue uses Events and includes slow 'AwaitChatReply' tasks that poll Postgres every 500 ms for up to 15 minutes.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
32. **[Rule]** The risk for the 'messaging' queue is that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and delay agents' messages and catch-up.
   > | `messaging` | Events | **`AwaitChatReply` (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, `SendSessionReply` | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents' messages and catch-up would wait behind them |
33. **[Status]** Workflow tasks are not the problem anywhere because they are short and each worker has its own pool.
   > Workflow tasks aren't the problem anywhere: they're short, and each worker has its own pool.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > The rule

1. **[Rule]** For a bounded resource, the resource sets its worker's concurrency.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
2. **[Rule]** Fast work never shares a queue with slow work.
   > **A bounded resource sets its worker's concurrency; fast work never shares a queue with slow work.**
3. **[Design]** In TASK_QUEUES.md, every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is equal to that model's slots.
   > - Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
4. **[Design]** In TASK_QUEUES.md, model slots consist of the values known by the runtime table, such as 4 for chat-perf and 1 for extraction, plus one to keep the next request ready.
   > - Every activity that calls a model runs on a queue whose `MaxConcurrentActivities` is that model's slots (the runtime table knows them: `chat-perf` 4, extraction 1, plus one to keep the next request ready).
5. **[Behaviour]** In TASK_QUEUES.md, writes, notifications, deliveries and sweeps get queues of their own, which are either uncapped or capped by their store.
   > - Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.
6. **[Rule]** In TASK_QUEUES.md, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.
   > - Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > In order

1. **[Status]** As of 2026-09-27, the `Embed` task for entries and facts is done and uses the `projection-embed` queue, which is capped at 2 concurrent embeddings via `Continuum:Projection:MaxConcurrentEmbeddings`.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
2. **[Rule]** In TASK_QUEUES.md, the `projection-embed` queue has no schedule-to-close because it may wait behind a bulk.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
3. **[Design]** In TASK_QUEUES.md, the `projection-embed` queue runs behind `Workflow.Patched`.
   > - ~~put `Embed` on its own queue, capped at the embedder's capacity~~ **done 2026-09-27:** `projection-embed`, `Continuum:Projection:MaxConcurrentEmbeddings` (2), for entries and facts, behind `Workflow.Patched`, with no schedule-to-close on it, since it may wait behind a bulk;
4. **[Status]** In TASK_QUEUES.md, the context sweep batch size is 2,000.
   > - ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
5. **[Behaviour]** In TASK_QUEUES.md, the scheduler updates an existing schedule to the current definition instead of leaving it alone so that a changed sweep reaches it.
   > - ~~raise the context sweep's batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);
6. **[Status]** In TASK_QUEUES.md, as of 2026-09-27, both the reconcile and orphan sweep schedules start their sweeps in a `maintenance` queue.
   > - ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
7. **[Behaviour]** In TASK_QUEUES.md, as of 2026-09-27, the sweeps start their repairs on `projection` by name.
   > - ~~move the reconcile and orphan sweeps to a `maintenance` queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on `projection` by name;
8. **[Intent]** In TASK_QUEUES.md, the long-term intent for step 1's ingestion workflow is to embed a source's sections in batches rather than using one workflow for each.
   > - long term: step 1's ingestion workflow embeds a source's sections in batches, not one workflow each.
9. **[Status]** In TASK_QUEUES.md, the replacement of `AwaitChatReply`'s poll with a signal was built on 2026-09-27 but is not yet run live.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
10. **[Behaviour]** In TASK_QUEUES.md, the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
11. **[Behaviour]** In TASK_QUEUES.md, the conversation workflow waits on durable timers with a 10-second typing activity between ticks.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
12. **[Behaviour]** In TASK_QUEUES.md, the conversation workflow records the reply in one short activity behind `Workflow.Patched("chat-reply-by-signal")`.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
13. **[Rule]** In TASK_QUEUES.md, no slot is held while a model writes.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
14. **[Design]** In TASK_QUEUES.md, the turn stays in the chat workflow rather than a child.
   > 2. ~~**Messaging:** replace `AwaitChatReply`'s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals `ChatReplyReady` to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind `Workflow.Patched("chat-reply-by-signal")`. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter.
15. **[Status]** In TASK_QUEUES.md, chat-model calls on a `model-chat` queue capped at 4 slots were done on 2026-09-27 and proven live at 12:00.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
16. **[Behaviour]** In TASK_QUEUES.md, `ExecuteInference`, `GenerateResponse`, the title, and `CallLlm` run on the `model-chat` queue behind `Workflow.Patched`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
17. **[Design]** In TASK_QUEUES.md, the `model-chat` queue is capped at 4 slots per `Continuum:Workers:ModelChatConcurrency`.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
18. **[Design]** In TASK_QUEUES.md, the `model-chat` queue is served by one worker composed by the Swarm Worker's host.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
19. **[Rule]** In TASK_QUEUES.md, a queue's activities must all be registered on the worker that polls it.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
20. **[Behaviour]** In TASK_QUEUES.md, a title is scheduled after its reply, so it waits behind replies and never ahead.
   > 3. ~~**Chat-model calls** on a `model-chat` queue capped at `chat-perf`'s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and `ExecuteInference` on `model-chat`): `ExecuteInference`, `GenerateResponse`, the title and `CallLlm` on `model-chat` (`ModelQueues`, `Continuum:Workers:ModelChatConcurrency`, 4), behind `Workflow.Patched`. One worker serves it, composed by the Swarm Worker's host, since a queue's activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead.
21. **[Status]** In TASK_QUEUES.md, visibility improvements were done on 2026-09-27 and proven live.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
22. **[Behaviour]** In TASK_QUEUES.md, `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait, and rates from `DescribeTaskQueue`.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
23. **[Behaviour]** In TASK_QUEUES.md, `continuum ops queues` exits 1 when work waits with nobody polling.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
24. **[Behaviour]** In TASK_QUEUES.md, `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
25. **[Behaviour]** In TASK_QUEUES.md, `continuum ops sweep` and `continuum ops queues` replaced the hand-run polls.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
26. **[Design]** In TASK_QUEUES.md, the SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest of the data.
   > 4. ~~**Visibility**~~ **done 2026-09-27, proven live:** `continuum ops queues` (and MCP `ops_status`'s `queues` scope) reads each queue's pollers, backlog, oldest wait and rates from `DescribeTaskQueue`, and exits 1 when work waits with nobody polling; `continuum ops sweep` (`ops_sweep`) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK's metrics (`temporal_activity_schedule_to_start_latency`) go through OpenTelemetry to the same place as the rest.
27. **[Status]** In TASK_QUEUES.md, the GPU lease functionality was done on 2026-09-27 and proven live.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
28. **[Design]** In TASK_QUEUES.md, `continuum lease take|release|list` (`lease_*` over MCP) are used for GPU leases.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
29. **[Rule]** In TASK_QUEUES.md, a load, unload, or restart refuses while another owner holds `gpu`.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.
30. **[Behaviour]** In TASK_QUEUES.md, the session preflight reports that the `gpu` is busy if another owner holds it.
   > 5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** `continuum lease take|release|list` (`lease_*` over MCP); a load, unload or restart refuses while another owner holds `gpu`, and the session preflight reports it busy.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > Workers, not one worker

1. **[Design]** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via `Continuum__Worker__Roles`, with each instance being its own resource.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
2. **[Design]** The resources created by the AppHost are `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, and `continuum-worker-sessions`.
   > **One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (`Continuum__Worker__Roles`), each its own resource: `continuum-worker-model-chat`, `continuum-worker-extraction`, `continuum-worker-embedding`, `continuum-worker-store`, `continuum-worker-sessions`.
3. **[Behaviour]** The dashboard, the health tree, and the traces show each workload apart, including its restarts and its load.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
4. **[Status]** Today, the dashboard, the health tree, and the traces all read as one app.
   > The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app.
5. **[Design]** Using many roles with one binary costs no new project.
   > It costs no new project, and a role moves to another machine by starting it there.
6. **[Behaviour]** In TASK_QUEUES.md, a role moves to another machine by starting it there.
   > It costs no new project, and a role moves to another machine by starting it there.
7. **[Design]** The Swarm Worker runs every queue in one process.
   > The Swarm Worker runs every queue in one process.
8. **[Behaviour]** Queues provide each workload its own slots.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
9. **[Behaviour]** Processes give each workload its own failure, memory, and scaling.
   > Queues already give each workload its own slots; processes give it its own failure, memory and scaling.
10. **[Definition]** In TASK_QUEUES.md, Model workers run only the model-calling queues, with one worker per model host.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
11. **[Status]** Today there is one Model worker per model host, such as the 5090.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
12. **[Rule]** Each Model worker is capped at its model's slots.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
13. **[Design]** In TASK_QUEUES.md, adding a GPU is adding a worker.
   > - **Model workers**, one per model host (the 5090 today, the laptop's GPU later), running only the model-calling queues, each capped at its model's slots.
14. **[Purpose]** The store worker handles records, projections' writes, purges, and sweeps.
   > - **The store worker:** records, projections' writes, purges, sweeps. CPU and I/O bound, uncapped.
15. **[Design]** The store worker is CPU and I/O bound and is uncapped.
   > - **The store worker:** records, projections' writes, purges, sweeps. CPU and I/O bound, uncapped.
16. **[Purpose]** The Events Worker handles signals and deliveries and contains no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
17. **[Status]** The Events Worker has no model code.
   > - **The Events Worker** (exists): signals and deliveries, with no model code.
18. **[Definition]** Sessions are for Claude Code turns, which run for minutes and spawn processes.
   > - **Sessions:** Claude Code turns, which run for minutes and spawn processes.
19. **[Behaviour]** Each model worker polls only the queues its model serves.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
20. **[Rule]** Each model worker polls only the queues its model serves so the runtime is never offered more than it has slots for.
   > Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from.
21. **[Status]** As of 2026-09-27, the task queues have three roles: `model` (`continuum-swarm-worker`), `ingest` (`continuum-ingest-worker`), and `sessions` (`continuum-sessions-worker`).
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
22. **[Behaviour]** After the restart, every queue in the task queues showed exactly one poller.
   > **Built 2026-09-27, proven live:** three roles, `model`, `ingest` and `sessions` (`continuum-swarm-worker`, `continuum-ingest-worker`, `continuum-sessions-worker`); after the restart every queue showed exactly one poller.
23. **[Design]** In the task queues, `model-chat` activities need the model role's registrations in the same process.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
24. **[Design]** In the task queues, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.
   > Coarser than the five below: `model-chat`'s activities need the model role's registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.

---

## TASK_QUEUES.md > Task queues: where slow work blocks fast work > What to change > To verify before relying on it

1. **[Definition]** In Task queues, task queue priority is a priority key on an activity that allows a record or a title to jump ahead in one queue.
   > - **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
2. **[Status]** Task queue priority is in newer Temporal servers and SDKs.
   > - **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
3. **[Status]** Whether the dev server and Temporalio support task queue priority is unchecked.
   > - **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.
4. **[Behaviour]** In Task queues, separate queues work today either way.
   > - **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and `Temporalio` here support it is unchecked; separate queues work today either way.

---

<!-- fact-run:json -->
```json
{
  "runId": "extract-prose-gemma-4-26b-a4b-it-20261231-6-adapted",
  "startedAt": "2026-12-31T07:42:09.2244208Z",
  "sourcePath": "C:\\GitHub\\screaming-in-space\\continuum-engine\\context/models/suites/data/unseen-prose/TASK_QUEUES.md",
  "extractor": {
    "modelKey": "gemma-4-26b-a4b-it",
    "configHash": null,
    "configVersion": 0,
    "promptVersion": "extract-facts/1",
    "schemaVersion": "fact/1"
  },
  "sections": [
    {
      "entryId": "01a2cb0c-954b-7acd-9582-f2b06ce631f1",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work",
      "content": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning. The user: \u0022Analyze any other room\nfor improvement on task queues getting blocked by slow activities. This is a common recurrence that I wish you were\nproactive about like I am\u0022, and \u0022Not everything needs to be a single worker\u0022.\n\n**Status:** an analysis from the code and one live run. Extraction and projection are fixed (below); the rest are\nproposals.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The TASK_QUEUES.md document was written on 2026-09-27.",
          "evidence": "Written 2026-09-27, after the fact-extraction dogfood run hit it twice in one morning."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The status of the TASK_QUEUES.md document is an analysis from the code and one live run.",
          "evidence": "**Status:** an analysis from the code and one live run."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, extraction and projection are fixed.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, the items other than extraction and projection are proposals.",
          "evidence": "Extraction and projection are fixed (below); the rest are proposals."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0c-954b-71af-b00c-e9d99e729986",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E The three ways a queue blocks",
      "content": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a\n   few slots. The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst\n   times out and retries into the same queue. Waiting belongs at Temporal, where no StartToClose runs.\n2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of\n   them. Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes.\n3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run. Enough of them, and the fast\n   activities on the same queue can\u0027t get one.\n\n**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog. Nothing in Continuum reports\neither yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "The runtime is oversubscribed when a worker runs up to 100 activities at once, which is the SDK\u0027s default, but a model has only a few slots.",
          "evidence": "1. **The runtime is oversubscribed.** A worker runs up to 100 activities at once (the SDK\u0027s default), but a model has a few slots."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the runtime is oversubscribed, excess activities queue inside LM Studio where each activity\u0027s StartToClose is already running, causing a burst to time out and retry into the same queue.",
          "evidence": "The excess queues inside LM Studio, where each activity\u0027s StartToClose is already running, so a burst times out and retries into the same queue."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Waiting belongs at Temporal, where no StartToClose runs.",
          "evidence": "Waiting belongs at Temporal, where no StartToClose runs."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "A FIFO backlog occurs because a task queue serves in order, causing a fast task scheduled after a burst of slow ones to wait for all of them.",
          "evidence": "2. **FIFO backlog.** A task queue serves in order, so a fast task scheduled after a burst of slow ones waits for all of them."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today, a FIFO backlog was found where 760 fact records were queued behind 760 extractions, resulting in no facts landing for 13 minutes.",
          "evidence": "Found today: 760 fact records queued behind 760 extractions, and no fact landed for 13 minutes."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Slot starvation is when a slow activity holds one of the worker\u0027s slots for its whole run.",
          "evidence": "3. **Slot starvation.** A slow activity holds one of the worker\u0027s slots for its whole run."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "If enough slow activities hold worker slots, fast activities on the same queue cannot get a slot.",
          "evidence": "Enough of them, and the fast activities on the same queue can\u0027t get one."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The ways a queue blocks are found first by looking at schedule-to-start latency per queue and the queue\u0027s backlog.",
          "evidence": "**Where it\u0027s found first:** schedule-to-start latency per queue, and the queue\u0027s backlog."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today, nothing in Continuum reports schedule-to-start latency per queue or the queue\u0027s backlog.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The dogfood run was watched through Temporal\u0027s HTTP API by hand because Continuum does not yet report latency or backlog.",
          "evidence": "Nothing in Continuum reports either yet; the dogfood run was watched through Temporal\u0027s HTTP API by hand."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0c-954b-7091-bf6d-2eca1f8fa02e",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E Every queue, as built",
      "content": "| Queue | Worker | Slow | Fast | Concurrency | Risk |\n|---|---|---|---|---|---|\n| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |\n| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |\n| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |\n| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |\n| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |\n| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |\n| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |\n| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |\n| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |\n| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |\n| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |\n\nWorkflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027context\u0027 (extraction) queue uses Swarm as a worker and contains slow \u0027ExtractFacts\u0027 Lightning calls lasting 5-20 seconds or up to 5 minutes.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today the concurrency for the \u0027context\u0027 (extraction) queue is fixed at 2, whereas it was previously 100 against 1 slot.",
          "evidence": "| \u0060context\u0060 (extraction) | Swarm | \u0060ExtractFacts\u0060 (a Lightning call, 5-20 s, up to 5 min) | none now | **2** (fixed today; was 100 against 1 slot) | fixed |"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027context-record\u0027 queue uses Swarm as a worker and features \u0027RecordFacts\u0027 as a fast task with a concurrency of 100.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The risk for the \u0027context-record\u0027 queue was that records had queued behind extractions, a problem that is fixed today.",
          "evidence": "| \u0060context-record\u0060 | Swarm | none | \u0060RecordFacts\u0060 | 100 | **fixed today** (records had queued behind extractions) |"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027projection\u0027 / \u0027projection-embed\u0027 queue uses Swarm and includes slow \u0027Embed\u0027 tasks and an orphan sweep of up to 10 minutes.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The concurrency for the \u0027projection\u0027 / \u0027projection-embed\u0027 queue is 2 for embedding and 100 for the rest, which is a fix implemented today.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "While the embedder was unloaded, the ingest started 761 entry projections and 77 fact projections that subsequently failed.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "When the embedder loads, retries and sweeps arrive at once and uncapped against an embedder that gains nothing from parallel requests.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Repairing the projection backlog is slow because the context sweep takes 100 per 15 minutes, requiring about 2 hours for this backlog.",
          "evidence": "| \u0060projection\u0060 / \u0060projection-embed\u0060 | Swarm | \u0060Embed\u0060 for entries and facts (the embedder, compute-bound); the orphan sweep (up to 10 min) | Qdrant and FalkorDB writes, marking projected, the drift query | **2 for embedding** (fixed today), 100 for the rest | **fixed today, found live**: 761 entry projections and 77 fact projections were started by the ingest while the embedder was unloaded; 761 have failed, and when it loads, the retries and the sweeps all arrive at once, uncapped, against an embedder that gains nothing from parallel requests. The sweeps wait behind the bulk. Repair is slow: the context sweep takes 100 per 15 minutes, so about 2 hours for this backlog |"
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027inference\u0027 queue uses Swarm and includes slow, streamed \u0027ExecuteInference\u0027 chat model calls lasting up to 5 minutes.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The risk for the \u0027inference\u0027 queue is that \u0027chat-perf\u0027 has only 4 slots, so a burst beyond 4 queues in LM Studio causes issues.",
          "evidence": "| \u0060inference\u0060 | Swarm | \u0060ExecuteInference\u0060 (the chat model, streamed, up to 5 min) | none (the rest are local activities) | 100 | **1**: \u0060chat-perf\u0060 has 4 slots. A burst beyond 4 queues in LM Studio |"
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027chat\u0027 queue uses Swarm and contains slow \u0027GenerateResponse\u0027 and title model calls.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The \u0027chat\u0027 queue shares the same 4 slots as inference, meaning a title waits in the same line as a person\u0027s reply.",
          "evidence": "| \u0060chat\u0060 | Swarm | \u0060GenerateResponse\u0060, and the title (both model calls) | purge activities | 100 | **1 and 2**: the same 4 slots; a title waits in the same line as a person\u0027s reply |"
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027agent\u0027 queue uses Swarm and includes slow \u0027CallLlm\u0027 tasks and tools that ingest documents.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The risk for the \u0027agent\u0027 queue is that tool calls are mixed and there is a limit of 1 for the model.",
          "evidence": "| \u0060agent\u0060 | Swarm | \u0060CallLlm\u0060, and tools that ingest documents | other tools | 100 | **1** for the model; tool calls are mixed |"
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027sessions\u0027 queue uses Swarm and includes slow \u0027RunTurn\u0027 Claude Code CLI turns lasting up to 20 minutes.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today, the risk for the \u0027sessions\u0027 queue is low, though the preflight can load models while a benchmark holds the GPU lease.",
          "evidence": "| \u0060sessions\u0060 | Swarm | \u0060RunTurn\u0060 (a Claude Code CLI turn, up to 20 min) | \u0060Preflight\u0060 | 100 | low today; the preflight can load models while a benchmark holds the card (the GPU lease, below) |"
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027recall\u0027 queue uses Swarm (model) and includes slow \u0027RecallCommand\u0027 tasks which perform one embedding call and then access the stores.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0027recall\u0027 queue has a concurrency of 4, which is sized to the embedder.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The capacity for the \u0027recall\u0027 queue was set on 2026-09-27.",
          "evidence": "| \u0060recall\u0060 | Swarm (model) | \u0060RecallCommand\u0060: the bot\u0027s \u0060/recall\u0060, one embedding call then the stores | none | **4**, sized to the embedder | built with the capacity set (2026-09-27) |"
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027evaluation\u0027 queue uses Swarm (model) and includes slow experiment retrieval per trial and trace retention sweeps.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0027evaluation\u0027 queue has a concurrency of 2, sized to the embedder, and each trial\u0027s answer runs on \u0027model-chat\u0027 one at a time per experiment.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0027evaluation\u0027 queue was built on 2026-09-28.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The embedder\u0027s cap is shared among \u0027projection-embed\u0027 (2), \u0027recall\u0027 (4), and \u0027evaluation\u0027 (2), in addition to every chat turn\u0027s recall which has no cap.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Decision",
          "statement": "The fix for the shared embedder cap is one embedding queue or an embedder lease, rather than a cap per queue.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The trace retention sweep resides in the \u0027evaluation\u0027 queue rather than on \u0027maintenance\u0027.",
          "evidence": "| \u0060evaluation\u0060 | Swarm (model) | an experiment\u0027s retrieval per trial (one query embedding, then the stores), the trace retention sweep (one \u0060DELETE\u0060 batch per activity) | the experiment workflow itself | **2**, sized to the embedder; each trial\u0027s answer runs on \u0060model-chat\u0060, one at a time per experiment | built 2026-09-28. **The embedder\u0027s cap is shared, not set once:** \u0060projection-embed\u0060 (2, ingest role), \u0060recall\u0060 (4) and \u0060evaluation\u0060 (2) can reach it together, beside every chat turn\u0027s recall, which has no cap of its own. Measured nowhere; the fix is one embedding queue or an embedder lease, not a cap per queue. The retention sweep sits here rather than on \u0060maintenance\u0060, whose worker is built inside \u0060Continuum.Workflows.Projection\u0060 |"
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027ingest\u0027 queue uses Swarm (ingest) and includes slow \u0027IngestCommand\u0027 tasks and fast \u0027RememberCommand\u0027 Postgres writes.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The \u0027ingest\u0027 queue has a concurrency of 4.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0027ingest\u0027 queue capacity was set on 2026-09-27.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The \u0027ingest\u0027 queue has no model call on it.",
          "evidence": "| \u0060ingest\u0060 | Swarm (ingest) | \u0060IngestCommand\u0060: the bot\u0027s \u0060/ingest\u0060, a download and a split | \u0060RememberCommand\u0060: a few Postgres writes | **4** | built with the capacity set (2026-09-27); no model call on it |"
        },
        {
          "ordinal": 31,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, the \u0027messaging\u0027 queue uses Events and includes slow \u0027AwaitChatReply\u0027 tasks that poll Postgres every 500 ms for up to 15 minutes.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 32,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "The risk for the \u0027messaging\u0027 queue is that every chat turn on a channel holds a slot for its whole reply, so a hundred concurrent chats would take every slot and delay agents\u0027 messages and catch-up.",
          "evidence": "| \u0060messaging\u0060 | Events | **\u0060AwaitChatReply\u0060 (polls Postgres every 500 ms, up to 15 min)** | deliveries, catch-up, \u0060SendSessionReply\u0060 | 100 | **3**: every chat turn on a channel holds a slot for its whole reply. A hundred concurrent chats would take every slot, and agents\u0027 messages and catch-up would wait behind them |"
        },
        {
          "ordinal": 33,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Workflow tasks are not the problem anywhere because they are short and each worker has its own pool.",
          "evidence": "Workflow tasks aren\u0027t the problem anywhere: they\u0027re short, and each worker has its own pool."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0c-954b-73f3-89ce-24b1614b3b3a",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E The rule",
      "content": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**\n- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the\n  runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready).\n- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store.\n- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "For a bounded resource, the resource sets its worker\u0027s concurrency.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Fast work never shares a queue with slow work.",
          "evidence": "**A bounded resource sets its worker\u0027s concurrency; fast work never shares a queue with slow work.**"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is equal to that model\u0027s slots.",
          "evidence": "- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, model slots consist of the values known by the runtime table, such as 4 for chat-perf and 1 for extraction, plus one to keep the next request ready.",
          "evidence": "- Every activity that calls a model runs on a queue whose \u0060MaxConcurrentActivities\u0060 is that model\u0027s slots (the runtime table knows them: \u0060chat-perf\u0060 4, extraction 1, plus one to keep the next request ready)."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, writes, notifications, deliveries and sweeps get queues of their own, which are either uncapped or capped by their store.",
          "evidence": "- Writes, notifications, deliveries and sweeps get queues of their own, uncapped or capped by their store."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In TASK_QUEUES.md, anything that waits for something else, such as a chat reply or a person, waits by signal and never by holding a slot.",
          "evidence": "- Anything that waits for something else (a chat reply, a person) waits by signal, never by holding a slot."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0c-954b-7077-b30e-5794e4bc51bd",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E In order",
      "content": "1. **Projection** (it was live):\n   - ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060,\n     \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no\n     schedule-to-close on it, since it may wait behind a bulk;\n   - ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the\n     current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries\n     2,000);\n   - ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their\n     sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;\n   - long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each.\n2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn\n   signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a\n   10-second typing activity between ticks, then records the reply in one short activity, behind\n   \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat\n   workflow rather than a child: it only had to tell its waiter.\n3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live\n   at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060\n   (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed\n   by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles\n   share it: a title is scheduled after its reply, so it waits behind replies, never ahead.\n4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope)\n   reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with\n   nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s\n   metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest.\n5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load,\n   unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "As of 2026-09-27, the \u0060Embed\u0060 task for entries and facts is done and uses the \u0060projection-embed\u0060 queue, which is capped at 2 concurrent embeddings via \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In TASK_QUEUES.md, the \u0060projection-embed\u0060 queue has no schedule-to-close because it may wait behind a bulk.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, the \u0060projection-embed\u0060 queue runs behind \u0060Workflow.Patched\u0060.",
          "evidence": "- ~~put \u0060Embed\u0060 on its own queue, capped at the embedder\u0027s capacity~~ **done 2026-09-27:** \u0060projection-embed\u0060, \u0060Continuum:Projection:MaxConcurrentEmbeddings\u0060 (2), for entries and facts, behind \u0060Workflow.Patched\u0060, with no schedule-to-close on it, since it may wait behind a bulk;"
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, the context sweep batch size is 2,000.",
          "evidence": "- ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, the scheduler updates an existing schedule to the current definition instead of leaving it alone so that a changed sweep reaches it.",
          "evidence": "- ~~raise the context sweep\u0027s batch~~ **done:** 2,000, and the scheduler now updates an existing schedule to the current definition instead of leaving it alone, so a changed sweep reaches it (checked: the live schedule carries 2,000);"
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, as of 2026-09-27, both the reconcile and orphan sweep schedules start their sweeps in a \u0060maintenance\u0060 queue.",
          "evidence": "- ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, as of 2026-09-27, the sweeps start their repairs on \u0060projection\u0060 by name.",
          "evidence": "- ~~move the reconcile and orphan sweeps to a \u0060maintenance\u0060 queue~~ **done 2026-09-27:** both schedules start their sweeps there (read back from the live schedule), and the sweeps start their repairs on \u0060projection\u0060 by name;"
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Intent",
          "statement": "In TASK_QUEUES.md, the long-term intent for step 1\u0027s ingestion workflow is to embed a source\u0027s sections in batches rather than using one workflow for each.",
          "evidence": "- long term: step 1\u0027s ingestion workflow embeds a source\u0027s sections in batches, not one workflow each."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, the replacement of \u0060AwaitChatReply\u0060\u0027s poll with a signal was built on 2026-09-27 but is not yet run live.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, the conversation workflow waits on durable timers with a 10-second typing activity between ticks.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, the conversation workflow records the reply in one short activity behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In TASK_QUEUES.md, no slot is held while a model writes.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, the turn stays in the chat workflow rather than a child.",
          "evidence": "2. ~~**Messaging:** replace \u0060AwaitChatReply\u0060\u0027s poll with a signal~~ **built 2026-09-27, not yet run live:** the chat turn signals \u0060ChatReplyReady\u0060 to the conversation workflow named in its prompt, which waits on durable timers with a 10-second typing activity between ticks, then records the reply in one short activity, behind \u0060Workflow.Patched(\u0022chat-reply-by-signal\u0022)\u0060. No slot is held while a model writes. The turn stays in the chat workflow rather than a child: it only had to tell its waiter."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, chat-model calls on a \u0060model-chat\u0060 queue capped at 4 slots were done on 2026-09-27 and proven live at 12:00.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title, and \u0060CallLlm\u0060 run on the \u0060model-chat\u0060 queue behind \u0060Workflow.Patched\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, the \u0060model-chat\u0060 queue is capped at 4 slots per \u0060Continuum:Workers:ModelChatConcurrency\u0060.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, the \u0060model-chat\u0060 queue is served by one worker composed by the Swarm Worker\u0027s host.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In TASK_QUEUES.md, a queue\u0027s activities must all be registered on the worker that polls it.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, a title is scheduled after its reply, so it waits behind replies and never ahead.",
          "evidence": "3. ~~**Chat-model calls** on a \u0060model-chat\u0060 queue capped at \u0060chat-perf\u0060\u0027s 4 slots~~ **done 2026-09-27, proven live at 12:00** (four Gateway inferences; each history records the patch and \u0060ExecuteInference\u0060 on \u0060model-chat\u0060): \u0060ExecuteInference\u0060, \u0060GenerateResponse\u0060, the title and \u0060CallLlm\u0060 on \u0060model-chat\u0060 (\u0060ModelQueues\u0060, \u0060Continuum:Workers:ModelChatConcurrency\u0060, 4), behind \u0060Workflow.Patched\u0060. One worker serves it, composed by the Swarm Worker\u0027s host, since a queue\u0027s activities must all be registered on the worker that polls it. Titles share it: a title is scheduled after its reply, so it waits behind replies, never ahead."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, visibility improvements were done on 2026-09-27 and proven live.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait, and rates from \u0060DescribeTaskQueue\u0060.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, \u0060continuum ops queues\u0060 exits 1 when work waits with nobody polling.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 25,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, \u0060continuum ops sweep\u0060 and \u0060continuum ops queues\u0060 replaced the hand-run polls.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 26,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, the SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest of the data.",
          "evidence": "4. ~~**Visibility**~~ **done 2026-09-27, proven live:** \u0060continuum ops queues\u0060 (and MCP \u0060ops_status\u0060\u0027s \u0060queues\u0060 scope) reads each queue\u0027s pollers, backlog, oldest wait and rates from \u0060DescribeTaskQueue\u0060, and exits 1 when work waits with nobody polling; \u0060continuum ops sweep\u0060 (\u0060ops_sweep\u0060) runs the reconcile sweeps now. They replaced the hand-run polls. The SDK\u0027s metrics (\u0060temporal_activity_schedule_to_start_latency\u0060) go through OpenTelemetry to the same place as the rest."
        },
        {
          "ordinal": 27,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "In TASK_QUEUES.md, the GPU lease functionality was done on 2026-09-27 and proven live.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 28,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP) are used for GPU leases.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 29,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "In TASK_QUEUES.md, a load, unload, or restart refuses while another owner holds \u0060gpu\u0060.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        },
        {
          "ordinal": 30,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, the session preflight reports that the \u0060gpu\u0060 is busy if another owner holds it.",
          "evidence": "5. ~~**A GPU lease**~~ **done 2026-09-27, proven live:** \u0060continuum lease take|release|list\u0060 (\u0060lease_*\u0060 over MCP); a load, unload or restart refuses while another owner holds \u0060gpu\u0060, and the session preflight reports it busy."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0c-954b-7b2f-9b5e-a72d3d78ab04",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E Workers, not one worker",
      "content": "\u003E **Tristan:** \u0022Or spin up multiple workers with arguments for role etc. This makes for poor visibility from an\n\u003E infrastructure standpoint, it all looks like one app externally\u0022\n\n**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060,\n\u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller. Coarser\nthan the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction\nwith its records and embedding shares the ingest role until a second model host makes the split worth it.\n\n**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it\nserves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060,\n\u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060.\nThe dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today\nthey all read as one app. It costs no new project, and a role moves to another machine by starting it there.\n\nThe Swarm Worker runs every queue in one process. Queues already give each workload its own slots; processes give it\nits own failure, memory and scaling. The split that follows the resources:\n- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling\n  queues, each capped at its model\u0027s slots. Adding a GPU is adding a worker.\n- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped.\n- **The Events Worker** (exists): signals and deliveries, with no model code.\n- **Sessions:** Claude Code turns, which run for minutes and spawn processes.\n\nEach model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots\nfor, wherever the work comes from.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves via \u0060Continuum__Worker__Roles\u0060, with each instance being its own resource.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The resources created by the AppHost are \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, and \u0060continuum-worker-sessions\u0060.",
          "evidence": "**One binary, many roles.** The AppHost starts the Swarm Worker several times, each with a role naming the queues it serves (\u0060Continuum__Worker__Roles\u0060), each its own resource: \u0060continuum-worker-model-chat\u0060, \u0060continuum-worker-extraction\u0060, \u0060continuum-worker-embedding\u0060, \u0060continuum-worker-store\u0060, \u0060continuum-worker-sessions\u0060."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "The dashboard, the health tree, and the traces show each workload apart, including its restarts and its load.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today, the dashboard, the health tree, and the traces all read as one app.",
          "evidence": "The dashboard, the health tree and the traces then show each workload apart, its restarts and its load, where today they all read as one app."
        },
        {
          "ordinal": 5,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "Using many roles with one binary costs no new project.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 6,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In TASK_QUEUES.md, a role moves to another machine by starting it there.",
          "evidence": "It costs no new project, and a role moves to another machine by starting it there."
        },
        {
          "ordinal": 7,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The Swarm Worker runs every queue in one process.",
          "evidence": "The Swarm Worker runs every queue in one process."
        },
        {
          "ordinal": 8,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Queues provide each workload its own slots.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 9,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Processes give each workload its own failure, memory, and scaling.",
          "evidence": "Queues already give each workload its own slots; processes give it its own failure, memory and scaling."
        },
        {
          "ordinal": 10,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In TASK_QUEUES.md, Model workers run only the model-calling queues, with one worker per model host.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 11,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Today there is one Model worker per model host, such as the 5090.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 12,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Each Model worker is capped at its model\u0027s slots.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 13,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In TASK_QUEUES.md, adding a GPU is adding a worker.",
          "evidence": "- **Model workers**, one per model host (the 5090 today, the laptop\u0027s GPU later), running only the model-calling queues, each capped at its model\u0027s slots."
        },
        {
          "ordinal": 14,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The store worker handles records, projections\u0027 writes, purges, and sweeps.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 15,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "The store worker is CPU and I/O bound and is uncapped.",
          "evidence": "- **The store worker:** records, projections\u0027 writes, purges, sweeps. CPU and I/O bound, uncapped."
        },
        {
          "ordinal": 16,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Purpose",
          "statement": "The Events Worker handles signals and deliveries and contains no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 17,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "The Events Worker has no model code.",
          "evidence": "- **The Events Worker** (exists): signals and deliveries, with no model code."
        },
        {
          "ordinal": 18,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "Sessions are for Claude Code turns, which run for minutes and spawn processes.",
          "evidence": "- **Sessions:** Claude Code turns, which run for minutes and spawn processes."
        },
        {
          "ordinal": 19,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "Each model worker polls only the queues its model serves.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 20,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Rule",
          "statement": "Each model worker polls only the queues its model serves so the runtime is never offered more than it has slots for.",
          "evidence": "Each model worker then polls only the queues its model serves, so the runtime is never offered more than it has slots for, wherever the work comes from."
        },
        {
          "ordinal": 21,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "As of 2026-09-27, the task queues have three roles: \u0060model\u0060 (\u0060continuum-swarm-worker\u0060), \u0060ingest\u0060 (\u0060continuum-ingest-worker\u0060), and \u0060sessions\u0060 (\u0060continuum-sessions-worker\u0060).",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 22,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "After the restart, every queue in the task queues showed exactly one poller.",
          "evidence": "**Built 2026-09-27, proven live:** three roles, \u0060model\u0060, \u0060ingest\u0060 and \u0060sessions\u0060 (\u0060continuum-swarm-worker\u0060, \u0060continuum-ingest-worker\u0060, \u0060continuum-sessions-worker\u0060); after the restart every queue showed exactly one poller."
        },
        {
          "ordinal": 23,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the task queues, \u0060model-chat\u0060 activities need the model role\u0027s registrations in the same process.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        },
        {
          "ordinal": 24,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Design",
          "statement": "In the task queues, extraction with its records and embedding shares the ingest role until a second model host makes the split worth it.",
          "evidence": "Coarser than the five below: \u0060model-chat\u0060\u0027s activities need the model role\u0027s registrations in the same process, and extraction with its records and embedding shares the ingest role until a second model host makes the split worth it."
        }
      ],
      "rejected": []
    },
    {
      "entryId": "01a2cb0c-954b-7597-bbab-3711a437a0af",
      "sectionPath": "TASK_QUEUES.md \u003E Task queues: where slow work blocks fast work \u003E What to change \u003E To verify before relying on it",
      "content": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer\n  Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work\n  today either way.",
      "facts": [
        {
          "ordinal": 1,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Definition",
          "statement": "In Task queues, task queue priority is a priority key on an activity that allows a record or a title to jump ahead in one queue.",
          "evidence": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 2,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Task queue priority is in newer Temporal servers and SDKs.",
          "evidence": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 3,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Status",
          "statement": "Whether the dev server and Temporalio support task queue priority is unchecked.",
          "evidence": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        },
        {
          "ordinal": 4,
          "factId": "00000000-0000-0000-0000-000000000000",
          "kind": "Behaviour",
          "statement": "In Task queues, separate queues work today either way.",
          "evidence": "- **Task queue priority** (a priority key on an activity, so a record or a title jumps ahead in one queue) is in newer Temporal servers and SDKs. Whether the dev server and \u0060Temporalio\u0060 here support it is unchecked; separate queues work today either way."
        }
      ],
      "rejected": []
    }
  ]
}
```
