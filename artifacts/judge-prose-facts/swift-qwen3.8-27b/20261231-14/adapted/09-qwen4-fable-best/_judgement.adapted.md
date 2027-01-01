# Judgement — 09-qwen4-fable-best

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 393.7s

| Measure | Count |
|---|---|
| Claims judged | 192 |
| Clean (all five axes) | 157 (82 %) |
| Unsupported | 1 |
| Unfaithful | 5 |
| Not atomic | 4 |
| Not standalone | 10 |
| Wrong kind | 20 |
| Missed (recall) | 8 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 7 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 192 |
| Facts judged | 192 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 8 |
| Design -> Status | 4 |
| Decision -> Status | 2 |
| Behaviour -> Status | 1 |
| Decision -> Intent | 1 |
| Definition -> Status | 1 |
| Design -> Rule | 1 |
| Rule -> Behaviour | 1 |
| Status -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
