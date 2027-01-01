# Judgement — 15-swift-qwen4-prod-best

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 307.0s

| Measure | Count |
|---|---|
| Claims judged | 136 |
| Clean (all five axes) | 111 (82 %) |
| Unsupported | 0 |
| Unfaithful | 0 |
| Not atomic | 4 |
| Not standalone | 7 |
| Wrong kind | 15 |
| Missed (recall) | 9 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 5 |
| Sections judged | 5 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 136 |
| Facts judged | 136 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 5 |
| Decision -> Design | 3 |
| Rule -> Design | 2 |
| Behaviour -> Design | 1 |
| Design -> Status | 1 |
| Purpose -> Status | 1 |
| Rule -> Intent | 1 |
| Status -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
