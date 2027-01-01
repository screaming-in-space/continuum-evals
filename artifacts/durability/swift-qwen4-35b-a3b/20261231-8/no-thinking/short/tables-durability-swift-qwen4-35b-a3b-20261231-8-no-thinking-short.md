Model `swift-qwen4-35b-a3b`, loaded with context 16384 and parallel 1 (lms ps); GPU 26462 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.keepModelInMemory=false, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":20,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 224 | 217 | 261 | 265 | 204 | 265 | 51 |
| Durable workflow only | 40 | 239 | 233 | 280 | 286 | 215 | 286 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 16 | 16 | 19 | 21 |
| % of direct | 7.0% | 7.5% | 7.2% | 7.9% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 96 | 124 | 127 |
| Durable: workflow start acknowledged | 3 | 4 | 7 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 5 | 16 | 18 |
| The inference activity | 217 | 263 | 266 |
| Activity completed to workflow completed | 5 | 7 | 8 |
| Whole workflow | 229 | 273 | 280 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | -0 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 218 ms + 0.00 ms × tokens (40 runs, mean platform output 51 tokens). Answered by `swift-qwen4-35b-a3b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 16 | 63 | 68 | 22 |
| Platform overhead, % of the direct call | 7.2% | 28.7% | 31.4% | 9.9% |
| Outside the activity (client total − activity), ms | 15 | 26 | 27 | 17 |
| Inside the activity (activity − direct call), ms | -1 | 45 | 49 | 5 |
