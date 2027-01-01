# nemotron-3.5-bolt-74b-a9b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 92.3* (86.8 to 96.4) | Could take it | +1.7 (-4.8 to 8.2), not told apart | - |
| extract-code | adapted | 93.9* (88.7 to 98.5) | Could take it | -4.3 (-10.5 to 1.4), not told apart | - |
| chat | adapted | 94.5* (89.3 to 98.7) | Take it | +26.8 (16.8 to 38.5) | - |
| chat | thinking | 93.3* (85.3 to 99.2) | Take it | +25.7 (15.0 to 37.4) | - |
| write-code | adapted | 18.4 (8.1 to 29.4) | Not for this | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 23 | 0.78 s (slowest of 23) | 20.36 s (slowest of 23) | 262.7 tokens/s (slowest of 23) | - | 19.98 s (slowest of 23) |
| extract-code | adapted | 11 | 0.68 s (slowest of 11) | 46.2 s (slowest of 11) | 219.6 tokens/s (slowest of 11) | 38.47 s (slowest of 11) | 8.37 s (slowest of 11) |
| chat | adapted | 60 | 1.35 s | 4.56 s | 184.3 tokens/s (slowest of 37) | - | 4.42 s |
| chat | thinking | 60 | 1.35 s | 6.86 s | 219.9 tokens/s | 5.52 s | 3.81 s |
| write-code | adapted | 60 | 0.94 s | 43.2 s | 232.6 tokens/s | 36.08 s | 8.47 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 39.8 ms | - | 0.36 s | 0.18 s |
| 4k-document | 40 | 31.8 ms | - | 1.62 s | 1.16 s |

- **no-thinking:** 2026-12-31 01:56 UTC, run 20261231-3, 28202 MiB of the card in use, `artifacts/durability/nemotron-3.5-bolt-74b-a9b/20261231-3/no-thinking/short/run-durability-nemotron-3.5-bolt-74b-a9b-20261231-3-no-thinking-short.json`, `artifacts/durability/nemotron-3.5-bolt-74b-a9b/20261231-3/no-thinking/context-heavy-4k/run-durability-nemotron-3.5-bolt-74b-a9b-20261231-3-no-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**92.3* (86.8 to 96.4): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 92.8% | 192 of 207 | 37.1 |
| Reads alone | 15 | 0.0% | 100.0% | 207 of 207 | 15.0 |
| One answer each | 10 | 0.0% | 96.1% | 199 of 207 | 9.6 |
| Right kind | 10 | 12.5% | 86.5% | 179 of 207 | 8.5 |
| Accepted | 10 | 0.0% | 82.8% | 207 of 250 | 8.3 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Against the incumbent:** +1.7 (-4.8 to 8.2), not told apart, over 20 shared clusters, on supported-faithful, reads-alone, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 20.
- **Gate `says-little`** (at least 50.0%): passed at 131.0%, 207 of 158; accepted facts, over the 20 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2026-12-31 02:57 UTC, `artifacts/extract-prose/nemotron-3.5-bolt-74b-a9b/20261231-3/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 20.37 s | under 200 items | 0 | 28202 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 9,107 of 16,384 | 5,877 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-bolt-74b-a9b",
  "prompt": [
    "extract-facts/1"
  ],
  "schema": [
    "fact/1"
  ],
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 0,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none"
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
      "servedAs": "nvidia-nemotron-3.5-bolt-74b-a9b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16",
      "name": "NVIDIA Nemotron 3.5 Bolt 74B A9B BF16",
      "developer": "Nvidia",
      "quantization": "UD-IQ2_XXS",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Bolt-74B-A9B-UD-IQ2_XXS.gguf",
          "sha256": "ca066649ee6707dab84aebaeff6455905d91c49dde21d174dad0d232da765cf5"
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
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf\""
      }
    }
  },
  "run": "20261231-3",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3.5-bolt, read 2026-12-31), top_k and min_p neutral, since it names none, without its medium thinking effort, which LM Studio drops for its weights, not thinking, room for 4,174 tokens in, 8,192 out",
  "warmupTokensPerSecond": 277.3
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

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 43 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 5 grades whose judge had its thinking stopped at its limit
- `over-claims`: 4 facts judged supported and not faithful
- `wrong-kind`: 28 facts whose kind isn't the expected one

