# Judgement — adapted

- **Judge** `gemma-4-26b-a4b-it`
- **Rubric** judge-code-claims/4 / code-claim-verdict/2
- **Settings** Override: t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Sent** t1 p0.95 k64 m0 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 187.4s

| Measure | Count |
|---|---|
| Claims judged | 40 |
| Clean (all five axes) | 34 (85 %) |
| Unsupported | 3 |
| Unfaithful | 3 |
| Not atomic | 1 |
| Not standalone | 0 |
| Wrong kind | 2 |
| Missed (recall) | 17 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 15 |
| Sections judged | 10 |
| Sections with no facts, not sent | 5 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 40 |
| Facts judged | 40 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Design -> Behaviour | 1 |
| Design -> Definition | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
