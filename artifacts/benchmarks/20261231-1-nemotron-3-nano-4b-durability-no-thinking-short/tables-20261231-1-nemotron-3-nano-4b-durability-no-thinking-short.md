Model `nvidia-nemotron-3-nano-4b`, loaded with context 16384 and parallel 1 (lms ps); GPU 6571 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":1,"top_p":1,"top_k":0,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 200 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 200 | 212 | 208 | 232 | 249 | 200 | 256 | 51 |
| Durable workflow only | 200 | 235 | 232 | 256 | 269 | 218 | 283 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 23 | 24 | 24 | 21 |
| % of direct | 10.6% | 11.4% | 10.4% | 8.2% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 65 | 86 | 98 |
| Durable: workflow start acknowledged | 4 | 7 | 11 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 18 | 21 |
| The inference activity | 212 | 237 | 243 |
| Activity completed to workflow completed | 5 | 6 | 11 |
| Whole workflow | 227 | 250 | 264 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 4 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 208 ms + 0.00 ms × tokens (200 runs, mean platform output 51 tokens). Answered by `nvidia-nemotron-3-nano-4b` × 200.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 24 | 48 | 61 | 26 |
| Platform overhead, % of the direct call | 11.3% | 22.9% | 29.3% | 12.5% |
| Outside the activity (client total − activity), ms | 17 | 29 | 31 | 19 |
| Inside the activity (activity − direct call), ms | 4 | 28 | 35 | 7 |

No durable workflow traces found in the dashboard for this run.
