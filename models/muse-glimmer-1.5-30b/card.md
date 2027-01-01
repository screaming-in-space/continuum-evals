# muse-glimmer-1.5-30b: role card

Suite `roles/1` ([what a score means](../ROLE_EVALUATION.md)). Built by `continuum model-eval card` from `measurements/` and `durability/`; don't edit it.

| Role | Configuration | Score (95%) | Verdict | Against the incumbent | Failed |
|---|---|---|---|---|---|
| chat | adapted | 98.7* (95.9 to 100.0) | Take it | +31.1 (20.9 to 42.7) | - |

A score marked * is provisional: part of the role's weight isn't measured. An interval is the score's before any cap.

<!-- thinking-level: checks/lmstudio.py -->
## Thinking level

What LM Studio ran, which is not always what was asked: LM Studio drops the setting, so it always thinks, at the template's xhigh. The settings further down are as they were sent.

| Roles | Asked for | Ran at |
|---|---|---|
| chat | nothing | xhigh |

**No conclusion can be drawn from a thinking level:** no test compared one level with another. It thought in every role, so none of its scores is a score without thinking.
<!-- /thinking-level -->

## Speed

The roles' own items, one request at a time, each token timed as it arrived. A figure is the p95, or, from under 40 answers, the slowest. Beside the scores and never in them.

| Role | Configuration | Answers | First token | Last token | Writes at | Thinks for | Then answers for |
|---|---|---|---|---|---|---|---|
| chat | adapted | 60 | 0.86 s | 29.56 s | 140.8 tokens/s | 24.58 s | 5.61 s |

## Durability

What a durable workflow adds around a model call: the same request made directly and inside one, in turn. Every request's prompt is its own, so none is answered from a cache.

| Prompt | Runs | Durability adds, p95 | Durability adds, p99 | The call itself, p95 | Its first token, p95 |
|---|---|---|---|---|---|
| short | 40 | 28.9 ms | - | 1.38 s | 0.11 s |
| 4k-document | 40 | 30.5 ms | - | 2.06 s | 0.7 s |

- **thinking:** 2026-12-31 06:19 UTC, run 20261231-4, 24528 MiB of the card in use, `artifacts/durability/muse-glimmer-1.5-30b/20261231-4/thinking/short/run-durability-muse-glimmer-1.5-30b-20261231-4-thinking-short.json`, `artifacts/durability/muse-glimmer-1.5-30b/20261231-4/thinking/context-heavy-4k/run-durability-muse-glimmer-1.5-30b-20261231-4-thinking-context-heavy-4k.json`.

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
  "thinkingApplied": "xhigh",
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

- Checked answers right: 24.5 points above the incumbent (95% 13.2 to 36.7)
- Explanations: 42.0 points above the incumbent (95% 21.4 to 66.3)

**Weaknesses**: none.

**Anomalies**

- `slow-tail`: an item takes 29.6 s at p95, against the incumbent's 2.7 s
- `thinking-cut-short`: 1 answers whose thinking was stopped at its limit: more room might have changed them
