# Judgement — adapted

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 543.6s

| Measure | Count |
|---|---|
| Claims judged | 207 |
| Clean (all five axes) | 166 (80 %) |
| Unsupported | 11 |
| Unfaithful | 7 |
| Not atomic | 8 |
| Not standalone | 0 |
| Wrong kind | 28 |
| Missed (recall) | 26 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 20 |
| Sections judged | 20 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 207 |
| Facts judged | 207 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Intent -> Purpose | 5 |
| Behaviour -> Purpose | 4 |
| Rule -> Behaviour | 3 |
| Behaviour -> Status | 2 |
| Design -> Behaviour | 2 |
| Rule -> Design | 2 |
| Rule -> Status | 2 |
| Behaviour -> Rule | 1 |
| Decision -> Design | 1 |
| Definition -> Behaviour | 1 |
| Definition -> Design | 1 |
| Definition -> Status | 1 |
| Purpose -> Design | 1 |
| Status -> Behaviour | 1 |
| Status -> Purpose | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
