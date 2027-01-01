# Judgement — 01-lightning-plain

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 719.5s

| Measure | Count |
|---|---|
| Claims judged | 173 |
| Clean (all five axes) | 95 (55 %) |
| Unsupported | 12 |
| Unfaithful | 14 |
| Not atomic | 18 |
| Not standalone | 16 |
| Wrong kind | 42 |
| Missed (recall) | 48 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 16 |
| Sections judged | 16 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 173 |
| Facts judged | 173 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 21 |
| Rule -> Definition | 6 |
| Rule -> Status | 4 |
| Purpose -> Behaviour | 2 |
| Purpose -> Rule | 2 |
| Rule -> Design | 2 |
| Behaviour -> Rule | 1 |
| Definition -> Design | 1 |
| Design -> Behaviour | 1 |
| Design -> Definition | 1 |
| Design -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
