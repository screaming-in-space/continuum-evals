# Judgement — 05-swift-qwen4-plain

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 830.4s

| Measure | Count |
|---|---|
| Claims judged | 277 |
| Clean (all five axes) | 202 (73 %) |
| Unsupported | 17 |
| Unfaithful | 20 |
| Not atomic | 4 |
| Not standalone | 8 |
| Wrong kind | 48 |
| Missed (recall) | 14 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 16 |
| Sections judged | 16 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 277 |
| Facts judged | 277 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 11 |
| Rule -> Behaviour | 9 |
| Rule -> Status | 4 |
| Behaviour -> Rule | 3 |
| Decision -> Design | 3 |
| Design -> Rule | 3 |
| Rule -> Definition | 3 |
| Decision -> Status | 2 |
| Intent -> Design | 2 |
| Rule -> Design | 2 |
| Behaviour -> Status | 1 |
| Decision -> Rule | 1 |
| Definition -> Status | 1 |
| Design -> Definition | 1 |
| Design -> Status | 1 |
| Intent -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
