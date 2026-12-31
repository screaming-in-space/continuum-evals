# Judgement — 13-swift-qwen4-fable-best

- **Judge** `muse-glimmer-1.5-30b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think none budget 8192 max 17408 seed 42
- **Elapsed** 350.5s

| Measure | Count |
|---|---|
| Claims judged | 76 |
| Clean (all five axes) | 73 (96 %) |
| Unsupported | 0 |
| Unfaithful | 0 |
| Not atomic | 0 |
| Not standalone | 1 |
| Wrong kind | 2 |
| Missed (recall) | 9 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 7 |
| Sections judged | 6 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 1 |
| Sections failed: no usable answer | 0 |
| Facts | 151 |
| Facts judged | 76 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 75 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 2 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
