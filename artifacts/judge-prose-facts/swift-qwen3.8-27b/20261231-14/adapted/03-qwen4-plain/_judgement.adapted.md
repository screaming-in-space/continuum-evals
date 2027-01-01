# Judgement — 03-qwen4-plain

- **Judge** `swift-qwen3.8-27b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k20 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 955.8s

| Measure | Count |
|---|---|
| Claims judged | 364 |
| Clean (all five axes) | 272 (75 %) |
| Unsupported | 43 |
| Unfaithful | 45 |
| Not atomic | 6 |
| Not standalone | 4 |
| Wrong kind | 57 |
| Missed (recall) | 17 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 18 |
| Sections judged | 18 |
| Sections with no facts, not sent | 0 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 364 |
| Facts judged | 364 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Rule -> Behaviour | 9 |
| Rule -> Definition | 7 |
| Design -> Definition | 6 |
| Rule -> Design | 6 |
| Behaviour -> Design | 5 |
| Design -> Behaviour | 4 |
| Decision -> Design | 3 |
| Decision -> Rule | 3 |
| Decision -> Definition | 2 |
| Design -> Rule | 2 |
| Purpose -> Definition | 2 |
| Behaviour -> Definition | 1 |
| Decision -> Behaviour | 1 |
| Decision -> Status | 1 |
| Definition -> Status | 1 |
| Design -> Status | 1 |
| Purpose -> Rule | 1 |
| Rule -> Purpose | 1 |
| Rule -> Status | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