## extract-code, adapted

**93.9* (88.7 to 98.5): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 92.5% | 49 of 53 | 37.0 |
| Reads alone | 10 | 0.0% | 100.0% | 53 of 53 | 10.0 |
| Named in full | 10 | 0.0% | 100.0% | 38 of 38 | 10.0 |
| One answer each | 10 | 0.0% | 98.1% | 52 of 53 | 9.8 |
| Right kind | 10 | 20.0% | 94.3% | 50 of 53 | 9.3 |
| Accepted | 10 | 0.0% | 84.1% | 53 of 63 | 8.4 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Against the incumbent:** -4.3 (-10.5 to 1.4), not told apart, over 15 shared clusters, on supported-faithful, reads-alone, named-in-full, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): passed at 88.3%, 53 of 60; accepted facts, over the 15 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2026-12-31 03:00 UTC, `artifacts/extract-code/nemotron-3.5-bolt-74b-a9b/20261231-3/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 46.21 s | under 200 items | 8178 | 28279 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 13,343 of 28,672 | 2,431 of 8,192 | 8,178 of 8,192 | 4 of 11 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-bolt-74b-a9b",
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
    "top_k": 0,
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
      "servedAs": "nvidia-nemotron-3.5-bolt-74b-a9b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16",
      "name": "NVIDIA Nemotron 3.5 Bolt 74B A9B BF16",
      "developer": "Nvidia",
      "quantization": "UD-IQ2_XXS",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Bolt-74B-A9B-UD-IQ2_XXS.gguf",
          "sha256": "ca066649ee6707dab84aebaeff6455905d91c49dde21d174dad0d232da765cf5"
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
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf\""
      }
    }
  },
  "run": "20261231-3",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3.5-bolt, read 2026-12-31), top_k and min_p neutral, since it names none, without its medium thinking effort, which LM Studio drops for its weights, thinking, room for 8,962 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 271.3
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
    "judge-code-claims/4 / code-claim-verdict/2"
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

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 10 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 2 grades whose judge had its thinking stopped at its limit
- `thinking-cut-short`: 4 answers whose thinking was stopped at its limit: more room might have changed them
- `wrong-kind`: 3 facts whose kind isn't the expected one

## chat, adapted

**94.5* (89.3 to 98.7): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 93.9% | 46 of 49 | 46.9 |
| Explanations | 30 | 0.0% | 95.5% | over 11 | 28.6 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +26.8 (16.8 to 38.5), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 02:02 UTC, `artifacts/chat/nemotron-3.5-bolt-74b-a9b/20261231-3/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/nemotron-3.5-bolt-74b-a9b/20261231-3/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 4.56 s | under 200 items | 0 | 28215 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,191 of 20,480 | 1,066 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-bolt-74b-a9b",
  "answeredBy": "nvidia-nemotron-3.5-bolt-74b-a9b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 0,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "none"
  },
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "nvidia-nemotron-3.5-bolt-74b-a9b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16",
      "name": "NVIDIA Nemotron 3.5 Bolt 74B A9B BF16",
      "developer": "Nvidia",
      "quantization": "UD-IQ2_XXS",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Bolt-74B-A9B-UD-IQ2_XXS.gguf",
          "sha256": "ca066649ee6707dab84aebaeff6455905d91c49dde21d174dad0d232da765cf5"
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
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf\""
      }
    }
  },
  "run": "20261231-3",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3.5-bolt, read 2026-12-31), top_k and min_p neutral, since it names none, without its medium thinking effort, which LM Studio drops for its weights, not thinking, room for 8,527 tokens in, 8,192 out",
  "warmupTokensPerSecond": 282.8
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

