# Judgement — 04-qwen4-think

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 860.8s

| Measure | Count |
|---|---|
| Claims judged | 316 |
| Clean (all five axes) | 268 (85 %) |
| Unsupported | 7 |
| Unfaithful | 9 |
| Not atomic | 4 |
| Not standalone | 4 |
| Wrong kind | 36 |
| Missed (recall) | 0 |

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
| Rule -> Design | 7 |
| Design -> Behaviour | 5 |
| Rule -> Behaviour | 5 |
| Status -> Behaviour | 4 |
| Rule -> Definition | 3 |
| Definition -> Design | 2 |
| Behaviour -> Rule | 1 |
| Decision -> Behaviour | 1 |
| Decision -> Status | 1 |
| Definition -> Status | 1 |
| Design -> Definition | 1 |
| Purpose -> Rule | 1 |
| Rule -> Decision | 1 |
| Rule -> Status | 1 |
| Status -> Design | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
