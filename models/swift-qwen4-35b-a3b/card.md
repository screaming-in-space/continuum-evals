# swift-qwen4-35b-a3b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| judge-prose-facts | adapted | 59.0* (43.1 to 72.7) | Could take it | -1.3 (-15.3 to 14.4), not told apart | - |
| chat | adapted | 94.8* (89.6 to 98.8) | Take it | +27.1 (15.7 to 38.9) | - |
| chat | thinking | 98.4* (95.4 to 100.0) | Take it | +30.7 (19.6 to 42.7) | - |
| write-code | adapted | 40.3 (16.9 to 64.1) | Not for this | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| judge-prose-facts | adapted | 41 | 0.53 s | 25.1 s | 283.4 tokens/s | 21.26 s | 6.4 s |
| chat | adapted | 60 | 0.65 s | 2.93 s | 230.8 tokens/s | - | 2.8 s |
| chat | thinking | 60 | 0.67 s | 9.56 s | 236.6 tokens/s | 4.84 s | 4.57 s |
| write-code | adapted | 53 | 0.95 s | 48.22 s | 282.2 tokens/s | 32.92 s | 15.38 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 25.9 ms | - | 0.26 s | 0.12 s |
| 4k-document | 40 | 26.3 ms | - | 1 s | 0.58 s |

- **no-thinking:** 2027-01-01 05:57 UTC, run 20261231-8, 26209 MiB of the card in use, `artifacts/durability/swift-qwen4-35b-a3b/20261231-8/no-thinking/short/run-durability-swift-qwen4-35b-a3b-20261231-8-no-thinking-short.json`, `artifacts/durability/swift-qwen4-35b-a3b/20261231-8/no-thinking/context-heavy-4k/run-durability-swift-qwen4-35b-a3b-20261231-8-no-thinking-context-heavy-4k.json`.

## judge-prose-facts, adapted

**59.0* (43.1 to 72.7): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Agrees on supported and faithful | 40 | 50.0% | 84.3% | passes kept 47 of 49, failures caught 8 of 11 | 27.5 |
| Agrees on reads alone | 20 | 50.0% | 54.2% | passes kept 48 of 48, failures caught 1 of 12 | 1.7 |
| Agrees on atomic | 15 | 50.0% | not measured | the reference has 4 failures, under 10: passes kept 53 of 56, failures caught 4 of 4 | - |
| Expected kind matches the reference's | 15 | 12.5% | 76.7% | 46 of 60 | 11.0 |
| Every claim graded once | 10 | 0.0% | 100.0% | 518 of 518 | 10.0 |

- **Measured:** 85 of 100 weight, over 41 clusters (section).
- **Against the incumbent:** -1.3 (-15.3 to 14.4), not told apart, over 41 shared clusters, on supported-faithful, reads-alone, expected-kind, graded-once.
- **Gate `items-skipped`** (at most 1.0%): passed at 0.0%, 0 of 518.
- **Left out:** 458 graded only by the candidate.
- **Data:** prose-reference/1 + prose-reference/2, `619bb2a65948bff2`.
- **Run:** 2027-01-01 05:52 UTC, `artifacts/judge-prose-facts/swift-qwen4-35b-a3b/20261231-8/adapted/01-lightning-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen4-35b-a3b/20261231-8/adapted/02-lightning-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen4-35b-a3b/20261231-8/adapted/03-lightning-prod-base/_verdicts.adapted.jsonl`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| - | - | under 200 items | - | 26653 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 12,883 of 32,768 | 3,178 of 9,216 | 5,722 of 8,192 | 1 of 41 |

**Settings**

