# Judgement — 12-swift-qwen4-fable-base

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 360.3s

| Measure | Count |
|---|---|
| Claims judged | 118 |
| Clean (all five axes) | 101 (86 %) |
| Unsupported | 1 |
| Unfaithful | 2 |
| Not atomic | 3 |
| Not standalone | 2 |
| Wrong kind | 12 |
| Missed (recall) | 3 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 9 |
| Sections judged | 9 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 118 |
| Facts judged | 118 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Behaviour -> Purpose | 5 |
| Design -> Behaviour | 3 |
| Design -> Status | 1 |
| Intent -> Design | 1 |
| Intent -> Purpose | 1 |
| Rule -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
