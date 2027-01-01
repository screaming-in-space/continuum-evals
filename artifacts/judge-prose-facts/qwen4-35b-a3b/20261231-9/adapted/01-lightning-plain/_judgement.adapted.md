# Judgement — 01-lightning-plain

- **Judge** `qwen4-35b-a3b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 318.3s

| Measure | Count |
|---|---|
| Claims judged | 173 |
| Clean (all five axes) | 118 (68 %) |
| Unsupported | 7 |
| Unfaithful | 8 |
| Not atomic | 18 |
| Not standalone | 7 |
| Wrong kind | 33 |
| Missed (recall) | 30 |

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
| Rule -> Behaviour | 9 |
| Behaviour -> Rule | 5 |
| Design -> Rule | 4 |
| Rule -> Definition | 3 |
| Design -> Behaviour | 2 |
| Rule -> Design | 2 |
| Definition -> Decision | 1 |
| Definition -> Design | 1 |
| Definition -> Rule | 1 |
| Design -> Decision | 1 |
| Purpose -> Behaviour | 1 |
| Purpose -> Design | 1 |
| Rule -> Decision | 1 |
| Rule -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
