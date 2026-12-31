Model `nvidia-nemotron-3.5-bolt-74b-a9b`, loaded with context 16384 and parallel 1 (lms ps); GPU 28446 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.speculativeDecoding.draftDflashSidecar=true, llm.load.speculativeDecoding.draftModel="unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf". Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":0,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 328 | 322 | 356 | 363 | 308 | 363 | 51 |
| Durable workflow only | 40 | 349 | 345 | 383 | 433 | 325 | 433 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 21 | 23 | 28 | 70 |
| % of direct | 6.3% | 7.3% | 7.7% | 19.2% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 148 | 175 | 183 |
| Durable: workflow start acknowledged | 4 | 7 | 7 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 7 | 29 | 55 |
| The inference activity | 322 | 351 | 366 |
| Activity completed to workflow completed | 5 | 6 | 6 |
| Whole workflow | 341 | 378 | 427 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 1 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 323 ms + 0.00 ms × tokens (40 runs, mean platform output 51 tokens). Answered by `nvidia-nemotron-3.5-bolt-74b-a9b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 22 | 60 | 110 | 26 |
| Platform overhead, % of the direct call | 6.8% | 18.6% | 33.9% | 7.9% |
| Outside the activity (client total − activity), ms | 16 | 40 | 67 | 21 |
| Inside the activity (activity − direct call), ms | -1 | 28 | 43 | 4 |

No durable workflow traces found in the dashboard for this run.
