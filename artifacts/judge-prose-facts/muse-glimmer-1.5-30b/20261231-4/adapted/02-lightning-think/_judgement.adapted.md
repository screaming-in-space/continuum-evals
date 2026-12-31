# Judgement — 02-lightning-think

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 881.8s

| Measure | Count |
|---|---|
| Claims judged | 237 |
| Clean (all five axes) | 115 (49 %) |
| Unsupported | 18 |
| Unfaithful | 20 |
| Not atomic | 28 |
| Not standalone | 22 |
| Wrong kind | 90 |
| Missed (recall) | 30 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 18 |
| Sections judged | 18 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 237 |
| Facts judged | 237 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 31 |
| Rule -> Definition | 17 |
| Rule -> Status | 9 |
| Rule -> Design | 8 |
| Status -> Behaviour | 5 |
| Definition -> Behaviour | 2 |
| Definition -> Design | 2 |
| Definition -> Status | 2 |
| Design -> Intent | 2 |
| Rule -> Decision | 2 |
| Definition -> Purpose | 1 |
| Design -> Definition | 1 |
| Design -> Rule | 1 |
| Intent -> Behaviour | 1 |
| Purpose -> Decision | 1 |
| Purpose -> Design | 1 |
| Purpose -> Rule | 1 |
| Rule -> Purpose | 1 |
| Status -> Intent | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
