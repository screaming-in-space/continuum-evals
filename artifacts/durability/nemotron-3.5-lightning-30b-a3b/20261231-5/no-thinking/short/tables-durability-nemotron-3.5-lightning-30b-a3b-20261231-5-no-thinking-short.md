Model `nvidia-nemotron-3.5-lightning-30b-a3b`, loaded with context 16384 and parallel 1 (lms ps); GPU 28260 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=false, llm.load.llama.keepModelInMemory=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/short.txt` (54 characters). Sampling: {"temperature":0.2,"top_p":0.95,"top_k":0,"min_p":0.01,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 179 | 177 | 190 | 193 | 166 | 193 | 51 |
| Durable workflow only | 40 | 202 | 200 | 219 | 236 | 187 | 236 | 51 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 24 | 24 | 28 | 43 |
| % of direct | 13.2% | 13.3% | 14.9% | 22.1% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 67 | 80 | 82 |
| Durable: workflow start acknowledged | 4 | 5 | 7 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 19 | 28 |
| The inference activity | 182 | 192 | 192 |
| Activity completed to workflow completed | 5 | 19 | 40 |
| Whole workflow | 194 | 214 | 230 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 5 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 177 ms + 0.00 ms × tokens (40 runs, mean platform output 51 tokens). Answered by `nvidia-nemotron-3.5-lightning-30b-a3b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 23 | 42 | 59 | 25 |
| Platform overhead, % of the direct call | 13.2% | 23.5% | 33.2% | 14.2% |
| Outside the activity (client total − activity), ms | 17 | 36 | 53 | 21 |
| Inside the activity (activity − direct call), ms | 5 | 15 | 15 | 5 |

No durable workflow traces found in the dashboard for this run.
