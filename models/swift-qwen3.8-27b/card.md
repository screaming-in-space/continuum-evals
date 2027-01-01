# swift-qwen3.8-27b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 49.0*, capped from 97.2 (94.7 to 99.3) | Not for this | +6.5 (2.8 to 12.2) | sections-lost (5.0%, at most 2.0%) |
| extract-code | adapted | 98.2* (96.7 to 100.0) | Holds it | - | - |
| judge-prose-facts | adapted | 64.9* (51.4 to 76.4) | Could take it | +11.4 (-1.5 to 24.3), not told apart | - |
| chat | adapted | 95.5* (91.5 to 98.6) | Take it | +27.8 (17.6 to 38.9) | - |
| chat | thinking | 98.3* (95.4 to 99.9) | Take it | +30.6 (20.6 to 42.1) | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 20 | 0.75 s (slowest of 20) | 25.06 s (slowest of 20) | 198 tokens/s (slowest of 19) | - | 24.65 s (slowest of 20) |
| extract-code | adapted | 11 | 0.65 s (slowest of 11) | 63.16 s (slowest of 11) | 147.5 tokens/s (slowest of 11) | 53.16 s (slowest of 11) | 9.61 s (slowest of 11) |
| judge-prose-facts | adapted | 167 | 1.25 s | 71.28 s | 148.5 tokens/s | 56.46 s | 15.37 s |
| chat | adapted | 60 | 1.36 s | 7.62 s | 144 tokens/s | - | 7.51 s |
| chat | thinking | 60 | 1.38 s | 21.95 s | 134.4 tokens/s | 19.98 s | 5.74 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 27.1 ms | - | 0.35 s | 0.12 s |
| 4k-document | 40 | 38.2 ms | - | 1.54 s | 1.13 s |

- **no-thinking:** 2027-01-01 04:44 UTC, run 20261231-14, 20728 MiB of the card in use, `artifacts/durability/swift-qwen3.8-27b/20261231-14/no-thinking/short/run-durability-swift-qwen3.8-27b-20261231-14-no-thinking-short.json`, `artifacts/durability/swift-qwen3.8-27b/20261231-14/no-thinking/context-heavy-4k/run-durability-swift-qwen3.8-27b-20261231-14-no-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**49.0*, capped from 97.2 (94.7 to 99.3): Not for this.** Fails sections-lost.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 100.0% | 153 of 153 | 40.0 |
| Reads alone | 15 | 0.0% | 100.0% | 153 of 153 | 15.0 |
| One answer each | 10 | 0.0% | 98.7% | 151 of 153 | 9.9 |
| Right kind | 10 | 12.5% | 93.5% | 143 of 153 | 9.3 |
| Accepted | 10 | 0.0% | 84.5% | 153 of 181 | 8.5 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Against the incumbent:** +6.5 (2.8 to 12.2), over 20 shared clusters, on supported-faithful, reads-alone, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): failed at 5.0%, 1 of 20.
- **Gate `says-little`** (at least 50.0%): passed at 96.8%, 153 of 158; accepted facts, over the 20 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2027-01-01 05:30 UTC, `artifacts/extract-prose/swift-qwen3.8-27b/20261231-14/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 25.07 s | under 200 items | 0 | 20629 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 8,454 of 12,288 | 5,466 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "swift-qwen3.8-27b",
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
      "servedAs": "swift-qwen3.8-27b",
      "id": "ukisai/Swift-Qwen3.8-27B",
      "name": "Swift Qwen3.8 27B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen3.8-27B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen3.8-27B-Q4_K_S.gguf",
          "sha256": "974812e92df1ce82d91aa7aafa466ef1b707c91fdd3074dfb29438aa59d279d3"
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
        "llm.load.llama.keepModelInMemory": "true",
        "llm.load.offloadKVCacheToGpu": "true",
        "llm.load.seed": "{\"checked\":true,\"value\":42}",
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-14",
  "instruments": "instruments/1",
  "settingsFrom": "its maker's samplers, from its file, not thinking, room for 3,961 tokens in, 8,192 out",
  "warmupTokensPerSecond": 161.8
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

**Weaknesses**

- fails its gate: sections lost to truncation or a loop, more than 2%, at 5.0%

**Anomalies**

