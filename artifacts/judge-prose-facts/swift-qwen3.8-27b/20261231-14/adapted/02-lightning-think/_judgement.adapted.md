# Judgement — 02-lightning-think

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 911.1s

| Measure | Count |
|---|---|
| Claims judged | 237 |
| Clean (all five axes) | 97 (41 %) |
| Unsupported | 27 |
| Unfaithful | 27 |
| Not atomic | 23 |
| Not standalone | 48 |
| Wrong kind | 98 |
| Missed (recall) | 45 |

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
| Rule -> Behaviour | 29 |
| Rule -> Definition | 19 |
| Rule -> Design | 18 |
| Rule -> Status | 8 |
| Design -> Rule | 4 |
| Status -> Behaviour | 4 |
| Definition -> Status | 3 |
| Behaviour -> Definition | 2 |
| Status -> Rule | 2 |
| Definition -> Behaviour | 1 |
| Definition -> Purpose | 1 |
| Design -> Behaviour | 1 |
| Design -> Definition | 1 |
| Intent -> Status | 1 |
| Purpose -> Decision | 1 |
| Purpose -> Design | 1 |
| Purpose -> Rule | 1 |
| Rule -> Decision | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
