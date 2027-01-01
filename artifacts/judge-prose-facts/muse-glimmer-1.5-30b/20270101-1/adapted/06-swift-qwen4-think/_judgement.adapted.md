# Judgement — 06-swift-qwen4-think

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Elapsed** 1485.8s

| Measure | Count |
|---|---|
| Claims judged | 405 |
| Clean (all five axes) | 349 (86 %) |
| Unsupported | 5 |
| Unfaithful | 5 |
| Not atomic | 14 |
| Not standalone | 7 |
| Wrong kind | 32 |
| Missed (recall) | 2 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 22 |
| Sections judged | 22 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 405 |
| Facts judged | 405 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 10 |
| Rule -> Definition | 6 |
| Rule -> Decision | 4 |
| Rule -> Design | 3 |
| Design -> Definition | 2 |
| Design -> Purpose | 2 |
| Status -> Behaviour | 2 |
| Behaviour -> Rule | 1 |
| Design -> Behaviour | 1 |
| Rule -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