- `breaks-the-schema`: 28 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 2 grades whose judge had its thinking stopped at its limit
- `loops`: 1 answers that ran to the output cap
- `slow-tail`: an item takes 25.1 s at p95, against the incumbent's 11.2 s
- `wrong-kind`: 10 facts whose kind isn't the expected one

## extract-code, adapted

**98.2* (96.7 to 100.0): Holds it.** The incumbent.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 98.3% | 59 of 60 | 39.3 |
| Reads alone | 10 | 0.0% | 100.0% | 60 of 60 | 10.0 |
| Named in full | 10 | 0.0% | 100.0% | 43 of 43 | 10.0 |
| One answer each | 10 | 0.0% | 100.0% | 60 of 60 | 10.0 |
| Right kind | 10 | 20.0% | 95.0% | 57 of 60 | 9.4 |
| Accepted | 10 | 0.0% | 96.8% | 60 of 62 | 9.7 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): not checked.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2027-01-01 05:37 UTC, `artifacts/extract-code/swift-qwen3.8-27b/20261231-14/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 63.16 s | under 200 items | 8021 | 21728 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 12,949 of 28,672 | 2,355 of 8,192 | 8,021 of 8,192 | 0 of 11 |

**Settings**

```json
{
  "requestedId": "swift-qwen3.8-27b",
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
      "servedAs": "swift-qwen3.8-27b",
      "id": "ukisai/Swift-Qwen3.8-27B",
      "name": "Swift Qwen3.8 27B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen3.8-27B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen3.8-27B-Q4_K_S.gguf",
          "sha256": "974812e92df1ce82d91aa7aafa466ef1b707c91fdd3074dfb29438aa59d279d3"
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
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-14",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (UkisAI's model card, which gives none for not thinking, read 2026-12-30), thinking, room for 8,488 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 162.5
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

- `breaks-the-schema`: 2 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 7 grades whose judge had its thinking stopped at its limit
- `over-claims`: 1 facts judged supported and not faithful
- `wrong-kind`: 3 facts whose kind isn't the expected one

## judge-prose-facts, adapted

**64.9* (51.4 to 76.4): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Agrees on supported and faithful | 40 | 50.0% | 82.8% | passes kept 212 of 223, failures caught 12 of 17 | 26.3 |
| Agrees on reads alone | 20 | 50.0% | 67.1% | passes kept 211 of 215, failures caught 9 of 25 | 6.8 |
| Agrees on atomic | 15 | 50.0% | not measured | the reference has 4 failures, under 10: passes kept 233 of 236, failures caught 4 of 4 | - |
| Expected kind matches the reference's | 15 | 12.5% | 82.9% | 199 of 240 | 12.1 |
| Every claim graded once | 10 | 0.0% | 100.0% | 2901 of 2901 | 10.0 |

- **Measured:** 85 of 100 weight, over 167 clusters (section).
- **Against the incumbent:** +11.4 (-1.5 to 24.3), not told apart, over 167 shared clusters, on supported-faithful, reads-alone, expected-kind, graded-once.
- **Gate `items-skipped`** (at most 1.0%): passed at 0.0%, 0 of 2901.
- **Left out:** 2661 graded only by the candidate.
- **Data:** prose-reference/1 + prose-reference/2, `8702daec618bfe33`.
- **Run:** 2027-01-01 04:32 UTC, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/01-lightning-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/02-lightning-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/03-qwen4-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/04-qwen4-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/05-swift-qwen4-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/06-swift-qwen4-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/07-lightning-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/08-qwen4-fable-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/09-qwen4-fable-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/10-qwen4-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/11-qwen4-prod-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/12-swift-qwen4-fable-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/13-swift-qwen4-fable-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/14-swift-qwen4-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/swift-qwen3.8-27b/20261231-14/adapted/15-swift-qwen4-prod-best/_verdicts.adapted.jsonl`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| - | - | under 200 items | - | 22013 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 25,622 of 32,768 | 6,054 of 9,216 | 8,134 of 8,192 | 28 of 167 |

**Settings**

```json
{
  "label": "adapted",
  "model": "swift-qwen3.8-27b",
  "answeredBy": "swift-qwen3.8-27b",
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
    "model": "swift-qwen3.8-27b",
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
  "run": "20261231-14",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (UkisAI's model card, which gives none for not thinking, read 2026-12-30), thinking, room for 12,879 tokens in, 9,216 out and 8,192 to think",
  "warmupTokensPerSecond": 162.9,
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
      "servedAs": "swift-qwen3.8-27b",
      "id": "ukisai/Swift-Qwen3.8-27B",
      "name": "Swift Qwen3.8 27B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen3.8-27B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen3.8-27B-Q4_K_S.gguf",
          "sha256": "974812e92df1ce82d91aa7aafa466ef1b707c91fdd3074dfb29438aa59d279d3"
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
      "note": "15 of 15 runs have no record of this judgement"
    }
  ]
}
```

**Strengths**

- Agrees on reads alone: 15.1 points above the incumbent (95% 6.1 to 24.3)

**Weaknesses**: none.

**Anomalies**

- `lenient`: 5 items it passes that the reference fails; for facts, as supported and faithful
- `strict`: 11 items it fails that the reference passes; for facts, as supported and faithful
- `thinking-cut-short`: 28 answers whose thinking was stopped at its limit: more room might have changed them

## chat, adapted

**95.5* (91.5 to 98.6): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 95.9% | 47 of 49 | 48.0 |
| Explanations | 30 | 0.0% | 94.8% | over 11 | 28.5 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +27.8 (17.6 to 38.9), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2027-01-01 04:38 UTC, `artifacts/chat/swift-qwen3.8-27b/20261231-14/adapted/judged-gemma-chat.jsonl`, `artifacts/chat/swift-qwen3.8-27b/20261231-14/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 7.62 s | under 200 items | 0 | 20728 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,559 of 16,384 | 1,754 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "swift-qwen3.8-27b",
  "answeredBy": "swift-qwen3.8-27b",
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
      "servedAs": "swift-qwen3.8-27b",
      "id": "ukisai/Swift-Qwen3.8-27B",
      "name": "Swift Qwen3.8 27B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen3.8-27B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen3.8-27B-Q4_K_S.gguf",
          "sha256": "974812e92df1ce82d91aa7aafa466ef1b707c91fdd3074dfb29438aa59d279d3"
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
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-14",
  "instruments": "instruments/1",
  "settingsFrom": "its maker's samplers, from its file, not thinking, room for 8,077 tokens in, 8,192 out",
  "warmupTokensPerSecond": 162.6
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
- Explanations: 36.8 points above the incumbent (95% 17.9 to 59.3)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 7.6 s at p95, against the incumbent's 2.7 s

