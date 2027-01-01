Model `swift-qwen3.8-27b`, loaded with context 16384 and parallel 1 (lms ps); GPU 20894 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":20,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 1524 | 1523 | 1539 | 1545 | 1504 | 1545 | 62 |
| Durable workflow only | 40 | 1552 | 1549 | 1574 | 1581 | 1521 | 1581 | 61 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 27 | 27 | 35 | 36 |
| % of direct | 1.8% | 1.7% | 2.3% | 2.3% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 1123 | 1130 | 1130 |
| Durable: workflow start acknowledged | 4 | 6 | 17 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 8 | 26 | 38 |
| The inference activity | 1526 | 1542 | 1547 |
| Activity completed to workflow completed | 6 | 8 | 11 |
| Whole workflow | 1543 | 1568 | 1574 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 3 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 1417 ms + 1.74 ms × tokens (40 runs, mean platform output 61 tokens). Answered by `swift-qwen3.8-27b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 26 | 51 | 59 | 27 |
| Platform overhead, % of the direct call | 1.7% | 3.4% | 3.9% | 1.8% |
| Outside the activity (client total − activity), ms | 21 | 38 | 56 | 24 |
| Inside the activity (activity − direct call), ms | 3 | 14 | 20 | 3 |
