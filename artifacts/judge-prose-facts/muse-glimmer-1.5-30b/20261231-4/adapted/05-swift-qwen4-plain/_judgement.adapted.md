# Judgement — 05-swift-qwen4-plain

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 787.6s

| Measure | Count |
|---|---|
| Claims judged | 277 |
| Clean (all five axes) | 225 (81 %) |
| Unsupported | 4 |
| Unfaithful | 10 |
| Not atomic | 11 |
| Not standalone | 1 |
| Wrong kind | 38 |
| Missed (recall) | 5 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 16 |
| Sections judged | 16 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 277 |
| Facts judged | 277 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 9 |
| Status -> Behaviour | 6 |
| Rule -> Design | 3 |
| Decision -> Behaviour | 2 |
| Decision -> Rule | 2 |
| Design -> Purpose | 2 |
| Decision -> Status | 1 |
| Definition -> Behaviour | 1 |
| Definition -> Design | 1 |
| Definition -> Rule | 1 |
| Definition -> Status | 1 |
| Design -> Definition | 1 |
| Design -> Status | 1 |
| Intent -> Rule | 1 |
| Rule -> Decision | 1 |
| Rule -> Definition | 1 |
| Rule -> Status | 1 |
| Status -> Design | 1 |
| Status -> Intent | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