## chat, thinking

**98.3* (95.4 to 99.9): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 98.0% | 48 of 49 | 49.0 |
| Explanations | 30 | 0.0% | 98.8% | over 11 | 29.7 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +30.6 (20.6 to 42.1), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2027-01-01 04:32 UTC, `artifacts/chat/swift-qwen3.8-27b/20261231-14/thinking/judged-gemma-chat.jsonl`, `artifacts/chat/swift-qwen3.8-27b/20261231-14/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 21.95 s | under 200 items | 2569 | 22013 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 11,206 of 32,768 | 2,184 of 8,192 | 2,569 of 8,192 | 0 of 60 |

**Settings**

```json
{
  "requestedId": "swift-qwen3.8-27b",
  "answeredBy": "swift-qwen3.8-27b",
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
      "servedAs": "swift-qwen3.8-27b",
      "id": "ukisai/Swift-Qwen3.8-27B",
      "name": "Swift Qwen3.8 27B",
      "developer": "UkisAI",
      "quantization": "Q4_K_S",
      "weights": "ukisai/Swift-Qwen3.8-27B-GGUF",
      "files": [
        {
          "file": "Swift-Qwen3.8-27B-Q4_K_S.gguf",
          "sha256": "974812e92df1ce82d91aa7aafa466ef1b707c91fdd3074dfb29438aa59d279d3"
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
        "llm.load.llama.speculativeDecoding.draftMtp": "true"
      }
    }
  },
  "run": "20261231-14",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (UkisAI's model card, which gives none for not thinking, read 2026-12-30), thinking, room for 8,077 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 162.9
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
- Explanations: 40.8 points above the incumbent (95% 20.3 to 64.3)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 22 s at p95, against the incumbent's 2.7 s
