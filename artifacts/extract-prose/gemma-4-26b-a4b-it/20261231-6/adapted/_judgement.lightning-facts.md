# Judgement — adapted

- **Judge** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Rubric** judge-claims/4 / claim-verdict/4
- **Settings** Override: t0.6 p0.95 k0 m0.01 r1 think high budget 8192 max 17408 seed 42
- **Sent** t0.6 p0.95 k0 m0.01 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 408.3s

| Measure | Count |
|---|---|
| Claims judged | 210 |
| Clean (all five axes) | 202 (96 %) |
| Unsupported | 0 |
| Unfaithful | 5 |
| Not atomic | 0 |
| Not standalone | 1 |
| Wrong kind | 3 |
| Missed (recall) | 7 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 20 |
| Sections judged | 19 |
| Sections with no facts, not sent | 1 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 210 |
| Facts judged | 210 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

| Wrong kind (assigned -> expected) | Count |
|---|---|
| Definition -> Behaviour | 1 |
| Definition -> Status | 1 |
| Intent -> Design | 1 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
