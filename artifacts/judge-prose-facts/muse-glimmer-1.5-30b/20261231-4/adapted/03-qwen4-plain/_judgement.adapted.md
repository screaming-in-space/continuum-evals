# Judgement — 03-qwen4-plain

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 933.4s

| Measure | Count |
|---|---|
| Claims judged | 364 |
| Clean (all five axes) | 286 (79 %) |
| Unsupported | 30 |
| Unfaithful | 8 |
| Not atomic | 10 |
| Not standalone | 1 |
| Wrong kind | 51 |
| Missed (recall) | 14 |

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
| Rule -> Definition | 8 |
| Rule -> Behaviour | 7 |
| Design -> Behaviour | 5 |
| Rule -> Design | 5 |
| Design -> Definition | 4 |
| Status -> Behaviour | 4 |
| Decision -> Design | 3 |
| Definition -> Behaviour | 2 |
| Rule -> Purpose | 2 |
| Rule -> Status | 2 |
| Decision -> Behaviour | 1 |
| Decision -> Definition | 1 |
| Decision -> Status | 1 |
| Definition -> Design | 1 |
| Definition -> Purpose | 1 |
| Definition -> Rule | 1 |
| Definition -> Status | 1 |
| Purpose -> Definition | 1 |
| Purpose -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
