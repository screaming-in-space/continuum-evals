# Judgement — 08-qwen4-fable-base

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Elapsed** 394.0s

| Measure | Count |
|---|---|
| Claims judged | 82 |
| Clean (all five axes) | 74 (90 %) |
| Unsupported | 1 |
| Unfaithful | 1 |
| Not atomic | 2 |
| Not standalone | 2 |
| Wrong kind | 6 |
| Missed (recall) | 6 |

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
| Rule -> Intent | 2 |
| Decision -> Intent | 1 |
| Definition -> Status | 1 |
| Design -> Behaviour | 1 |
| Rule -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
