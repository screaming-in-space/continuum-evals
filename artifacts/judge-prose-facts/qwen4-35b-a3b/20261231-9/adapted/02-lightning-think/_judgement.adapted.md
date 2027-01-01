# Judgement — 02-lightning-think

- **Judge** `qwen4-35b-a3b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 384.4s

| Measure | Count |
|---|---|
| Claims judged | 237 |
| Clean (all five axes) | 128 (54 %) |
| Unsupported | 13 |
| Unfaithful | 20 |
| Not atomic | 9 |
| Not standalone | 25 |
| Wrong kind | 77 |
| Missed (recall) | 24 |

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
| Rule -> Behaviour | 25 |
| Rule -> Design | 9 |
| Rule -> Definition | 8 |
| Rule -> Status | 6 |
| Status -> Behaviour | 5 |
| Rule -> Decision | 4 |
| Definition -> Behaviour | 3 |
| Design -> Rule | 3 |
| Definition -> Status | 2 |
| Design -> Intent | 2 |
| Definition -> Design | 1 |
| Definition -> Purpose | 1 |
| Definition -> Rule | 1 |
| Design -> Definition | 1 |
| Intent -> Behaviour | 1 |
| Purpose -> Decision | 1 |
| Purpose -> Design | 1 |
| Purpose -> Rule | 1 |
| Status -> Decision | 1 |
| Status -> Rule | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
