# gemma-4-26b-a4b-it: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| extract-prose | adapted | 98.4* (96.2 to 99.6) | Take it | +7.7 (2.7 to 14.0) | - |
| extract-code | adapted | 97.3* (92.9 to 100.0) | Could take it | -0.9 (-6.2 to 2.7), not told apart | - |
| judge-prose-facts | adapted | 53.5* (41.1 to 65.3) | Holds it | - | - |
| chat | adapted | 96.3* (92.9 to 99.1) | Take it | +28.7 (19.2 to 39.1) | - |
| chat | thinking | 97.7* (94.3 to 100.0) | Take it | +30.0 (20.4 to 41.2) | - |
| write-code | adapted | 60.6 (40.3 to 80.0) | Could take it | - | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| extract-prose | adapted | 21 | 0.31 s (slowest of 21) | 20.44 s (slowest of 21) | 225.4 tokens/s (slowest of 21) | - | 20.24 s (slowest of 21) |
| extract-code | adapted | 11 | 0.27 s (slowest of 11) | 34.07 s (slowest of 11) | 241.2 tokens/s (slowest of 11) | 30.31 s (slowest of 11) | 4.25 s (slowest of 11) |
| judge-prose-facts | adapted | 167 | 0.47 s | 46.93 s | 235.9 tokens/s | 34.35 s | 13.66 s |
| chat | adapted | 60 | 0.41 s | 3.75 s | 246.8 tokens/s | - | 3.69 s |
| chat | thinking | 60 | 0.46 s | 14.7 s | 244.9 tokens/s | 11.47 s | 4.16 s |
| write-code | adapted | 48 | 0.44 s | 44.9 s | 238.9 tokens/s | 34.08 s | 19.82 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 28.4 ms | - | 0.24 s | 0.04 s |
| 4k-document | 40 | 33.9 ms | - | 0.62 s | 0.38 s |

- **no-thinking:** 2026-12-31 07:44 UTC, run 20261231-6, 22605 MiB of the card in use, `artifacts/durability/gemma-4-26b-a4b-it/20261231-6/no-thinking/short/run-durability-gemma-4-26b-a4b-it-20261231-6-no-thinking-short.json`, `artifacts/durability/gemma-4-26b-a4b-it/20261231-6/no-thinking/context-heavy-4k/run-durability-gemma-4-26b-a4b-it-20261231-6-no-thinking-context-heavy-4k.json`.

## extract-prose, adapted

