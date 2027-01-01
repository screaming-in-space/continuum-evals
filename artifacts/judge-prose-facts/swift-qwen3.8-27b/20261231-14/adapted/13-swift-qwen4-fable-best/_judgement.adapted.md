# Judgement — 13-swift-qwen4-fable-best

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 346.1s

| Measure | Count |
|---|---|
| Claims judged | 151 |
| Clean (all five axes) | 122 (81 %) |
| Unsupported | 2 |
| Unfaithful | 2 |
| Not atomic | 3 |
| Not standalone | 7 |
| Wrong kind | 19 |
| Missed (recall) | 12 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 7 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 151 |
| Facts judged | 151 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Status | 7 |
| Behaviour -> Definition | 3 |
| Design -> Behaviour | 3 |
| Behaviour -> Design | 2 |
| Behaviour -> Status | 2 |
| Behaviour -> Intent | 1 |
| Behaviour -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
