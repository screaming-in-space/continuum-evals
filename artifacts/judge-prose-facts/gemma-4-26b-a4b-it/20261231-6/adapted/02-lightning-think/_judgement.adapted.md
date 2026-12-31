# Judgement — 02-lightning-think

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 584.5s

| Measure | Count |
|---|---|
| Claims judged | 237 |
| Clean (all five axes) | 137 (58 %) |
| Unsupported | 13 |
| Unfaithful | 8 |
| Not atomic | 5 |
| Not standalone | 14 |
| Wrong kind | 75 |
| Missed (recall) | 16 |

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
| Rule -> Behaviour | 25 |
| Rule -> Status | 14 |
| Rule -> Definition | 7 |
| Rule -> Design | 7 |
| Rule -> Purpose | 4 |
| Design -> Behaviour | 3 |
| Behaviour -> Rule | 2 |
| Definition -> Design | 2 |
| Definition -> Status | 2 |
| Design -> Rule | 2 |
| Definition -> Behaviour | 1 |
| Definition -> Purpose | 1 |
| Intent -> Purpose | 1 |
| Purpose -> Decision | 1 |
| Purpose -> Design | 1 |
| Purpose -> Rule | 1 |
| Status -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
