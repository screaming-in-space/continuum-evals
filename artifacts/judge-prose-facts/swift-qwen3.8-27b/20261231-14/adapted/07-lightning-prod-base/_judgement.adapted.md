# Judgement — 07-lightning-prod-base

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 321.7s

| Measure | Count |
|---|---|
| Claims judged | 108 |
| Clean (all five axes) | 34 (31 %) |
| Unsupported | 45 |
| Unfaithful | 47 |
| Not atomic | 29 |
| Not standalone | 12 |
| Wrong kind | 11 |
| Missed (recall) | 14 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 7 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 108 |
| Facts judged | 108 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 5 |
| Design -> Behaviour | 2 |
| Design -> Status | 2 |
| Design -> Decision | 1 |
| Purpose -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
