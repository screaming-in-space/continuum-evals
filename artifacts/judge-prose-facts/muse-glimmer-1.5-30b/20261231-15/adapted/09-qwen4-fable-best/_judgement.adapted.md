# Judgement — 09-qwen4-fable-best

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 399.2s

| Measure | Count |
|---|---|
| Claims judged | 192 |
| Clean (all five axes) | 173 (90 %) |
| Unsupported | 2 |
| Unfaithful | 3 |
| Not atomic | 1 |
| Not standalone | 3 |
| Wrong kind | 15 |
| Missed (recall) | 1 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 7 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 192 |
| Facts judged | 192 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Status | 3 |
| Decision -> Status | 2 |
| Design -> Behaviour | 2 |
| Behaviour -> Design | 1 |
| Behaviour -> Intent | 1 |
| Decision -> Design | 1 |
| Decision -> Rule | 1 |
| Definition -> Status | 1 |
| Design -> Decision | 1 |
| Design -> Purpose | 1 |
| Rule -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
