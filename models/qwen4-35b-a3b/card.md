# qwen4-35b-a3b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 97.2* (93.9 to 99.3) | Take it | +6.5 (3.4 to 10.8) | - |
| extract-code | adapted | 91.2* (84.6 to 96.4) | Not for this | -7.0 (-14.2 to -1.4) | - |
| judge-prose-facts | adapted | 63.9* (46.5 to 79.4) | Could take it | +3.6 (-11.8 to 22.5), not told apart | - |
| chat | adapted | 96.8* (93.1 to 99.8) | Take it | +29.2 (18.7 to 40.9) | - |
| chat | thinking | 97.5* (93.8 to 100.0) | Take it | +29.8 (19.2 to 41.6) | - |
| write-code | adapted | 41.6 (16.9 to 67.2) | Not for this | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 21 | 0.66 s (slowest of 21) | 18.69 s (slowest of 21) | 272.1 tokens/s (slowest of 20) | - | 18.47 s (slowest of 21) |
| extract-code | adapted | 11 | 0.47 s (slowest of 11) | 16.29 s (slowest of 11) | 269.6 tokens/s (slowest of 11) | 12.26 s (slowest of 11) | 6.33 s (slowest of 11) |
| judge-prose-facts | adapted | 41 | 0.5 s | 36.54 s | 272.3 tokens/s | 30.41 s (slowest of 39) | 6.55 s |
| chat | adapted | 60 | 0.65 s | 2.89 s | 222.1 tokens/s | - | 2.79 s |
| chat | thinking | 60 | 0.67 s | 14.6 s | 242.7 tokens/s | 7.5 s | 5.26 s |
| write-code | adapted | 53 | 1.14 s | 49.87 s | 281.1 tokens/s | 31.75 s | 19.63 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 30.7 ms | - | 0.26 s | 0.12 s |
| 4k-document | 40 | 26.8 ms | - | 0.99 s | 0.58 s |

- **no-thinking:** 2027-01-01 06:50 UTC, run 20261231-9, 27146 MiB of the card in use, `artifacts/durability/qwen4-35b-a3b/20261231-9/no-thinking/short/run-durability-qwen4-35b-a3b-20261231-9-no-thinking-short.json`, `artifacts/durability/qwen4-35b-a3b/20261231-9/no-thinking/context-heavy-4k/run-durability-qwen4-35b-a3b-20261231-9-no-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**97.2* (93.9 to 99.3): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 98.9% | 260 of 263 | 39.5 |
| Reads alone | 15 | 0.0% | 100.0% | 263 of 263 | 15.0 |
| One answer each | 10 | 0.0% | 100.0% | 263 of 263 | 10.0 |
| Right kind | 10 | 12.5% | 89.7% | 236 of 263 | 8.8 |
| Accepted | 10 | 0.0% | 92.3% | 263 of 285 | 9.2 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Against the incumbent:** +6.5 (3.4 to 10.8), over 20 shared clusters, on supported-faithful, reads-alone, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 20.
- **Gate `says-little`** (at least 50.0%): passed at 166.5%, 263 of 158; accepted facts, over the 20 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2027-01-01 07:29 UTC, `artifacts/extract-prose/qwen4-35b-a3b/20261231-9/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 12.07 s | under 200 items | 0 | 27003 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 10,932 of 12,288 | 7,752 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "qwen4-35b-a3b",
  "prompt": [
    "extract-facts/1"
  ],
  "schema": [
    "fact/1"
  ],
  "sampling": {
    "temperature": 0.7,
    "top_p": 0.8,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 20,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none"
  },
  "promptSha256": [
    "12dc5ce718b0db01"
  ],
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "qwen4-35b-a3b",
      "id": "Qwen/Qwen4-35B-A3B",
      "name": "Qwen4 35B-A3B",
      "developer": "Qwen",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00001-of-00002.gguf",
          "sha256": "abc32169ddeeec56f2a246a9372d2456ffe03073b5ef0fd901a9f38fe77f3080"
        },
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00002-of-00002.gguf",
          "sha256": "419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4"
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
      "contextLength": 12288,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "12288",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-9",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/qwen4, read 2026-12-30), without its presence penalty of 1.5 when not thinking, which Continuum can't send yet and which works against quoting word for word, not thinking, room for 3,965 tokens in, 8,192 out",
  "warmupTokensPerSecond": 264.1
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

