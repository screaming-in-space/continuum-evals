# muse-glimmer-1.5-30b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 98.7* (96.9 to 99.7) | Take it | +8.1 (3.1 to 14.2) | - |
| extract-code | adapted | 97.5* (94.8 to 99.1) | Could take it | -0.7 (-4.5 to 1.9), not told apart | - |
| judge-prose-facts | adapted | 67.1* (54.4 to 78.4) | Take it | +13.6 (4.7 to 24.3) | - |
| chat | adapted | 98.7* (95.9 to 100.0) | Take it | +31.1 (20.9 to 42.7) | - |
| write-code | adapted | 91.3 (84.7 to 97.8) | Could take it | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 20 | 0.53 s (slowest of 20) | 74.85 s (slowest of 20) | 147.9 tokens/s (slowest of 20) | 46.06 s (slowest of 20) | 31.35 s (slowest of 20) |
| extract-code | adapted | 11 | 0.45 s (slowest of 11) | 55.56 s (slowest of 11) | 163.2 tokens/s (slowest of 11) | 47.2 s (slowest of 11) | 9.07 s (slowest of 11) |
| judge-prose-facts | adapted | 167 | 1.7 s | 67.51 s | 144.5 tokens/s | 58.09 s | 11.93 s |
| chat | adapted | 60 | 0.86 s | 29.56 s | 140.8 tokens/s | 24.58 s | 5.61 s |
| write-code | adapted | 36 | 0.9 s (slowest of 36) | 68.86 s (slowest of 36) | 158.3 tokens/s (slowest of 36) | 55.65 s (slowest of 36) | 16.33 s (slowest of 36) |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 28.9 ms | - | 1.38 s | 0.11 s |
| 4k-document | 40 | 30.5 ms | - | 2.06 s | 0.7 s |

- **thinking:** 2026-12-31 06:19 UTC, run 20261231-4, 24528 MiB of the card in use, `artifacts/durability/muse-glimmer-1.5-30b/20261231-4/thinking/short/run-durability-muse-glimmer-1.5-30b-20261231-4-thinking-short.json`, `artifacts/durability/muse-glimmer-1.5-30b/20261231-4/thinking/context-heavy-4k/run-durability-muse-glimmer-1.5-30b-20261231-4-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**98.7* (96.9 to 99.7): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 98.4% | 251 of 255 | 39.4 |
| Reads alone | 15 | 0.0% | 99.6% | 254 of 255 | 14.9 |
| One answer each | 10 | 0.0% | 100.0% | 255 of 255 | 10.0 |
| Right kind | 10 | 12.5% | 96.9% | 247 of 255 | 9.6 |
| Accepted | 10 | 0.0% | 99.6% | 255 of 256 | 10.0 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Against the incumbent:** +8.1 (3.1 to 14.2), over 20 shared clusters, on supported-faithful, reads-alone, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 20.
- **Gate `says-little`** (at least 50.0%): passed at 161.4%, 255 of 158; accepted facts, over the 20 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2026-12-31 06:27 UTC, `artifacts/extract-prose/muse-glimmer-1.5-30b/20261231-4/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 63.03 s | under 200 items | 8192 | 24557 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 19,305 of 20,480 | 7,710 of 8,192 | 8,192 of 8,192 | 2 of 20 |

**Settings**

