# nemotron-3.5-lightning-30b-a3b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 90.6* (84.2 to 95.0) | Holds it | - | - |
| extract-code | adapted | 92.5* (88.9 to 95.7) | Not for this | -5.7 (-10.2 to -1.7) | - |
| chat | adapted | 92.6* (84.4 to 98.3) | Take it | +24.9 (15.2 to 35.6) | - |
| chat | thinking | 96.4* (91.9 to 99.7) | Take it | +28.7 (19.5 to 39.4) | - |
| write-code | adapted | 20.9 (4.1 to 41.6) | Not for this | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 23 | 0.36 s (slowest of 23) | 12.52 s (slowest of 23) | 368.8 tokens/s (slowest of 23) | - | 12.38 s (slowest of 23) |
| extract-code | adapted | 11 | 0.25 s (slowest of 11) | 25.34 s (slowest of 11) | 345 tokens/s (slowest of 11) | 23.24 s (slowest of 11) | 3.1 s (slowest of 11) |
| chat | adapted | 60 | 0.53 s | 3.61 s | 233.5 tokens/s (slowest of 39) | - | 3.53 s |
| chat | thinking | 60 | 0.51 s | 6.41 s | 328.1 tokens/s | 4.3 s | 2.46 s |
| write-code | adapted | 58 | 2.15 s | 79.7 s | 316.9 tokens/s | 24.83 s | 52.72 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 35.6 ms | - | 0.19 s | 0.08 s |
| 4k-document | 40 | 32.6 ms | - | 0.74 s | 0.46 s |

- **no-thinking:** 2026-12-31 06:35 UTC, run 20261231-5, 27848 MiB of the card in use, `artifacts/durability/nemotron-3.5-lightning-30b-a3b/20261231-5/no-thinking/short/run-durability-nemotron-3.5-lightning-30b-a3b-20261231-5-no-thinking-short.json`, `artifacts/durability/nemotron-3.5-lightning-30b-a3b/20261231-5/no-thinking/context-heavy-4k/run-durability-nemotron-3.5-lightning-30b-a3b-20261231-5-no-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**90.6* (84.2 to 95.0): Holds it.** The incumbent.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 93.0% | 147 of 158 | 37.2 |
| Reads alone | 15 | 0.0% | 97.5% | 154 of 158 | 14.6 |
| One answer each | 10 | 0.0% | 96.8% | 153 of 158 | 9.7 |
| Right kind | 10 | 12.5% | 88.0% | 139 of 158 | 8.6 |
| Accepted | 10 | 0.0% | 69.0% | 158 of 229 | 6.9 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 20.
- **Gate `says-little`** (at least 50.0%): not checked.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2026-12-31 07:36 UTC, `artifacts/extract-prose/nemotron-3.5-lightning-30b-a3b/20261231-5/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 11.22 s | under 200 items | 0 | 27848 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 8,187 of 16,384 | 5,376 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "prompt": [
    "extract-facts/1"
  ],
  "schema": [
    "fact/1"
  ],
  "sampling": {
    "temperature": 0.2,
    "top_p": 0.95,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 0,
    "min_p": 0.01,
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
      "servedAs": "nvidia-nemotron-3.5-lightning-30b-a3b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
      "name": "Nemotron 3.5 Lightning 30B-A3B",
      "developer": "NVIDIA",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_S.gguf",
          "sha256": "98f35cfb211ee7e777f3d2625ba78931b1df870395b175ec98d775caf15705c6"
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
        "llm.load.llama.flashAttention": "false",
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-5",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/nemotron-3.5, read 2026-12-30), top_p from its file, not thinking, room for 4,174 tokens in, 8,192 out",
  "warmupTokensPerSecond": 388.5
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

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 71 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 5 grades whose judge had its thinking stopped at its limit
- `needs-its-subject`: 4 facts that don't read alone, or name a member without its type
- `over-claims`: 3 facts judged supported and not faithful
- `wrong-kind`: 19 facts whose kind isn't the expected one

## extract-code, adapted

**92.5* (88.9 to 95.7): Not for this.** Behind the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 90.0% | 36 of 40 | 36.0 |
| Reads alone | 10 | 0.0% | 100.0% | 40 of 40 | 10.0 |
| Named in full | 10 | 0.0% | 100.0% | 33 of 33 | 10.0 |
| One answer each | 10 | 0.0% | 97.5% | 39 of 40 | 9.8 |
| Right kind | 10 | 20.0% | 95.0% | 38 of 40 | 9.4 |
| Accepted | 10 | 0.0% | 81.6% | 40 of 49 | 8.2 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Against the incumbent:** -5.7 (-10.2 to -1.7), over 15 shared clusters, on supported-faithful, reads-alone, named-in-full, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): passed at 66.7%, 40 of 60; accepted facts, over the 15 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2026-12-31 07:39 UTC, `artifacts/extract-code/nemotron-3.5-lightning-30b-a3b/20261231-5/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 25.35 s | under 200 items | 8185 | 28724 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 12,196 of 28,672 | 1,281 of 8,192 | 8,185 of 8,192 | 10 of 11 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "prompt": [
    "extract-code-facts/3+code-notes/csharp/1"
  ],
  "schema": [
    "fact/1"
  ],
  "sampling": {
    "temperature": 0.6,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 0,
    "min_p": 0.01,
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
      "servedAs": "nvidia-nemotron-3.5-lightning-30b-a3b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
      "name": "Nemotron 3.5 Lightning 30B-A3B",
      "developer": "NVIDIA",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_S.gguf",
          "sha256": "98f35cfb211ee7e777f3d2625ba78931b1df870395b175ec98d775caf15705c6"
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
        "llm.load.llama.flashAttention": "false",
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-5",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/nemotron-3.5, read 2026-12-30), thinking, room for 8,962 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 435.3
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

**Weaknesses**

- Supported and faithful: 8.3 points below the incumbent (95% -16.0 to -2.6)
- Accepted: 15.1 points below the incumbent (95% -37.7 to -0.5)

**Anomalies**

- `breaks-the-schema`: 9 answers that don't parse, or facts the validator refuses
- `over-claims`: 1 facts judged supported and not faithful
- `thinking-cut-short`: 10 answers whose thinking was stopped at its limit: more room might have changed them
- `wrong-kind`: 2 facts whose kind isn't the expected one

## chat, adapted

**92.6* (84.4 to 98.3): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 95.9% | 47 of 49 | 48.0 |
| Explanations | 30 | 0.0% | 87.0% | over 11 | 26.1 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +24.9 (15.2 to 35.6), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 06:40 UTC, `artifacts/chat/nemotron-3.5-lightning-30b-a3b/20261231-5/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/nemotron-3.5-lightning-30b-a3b/20261231-5/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 3.61 s | under 200 items | 0 | 28140 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,116 of 20,480 | 1,419 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "answeredBy": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 0.2,
    "top_p": 0.95,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 0,
    "min_p": 0.01,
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
      "servedAs": "nvidia-nemotron-3.5-lightning-30b-a3b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
      "name": "Nemotron 3.5 Lightning 30B-A3B",
      "developer": "NVIDIA",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_S.gguf",
          "sha256": "98f35cfb211ee7e777f3d2625ba78931b1df870395b175ec98d775caf15705c6"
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
        "llm.load.llama.flashAttention": "false",
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-5",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/nemotron-3.5, read 2026-12-30), top_p from its file, not thinking, room for 8,527 tokens in, 8,192 out",
  "warmupTokensPerSecond": 428.4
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

