# Judgement — 04-qwen4-think

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Elapsed** 1180.9s

| Measure | Count |
|---|---|
| Claims judged | 316 |
| Clean (all five axes) | 273 (86 %) |
| Unsupported | 4 |
| Unfaithful | 10 |
| Not atomic | 6 |
| Not standalone | 6 |
| Wrong kind | 25 |
| Missed (recall) | 1 |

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
| Rule -> Behaviour | 6 |
| Rule -> Design | 5 |
| Design -> Behaviour | 3 |
| Rule -> Definition | 2 |
| Status -> Behaviour | 2 |
| Behaviour -> Rule | 1 |
| Decision -> Behaviour | 1 |
| Definition -> Design | 1 |
| Purpose -> Rule | 1 |
| Rule -> Decision | 1 |
| Status -> Decision | 1 |
| Status -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