```json
{
  "requestedId": "muse-glimmer-1.5-30b",
  "prompt": [
    "extract-facts/1"
  ],
  "schema": [
    "fact/1"
  ],
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none",
    "thinking_budget_tokens": 8192
  },
  "promptSha256": [
    "12dc5ce718b0db01"
  ],
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "muse-glimmer-1.5-30b",
      "id": "meta-models/Muse-Glimmer-1.5-30B",
      "name": "Muse Glimmer 1.5 30B",
      "developer": "Meta",
      "quantization": "NVFP4",
      "weights": "unsloth/Muse-Glimmer-1.5-30B-GGUF",
      "files": [
        {
          "file": "Muse-Glimmer-1.5-30B-NVFP4.gguf",
          "sha256": "5d663ba8062efe86452504283ce17ade96e9696582b7a2e82a712dfb21308a24"
        }
      ],
      "virtualModel": null
    },
    "engine": {
      "name": "llama.cpp",
      "version": "2.91.0",
      "host": "LM Studio 0.4.32.0, llama.cpp-win-x86_64-nvidia-cuda13-avx2",
      "readFrom": "the answer to a one-token request made before the run",
      "reported": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
      "pinned": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0"
    },
    "load": {
      "contextLength": 20480,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "20480",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf\""
      }
    }
  },
  "run": "20261231-4",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/muse-glimmer, read 2026-12-30), without a lower thinking effort for quick questions, which LM Studio drops for its weights, its own thinking, room for 3,819 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 192.4
}
```

**Grader**

```json
{
  "label": "gemma-facts",
  "model": "gemma-4-26b-a4b-it",
  "answeredBy": "gemma-4-26b-a4b-it",
  "runtime": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
  "rubrics": [
    "judge-claims/4 / claim-verdict/4"
  ],
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192,
    "max_output_tokens": 17408,
    "seed": 42
  },
  "request": {
    "temperature": 1,
    "top_p": 0.95,
    "model": "gemma-4-26b-a4b-it",
    "max_completion_tokens": 17408,
    "seed": 42,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192,
    "stream": true,
    "stream_options": {
      "include_usage": true
    }
  }
}
```

**Strengths**

- One answer each: 3.2 points above the incumbent (95% 0.5 to 8.0)
- Right kind: 8.9 points above the incumbent (95% 0.3 to 23.0)
- Accepted: 30.6 points above the incumbent (95% 6.6 to 55.4)

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 1 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 3 grades whose judge had its thinking stopped at its limit
- `needs-its-subject`: 1 facts that don't read alone, or name a member without its type
- `over-claims`: 2 facts judged supported and not faithful
- `slow-tail`: an item takes 63 s at p95, against the incumbent's 11.2 s
- `thinking-cut-short`: 2 answers whose thinking was stopped at its limit: more room might have changed them
- `wrong-kind`: 8 facts whose kind isn't the expected one

## extract-code, adapted

