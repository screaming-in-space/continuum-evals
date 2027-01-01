# nemotron-3-nano-4b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 49.0*, capped from 78.1 (66.4 to 89.0) | Not for this | -12.6 (-25.5 to 0.2), not told apart | sections-lost (5.0%, at most 2.0%) |
| extract-code | adapted | 49.0*, capped from 64.8 (54.3 to 71.1) | Not for this | -33.5 (-44.7 to -26.3) | says-little (35.0%, at least 50.0%) |
| chat | adapted | 67.7* (55.8 to 78.0) | Holds it | - | - |
| chat | thinking | 84.5* (74.8 to 93.1) | Take it | +16.8 (8.2 to 25.7) | - |
| write-code | adapted | 0.0 (0.0 to 0.0) | Not for this | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

<!-- thinking-level: checks/lmstudio.py -->
## Thinking level

What LM Studio ran, which is not always what was asked: on and off only. The settings further down are as they were sent.

| Roles | Asked for | Ran at |
|---|---|---|
| chat (thinking), extract-code, write-code | high | on |
| chat, extract-prose | none | off |

**No conclusion can be drawn from a thinking level:** no test compared one level with another. Chat compares thinking with not thinking, and nothing finer.
<!-- /thinking-level -->

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 24 | 0.53 s (slowest of 24) | 23.92 s (slowest of 24) | 291.3 tokens/s (slowest of 24) | - | 23.78 s (slowest of 24) |
| extract-code | adapted | 11 | 0.61 s (slowest of 11) | 11.43 s (slowest of 11) | 335.1 tokens/s (slowest of 11) | 8.47 s (slowest of 11) | 3.71 s (slowest of 11) |
| chat | adapted | 60 | 0.33 s | 2.65 s | 344.9 tokens/s (slowest of 33) | - | 2.58 s |
| chat | thinking | 60 | 0.32 s | 6.73 s | 331.1 tokens/s | 2.56 s | 4.54 s |
| write-code | adapted | 64 | 0.31 s | 29.51 s | 334.9 tokens/s | 23.81 s | 8.51 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 200 | 29.6 ms | 36.1 ms | 0.23 s | 0.08 s |
| 4k-document | 200 | 32.9 ms | 53 ms | 0.53 s | 0.28 s |

- **no-thinking:** 2026-12-31 01:18 UTC, run 20261231-2, 6839 MiB of the card in use, `artifacts/durability/nemotron-3-nano-4b/20261231-2/no-thinking/short/run-durability-nemotron-3-nano-4b-20261231-2-no-thinking-short.json`, `artifacts/durability/nemotron-3-nano-4b/20261231-2/no-thinking/context-heavy-4k/run-durability-nemotron-3-nano-4b-20261231-2-no-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**49.0*, capped from 78.1 (66.4 to 89.0): Not for this.** Fails sections-lost.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 79.5% | 116 of 146 | 31.8 |
| Reads alone | 15 | 0.0% | 98.6% | 144 of 146 | 14.8 |
| One answer each | 10 | 0.0% | 97.3% | 142 of 146 | 9.7 |
| Right kind | 10 | 12.5% | 56.2% | 82 of 146 | 5.0 |
| Accepted | 10 | 0.0% | 50.7% | 146 of 288 | 5.1 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Against the incumbent:** -12.6 (-25.5 to 0.2), not told apart, over 20 shared clusters, on supported-faithful, reads-alone, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): failed at 5.0%, 1 of 20.
- **Gate `says-little`** (at least 50.0%): passed at 92.4%, 146 of 158; accepted facts, over the 20 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2026-12-31 01:45 UTC, `artifacts/extract-prose/nemotron-3-nano-4b/20261231-2/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 25.35 s | under 200 items | 0 | 6839 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 10,807 of 16,384 | 7,589 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3-nano-4b",
  "prompt": [
    "extract-facts/1"
  ],
  "schema": [
    "fact/1"
  ],
  "thinkingApplied": "off",
  "sampling": {
    "temperature": 0.6,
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
      "servedAs": "nvidia-nemotron-3-nano-4b",
      "id": "nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16",
      "name": "Nemotron 3 Nano 4B",
      "developer": "NVIDIA",
      "quantization": "Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3-Nano-4B-Q4_K_S.gguf",
          "sha256": "0a03aa618c14742d252174d671fc059edde7e6a13f4c98b0c287d32f98fa68fa"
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
        "llm.load.seed": "{\"checked\":true,\"value\":42}"
      }
    }
  },
  "run": "20261231-2",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3, read 2026-12-30), top_k and min_p neutral, since it names none, not thinking, room for 4,174 tokens in, 8,192 out",
  "warmupTokensPerSecond": 300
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
  "thinkingApplied": "on",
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

