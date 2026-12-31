Model `nvidia-nemotron-3-nano-4b`, loaded with context 16384 and parallel 1 (lms ps); GPU 6649 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":1,"top_k":0,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 200 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 200 | 461 | 455 | 543 | 581 | 362 | 631 | 66 |
| Durable workflow only | 200 | 486 | 478 | 568 | 624 | 382 | 642 | 65 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 25 | 23 | 25 | 44 |
| % of direct | 5.5% | 5.1% | 4.5% | 7.5% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 269 | 275 | 280 |
| Durable: workflow start acknowledged | 4 | 6 | 8 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 7 | 20 | 36 |
| The inference activity | 457 | 532 | 604 |
| Activity completed to workflow completed | 6 | 9 | 16 |
| Whole workflow | 473 | 554 | 618 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 3 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 272 ms + 2.84 ms × tokens (200 runs, mean platform output 65 tokens). Answered by `nvidia-nemotron-3-nano-4b` × 200.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 25 | 42 | 114 | 28 |
| Platform overhead, % of the direct call | 5.6% | 9.3% | 24.4% | 6.1% |
| Outside the activity (client total − activity), ms | 19 | 33 | 57 | 23 |
| Inside the activity (activity − direct call), ms | 4 | 13 | 16 | 5 |

No durable workflow traces found in the dashboard for this run.
