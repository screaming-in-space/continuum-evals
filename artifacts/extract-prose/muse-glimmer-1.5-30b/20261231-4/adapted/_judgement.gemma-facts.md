# Judgement — adapted

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 472.0s

| Measure | Count |
|---|---|
| Claims judged | 255 |
| Clean (all five axes) | 243 (95 %) |
| Unsupported | 2 |
| Unfaithful | 4 |
| Not atomic | 0 |
| Not standalone | 1 |
| Wrong kind | 8 |
| Missed (recall) | 15 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 20 |
| Sections judged | 19 |
| Sections with no facts, not sent | 1 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 255 |
| Facts judged | 255 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Behaviour -> Purpose | 2 |
| Behaviour -> Design | 1 |
| Definition -> Design | 1 |
| Definition -> Status | 1 |
| Design -> Behaviour | 1 |
| Design -> Intent | 1 |
| Design -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
