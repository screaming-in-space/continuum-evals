Model `qwen4-35b-a3b`, loaded with context 16384 and parallel 1 (lms ps); GPU 27406 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.keepModelInMemory=false, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":0.7,"top_p":0.8,"top_k":20,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 222 | 215 | 262 | 263 | 199 | 263 | 51 |
| Durable workflow only | 40 | 235 | 233 | 252 | 279 | 218 | 279 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 13 | 18 | -10 | 15 |
| % of direct | 6.1% | 8.2% | -3.7% | 5.8% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 94 | 124 | 125 |
| Durable: workflow start acknowledged | 3 | 5 | 7 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 5 | 21 | 22 |
| The inference activity | 216 | 239 | 248 |
| Activity completed to workflow completed | 5 | 5 | 16 |
| Whole workflow | 228 | 249 | 274 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 1 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 215 ms + 0.00 ms × tokens (40 runs, mean platform output 51 tokens). Answered by `qwen4-35b-a3b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 18 | 37 | 64 | 20 |
| Platform overhead, % of the direct call | 8.1% | 17.3% | 29.5% | 9.3% |
| Outside the activity (client total − activity), ms | 15 | 31 | 32 | 17 |
| Inside the activity (activity − direct call), ms | 1 | 24 | 33 | 3 |
