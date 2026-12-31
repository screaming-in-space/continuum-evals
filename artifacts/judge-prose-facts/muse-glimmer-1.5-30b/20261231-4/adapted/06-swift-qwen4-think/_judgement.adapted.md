# Judgement — 06-swift-qwen4-think

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 1138.4s

| Measure | Count |
|---|---|
| Claims judged | 405 |
| Clean (all five axes) | 350 (86 %) |
| Unsupported | 4 |
| Unfaithful | 5 |
| Not atomic | 9 |
| Not standalone | 10 |
| Wrong kind | 37 |
| Missed (recall) | 0 |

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
| Rule -> Behaviour | 9 |
| Rule -> Design | 8 |
| Rule -> Definition | 6 |
| Design -> Behaviour | 3 |
| Rule -> Decision | 3 |
| Design -> Definition | 2 |
| Status -> Behaviour | 2 |
| Decision -> Behaviour | 1 |
| Design -> Decision | 1 |
| Design -> Purpose | 1 |
| Rule -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
