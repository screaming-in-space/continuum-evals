Model `gemma-4-26b-a4b-it`, loaded with context 16384 and parallel 1 (lms ps); GPU 22735 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":64,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 236 | 236 | 240 | 240 | 233 | 240 | 51 |
| Durable workflow only | 40 | 259 | 257 | 273 | 294 | 249 | 294 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 22 | 21 | 33 | 54 |
| % of direct | 9.5% | 8.8% | 13.7% | 22.5% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 38 | 40 | 41 |
| Durable: workflow start acknowledged | 3 | 5 | 6 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 19 | 44 |
| The inference activity | 239 | 244 | 247 |
| Activity completed to workflow completed | 5 | 6 | 7 |
| Whole workflow | 252 | 267 | 289 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 3 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 236 ms + 0.00 ms × tokens (40 runs, mean platform output 51 tokens). Answered by `gemma-4-26b-a4b-it` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 21 | 36 | 57 | 23 |
| Platform overhead, % of the direct call | 8.8% | 15.3% | 24.2% | 9.5% |
| Outside the activity (client total − activity), ms | 16 | 28 | 55 | 19 |
| Inside the activity (activity − direct call), ms | 3 | 7 | 10 | 3 |

No durable workflow traces found in the dashboard for this run.
