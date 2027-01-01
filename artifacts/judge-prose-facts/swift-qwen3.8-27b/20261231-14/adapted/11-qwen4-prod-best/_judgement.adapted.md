# Judgement — 11-qwen4-prod-best

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 434.9s

| Measure | Count |
|---|---|
| Claims judged | 189 |
| Clean (all five axes) | 170 (90 %) |
| Unsupported | 4 |
| Unfaithful | 7 |
| Not atomic | 1 |
| Not standalone | 5 |
| Wrong kind | 10 |
| Missed (recall) | 13 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 8 |
| Sections judged | 8 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 189 |
| Facts judged | 189 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 5 |
| Design -> Status | 2 |
| Behaviour -> Definition | 1 |
| Rule -> Design | 1 |
| Status -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
