Model `nvidia-nemotron-3-nano-4b`, loaded with context 16384 and parallel 1 (lms ps); GPU 6788 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":1,"top_k":0,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 200 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 200 | 212 | 208 | 233 | 250 | 199 | 264 | 51 |
| Durable workflow only | 200 | 236 | 233 | 262 | 287 | 218 | 353 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 24 | 25 | 29 | 37 |
| % of direct | 11.2% | 11.9% | 12.4% | 14.8% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 64 | 84 | 90 |
| Durable: workflow start acknowledged | 3 | 7 | 14 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 19 | 24 |
| The inference activity | 212 | 238 | 256 |
| Activity completed to workflow completed | 5 | 8 | 15 |
| Whole workflow | 227 | 258 | 283 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 3 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 208 ms + 0.00 ms × tokens (200 runs, mean platform output 51 tokens). Answered by `nvidia-nemotron-3-nano-4b` × 200.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 25 | 54 | 79 | 28 |
| Platform overhead, % of the direct call | 11.8% | 25.8% | 37.8% | 13.3% |
| Outside the activity (client total − activity), ms | 17 | 30 | 36 | 20 |
| Inside the activity (activity − direct call), ms | 3 | 30 | 48 | 8 |

No durable workflow traces found in the dashboard for this run.
