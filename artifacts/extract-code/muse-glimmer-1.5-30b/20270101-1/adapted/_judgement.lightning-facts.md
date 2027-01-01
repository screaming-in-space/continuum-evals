# Judgement — adapted

- **Judge** `nvidia-nemotron-3.5-lightning-30b-a3b`
- **Rubric** judge-code-claims/4 / code-claim-verdict/2
- **Settings** Override: t0.6 p0.95 k0 m0.01 r1 think high budget 8192 max 17408 seed 42
- **Sent** t0.6 p0.95 k0 m0.01 r1 think high budget 8192 max 17408 seed 42
- **Elapsed** 244.3s

| Measure | Count |
|---|---|
| Claims judged | 64 |
| Clean (all five axes) | 64 (100 %) |
| Unsupported | 0 |
| Unfaithful | 0 |
| Not atomic | 0 |
| Not standalone | 0 |
| Wrong kind | 0 |
| Missed (recall) | 3 |

Rates are over the facts judged.

| Coverage | Count |
|---|---|
| Sections | 15 |
| Sections judged | 11 |
| Sections with no facts, not sent | 4 |
| Sections failed: truncated, at the output cap or a full context | 0 |
| Sections failed: no usable answer | 0 |
| Facts | 64 |
| Facts judged | 64 |
| Facts skipped by the judge | 0 |
| Facts in failed sections | 0 |
| Verdicts matching no fact, dropped | 0 |
| Duplicate verdicts, dropped | 0 |

Per-document detail is in the `*.judged.md` files beside this one.

**These numbers describe one extractor configuration against one corpus.** They are comparable only to another run over the same files with the same judge - the config hash in each run file is what makes that checkable.
