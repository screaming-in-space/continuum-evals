# Judgement — 03-qwen4-plain

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Elapsed** 1340.4s

| Measure | Count |
|---|---|
| Claims judged | 364 |
| Clean (all five axes) | 283 (78 %) |
| Unsupported | 27 |
| Unfaithful | 28 |
| Not atomic | 17 |
| Not standalone | 1 |
| Wrong kind | 57 |
| Missed (recall) | 7 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 18 |
| Sections judged | 18 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 364 |
| Facts judged | 364 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 9 |
| Rule -> Behaviour | 9 |
| Rule -> Definition | 7 |
| Behaviour -> Design | 5 |
| Status -> Behaviour | 5 |
| Rule -> Design | 4 |
| Decision -> Behaviour | 2 |
| Decision -> Status | 2 |
| Design -> Definition | 2 |
| Decision -> Design | 1 |
| Decision -> Rule | 1 |
| Definition -> Behaviour | 1 |
| Definition -> Design | 1 |
| Definition -> Purpose | 1 |
| Design -> Rule | 1 |
| Design -> Status | 1 |
| Purpose -> Definition | 1 |
| Purpose -> Rule | 1 |
| Rule -> Decision | 1 |
| Rule -> Purpose | 1 |
| Rule -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
