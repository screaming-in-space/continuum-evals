# Judgement — adapted

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 446.8s

| Measure | Count |
|---|---|
| Claims judged | 158 |
| Clean (all five axes) | 121 (77 %) |
| Unsupported | 8 |
| Unfaithful | 4 |
| Not atomic | 5 |
| Not standalone | 4 |
| Wrong kind | 19 |
| Missed (recall) | 32 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 20 |
| Sections judged | 19 |
| Sections with no facts, not sent | 1 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 158 |
| Facts judged | 158 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Purpose -> Behaviour | 7 |
| Rule -> Status | 3 |
| Definition -> Status | 2 |
| Definition -> Behaviour | 1 |
| Definition -> Design | 1 |
| Design -> Intent | 1 |
| Design -> Rule | 1 |
| Rule -> Behaviour | 1 |
| Status -> Behaviour | 1 |
| Status -> Purpose | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