- Supported and faithful: 13.6 points below the incumbent (95% -29.8 to -3.0)
- Right kind: 31.8 points below the incumbent (95% -54.6 to -7.4)
- fails its gate: sections lost to truncation or a loop, more than 2%, at 5.0%

**Anomalies**

- `breaks-the-schema`: 142 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 3 grades whose judge had its thinking stopped at its limit
- `loops`: 1 answers that ran to the output cap
- `needs-its-subject`: 2 facts that don't read alone, or name a member without its type
- `over-claims`: 19 facts judged supported and not faithful
- `slow-tail`: an item takes 25.4 s at p95, against the incumbent's 11.2 s
- `wrong-kind`: 64 facts whose kind isn't the expected one

## extract-code, adapted

**49.0*, capped from 64.8 (54.3 to 71.1): Not for this.** Fails says-little.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 57.1% | 12 of 21 | 22.9 |
| Reads alone | 10 | 0.0% | 81.0% | 17 of 21 | 8.1 |
| Named in full | 10 | 0.0% | 73.3% | 11 of 15 | 7.3 |
| One answer each | 10 | 0.0% | 95.2% | 20 of 21 | 9.5 |
| Right kind | 10 | 20.0% | 71.4% | 15 of 21 | 6.4 |
| Accepted | 10 | 0.0% | 40.4% | 21 of 52 | 4.0 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Against the incumbent:** -33.5 (-44.7 to -26.3), over 15 shared clusters, on supported-faithful, reads-alone, named-in-full, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): failed at 35.0%, 21 of 60; accepted facts, over the 15 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2026-12-31 01:48 UTC, `artifacts/extract-code/nemotron-3-nano-4b/20261231-2/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 11.43 s | under 200 items | 2841 | 6577 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 6,364 of 28,672 | 1,250 of 8,192 | 2,841 of 8,192 | 0 of 11 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3-nano-4b",
  "prompt": [
    "extract-code-facts/3+code-notes/csharp/1"
  ],
  "schema": [
    "fact/1"
  ],
  "thinkingApplied": "on",
  "sampling": {
    "temperature": 0.6,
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
      "servedAs": "nvidia-nemotron-3-nano-4b",
      "id": "nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16",
      "name": "Nemotron 3 Nano 4B",
      "developer": "NVIDIA",
      "quantization": "Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3-Nano-4B-Q4_K_S.gguf",
          "sha256": "0a03aa618c14742d252174d671fc059edde7e6a13f4c98b0c287d32f98fa68fa"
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
        "llm.load.seed": "{\"checked\":true,\"value\":42}"
      }
    }
  },
  "run": "20261231-2",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3, read 2026-12-30), top_k and min_p neutral, since it names none, thinking, room for 8,962 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 338.6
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
  "thinkingApplied": "on",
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

- Supported and faithful: 41.2 points below the incumbent (95% -53.3 to -27.3)
- Accepted: 56.4 points below the incumbent (95% -72.3 to -41.7)
- fails its gate: fewer than half the incumbent's facts on the same files, at 35.0%

**Anomalies**

- `breaks-the-schema`: 31 answers that don't parse, or facts the validator refuses
- `needs-its-subject`: 4 facts that don't read alone, or name a member without its type
- `over-claims`: 2 facts judged supported and not faithful
- `says-little`: 21 facts to the incumbent's 60: accepted facts, over the 15 clusters both hold
- `wrong-kind`: 6 facts whose kind isn't the expected one

## chat, adapted

**67.7* (55.8 to 78.0): Holds it.** The incumbent.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 73.5% | 36 of 49 | 36.7 |
| Explanations | 30 | 0.0% | 58.0% | over 11 | 17.4 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 01:19 UTC, `artifacts/chat/nemotron-3-nano-4b/20261231-2/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/nemotron-3-nano-4b/20261231-2/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 2.65 s | under 200 items | 0 | 6436 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,118 of 20,480 | 1,839 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3-nano-4b",
  "answeredBy": "nvidia-nemotron-3-nano-4b",
  "prompt": "the question alone, as one user message",
  "thinkingApplied": "off",
  "sampling": {
    "temperature": 1,
    "top_p": 1,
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
      "servedAs": "nvidia-nemotron-3-nano-4b",
      "id": "nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16",
      "name": "Nemotron 3 Nano 4B",
      "developer": "NVIDIA",
      "quantization": "Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3-Nano-4B-Q4_K_S.gguf",
          "sha256": "0a03aa618c14742d252174d671fc059edde7e6a13f4c98b0c287d32f98fa68fa"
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
        "llm.load.seed": "{\"checked\":true,\"value\":42}"
      }
    }
  },
  "run": "20261231-2",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3, read 2026-12-30), top_k and min_p neutral, since it names none, not thinking, room for 8,527 tokens in, 8,192 out",
  "warmupTokensPerSecond": 335.4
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
    "thinkingApplied": "off",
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

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**: none.