**98.4* (96.2 to 99.6): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 97.6% | 205 of 210 | 39.1 |
| Reads alone | 15 | 0.0% | 99.5% | 209 of 210 | 14.9 |
| One answer each | 10 | 0.0% | 100.0% | 210 of 210 | 10.0 |
| Right kind | 10 | 12.5% | 98.6% | 207 of 210 | 9.8 |
| Accepted | 10 | 0.0% | 98.1% | 210 of 214 | 9.8 |
| Coverage | 15 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 85 of 100 weight, over 20 clusters (section).
- **Against the incumbent:** +7.7 (2.7 to 14.0), over 20 shared clusters, on supported-faithful, reads-alone, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 20.
- **Gate `says-little`** (at least 50.0%): passed at 132.9%, 210 of 158; accepted facts, over the 20 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-prose/1, `50f0c36fd3aae083`.
- **Run:** 2026-12-31 10:09 UTC, `artifacts/extract-prose/gemma-4-26b-a4b-it/20261231-6/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 20 | 18.77 s | under 200 items | 0 | 22605 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 8,027 of 16,384 | 4,849 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "gemma-4-26b-a4b-it",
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
    "top_k": 64,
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
      "servedAs": "gemma-4-26b-a4b-it",
      "id": "google/gemma-4-26B-A4B-it",
      "name": "Gemma 4 26B-A4B",
      "developer": "Google",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/gemma-4-26B-A4B-it-GGUF",
      "files": [
        {
          "file": "gemma-4-26B-A4B-it-UD-Q4_K_S.gguf",
          "sha256": "675de4b188a3072c9da8260fe2eddfdb7d03b16f615b6619021989d929a51b2b"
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
  "run": "20261231-6",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/gemma-4, read 2026-12-30), not thinking, room for 4,132 tokens in, 8,192 out",
  "warmupTokensPerSecond": 178.3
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
    "judge-claims/4 / claim-verdict/4"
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

**Strengths**

- One answer each: 3.2 points above the incumbent (95% 0.5 to 8.0)
- Right kind: 10.6 points above the incumbent (95% 3.7 to 23.7)
- Accepted: 29.1 points above the incumbent (95% 4.4 to 55.5)

**Weaknesses**: none.

**Anomalies**

- `breaks-the-schema`: 4 answers that don't parse, or facts the validator refuses
- `grader-cut-short`: 13 grades whose judge had its thinking stopped at its limit
- `needs-its-subject`: 1 facts that don't read alone, or name a member without its type
- `over-claims`: 5 facts judged supported and not faithful
- `wrong-kind`: 3 facts whose kind isn't the expected one

## extract-code, adapted

**97.3* (92.9 to 100.0): Could take it.** Not told apart from the incumbent; the cost decides.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Supported and faithful | 40 | 0.0% | 95.2% | 40 of 42 | 38.1 |
| Reads alone | 10 | 0.0% | 100.0% | 42 of 42 | 10.0 |
| Named in full | 10 | 0.0% | 100.0% | 31 of 31 | 10.0 |
| One answer each | 10 | 0.0% | 97.6% | 41 of 42 | 9.8 |
| Right kind | 10 | 20.0% | 97.6% | 41 of 42 | 9.7 |
| Accepted | 10 | 0.0% | 100.0% | 42 of 42 | 10.0 |
| Coverage | 10 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 90 of 100 weight, over 15 clusters (section).
- **Against the incumbent:** -0.9 (-6.2 to 2.7), not told apart, over 15 shared clusters, on supported-faithful, reads-alone, named-in-full, one-answer, right-kind, accepted.
- **Gate `sections-lost`** (at most 2.0%): passed at 0.0%, 0 of 11.
- **Gate `says-little`** (at least 50.0%): passed at 70.0%, 42 of 60; accepted facts, over the 15 clusters both hold.
- **Left out:** nothing recorded.
- **Data:** unseen-code/1, `def3713a765ba227`.
- **Run:** 2026-12-31 10:12 UTC, `artifacts/extract-code/gemma-4-26b-a4b-it/20261231-6/adapted`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 11 | 34.09 s | under 200 items | 7333 | 22871 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 10,589 of 28,672 | 1,022 of 8,192 | 7,333 of 8,192 | 0 of 11 |

**Settings**

```json
{
  "requestedId": "gemma-4-26b-a4b-it",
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
      "servedAs": "gemma-4-26b-a4b-it",
      "id": "google/gemma-4-26B-A4B-it",
      "name": "Gemma 4 26B-A4B",
      "developer": "Google",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/gemma-4-26B-A4B-it-GGUF",
      "files": [
        {
          "file": "gemma-4-26B-A4B-it-UD-Q4_K_S.gguf",
          "sha256": "675de4b188a3072c9da8260fe2eddfdb7d03b16f615b6619021989d929a51b2b"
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
  "run": "20261231-6",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/gemma-4, read 2026-12-30), thinking, room for 8,869 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 180.2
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

- `grader-cut-short`: 6 grades whose judge had its thinking stopped at its limit
- `wrong-kind`: 1 facts whose kind isn't the expected one

## judge-prose-facts, adapted

**53.5* (41.1 to 65.3): Holds it.** The incumbent.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Agrees on supported and faithful | 40 | 50.0% | 78.1% | passes kept 217 of 223, failures caught 10 of 17 | 22.5 |
| Agrees on reads alone | 20 | 50.0% | 52.0% | passes kept 215 of 215, failures caught 1 of 25 | 0.8 |
| Agrees on atomic | 15 | 50.0% | not measured | the reference has 4 failures, under 10: passes kept 236 of 236, failures caught 1 of 4 | - |
| Expected kind matches the reference's | 15 | 12.5% | 83.8% | 201 of 240 | 12.2 |
| Every claim graded once | 10 | 0.0% | 100.0% | 2901 of 2901 | 10.0 |

- **Measured:** 85 of 100 weight, over 167 clusters (section).
- **Gate `items-skipped`** (at most 1.0%): passed at 0.0%, 0 of 2901.
- **Left out:** 2661 graded only by the candidate.
- **Data:** prose-reference/1 + prose-reference/2, `8702daec618bfe33`.
- **Run:** 2026-12-31 09:20 UTC, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/01-lightning-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/02-lightning-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/03-qwen4-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/04-qwen4-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/05-swift-qwen4-plain/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/06-swift-qwen4-think/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/07-lightning-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/08-qwen4-fable-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/09-qwen4-fable-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/10-qwen4-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/11-qwen4-prod-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/12-swift-qwen4-fable-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/13-swift-qwen4-fable-best/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/14-swift-qwen4-prod-base/_verdicts.adapted.jsonl`, `artifacts/judge-prose-facts/gemma-4-26b-a4b-it/20261231-6/adapted/15-swift-qwen4-prod-best/_verdicts.adapted.jsonl`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| - | - | under 200 items | - | 22961 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 25,703 of 32,768 | 5,548 of 9,216 | 8,191 of 8,192 | 57 of 167 |

**Settings**

```json
{
  "label": "adapted",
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
  },
  "run": "20261231-6",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/gemma-4, read 2026-12-30), thinking, room for 13,463 tokens in, 9,216 out and 8,192 to think",
  "warmupTokensPerSecond": 179.9,
  "notes": [
    "prose-reference/1 is development data: prompts or rubrics may have been tuned on it"
  ],
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "gemma-4-26b-a4b-it",
      "id": "google/gemma-4-26B-A4B-it",
      "name": "Gemma 4 26B-A4B",
      "developer": "Google",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/gemma-4-26B-A4B-it-GGUF",
      "files": [
        {
          "file": "gemma-4-26B-A4B-it-UD-Q4_K_S.gguf",
          "sha256": "675de4b188a3072c9da8260fe2eddfdb7d03b16f615b6619021989d929a51b2b"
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

**Strengths**: none.

**Weaknesses**: none.

**Anomalies**

- `lenient`: 7 items it passes that the reference fails; for facts, as supported and faithful
- `strict`: 6 items it fails that the reference passes; for facts, as supported and faithful
- `thinking-cut-short`: 57 answers whose thinking was stopped at its limit: more room might have changed them

## chat, adapted

**96.3* (92.9 to 99.1): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 98.0% | 48 of 49 | 49.0 |
| Explanations | 30 | 0.0% | 93.6% | over 11 | 28.1 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +28.7 (19.2 to 39.1), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 0.0%, 0 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 09:27 UTC, `artifacts/chat/gemma-4-26b-a4b-it/20261231-6/adapted/judged-lightning-chat.jsonl`, `artifacts/chat/gemma-4-26b-a4b-it/20261231-6/adapted/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 3.76 s | under 200 items | 0 | 22932 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 5,214 of 20,480 | 1,147 of 8,192 | 0 | - |

**Settings**

```json
{
  "requestedId": "gemma-4-26b-a4b-it",
  "answeredBy": "gemma-4-26b-a4b-it",
  "prompt": "the question alone, as one user message",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "max_completion_tokens": 8192,
    "seed": 42,
    "top_k": 64,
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
      "servedAs": "gemma-4-26b-a4b-it",
      "id": "google/gemma-4-26B-A4B-it",
      "name": "Gemma 4 26B-A4B",
      "developer": "Google",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/gemma-4-26B-A4B-it-GGUF",
      "files": [
        {
          "file": "gemma-4-26B-A4B-it-UD-Q4_K_S.gguf",
          "sha256": "675de4b188a3072c9da8260fe2eddfdb7d03b16f615b6619021989d929a51b2b"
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
  "run": "20261231-6",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/gemma-4, read 2026-12-30), not thinking, room for 8,439 tokens in, 8,192 out",
  "warmupTokensPerSecond": 179.8
}
```

**Grader**

```json
{
  "checked-answers": "automatic checks, by code",
  "explanations": {
    "label": "lightning-chat",
    "model": "nvidia-nemotron-3.5-lightning-30b-a3b",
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
- Explanations: 35.6 points above the incumbent (95% 17.9 to 54.9)

**Weaknesses**: none.

**Anomalies**: none.

## chat, thinking

**97.7* (94.3 to 100.0): Take it.** Beats the incumbent by more than the interval.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Checked answers right | 50 | 0.0% | 98.0% | 48 of 49 | 49.0 |
| Explanations | 30 | 0.0% | 97.3% | over 11 | 29.2 |
| Grounded | 20 | 0.0% | not measured | no instrument yet | - |

- **Measured:** 80 of 100 weight, over 60 clusters (question).
- **Against the incumbent:** +30.0 (20.4 to 41.2), over 60 shared clusters, on checked-answers, explanations.
- **Gate `inadmissible`** (at most 5.0%): passed at 1.7%, 1 of 60.
- **Left out:** nothing recorded.
- **Data:** chat-v2, `275f5eaaff3c199a`.
- **Run:** 2026-12-31 09:20 UTC, `artifacts/chat/gemma-4-26b-a4b-it/20261231-6/thinking/judged-lightning-chat.jsonl`, `artifacts/chat/gemma-4-26b-a4b-it/20261231-6/thinking/run.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 60 | 14.7 s | under 200 items | 2855 | 22961 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 21,382 of 32,768 | 8,193 of 8,192 | 2,855 of 8,192 | 1 of 60 |

**Settings**

```json
{
  "requestedId": "gemma-4-26b-a4b-it",
  "answeredBy": "gemma-4-26b-a4b-it",
  "prompt": "the question alone, as one user message",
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
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "gemma-4-26b-a4b-it",
      "id": "google/gemma-4-26B-A4B-it",
      "name": "Gemma 4 26B-A4B",
      "developer": "Google",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/gemma-4-26B-A4B-it-GGUF",
      "files": [
        {
          "file": "gemma-4-26B-A4B-it-UD-Q4_K_S.gguf",
          "sha256": "675de4b188a3072c9da8260fe2eddfdb7d03b16f615b6619021989d929a51b2b"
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
  "run": "20261231-6",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/gemma-4, read 2026-12-30), thinking, room for 8,439 tokens in, 8,192 out and 8,192 to think",
  "warmupTokensPerSecond": 179.9
}
```

**Grader**

```json
{
  "checked-answers": "automatic checks, by code",
  "explanations": {
    "label": "lightning-chat",
    "model": "nvidia-nemotron-3.5-lightning-30b-a3b",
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
- Explanations: 39.3 points above the incumbent (95% 20.1 to 60.6)

**Weaknesses**: none.

**Anomalies**

- `loops`: 1 answers that ran to the output cap
- `slow-tail`: an item takes 14.7 s at p95, against the incumbent's 2.7 s
- `thinking-cut-short`: 1 answers whose thinking was stopped at its limit: more room might have changed them

## write-code, adapted

**60.6 (40.3 to 80.0): Could take it.** No incumbent to compare with.

| Component | Weight | Floor | Value | Counted | Points |
|---|---|---|---|---|---|
| Right first time | 60 | 0.0% | 50.0% | 16 of 32 | 30.0 |
| Right after one repair | 30 | 0.0% | 75.0% | 24 of 32 | 22.5 |
| Compiles first time | 10 | 0.0% | 81.3% | 26 of 32 | 8.1 |

- **Measured:** 100 of 100 weight, over 8 clusters (task).
- **Left out:** nothing recorded.
- **Data:** coding challenge.
- **Run:** 2026-12-31 10:02 UTC, `artifacts/write-code/gemma-4-26b-a4b-it/20261231-6/adapted/results.json`.

| Items | One item, p95 | One item, p99 | Reasoning tokens, p95 | Memory | Loads alone |
|---|---|---|---|---|---|
| 32 | 53.57 s | under 200 items | 8191 | 23286 MiB | - |

**What it needed** (tokens)

| Context, most used | Longest answer | Thinking, p95 | Answers that used all their thinking room |
|---|---|---|---|
| 25,158 of 36,864 | 16,385 of 16,384 | 8,191 of 8,192 | 38 of 48 |

**Settings**

```json
{
  "requestedId": "gemma-4-26b-a4b-it",
  "sampling": {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "min_p": 0,
    "repeat_penalty": 1,
    "reasoning_effort": "high",
    "max_tokens": 24576,
    "seed": 42,
    "thinking_budget_tokens": 8192
  },
  "arm": "adapted",
  "run": "20261231-6",
  "instruments": "instruments/1",
  "settingsFrom": "its publisher's samplers (unsloth.ai/docs/models/gemma-4, read 2026-12-30), thinking, room for 8,869 tokens in, 16,384 out and 8,192 to think",
  "warmupTokensPerSecond": 178.4,
  "producedBy": {
    "code": {
      "commit": "781064cd1d47977fd18040577ead22e0dbaed855",
      "source": "as committed"
    },
    "machine": "AMD Ryzen 9 9950X3D 16-Core Processor, 94 GB, NVIDIA GeForce RTX 5090 (32607 MiB, driver 621.47), Microsoft Windows 10.0.26300",
    "model": {
      "servedAs": "gemma-4-26b-a4b-it",
      "id": "google/gemma-4-26B-A4B-it",
      "name": "Gemma 4 26B-A4B",
      "developer": "Google",
      "quantization": "UD-Q4_K_S",
      "weights": "unsloth/gemma-4-26B-A4B-it-GGUF",
      "files": [
        {
          "file": "gemma-4-26B-A4B-it-UD-Q4_K_S.gguf",
          "sha256": "675de4b188a3072c9da8260fe2eddfdb7d03b16f615b6619021989d929a51b2b"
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

- `loops`: 1 answers that ran to the output cap
- `thinking-cut-short`: 38 answers whose thinking was stopped at its limit: more room might have changed them
