# Judgement — 10-qwen4-prod-base

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 32768 max 41984 seed 42
- **Elapsed** 324.8s

| Measure | Count |
|---|---|
| Claims judged | 67 |
| Clean (all five axes) | 64 (96 %) |
| Unsupported | 0 |
| Unfaithful | 0 |
| Not atomic | 0 |
| Not standalone | 0 |
| Wrong kind | 3 |
| Missed (recall) | 7 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 4 |
| Sections judged | 4 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 67 |
| Facts judged | 67 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 1 |
| Rule -> Design | 1 |
| Status -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
