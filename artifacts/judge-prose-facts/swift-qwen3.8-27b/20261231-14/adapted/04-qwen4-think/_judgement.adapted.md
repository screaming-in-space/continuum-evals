# Judgement — 04-qwen4-think

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 952.4s

| Measure | Count |
|---|---|
| Claims judged | 316 |
| Clean (all five axes) | 239 (76 %) |
| Unsupported | 14 |
| Unfaithful | 19 |
| Not atomic | 7 |
| Not standalone | 16 |
| Wrong kind | 47 |
| Missed (recall) | 6 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 17 |
| Sections judged | 17 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 316 |
| Facts judged | 316 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 15 |
| Rule -> Behaviour | 10 |
| Rule -> Design | 4 |
| Behaviour -> Rule | 2 |
| Design -> Rule | 2 |
| Status -> Behaviour | 2 |
| Behaviour -> Status | 1 |
| Decision -> Behaviour | 1 |
| Decision -> Design | 1 |
| Decision -> Purpose | 1 |
| Definition -> Design | 1 |
| Design -> Definition | 1 |
| Rule -> Decision | 1 |
| Rule -> Definition | 1 |
| Status -> Decision | 1 |
| Status -> Design | 1 |
| Status -> Purpose | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