- Reads alone: 2.5 points above the incumbent (95% 0.6 to 5.1)
- One answer each: 3.2 points above the incumbent (95% 0.5 to 8.0)
- Accepted: 23.3 points above the incumbent (95% 4.6 to 43.2)

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 22 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 2 grades whose judge had its thinking stopped at its limit
- `over-claims`: 2 facts judged supported and not faithful
- `wrong-kind`: 27 facts whose kind isn't the expected one

## extract-code, adapted

**91.2* (84.6 to 96.4): Not for this.** Behind the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 93.9% | 61 of 65 | 37.5 |
| Reads alone | 10 | 0.0% | 78.5% | 51 of 65 | 7.9 |
| Named in full | 10 | 0.0% | 74.0% | 37 of 50 | 7.4 |
| One answer each | 10 | 0.0% | 98.5% | 64 of 65 | 9.9 |
| Right kind | 10 | 20.0% | 95.4% | 62 of 65 | 9.4 |
| Accepted | 10 | 0.0% | 100.0% | 65 of 65 | 10.0 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Against the incumbent:** -7.0 (-14.2 to -1.4), over 15 shared clusters, on supported-faithful, reads-alone, named-in-full, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): passed at 108.3%, 65 of 60; accepted facts, over the 15 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2027-01-01 07:35 UTC, `artifacts/extract-code/qwen4-35b-a3b/20261231-9/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 16.3 s | under 200 items | 3209 | 27446 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 7,218 of 28,672 | 2,458 of 8,192 | 3,209 of 8,192 | 0 of 11 |

**Settings**

```json
{
  "requestedId": "qwen4-35b-a3b",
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
    "top_k": 20,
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
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "qwen4-35b-a3b",
      "id": "Qwen/Qwen4-35B-A3B",
      "name": "Qwen4 35B-A3B",
      "developer": "Qwen",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00001-of-00002.gguf",
          "sha256": "abc32169ddeeec56f2a246a9372d2456ffe03073b5ef0fd901a9f38fe77f3080"
        },
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00002-of-00002.gguf",
          "sha256": "419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4"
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
      "contextLength": 28672,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "28672",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-9",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/qwen4, read 2026-12-30), without its presence penalty of 1.5 when not thinking, which Continuum can't send yet and which works against quoting word for word, thinking, room for 8,497 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 258.4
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

**Weaknesses**

- Reads alone: 21.5 points below the incumbent (95% -45.3 to -4.3)
- Named in full: 26.0 points below the incumbent (95% -56.3 to -3.8)

**Anomalies**

- `grader-cut-short`: 8 grades whose judge had its thinking stopped at its limit
- `needs-its-subject`: 14 facts that don't read alone, or name a member without its type
- `wrong-kind`: 3 facts whose kind isn't the expected one

## judge-prose-facts, adapted

**63.9* (46.5 to 79.4): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Agrees on supported and faithful | 40 | 50.0% | 84.3% | passes kept 47 of 49, failures caught 8 of 11 | 27.5 |
| Agrees on reads alone | 20 | 50.0% | 62.5% | passes kept 48 of 48, failures caught 3 of 12 | 5.0 |
| Agrees on atomic | 15 | 50.0% | not measured | the reference has 4 failures, under 10: passes kept 54 of 56, failures caught 4 of 4 | - |
| Expected kind matches the reference's | 15 | 12.5% | 81.7% | 49 of 60 | 11.9 |
| Every claim graded once | 10 | 0.0% | 100.0% | 518 of 518 | 10.0 |

