# Judgement — 06-swift-qwen4-think

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 734.0s

| Measure | Count |
|---|---|
| Claims judged | 405 |
| Clean (all five axes) | 349 (86 %) |
| Unsupported | 6 |
| Unfaithful | 9 |
| Not atomic | 1 |
| Not standalone | 3 |
| Wrong kind | 47 |
| Missed (recall) | 3 |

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
| Design -> Behaviour | 18 |
| Rule -> Behaviour | 9 |
| Rule -> Status | 4 |
| Design -> Definition | 3 |
| Rule -> Design | 3 |
| Rule -> Purpose | 3 |
| Behaviour -> Design | 1 |
| Behaviour -> Rule | 1 |
| Decision -> Design | 1 |
| Decision -> Purpose | 1 |
| Definition -> Behaviour | 1 |
| Definition -> Status | 1 |
| Design -> Purpose | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
