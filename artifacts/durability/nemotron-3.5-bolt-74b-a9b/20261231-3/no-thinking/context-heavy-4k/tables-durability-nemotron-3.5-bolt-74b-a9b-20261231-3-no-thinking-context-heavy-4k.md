Model `nvidia-nemotron-3.5-bolt-74b-a9b`, loaded with context 16384 and parallel 1 (lms ps); GPU 28458 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.speculativeDecoding.draftDflashSidecar=true, llm.load.speculativeDecoding.draftModel="unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf". Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":0,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 1519 | 1499 | 1619 | 1735 | 1423 | 1735 | 72 |
| Durable workflow only | 40 | 1549 | 1527 | 1662 | 1743 | 1469 | 1743 | 73 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 30 | 29 | 43 | 8 |
| % of direct | 2.0% | 1.9% | 2.7% | 0.5% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 1144 | 1162 | 1169 |
| Durable: workflow start acknowledged | 4 | 6 | 8 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 8 | 20 | 33 |
| The inference activity | 1510 | 1645 | 1712 |
| Activity completed to workflow completed | 6 | 7 | 9 |
| Whole workflow | 1522 | 1657 | 1726 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 12 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 1075 ms + 6.09 ms × tokens (40 runs, mean platform output 73 tokens). Answered by `nvidia-nemotron-3.5-bolt-74b-a9b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 21 | 67 | 136 | 26 |
| Platform overhead, % of the direct call | 1.4% | 4.5% | 8.9% | 1.7% |
| Outside the activity (client total − activity), ms | 19 | 32 | 44 | 22 |
| Inside the activity (activity − direct call), ms | 3 | 47 | 114 | 4 |

No durable workflow traces found in the dashboard for this run.