**97.5* (94.8 to 99.1): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 98.3% | 57 of 58 | 39.3 |
| Reads alone | 10 | 0.0% | 98.3% | 57 of 58 | 9.8 |
| Named in full | 10 | 0.0% | 100.0% | 45 of 45 | 10.0 |
| One answer each | 10 | 0.0% | 100.0% | 58 of 58 | 10.0 |
| Right kind | 10 | 20.0% | 96.6% | 56 of 58 | 9.6 |
| Accepted | 10 | 0.0% | 90.6% | 58 of 64 | 9.1 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Against the incumbent:** -0.7 (-4.5 to 1.9), not told apart, over 15 shared clusters, on supported-faithful, reads-alone, named-in-full, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): passed at 96.7%, 58 of 60; accepted facts, over the 15 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2026-12-31 06:32 UTC, `artifacts/extract-code/muse-glimmer-1.5-30b/20261231-4/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 55.57 s | under 200 items | 8192 | 24609 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 13,408 of 24,576 | 2,198 of 8,192 | 8,192 of 8,192 | 2 of 11 |

**Settings**

```json
{
  "requestedId": "muse-glimmer-1.5-30b",
  "prompt": [
    "extract-code-facts/3+code-notes/csharp/1"
  ],
  "schema": [
    "fact/1"
  ],
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192
  },
  "promptSha256": [
    "e958b952afc656ad"
  ],
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "muse-glimmer-1.5-30b",
      "id": "meta-models/Muse-Glimmer-1.5-30B",
      "name": "Muse Glimmer 1.5 30B",
      "developer": "Meta",
      "quantization": "NVFP4",
      "weights": "unsloth/Muse-Glimmer-1.5-30B-GGUF",
      "files": [
        {
          "file": "Muse-Glimmer-1.5-30B-NVFP4.gguf",
          "sha256": "5d663ba8062efe86452504283ce17ade96e9696582b7a2e82a712dfb21308a24"
        }
      ],
      "virtualModel": null
    },
    "engine": {
      "name": "llama.cpp",
      "version": "2.91.0",
      "host": "LM Studio 0.4.32.0, llama.cpp-win-x86_64-nvidia-cuda13-avx2",
      "readFrom": "the answer to a one-token request made before the run",
      "reported": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
      "pinned": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0"
    },
    "load": {
      "contextLength": 24576,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "24576",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf\""
      }
    }
  },
  "run": "20261231-4",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/muse-glimmer, read 2026-12-30), without a lower thinking effort for quick questions, which LM Studio drops for its weights, its own thinking, room for 8,174 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 191.8
}
```

**Grader**

```json
{
  "label": "lightning-facts",
  "model": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "answeredBy": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "runtime": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
  "rubrics": [
    "judge-code-claims/4 / code-claim-verdict/2"
  ],
  "sampling": {
    "temperature": 0.6,
    "top_p": 0.95,
    "top_k": 0,
    "min_p": 0.01,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192,
    "max_output_tokens": 17408,
    "seed": 42
  },
  "request": {
    "temperature": 0.6,
    "top_p": 0.95,
    "model": "nvidia-nemotron-3.5-lightning-30b-a3b",
    "max_completion_tokens": 17408,
    "seed": 42,
    "top_k": 0,
    "min_p": 0.01,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192,
    "stream": true,
    "stream_options": {
      "include_usage": true
    }
  }
}
```

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 6 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 6 grades whose judge had its thinking stopped at its limit
- `needs-its-subject`: 1 facts that don't read alone, or name a member without its type
- `thinking-cut-short`: 2 answers whose thinking was stopped at its limit: more room might have changed them
- `wrong-kind`: 2 facts whose kind isn't the expected one

## judge-prose-facts, adapted

**67.1* (54.4 to 78.4): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Agrees on supported and faithful | 40 | 50.0% | 84.2% | passes kept 218 of 223, failures caught 12 of 17 | 27.3 |
| Agrees on reads alone | 20 | 50.0% | 68.0% | passes kept 215 of 215, failures caught 9 of 25 | 7.2 |
| Agrees on atomic | 15 | 50.0% | not measured | the reference has 4 failures, under 10: passes kept 229 of 236, failures caught 4 of 4 | - |
| Expected kind matches the reference's | 15 | 12.5% | 85.4% | 205 of 240 | 12.5 |
| Every claim graded once | 10 | 0.0% | 100.0% | 2901 of 2901 | 10.0 |

- **Measured:** 85 of 100 weight, over 167 clusters (section).
- **Against the incumbent:** +13.6 (4.7 to 24.3), over 167 shared clusters, on supported-faithful, reads-alone, expected-kind, graded-once.
- **Gate `items-skipped`** (at most 1.0%): passed at 0.0%, 0 of 2901.
- **Left out:** 2661 graded only by the candidate.
- **Data:** prose-reference/1 + prose-reference/2, `8702daec618bfe33`.
- **Run:** 2027-01-01 02:00 UTC, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/01-lightning-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/02-lightning-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/03-qwen4-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/04-qwen4-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/05-swift-qwen4-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/06-swift-qwen4-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/07-lightning-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/08-qwen4-fable-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/09-qwen4-fable-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/10-qwen4-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/11-qwen4-prod-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/12-swift-qwen4-fable-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/13-swift-qwen4-fable-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/14-swift-qwen4-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/muse-glimmer-1.5-30b/20261231-15/adapted/15-swift-qwen4-prod-best/_verdicts.adapted.jsonl`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| - | - | under 200 items | - | 24685 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 34,178 of 40,960 | 4,340 of 9,216 | 8,192 of 8,192 | 93 of 167 |

**Settings**