- **Measured:** 85 of 100 weight, over 41 clusters (section).
- **Against the incumbent:** +3.6 (-11.8 to 22.5), not told apart, over 41 shared clusters, on supported-faithful, reads-alone, expected-kind, graded-once.
- **Gate `items-skipped`** (at most 1.0%): passed at 0.0%, 0 of 518.
- **Left out:** 458 graded only by the candidate.
- **Data:** prose-reference/1 + prose-reference/2, `619bb2a65948bff2`.
- **Run:** 2027-01-01 06:43 UTC, `artifacts/judge-prose-facts/qwen4-35b-a3b/20261231-9/adapted/01-lightning-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/qwen4-35b-a3b/20261231-9/adapted/02-lightning-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/qwen4-35b-a3b/20261231-9/adapted/03-lightning-prod-base/_verdicts.adapted.jsonl`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| - | - | under 200 items | - | 27558 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 15,965 of 32,768 | 3,258 of 9,216 | 8,170 of 8,192 | 7 of 41 |

**Settings**

```json
{
  "label": "adapted",
  "model": "qwen4-35b-a3b",
  "answeredBy": "qwen4-35b-a3b",
  "runtime": "llama.cpp-win-x86_64-nvidia-cuda13-avx2 2.91.0",
  "rubrics": [
    "judge-claims/4 / claim-verdict/4"
  ],
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 20,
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
    "model": "qwen4-35b-a3b",
    "max_completion_tokens": 17408,
    "seed": 42,
    "top_k": 20,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192,
    "stream": true,
    "stream_options": {
      "include_usage": true
    }
  },
  "run": "20261231-9",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/qwen4, read 2026-12-30), without its presence penalty of 1.5 when not thinking, which Continuum can't send yet and which works against quoting word for word, thinking, room for 12,893 tokens in, 9,216 out and 8,192 to think",
  "warmupTokensPerSecond": 269.4,
  "notes": [
    "judges 3 of the 15 graded runs: the rest are its own family's",
    "prose-reference/1 is development data: prompts or rubrics may have been tuned on it"
  ],
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "qwen4-35b-a3b",
      "id": "Qwen/Qwen4-35B-A3B",
      "name": "Qwen4 35B-A3B",
      "developer": "Qwen",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00001-of-00002.gguf",
          "sha256": "abc32169ddeeec56f2a246a9372d2456ffe03073b5ef0fd901a9f38fe77f3080"
        },
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00002-of-00002.gguf",
          "sha256": "419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4"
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
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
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
      "note": "3 of 3 runs have no record of this judgement"
    }
  ]
}
```

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**

- `lenient`: 3 items it passes that the reference fails; for facts, as supported and faithful
- `strict`: 2 items it fails that the reference passes; for facts, as supported and faithful
- `thinking-cut-short`: 7 answers whose thinking was stopped at its limit: more room might have changed them

## chat, adapted

**96.8* (93.1 to 99.8): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 95.9% | 47 of 49 | 48.0 |
| Explanations | 30 | 0.0% | 98.4% | over 11 | 29.5 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +29.2 (18.7 to 40.9), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2027-01-01 06:47 UTC, `artifacts/chat/qwen4-35b-a3b/20261231-9/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/qwen4-35b-a3b/20261231-9/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 2.89 s | under 200 items | 0 | 27146 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,223 of 16,384 | 1,187 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "qwen4-35b-a3b",
  "answeredBy": "qwen4-35b-a3b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 0.7,
    "top_p": 0.8,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 20,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none"
  },
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "qwen4-35b-a3b",
      "id": "Qwen/Qwen4-35B-A3B",
      "name": "Qwen4 35B-A3B",
      "developer": "Qwen",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00001-of-00002.gguf",
          "sha256": "abc32169ddeeec56f2a246a9372d2456ffe03073b5ef0fd901a9f38fe77f3080"
        },
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00002-of-00002.gguf",
          "sha256": "419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4"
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
      "contextLength": 16384,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "16384",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-9",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/qwen4, read 2026-12-30), without its presence penalty of 1.5 when not thinking, which Continuum can't send yet and which works against quoting word for word, not thinking, room for 8,085 tokens in, 8,192 out",
  "warmupTokensPerSecond": 291.4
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

- Checked answers right: 22.4 points above the incumbent (95% 10.0 to 35.4)
- Explanations: 40.4 points above the incumbent (95% 20.5 to 63.0)

**Weaknesses**: none.

**Anomalies**: none.

## chat, thinking

**97.5* (93.8 to 100.0): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 95.9% | 47 of 49 | 48.0 |
| Explanations | 30 | 0.0% | 100.0% | over 11 | 30.0 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +29.8 (19.2 to 41.6), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2027-01-01 06:43 UTC, `artifacts/chat/qwen4-35b-a3b/20261231-9/thinking/judged-gemma-chat.jsonl`, `artifacts/chat/qwen4-35b-a3b/20261231-9/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 14.61 s | under 200 items | 1738 | 27558 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 13,426 of 32,768 | 1,890 of 8,192 | 1,738 of 8,192 | 1 of 60 |