## chat, thinking

**84.5* (74.8 to 93.1): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 91.8% | 45 of 49 | 45.9 |
| Explanations | 30 | 0.0% | 72.3% | over 11 | 21.7 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +16.8 (8.2 to 25.7), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 01:20 UTC, `artifacts/chat/nemotron-3-nano-4b/20261231-2/thinking/judged-gemma-chat.jsonl`, `artifacts/chat/nemotron-3-nano-4b/20261231-2/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 6.74 s | under 200 items | 878 | 6649 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,296 of 32,768 | 2,339 of 8,192 | 878 of 8,192 | 0 of 60 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3-nano-4b",
  "answeredBy": "nvidia-nemotron-3-nano-4b",
  "prompt": "the question alone, as one user message",
  "thinkingApplied": "on",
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
      "servedAs": "nvidia-nemotron-3-nano-4b",
      "id": "nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16",
      "name": "Nemotron 3 Nano 4B",
      "developer": "NVIDIA",
      "quantization": "Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3-Nano-4B-Q4_K_S.gguf",
          "sha256": "0a03aa618c14742d252174d671fc059edde7e6a13f4c98b0c287d32f98fa68fa"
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
        "llm.load.seed": "{\"checked\":true,\"value\":42}"
      }
    }
  },
  "run": "20261231-2",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3, read 2026-12-30), top_k and min_p neutral, since it names none, thinking, room for 8,527 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 336.5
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
    "thinkingApplied": "off",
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

- Checked answers right: 18.4 points above the incumbent (95% 6.1 to 30.8)
- Explanations: 14.3 points above the incumbent (95% 5.4 to 26.1)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 6.7 s at p95, against the incumbent's 2.7 s

## write-code, adapted

**0.0 (0.0 to 0.0): Not for this.** Scores 0, no more than a failed gate allows (49); no incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 0.0% | 0 of 32 | 0.0 |
| Right after one repair | 30 | 0.0% | 0.0% | 0 of 32 | 0.0 |
| Compiles first time | 10 | 0.0% | 0.0% | 0 of 32 | 0.0 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2026-12-31 01:37 UTC, `artifacts/write-code/nemotron-3-nano-4b/20261231-2/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 32.4 s | under 200 items | 8163 | 6704 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 26,879 of 36,864 | 20,620 of 16,384 | 8,006 of 8,192 | 2 of 64 |

**Settings**

```json
{
  "requestedId": "nvidia-nemotron-3-nano-4b",
  "thinkingApplied": "on",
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
  "run": "20261231-2",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (NVIDIA's model card and unsloth.ai/docs/models/nemotron-3, read 2026-12-30), top_k and min_p neutral, since it names none, thinking, room for 8,962 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 338,
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "nvidia-nemotron-3-nano-4b",
      "id": "nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16",
      "name": "Nemotron 3 Nano 4B",
      "developer": "NVIDIA",
      "quantization": "Q4_K_S",
      "weights": "unsloth/NVIDIA-Nemotron-3-Nano-4B-GGUF",
      "files": [
        {
          "file": "NVIDIA-Nemotron-3-Nano-4B-Q4_K_S.gguf",
          "sha256": "0a03aa618c14742d252174d671fc059edde7e6a13f4c98b0c287d32f98fa68fa"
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
        "llm.load.seed": "{\"checked\":true,\"value\":42}"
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

- `loops`: 2 answers that ran to the output cap
- `thinking-cut-short`: 2 answers whose thinking was stopped at its limit: more room might have changed them
