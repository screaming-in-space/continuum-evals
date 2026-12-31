Model `nvidia-nemotron-3.5-lightning-30b-a3b`, loaded with context 16384 and parallel 1 (lms ps); GPU 28264 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=false, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":0.2,"top_p":0.95,"top_k":0,"min_p":0.01,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 675 | 678 | 742 | 750 | 590 | 750 | 70 |
| Durable workflow only | 40 | 710 | 706 | 763 | 814 | 622 | 814 | 72 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 36 | 28 | 21 | 65 |
| % of direct | 5.3% | 4.1% | 2.9% | 8.6% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 433 | 462 | 472 |
| Durable: workflow start acknowledged | 4 | 5 | 7 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 7 | 21 | 21 |
| The inference activity | 689 | 739 | 795 |
| Activity completed to workflow completed | 6 | 9 | 18 |
| Whole workflow | 701 | 752 | 809 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 11 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 426 ms + 3.42 ms × tokens (40 runs, mean platform output 72 tokens). Answered by `nvidia-nemotron-3.5-lightning-30b-a3b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 32 | 84 | 88 | 39 |
| Platform overhead, % of the direct call | 4.8% | 12.8% | 12.9% | 5.9% |
| Outside the activity (client total − activity), ms | 18 | 33 | 33 | 21 |
| Inside the activity (activity − direct call), ms | 12 | 55 | 57 | 18 |

No durable workflow traces found in the dashboard for this run.