```json
{
  "label": "adapted",
  "model": "muse-glimmer-1.5-30b",
  "answeredBy": "muse-glimmer-1.5-30b",
  "runtime": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
  "rubrics": [
    "judge-claims/4 / claim-verdict/4"
  ],
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none",
    "thinking_budget_tokens": 8192,
    "max_output_tokens": 17408,
    "seed": 42
  },
  "request": {
    "temperature": 1,
    "top_p": 0.95,
    "model": "muse-glimmer-1.5-30b",
    "max_completion_tokens": 17408,
    "seed": 42,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none",
    "thinking_budget_tokens": 8192,
    "stream": true,
    "stream_options": {
      "include_usage": true
    }
  },
  "run": "20261231-15",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/muse-glimmer, read 2026-12-30), without a lower thinking effort for quick questions, which LM Studio drops for its weights, its own thinking, room for 23,131 tokens in, 9,216 out and 8,192 to think",
  "warmupTokensPerSecond": 172.4,
  "notes": [
    "prose-reference/1 is development data: prompts or rubrics may have been tuned on it"
  ],
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "muse-glimmer-1.5-30b",
      "id": "meta-models/Muse-Glimmer-1.5-30B",
      "name": "Muse Glimmer 1.5 30B",
      "developer": "Meta",
      "quantization": "NVFP4",
      "weights": "unsloth/Muse-Glimmer-1.5-30B-GGUF",
      "files": [
        {
          "file": "Muse-Glimmer-1.5-30B-NVFP4.gguf",
          "sha256": "5d663ba8062efe86452504283ce17ade96e9696582b7a2e82a712dfb21308a24"
        }
      ],
      "virtualModel": null
    },
    "engine": {
      "name": "llama.cpp",
      "version": "2.91.0",
      "host": "LM Studio 0.4.32.0, llama.cpp-win-x86_64-nvidia-cuda13-avx2",
      "readFrom": "the answer to a one-token request made before the run",
      "reported": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
      "pinned": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0"
    },
    "load": {
      "contextLength": 40960,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "40960",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf\""
      }
    }
  }
}
```

**Grader**

```json
{
  "kind": "a reference judgement",
  "references": [
    {
      "label": "fable",
      "note": "15 of 15 runs have no record of this judgement"
    }
  ]
}
```

**Strengths**

- Agrees on reads alone: 16.0 points above the incumbent (95% 7.1 to 25.0)

**Weaknesses**: none.

**Anomalies**

- `lenient`: 5 items it passes that the reference fails; for facts, as supported and faithful
- `strict`: 5 items it fails that the reference passes; for facts, as supported and faithful
- `thinking-cut-short`: 93 answers whose thinking was stopped at its limit: more room might have changed them

## chat, adapted

