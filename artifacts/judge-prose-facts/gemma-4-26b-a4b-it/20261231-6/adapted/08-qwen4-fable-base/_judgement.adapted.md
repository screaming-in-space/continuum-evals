# Judgement — 08-qwen4-fable-base

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 180.7s

| Measure | Count |
|---|---|
| Claims judged | 82 |
| Clean (all five axes) | 73 (89 %) |
| Unsupported | 1 |
| Unfaithful | 1 |
| Not atomic | 0 |
| Not standalone | 0 |
| Wrong kind | 8 |
| Missed (recall) | 3 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 6 |
| Sections judged | 6 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 82 |
| Facts judged | 82 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Behaviour -> Purpose | 1 |
| Behaviour -> Status | 1 |
| Definition -> Behaviour | 1 |
| Definition -> Status | 1 |
| Design -> Rule | 1 |
| Rule -> Behaviour | 1 |
| Rule -> Intent | 1 |
| Rule -> Purpose | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
