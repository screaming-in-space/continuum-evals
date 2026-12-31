Model `muse-glimmer-1.5-30b`, loaded with context 16384 and parallel 1 (lms ps); GPU 24652 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.keepModelInMemory=false, llm.load.speculativeDecoding.draftDflashSidecar=true, llm.load.speculativeDecoding.draftModel="unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf". Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":64,"min_p":0,"repeat_penalty":1,"max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 2033 | 2038 | 2061 | 2076 | 1984 | 2076 | 256 |
| Durable workflow only | 40 | 2045 | 2051 | 2085 | 2130 | 1889 | 2130 | 256 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 11 | 13 | 23 | 54 |
| % of direct | 0.6% | 0.7% | 1.1% | 2.6% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 687 | 700 | 704 |
| Durable: workflow start acknowledged | 4 | 5 | 8 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 7 | 20 | 24 |
| The inference activity | 2029 | 2067 | 2100 |
| Activity completed to workflow completed | 6 | 9 | 9 |
| Whole workflow | 2042 | 2081 | 2127 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | -9 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 2038 ms + 0.00 ms × tokens (40 runs, mean platform output 256 tokens). Answered by `muse-glimmer-1.5-30b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 13 | 47 | 92 | 6 |
| Platform overhead, % of the direct call | 0.6% | 2.3% | 4.5% | 0.3% |
| Outside the activity (client total − activity), ms | 19 | 30 | 33 | 21 |
| Inside the activity (activity − direct call), ms | -9 | 28 | 62 | -14 |

No durable workflow traces found in the dashboard for this run.