**Settings**

```json
{
  "requestedId": "qwen4-35b-a3b",
  "answeredBy": "qwen4-35b-a3b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 20,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192
  },
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "qwen4-35b-a3b",
      "id": "Qwen/Qwen4-35B-A3B",
      "name": "Qwen4 35B-A3B",
      "developer": "Qwen",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00001-of-00002.gguf",
          "sha256": "abc32169ddeeec56f2a246a9372d2456ffe03073b5ef0fd901a9f38fe77f3080"
        },
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00002-of-00002.gguf",
          "sha256": "419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4"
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
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-9",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/qwen4, read 2026-12-30), without its presence penalty of 1.5 when not thinking, which Continuum can't send yet and which works against quoting word for word, thinking, room for 8,085 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 269.4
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

- Checked answers right: 22.4 points above the incumbent (95% 10.0 to 35.4)
- Explanations: 42.0 points above the incumbent (95% 21.4 to 66.3)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 14.6 s at p95, against the incumbent's 2.7 s
- `thinking-cut-short`: 1 answers whose thinking was stopped at its limit: more room might have changed them

## write-code, adapted

**41.6 (16.9 to 67.2): Not for this.** Scores 41.6, no more than a failed gate allows (49); no incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 34.4% | 11 of 32 | 20.6 |
| Right after one repair | 30 | 0.0% | 53.1% | 17 of 32 | 15.9 |
| Compiles first time | 10 | 0.0% | 50.0% | 16 of 32 | 5.0 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2027-01-01 07:21 UTC, `artifacts/write-code/qwen4-35b-a3b/20261231-9/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 71.5 s | under 200 items | 8159 | 28153 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 31,280 of 53,248 | 16,493 of 16,384 | 8,116 of 8,192 | 3 of 53 |

**Settings**

```json
{
  "requestedId": "qwen4-35b-a3b",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 20,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "max_tokens": 24576,
    "seed": 42,
    "thinking_budget_tokens": 8192
  },
  "arm": "adapted",
  "run": "20261231-9",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/qwen4, read 2026-12-30), without its presence penalty of 1.5 when not thinking, which Continuum can't send yet and which works against quoting word for word, thinking, room for 26,481 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 287.9,
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "qwen4-35b-a3b",
      "id": "Qwen/Qwen4-35B-A3B",
      "name": "Qwen4 35B-A3B",
      "developer": "Qwen",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00001-of-00002.gguf",
          "sha256": "abc32169ddeeec56f2a246a9372d2456ffe03073b5ef0fd901a9f38fe77f3080"
        },
        {
          "file": "Qwen4-35B-A3B-UD-Q4_K_S-00002-of-00002.gguf",
          "sha256": "419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4"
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
      "contextLength": 53248,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "53248",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.keepModelInMemory": "false",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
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

- `loops`: 1 answers that ran to the output cap
- `thinking-cut-short`: 3 answers whose thinking was stopped at its limit: more room might have changed them
