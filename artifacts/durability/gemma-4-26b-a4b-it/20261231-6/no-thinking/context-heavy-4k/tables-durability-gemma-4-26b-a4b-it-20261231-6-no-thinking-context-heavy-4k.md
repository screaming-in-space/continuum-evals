Model `gemma-4-26b-a4b-it`, loaded with context 16384 and parallel 1 (lms ps); GPU 22737 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":64,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 605 | 605 | 624 | 628 | 575 | 628 | 56 |
| Durable workflow only | 40 | 626 | 627 | 651 | 672 | 579 | 672 | 55 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 21 | 23 | 27 | 44 |
| % of direct | 3.5% | 3.7% | 4.3% | 6.9% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 372 | 384 | 385 |
| Durable: workflow start acknowledged | 4 | 6 | 14 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 7 | 20 | 24 |
| The inference activity | 604 | 627 | 653 |
| Activity completed to workflow completed | 6 | 8 | 9 |
| Whole workflow | 623 | 646 | 666 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | -1 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 395 ms + 3.73 ms × tokens (40 runs, mean platform output 55 tokens). Answered by `gemma-4-26b-a4b-it` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 23 | 45 | 61 | 26 |
| Platform overhead, % of the direct call | 3.8% | 7.6% | 9.9% | 4.4% |
| Outside the activity (client total − activity), ms | 18 | 34 | 39 | 22 |
| Inside the activity (activity − direct call), ms | 4 | 11 | 42 | 5 |

No durable workflow traces found in the dashboard for this run.
