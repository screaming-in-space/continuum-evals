# Judgement — 20261231-1-nemotron-3-nano-4b-extract-prose-adapted

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 492.0s

| Measure | Count |
|---|---|
| Claims judged | 146 |
| Clean (all five axes) | 68 (47 %) |
| Unsupported | 11 |
| Unfaithful | 29 |
| Not atomic | 4 |
| Not standalone | 2 |
| Wrong kind | 64 |
| Missed (recall) | 37 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 20 |
| Sections judged | 17 |
| Sections with no facts, not sent | 3 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 146 |
| Facts judged | 146 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 15 |
| Definition -> Behaviour | 10 |
| Rule -> Behaviour | 10 |
| Definition -> Status | 4 |
| Intent -> Behaviour | 4 |
| Intent -> Status | 4 |
| Design -> Purpose | 3 |
| Intent -> Purpose | 3 |
| Behaviour -> Purpose | 2 |
| Design -> Rule | 2 |
| Rule -> Design | 2 |
| Behaviour -> Status | 1 |
| Definition -> Purpose | 1 |
| Design -> Status | 1 |
| Intent -> Design | 1 |
| Status -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
