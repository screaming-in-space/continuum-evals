# Judgement — 13-swift-qwen4-fable-best

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 187.3s

| Measure | Count |
|---|---|
| Claims judged | 151 |
| Clean (all five axes) | 130 (86 %) |
| Unsupported | 0 |
| Unfaithful | 1 |
| Not atomic | 0 |
| Not standalone | 0 |
| Wrong kind | 20 |
| Missed (recall) | 6 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 7 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 151 |
| Facts judged | 151 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Status | 6 |
| Design -> Behaviour | 5 |
| Behaviour -> Definition | 3 |
| Behaviour -> Intent | 3 |
| Behaviour -> Status | 2 |
| Behaviour -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