- Checked answers right: 20.4 points above the incumbent (95% 7.8 to 33.3)
- Explanations: 37.5 points above the incumbent (95% 19.1 to 59.2)

**Weaknesses**: none.

**Anomalies**: none.

## chat, thinking

**93.3* (85.3 to 99.2): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 95.9% | 47 of 49 | 48.0 |
| Explanations | 30 | 0.0% | 89.0% | over 11 | 26.7 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +25.7 (15.0 to 37.4), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 02:04 UTC, `artifacts/chat/nemotron-3.5-bolt-74b-a9b/20261231-3/thinking/judged-gemma-chat.jsonl`, `artifacts/chat/nemotron-3.5-bolt-74b-a9b/20261231-3/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 6.86 s | under 200 items | 1507 | 28311 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 9,050 of 32,768 | 1,017 of 8,192 | 1,507 of 8,192 | 1 of 60 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-bolt-74b-a9b",
  "answeredBy": "nvidia-nemotron-3.5-bolt-74b-a9b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 0,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "thinking_budget_tokens": 8192
  },
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "nvidia-nemotron-3.5-bolt-74b-a9b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16",
      "name": "NVIDIA Nemotron 3.5 Bolt 74B A9B BF16",
      "developer": "Nvidia",
      "quantization": "UD-IQ2_XXS",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Bolt-74B-A9B-UD-IQ2_XXS.gguf",
          "sha256": "ca066649ee6707dab84aebaeff6455905d91c49dde21d174dad0d232da765cf5"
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
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf\""
      }
    }
  },
  "run": "20261231-3",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3.5-bolt, read 2026-12-31), top_k and min_p neutral, since it names none, without its medium thinking effort, which LM Studio drops for its weights, thinking, room for 8,527 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 275.2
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
- Explanations: 31.0 points above the incumbent (95% 12.0 to 54.4)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 6.9 s at p95, against the incumbent's 2.7 s
- `thinking-cut-short`: 1 answers whose thinking was stopped at its limit: more room might have changed them

## write-code, adapted

**18.4 (8.1 to 29.4): Not for this.** Scores 18.4, no more than a failed gate allows (49); no incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 12.5% | 4 of 32 | 7.5 |
| Right after one repair | 30 | 0.0% | 28.1% | 9 of 32 | 8.4 |
| Compiles first time | 10 | 0.0% | 25.0% | 8 of 32 | 2.5 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2026-12-31 02:48 UTC, `artifacts/write-code/nemotron-3.5-bolt-74b-a9b/20261231-3/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 44.18 s | under 200 items | 8189 | 28343 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 15,134 of 36,864 | 3,006 of 16,384 | 8,188 of 8,192 | 38 of 60 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-bolt-74b-a9b",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 0,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "max_tokens": 24576,
    "seed": 42,
    "thinking_budget_tokens": 8192
  },
  "arm": "adapted",
  "run": "20261231-3",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3.5-bolt, read 2026-12-31), top_k and min_p neutral, since it names none, without its medium thinking effort, which LM Studio drops for its weights, thinking, room for 8,962 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 275.1,
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "nvidia-nemotron-3.5-bolt-74b-a9b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16",
      "name": "NVIDIA Nemotron 3.5 Bolt 74B A9B BF16",
      "developer": "Nvidia",
      "quantization": "UD-IQ2_XXS",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Bolt-74B-A9B-UD-IQ2_XXS.gguf",
          "sha256": "ca066649ee6707dab84aebaeff6455905d91c49dde21d174dad0d232da765cf5"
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
      "contextLength": 36864,
      "slots": 1,
      "fields": {
        "llm.load.contextLength": "36864",
        "llm.load.numParallelSessions": "1",
        "llm.load.llama.flashAttention": "true",
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.speculativeDecoding.draftDflashSidecar": "true",
        "llm.load.speculativeDecoding.draftModel": "\"unsloth/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-GGUF/dflash-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4.gguf\""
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

- `thinking-cut-short`: 38 answers whose thinking was stopped at its limit: more room might have changed them