- Checked answers right: 22.4 points above the incumbent (95% 11.3 to 34.0)
- Explanations: 29.0 points above the incumbent (95% 12.3 to 50.4)

**Weaknesses**: none.

**Anomalies**: none.

## chat, thinking

**96.4* (91.9 to 99.7): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 98.0% | 48 of 49 | 49.0 |
| Explanations | 30 | 0.0% | 93.8% | over 11 | 28.2 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +28.7 (19.5 to 39.4), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 06:41 UTC, `artifacts/chat/nemotron-3.5-lightning-30b-a3b/20261231-5/thinking/judged-gemma-chat.jsonl`, `artifacts/chat/nemotron-3.5-lightning-30b-a3b/20261231-5/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 6.42 s | under 200 items | 1648 | 29016 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 6,634 of 32,768 | 1,139 of 8,192 | 1,648 of 8,192 | 0 of 60 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "answeredBy": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 0.6,
    "top_p": 0.95,
    "max_completion_tokens": 16384,
    "seed": 42,
    "top_k": 0,
    "min_p": 0.01,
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
      "servedAs": "nvidia-nemotron-3.5-lightning-30b-a3b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
      "name": "Nemotron 3.5 Lightning 30B-A3B",
      "developer": "NVIDIA",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_S.gguf",
          "sha256": "98f35cfb211ee7e777f3d2625ba78931b1df870395b175ec98d775caf15705c6"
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
        "llm.load.llama.flashAttention": "false",
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-5",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/nemotron-3.5, read 2026-12-30), thinking, room for 8,527 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 428.1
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
- Explanations: 35.8 points above the incumbent (95% 19.1 to 56.0)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 6.4 s at p95, against the incumbent's 2.7 s

## write-code, adapted

**20.9 (4.1 to 41.6): Not for this.** Scores 20.9, no more than a failed gate allows (49); no incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 18.8% | 6 of 32 | 11.3 |
| Right after one repair | 30 | 0.0% | 25.0% | 8 of 32 | 7.5 |
| Compiles first time | 10 | 0.0% | 21.9% | 7 of 32 | 2.2 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2026-12-31 18:32 UTC, `artifacts/write-code/nemotron-3.5-lightning-30b-a3b/20261231-12/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 74.32 s | under 200 items | 8185 | 29805 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 42,200 of 53,248 | 16,508 of 16,384 | 8,184 of 8,192 | 44 of 58 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3.5-lightning-30b-a3b",
  "sampling": {
    "temperature": 0.6,
    "top_p": 0.95,
    "top_k": 0,
    "min_p": 0.01,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "max_tokens": 24576,
    "seed": 42,
    "thinking_budget_tokens": 8192
  },
  "arm": "adapted",
  "run": "20261231-12",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/nemotron-3.5, read 2026-12-30), thinking, room for 26,574 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 410.7,
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "nvidia-nemotron-3.5-lightning-30b-a3b",
      "id": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
      "name": "Nemotron 3.5 Lightning 30B-A3B",
      "developer": "NVIDIA",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_S.gguf",
          "sha256": "98f35cfb211ee7e777f3d2625ba78931b1df870395b175ec98d775caf15705c6"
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
        "llm.load.llama.flashAttention": "false",
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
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

- `loops`: 20 answers that ran to the output cap
- `thinking-cut-short`: 44 answers whose thinking was stopped at its limit: more room might have changed them
