Model `qwen4-35b-a3b`, loaded with context 16384 and parallel 1 (lms ps); GPU 27414 of 32607 MiB used. Load config written: llm.load.contextLength=16384, llm.load.numParallelSessions=1, llm.load.llama.flashAttention=true, llm.load.offloadKVCacheToGpu=true, llm.load.seed={"checked":true,"value":42}, llm.load.llama.keepModelInMemory=false, llm.load.llama.speculativeDecoding.draftMtp=true. Preflight passed: warmup at the floor (drift not checked: this run loads away from the table on purpose). Temporal at `localhost:7233`.

Prompt: the file `C:/GitHub/screaming-in-space/continuum-engine/src/Core/Utilities/Continuum.Benchmarks/Models/Prompts/context-heavy-4k.md` (16,966 characters). Sampling: {"temperature":0.7,"top_p":0.8,"top_k":20,"min_p":0,"repeat_penalty":1,"reasoning_effort":"none","max_output_tokens":256,"seed":42}. 40 runs per arm after 5 warmups.

| Arm | Runs | Mean ms | p50 | p95 | p99 | Min | Max | Mean output tokens |
|---|---|---|---|---|---|---|---|---|
| Direct model call | 40 | 916 | 900 | 993 | 1059 | 863 | 1059 | 109 |
| Durable workflow only | 40 | 934 | 928 | 1006 | 1041 | 870 | 1041 | 108 |

| Overhead | Mean | p50 | p95 | p99 |
|---|---|---|---|---|
| ms | 19 | 28 | 14 | -18 |
| % of direct | 2.0% | 3.1% | 1.4% | -1.7% |

| Milestone | p50 ms | p95 | p99 |
|---|---|---|---|
| Direct: first token | 574 | 583 | 594 |
| Durable: workflow start acknowledged | 3 | 6 | 8 |

From each workflow's Temporal history (server clock):

| Stretch | p50 ms | p95 | p99 |
|---|---|---|---|
| Workflow started to activity started | 6 | 18 | 19 |
| The inference activity | 911 | 990 | 1025 |
| Activity completed to workflow completed | 5 | 8 | 8 |
| Whole workflow | 922 | 1002 | 1036 |
| Inside the activity beyond the direct call (p50 activity − p50 direct) | 11 | | |

Equal output: each platform run against a direct call of the same length, from the direct runs' robust (Theil-Sen) fit, time = 598 ms + 2.87 ms × tokens (40 runs, mean platform output 108 tokens). Answered by `qwen4-35b-a3b` × 40.

| Measure | p50 | p95 | p99 | Mean |
|---|---|---|---|---|
| Platform overhead, ms | 22 | 73 | 100 | 26 |
| Platform overhead, % of the direct call | 2.4% | 7.8% | 11.3% | 2.9% |
| Outside the activity (client total − activity), ms | 16 | 27 | 30 | 18 |
| Inside the activity (activity − direct call), ms | 6 | 57 | 70 | 8 |
