# Judgement — 05-swift-qwen4-plain

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 533.1s

| Measure | Count |
|---|---|
| Claims judged | 277 |
| Clean (all five axes) | 252 (91 %) |
| Unsupported | 2 |
| Unfaithful | 5 |
| Not atomic | 2 |
| Not standalone | 0 |
| Wrong kind | 19 |
| Missed (recall) | 2 |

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
| Intent -> Design | 3 |
| Decision -> Purpose | 2 |
| Definition -> Status | 2 |
| Rule -> Behaviour | 2 |
| Rule -> Design | 2 |
| Behaviour -> Rule | 1 |
| Behaviour -> Status | 1 |
| Decision -> Behaviour | 1 |
| Decision -> Design | 1 |
| Decision -> Rule | 1 |
| Design -> Definition | 1 |
| Status -> Behaviour | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
