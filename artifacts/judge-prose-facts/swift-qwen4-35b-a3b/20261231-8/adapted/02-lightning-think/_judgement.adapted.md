# Judgement — 02-lightning-think

- **Judge** `swift-qwen4-35b-a3b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 299.2s

| Measure | Count |
|---|---|
| Claims judged | 237 |
| Clean (all five axes) | 134 (57 %) |
| Unsupported | 12 |
| Unfaithful | 16 |
| Not atomic | 13 |
| Not standalone | 21 |
| Wrong kind | 70 |
| Missed (recall) | 23 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 18 |
| Sections judged | 18 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 237 |
| Facts judged | 237 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 18 |
| Rule -> Design | 13 |
| Rule -> Status | 9 |
| Rule -> Definition | 7 |
| Status -> Behaviour | 5 |
| Design -> Rule | 4 |
| Definition -> Purpose | 3 |
| Definition -> Behaviour | 2 |
| Definition -> Status | 2 |
| Design -> Definition | 1 |
| Intent -> Rule | 1 |
| Purpose -> Decision | 1 |
| Purpose -> Design | 1 |
| Purpose -> Rule | 1 |
| Rule -> Decision | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
