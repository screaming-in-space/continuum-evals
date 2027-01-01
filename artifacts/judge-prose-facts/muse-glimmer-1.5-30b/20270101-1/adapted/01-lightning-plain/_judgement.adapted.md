# Judgement — 01-lightning-plain

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Elapsed** 954.2s

| Measure | Count |
|---|---|
| Claims judged | 173 |
| Clean (all five axes) | 112 (65 %) |
| Unsupported | 7 |
| Unfaithful | 7 |
| Not atomic | 19 |
| Not standalone | 3 |
| Wrong kind | 38 |
| Missed (recall) | 35 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 16 |
| Sections judged | 16 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 173 |
| Facts judged | 173 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 22 |
| Rule -> Definition | 6 |
| Definition -> Design | 1 |
| Definition -> Status | 1 |
| Design -> Behaviour | 1 |
| Design -> Decision | 1 |
| Design -> Rule | 1 |
| Purpose -> Behaviour | 1 |
| Rule -> Decision | 1 |
| Rule -> Design | 1 |
| Rule -> Purpose | 1 |
| Rule -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
