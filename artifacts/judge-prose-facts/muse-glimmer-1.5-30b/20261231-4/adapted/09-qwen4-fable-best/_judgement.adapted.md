# Judgement — 09-qwen4-fable-best

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 370.1s

| Measure | Count |
|---|---|
| Claims judged | 116 |
| Clean (all five axes) | 97 (84 %) |
| Unsupported | 1 |
| Unfaithful | 3 |
| Not atomic | 2 |
| Not standalone | 4 |
| Wrong kind | 16 |
| Missed (recall) | 2 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 6 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 1 |
| Sections failed: no usable answer | 0 |
| Facts | 192 |
| Facts judged | 116 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 76 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 6 |
| Behaviour -> Intent | 2 |
| Decision -> Status | 2 |
| Behaviour -> Design | 1 |
| Behaviour -> Purpose | 1 |
| Behaviour -> Status | 1 |
| Definition -> Status | 1 |
| Design -> Decision | 1 |
| Rule -> Behaviour | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
