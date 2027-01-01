# Judgement — 07-lightning-prod-base

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 380.6s

| Measure | Count |
|---|---|
| Claims judged | 108 |
| Clean (all five axes) | 36 (33 %) |
| Unsupported | 44 |
| Unfaithful | 23 |
| Not atomic | 25 |
| Not standalone | 2 |
| Wrong kind | 14 |
| Missed (recall) | 20 |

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
| Design -> Behaviour | 4 |
| Definition -> Design | 3 |
| Purpose -> Behaviour | 2 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