**98.7* (95.9 to 100.0): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 98.0% | 48 of 49 | 49.0 |
| Explanations | 30 | 0.0% | 100.0% | over 11 | 30.0 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +31.1 (20.9 to 42.7), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 05:35 UTC, `artifacts/chat/muse-glimmer-1.5-30b/20261231-4/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/muse-glimmer-1.5-30b/20261231-4/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 29.56 s | under 200 items | 3207 | 24713 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 13,436 of 32,768 | 1,204 of 8,192 | 3,207 of 8,192 | 1 of 60 |

**Settings**

```json
{
  "requestedId": "muse-glimmer-1.5-30b",
  "answeredBy": "muse-glimmer-1.5-30b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "thinking_budget_tokens": 8192
  },
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "muse-glimmer-1.5-30b",
      "id": "meta-models/Muse-Glimmer-1.5-30B",
      "name": "Muse Glimmer 1.5 30B",
      "developer": "Meta",
      "quantization": "NVFP4",
      "weights": "unsloth/Muse-Glimmer-1.5-30B-GGUF",
      "files": [
        {
          "file": "Muse-Glimmer-1.5-30B-NVFP4.gguf",
          "sha256": "5d663ba8062efe86452504283ce17ade96e9696582b7a2e82a712dfb21308a24"
        }
      ],
      "virtualModel": null
    },
    "engine": {
      "name": "llama.cpp",
      "version": "2.91.0",
      "host": "LM Studio 0.4.32.0, llama.cpp-win-x86_64-nvidia-cuda13-avx2",
      "readFrom": "the answer to a one-token request made before the run",
      "reported": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
      "pinned": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0"
    },
    "load": {
      "contextLength": 32768,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "32768",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf\""
      }
    }
  },
  "run": "20261231-4",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/muse-glimmer, read 2026-12-30), without a lower thinking effort for quick questions, which LM Studio drops for its weights, its own thinking, room for 7,778 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 191.7
}
```

**Grader**

```json
{
  "checked-answers": "automatic checks, by code",
  "explanations": {
    "label": "gemma-chat",
    "model": "gemma-4-26b-a4b-it",
    "rubrics": [
      "judge-chat/5"
    ],
    "runtime": "llama.cpp 2.91.0",
    "sampling": {
      "temperature": 0.2,
      "top_p": 0.95,
      "top_k": 0,
      "min_p": 0,
      "repeat_penalty": 1,
      "reasoning_effort": "none",
      "max_output_tokens": 2048,
      "seed": 42
    },
    "note": null
  }
}
```

**Strengths**

- Checked answers right: 24.5 points above the incumbent (95% 13.2 to 36.7)
- Explanations: 42.0 points above the incumbent (95% 21.4 to 66.3)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 29.6 s at p95, against the incumbent's 2.7 s
- `thinking-cut-short`: 1 answers whose thinking was stopped at its limit: more room might have changed them

## write-code, adapted

**91.3 (84.7 to 97.8): Could take it.** No incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 87.5% | 28 of 32 | 52.5 |
| Right after one repair | 30 | 0.0% | 100.0% | 32 of 32 | 30.0 |
| Compiles first time | 10 | 0.0% | 87.5% | 28 of 32 | 8.8 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2026-12-31 06:14 UTC, `artifacts/write-code/muse-glimmer-1.5-30b/20261231-4/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 68.85 s | under 200 items | 8192 | 24713 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 13,001 of 32,768 | 3,813 of 16,384 | 8,192 of 8,192 | 24 of 36 |

**Settings**

```json
{
  "requestedId": "muse-glimmer-1.5-30b",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "max_tokens": 24576,
    "seed": 42,
    "thinking_budget_tokens": 8192
  },
  "arm": "adapted",
  "run": "20261231-4",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/muse-glimmer, read 2026-12-30), without a lower thinking effort for quick questions, which LM Studio drops for its weights, its own thinking, room for 8,174 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 191.7,
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "muse-glimmer-1.5-30b",
      "id": "meta-models/Muse-Glimmer-1.5-30B",
      "name": "Muse Glimmer 1.5 30B",
      "developer": "Meta",
      "quantization": "NVFP4",
      "weights": "unsloth/Muse-Glimmer-1.5-30B-GGUF",
      "files": [
        {
          "file": "Muse-Glimmer-1.5-30B-NVFP4.gguf",
          "sha256": "5d663ba8062efe86452504283ce17ade96e9696582b7a2e82a712dfb21308a24"
        }
      ],
      "virtualModel": null
    },
    "engine": {
      "name": "llama.cpp",
      "version": "2.91.0",
      "host": "LM Studio 0.4.32.0, llama.cpp-win-x86_64-nvidia-cuda13-avx2",
      "readFrom": "the answer to a one-token request made before the run",
      "reported": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
      "pinned": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0"
    },
    "load": {
      "contextLength": 32768,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "32768",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/Muse-Glimmer-1.5-30B-GGUF/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf\""
      }
    }
  }
}
```

**Grader**

```json
{
  "kind": "hidden cases, run by the challenge's own runner"
}
```

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**

- `thinking-cut-short`: 24 answers whose thinking was stopped at its limit: more room might have changed them
