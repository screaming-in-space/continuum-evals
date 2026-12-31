Model `muse-glimmer-1.5-30b`, loaded with context 16384 and parallel 1 (lms ps); GPU 24652 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.keepModelInMemory=false, llm.load.speculativeDecoding.draftDflashSidecar=true, llm.load.speculativeDecoding.draftModel="unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf". Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":64,"min_p":0,"repeat_penalty":1,"max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 1098 | 1198 | 1384 | 1461 | 574 | 1461 | 219 |
| Durable workflow only | 40 | 1081 | 1200 | 1456 | 1527 | 593 | 1527 | 212 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | -16 | 2 | 73 | 66 |
| % of direct | -1.5% | 0.1% | 5.3% | 4.5% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 104 | 108 | 111 |
| Durable: workflow start acknowledged | 3 | 5 | 12 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 19 | 58 |
| The inference activity | 1184 | 1393 | 1499 |
| Activity completed to workflow completed | 5 | 6 | 9 |
| Whole workflow | 1197 | 1454 | 1524 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | -15 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = -178 ms + 5.89 ms × tokens (40 runs, mean platform output 212 tokens). Answered by `muse-glimmer-1.5-30b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 29 | 127 | 197 | 13 |
| Platform overhead, % of the direct call | 2.6% | 9.9% | 14.8% | 1.9% |
| Outside the activity (client total − activity), ms | 16 | 29 | 69 | 19 |
| Inside the activity (activity − direct call), ms | 11 | 63 | 170 | -6 |

No durable workflow traces found in the dashboard for this run.
