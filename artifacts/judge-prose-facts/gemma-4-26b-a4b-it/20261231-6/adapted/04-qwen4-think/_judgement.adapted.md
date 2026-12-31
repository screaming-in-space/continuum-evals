# Judgement — 04-qwen4-think

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 600.2s

| Measure | Count |
|---|---|
| Claims judged | 316 |
| Clean (all five axes) | 269 (85 %) |
| Unsupported | 3 |
| Unfaithful | 6 |
| Not atomic | 0 |
| Not standalone | 0 |
| Wrong kind | 42 |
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
| Rule -> Behaviour | 9 |
| Design -> Behaviour | 6 |
| Rule -> Design | 4 |
| Behaviour -> Rule | 3 |
| Design -> Rule | 3 |
| Decision -> Design | 2 |
| Decision -> Rule | 2 |
| Definition -> Design | 2 |
| Behaviour -> Status | 1 |
| Decision -> Purpose | 1 |
| Decision -> Status | 1 |
| Definition -> Status | 1 |
| Design -> Purpose | 1 |
| Intent -> Behaviour | 1 |
| Rule -> Definition | 1 |
| Rule -> Intent | 1 |
| Rule -> Status | 1 |
| Status -> Behaviour | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
