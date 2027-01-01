Model `swift-qwen4-35b-a3b`, loaded with context 16384 and parallel 1 (lms ps); GPU 26469 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.keepModelInMemory=false, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":1,"top_p":0.95,"top_k":20,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 934 | 923 | 1003 | 1194 | 804 | 1194 | 109 |
| Durable workflow only | 40 | 942 | 951 | 1039 | 1105 | 844 | 1105 | 106 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 8 | 27 | 35 | -88 |
| % of direct | 0.9% | 3.0% | 3.5% | -7.4% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 573 | 583 | 587 |
| Durable: workflow start acknowledged | 4 | 6 | 7 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 16 | 21 |
| The inference activity | 928 | 1023 | 1080 |
| Activity completed to workflow completed | 5 | 8 | 17 |
| Whole workflow | 945 | 1034 | 1091 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 4 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 558 ms + 3.50 ms × tokens (40 runs, mean platform output 106 tokens). Answered by `swift-qwen4-35b-a3b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 11 | 50 | 65 | 15 |
| Platform overhead, % of the direct call | 1.2% | 5.5% | 7.1% | 1.7% |
| Outside the activity (client total − activity), ms | 17 | 26 | 32 | 18 |
| Inside the activity (activity − direct call), ms | -7 | 34 | 49 | -3 |
