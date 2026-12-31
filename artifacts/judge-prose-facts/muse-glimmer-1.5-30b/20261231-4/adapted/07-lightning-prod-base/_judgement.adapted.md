# Judgement — 07-lightning-prod-base

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 317.8s

| Measure | Count |
|---|---|
| Claims judged | 108 |
| Clean (all five axes) | 39 (36 %) |
| Unsupported | 46 |
| Unfaithful | 46 |
| Not atomic | 19 |
| Not standalone | 4 |
| Wrong kind | 17 |
| Missed (recall) | 26 |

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
| Design -> Behaviour | 6 |
| Rule -> Behaviour | 5 |
| Definition -> Behaviour | 3 |
| Purpose -> Behaviour | 2 |
| Design -> Decision | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