```json
{
  "label": "adapted",
  "model": "swift-qwen4-35b-a3b",
  "answeredBy": "swift-qwen4-35b-a3b",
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
    "model": "swift-qwen4-35b-a3b",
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
  "run": "20261231-8",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (UkisAI's model card, which gives none for not thinking, read 2026-12-30), thinking, room for 12,893 tokens in, 9,216 out and 8,192 to think",
  "warmupTokensPerSecond": 283.2,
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
      "servedAs": "swift-qwen4-35b-a3b",
      "id": "ukisai/Swift-Qwen4-35B-A3B",
      "name": "Swift Qwen4 35B-A3B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00001-of-00002.gguf",
          "sha256": "c9faa11481a62cc888bd97ec2684aca68dc09f4b5786f83cd2d3f4820d9139fa"
        },
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00002-of-00002.gguf",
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
- `thinking-cut-short`: 1 answers whose thinking was stopped at its limit: more room might have changed them

## chat, adapted

**94.8* (89.6 to 98.8): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 91.8% | 45 of 49 | 45.9 |
| Explanations | 30 | 0.0% | 99.6% | over 11 | 29.9 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +27.1 (15.7 to 38.9), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2027-01-01 05:54 UTC, `artifacts/chat/swift-qwen4-35b-a3b/20261231-8/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/swift-qwen4-35b-a3b/20261231-8/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 2.94 s | under 200 items | 0 | 26209 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,175 of 16,384 | 1,081 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "swift-qwen4-35b-a3b",
  "answeredBy": "swift-qwen4-35b-a3b",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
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
      "servedAs": "swift-qwen4-35b-a3b",
      "id": "ukisai/Swift-Qwen4-35B-A3B",
      "name": "Swift Qwen4 35B-A3B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00001-of-00002.gguf",
          "sha256": "c9faa11481a62cc888bd97ec2684aca68dc09f4b5786f83cd2d3f4820d9139fa"
        },
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00002-of-00002.gguf",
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
  "run": "20261231-8",
  "instruments": "instruments/1",
  "settingsFrom": "its maker's samplers, from its file, min_p and repeat_penalty neutral, since it names none, not thinking, room for 8,085 tokens in, 8,192 out",
  "warmupTokensPerSecond": 258.7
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

- Checked answers right: 18.4 points above the incumbent (95% 4.3 to 31.9)
- Explanations: 41.6 points above the incumbent (95% 20.9 to 65.9)

**Weaknesses**: none.

**Anomalies**: none.

## chat, thinking

**98.4* (95.4 to 100.0): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 98.0% | 48 of 49 | 49.0 |
| Explanations | 30 | 0.0% | 99.1% | over 11 | 29.7 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +30.7 (19.6 to 42.7), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2027-01-01 05:52 UTC, `artifacts/chat/swift-qwen4-35b-a3b/20261231-8/thinking/judged-gemma-chat.jsonl`, `artifacts/chat/swift-qwen4-35b-a3b/20261231-8/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 9.57 s | under 200 items | 1162 | 26653 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 8,109 of 32,768 | 1,571 of 8,192 | 1,162 of 8,192 | 0 of 60 |

**Settings**

```json
{
  "requestedId": "swift-qwen4-35b-a3b",
  "answeredBy": "swift-qwen4-35b-a3b",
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
      "servedAs": "swift-qwen4-35b-a3b",
      "id": "ukisai/Swift-Qwen4-35B-A3B",
      "name": "Swift Qwen4 35B-A3B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00001-of-00002.gguf",
          "sha256": "c9faa11481a62cc888bd97ec2684aca68dc09f4b5786f83cd2d3f4820d9139fa"
        },
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00002-of-00002.gguf",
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
  "run": "20261231-8",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (UkisAI's model card, which gives none for not thinking, read 2026-12-30), thinking, room for 8,085 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 283.2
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

- Checked answers right: 24.5 points above the incumbent (95% 11.4 to 38.0)
- Explanations: 41.1 points above the incumbent (95% 21.4 to 64.7)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 9.6 s at p95, against the incumbent's 2.7 s

## write-code, adapted

**40.3 (16.9 to 64.1): Not for this.** Scores 40.3, no more than a failed gate allows (49); no incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 34.4% | 11 of 32 | 20.6 |
| Right after one repair | 30 | 0.0% | 43.8% | 14 of 32 | 13.1 |
| Compiles first time | 10 | 0.0% | 65.6% | 21 of 32 | 6.6 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2027-01-01 06:22 UTC, `artifacts/write-code/swift-qwen4-35b-a3b/20261231-8/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 48.22 s | under 200 items | 8136 | 27218 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 21,285 of 53,248 | 7,451 of 16,384 | 8,163 of 8,192 | 6 of 53 |

**Settings**

```json
{
  "requestedId": "swift-qwen4-35b-a3b",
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
  "run": "20261231-8",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (UkisAI's model card, which gives none for not thinking, read 2026-12-30), thinking, room for 26,481 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 285.2,
  "producedBy": {
    "code": {
      "commit": "e91de87b54a2d27ceef23f814ad54b76e68fc8b6",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "swift-qwen4-35b-a3b",
      "id": "ukisai/Swift-Qwen4-35B-A3B",
      "name": "Swift Qwen4 35B-A3B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen4-35B-A3B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00001-of-00002.gguf",
          "sha256": "c9faa11481a62cc888bd97ec2684aca68dc09f4b5786f83cd2d3f4820d9139fa"
        },
        {
          "file": "Swift-Qwen4-35B-A3B-Q4_K_S-00002-of-00002.gguf",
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

- `thinking-cut-short`: 6 answers whose thinking was stopped at its limit: more room might have changed them
