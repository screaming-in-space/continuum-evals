Model `nvidia-nemotron-3-nano-4b`, loaded with context 16384 and parallel 1 (lms ps); GPU 6490 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":1,"top_k":0,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 200 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 200 | 462 | 456 | 535 | 572 | 330 | 693 | 67 |
| Durable workflow only | 200 | 486 | 481 | 559 | 609 | 383 | 633 | 66 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 24 | 25 | 24 | 36 |
| % of direct | 5.2% | 5.6% | 4.6% | 6.4% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 269 | 275 | 278 |
| Durable: workflow start acknowledged | 4 | 6 | 14 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 7 | 21 | 42 |
| The inference activity | 459 | 530 | 590 |
| Activity completed to workflow completed | 6 | 8 | 15 |
| Whole workflow | 476 | 555 | 605 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 3 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 272 ms + 2.84 ms × tokens (200 runs, mean platform output 66 tokens). Answered by `nvidia-nemotron-3-nano-4b` × 200.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 24 | 42 | 55 | 27 |
| Platform overhead, % of the direct call | 5.3% | 9.6% | 12.4% | 5.9% |
| Outside the activity (client total − activity), ms | 19 | 33 | 53 | 22 |
| Inside the activity (activity − direct call), ms | 4 | 13 | 22 | 4 |

No durable workflow traces found in the dashboard for this run.
