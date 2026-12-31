# Judgement — 15-swift-qwen4-prod-best

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 191.8s

| Measure | Count |
|---|---|
| Claims judged | 136 |
| Clean (all five axes) | 123 (90 %) |
| Unsupported | 1 |
| Unfaithful | 1 |
| Not atomic | 0 |
| Not standalone | 0 |
| Wrong kind | 13 |
| Missed (recall) | 6 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 5 |
| Sections judged | 5 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 136 |
| Facts judged | 136 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 7 |
| Design -> Status | 3 |
| Rule -> Behaviour | 2 |
| Behaviour -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
