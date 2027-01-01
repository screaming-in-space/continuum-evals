Model `swift-qwen3.8-27b`, loaded with context 16384 and parallel 1 (lms ps); GPU 20894 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":20,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 336 | 337 | 346 | 349 | 320 | 349 | 51 |
| Durable workflow only | 40 | 356 | 355 | 371 | 379 | 336 | 379 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 20 | 18 | 25 | 30 |
| % of direct | 5.9% | 5.4% | 7.3% | 8.5% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 113 | 120 | 124 |
| Durable: workflow start acknowledged | 3 | 6 | 12 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 17 | 28 |
| The inference activity | 337 | 348 | 356 |
| Activity completed to workflow completed | 5 | 6 | 9 |
| Whole workflow | 352 | 366 | 374 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 0 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 337 ms + 0.00 ms × tokens (40 runs, mean platform output 51 tokens). Answered by `swift-qwen3.8-27b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 18 | 34 | 42 | 19 |
| Platform overhead, % of the direct call | 5.3% | 10.1% | 12.4% | 5.7% |
| Outside the activity (client total − activity), ms | 16 | 27 | 37 | 18 |
| Inside the activity (activity − direct call), ms | 0 | 11 | 19 | 1 |
