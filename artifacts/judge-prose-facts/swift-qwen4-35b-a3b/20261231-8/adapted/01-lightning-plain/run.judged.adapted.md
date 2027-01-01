# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `swift-qwen4-35b-a3b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **FAIL** A ranking system that weights by authority can be captured, and the party most able to capture it is whoever operates it. — not atomic, wrong kind (should be Behaviour)
  - The evidence is the verbatim sentence, so the claim's content is exactly stated, but it bundles two separable assertions (that such a ranking is capturable, and that the operator is the party most able to capture it), and it characterises a property/vulnerability of a system rather than how it is built.
- **FAIL** Guidance does not survive the authority-based ranking system; invariants enforced in code might. — wrong kind (should be Behaviour)
  - The evidence says guidance does not survive 'that' and code-enforced invariants might; the claim resolves the pronoun to the authority-weighted ranking described in the preceding sentence, which is the situation just described, and states the same contrast with the same hedge 'might'.
- **PASS** The critical constraint on drafting laws is that a law must be mechanically checkable.
  - The evidence states the critical drafting constraint as 'a law must be mechanically checkable', and the claim restates that obligation as a rule with no added condition or certainty.
- **PASS** "Do not allow false claims to dominate" is unenforceable because nothing here can adjudicate truth.
  - The evidence gives the judgement and its reason verbatim, and the claim asserts only that, keeping the reason attached.
- **FAIL** "No claim may be removed from candidacy" is a predicate over a query plan. — wrong kind (should be Rule)
  - The evidence says the quoted formulation is a predicate over a query plan; the claim repeats that, though labelling it a Definition is off, since it characterises a candidate law's checkability rather than defining a term.
- **PASS** The laws protect the process by which a store can be corrected, not truth.
  - The evidence states the laws do not protect truth and protect the correction process, which is exactly what the claim asserts as their purpose.
- **FAIL** Nothing below asserts that anything is true. — not standalone, wrong kind (should be Status)
  - The evidence is verbatim, but it is a scoping statement about what the laws assert (a status/scope fact), not an obligation, and its deictic 'below' leaves the subject unnamed for a standalone reader.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **FAIL** The first mechanical prohibition of Law Zero is to not misrepresent what you hold. — unsupported, unfaithful
  - The evidence gives the prohibition itself ("Do not misrepresent what you hold"); the claim additionally labels it "the first mechanical prohibition", an ordinal and classification the text never states — Law Zero is presented as the spirit, distinct from the four mechanical prohibitions.
- **FAIL** Law Zero was previously stated as 'be truthful', but that version was unusable. — wrong kind (should be Status)
  - The evidence states the earlier wording was "be truthful" and that version was unusable, exactly what the claim asserts, though this is a historical status statement rather than a description of how the subject is built.
- **FAIL** Four mechanical prohibitions are insufficient because rules govern only the cases they reach, and everything else is discretion where a system is actually shaped. — wrong kind (should be Design)
  - The evidence states the insufficiency and both halves of the reason verbatim; the claim adds nothing, but it explains how rules and discretion work rather than stating something that must or must not happen.
- **FAIL** A system can satisfy all four laws and still be dishonest. — wrong kind (should be Behaviour)
  - The evidence states that a store satisfying all four laws can still be dishonest, and the claim says exactly that, though it reports what is possible rather than prescribing a must or must not.
- **PASS** A system can satisfy the 'nothing deleted' law while ordering the inconvenient thing so it is never seen.
  - The evidence's table row pairs "Nothing deleted" with "ordered so the inconvenient thing is never seen", which is what the claim states.
- **PASS** A system can satisfy the 'everything reachable' law while providing a path so obscure that nobody walks it.
  - The evidence's table row pairs "Everything reachable" with a path "so obscure nobody walks it", which is what the claim states.
- **PASS** A system can satisfy the 'contradiction surfaced' law while framing one side of the contradiction as fringe.
  - The evidence's table row pairs "Contradiction surfaced" with "one side framed as fringe", which is what the claim states.
- **PASS** A system can satisfy the 'full provenance provided' law while providing provenance in a form nobody can read.
  - The evidence's table row pairs "Full provenance provided" with "a form nobody can read", which is what the claim states.
- **PASS** Law Zero forbids malicious compliance, which a rules-only system invites.
  - The evidence names the pattern malicious compliance, says a rules-only system invites it, and says Law Zero forbids it; the claim states those two linked points and nothing more.
- **FAIL** Law Zero was stated as "be truthful" in an earlier draft. — wrong kind (should be Status)
  - The evidence supports the statement about the earlier draft's wording, but it is a historical fact about wording rather than a definition of a term, and it duplicates the substance of claim 1.
- **FAIL** The "be truthful" draft of Law Zero was unusable because of the whole difficulty with spirit clauses. — wrong kind (should be Design)
  - The evidence says the reason that version was unusable is the whole difficulty with spirit clauses, which the claim reports; this is an explanatory reason about wording, not a must or must not, and it overlaps claim 1.
- **FAIL** In Law Zero, when the letter is satisfied by "Nothing deleted", the spirit is violated because the inconvenient thing is ordered so it is never seen. — unfaithful, wrong kind (should be Behaviour)
  - The evidence gives an illustrative pairing of letter-satisfied and spirit-violated, while the claim recasts it as a general conditional with a causal "because" the table never asserts, and it repeats claim 4.
- **FAIL** In Law Zero, when the letter is satisfied by "Everything reachable", the spirit is violated because everything is reachable by a path so obscure nobody walks it. — unfaithful, wrong kind (should be Behaviour)
  - The evidence gives an illustrative pairing of letter-satisfied and spirit-violated, while the claim recasts it as a general conditional with a causal "because" the table never asserts, and it repeats claim 5.
- **FAIL** In Law Zero, when the letter is satisfied by "Contradiction surfaced", the spirit is violated because one side is framed as fringe. — unfaithful, wrong kind (should be Behaviour)
  - The evidence gives an illustrative pairing of letter-satisfied and spirit-violated, while the claim recasts it as a general conditional with a causal "because" the table never asserts, and it repeats claim 6.

**Missed**
- The reason the "be truthful" wording was unusable is treated in a later section, "Why this is narrow", which the text points the reader to.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** This text explains why Asimov's Zeroth Law is problematic and emphasizes the need for precision regarding the Spirit's precedence over the four laws. — unsupported, unfaithful, not atomic
  - The quote only says Asimov got this part wrong and that precision is worthwhile, while the claim also asserts the text is about the Spirit's precedence over the four laws, which the quote does not state.
- **PASS** Asimov's Zeroth Law was to protect humanity above protecting any individual.
  - The evidence states verbatim that the Zeroth Law was to protect humanity above protecting any individual, which is exactly the definition the claim gives.
- **FAIL** The author views a spirit that can override rules not as a spirit, but as a rule with unbounded scope that will be used to justify anything. — wrong kind (should be Definition)
  - The evidence says a rule-overriding spirit is not a spirit but a rule of unbounded scope used to justify anything, and the claim says only that, hedged as the author's view.
- **PASS** The four laws are binding, and Law Zero never authorises breaking one.
  - The evidence states the four laws are binding and that Law Zero never authorises breaking one, matching the claim exactly.
- **FAIL** Law Zero governs the space that the four laws do not reach. — wrong kind (should be Behaviour)
  - The evidence says Law Zero governs the space the laws do not reach, which is precisely the claim; it describes a scope of operation rather than a prohibition.
- **PASS** If the spirit seems to require violating a law, that is a signal the law is wrong and should be amended deliberately and in the open, and should never be circumvented in the name of a higher good.
  - The evidence gives the same rule — apparent conflict means the law is wrong and must be amended deliberately and openly, never circumvented for a higher good — and the claim adds nothing.

**Missed**
- Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **FAIL** In the Context Store, no claim may be destroyed or altered, and a claim may only be superseded by another claim while remaining queryable forever. — not atomic
  - The evidence states both the prohibition on destruction and the supersession/queryability rule, and the claim restates them, but it bundles two separate assertions (what may not happen to a claim, and what must happen after supersession) that claim 1 extracts on its own.
- **PASS** In the Context Store, when a claim is superseded, the superseded claim remains queryable forever.
  - The evidence says the superseded claim remains queryable forever, and the claim asserts exactly that as a rule, without extra conditions.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The sentence 'Everything else depends on the record existing' is the stated rationale for the First Law, and the claim reproduces it as the reason the law matters, classified as Purpose.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced by `012_create-context-lineage.sql`. — unsupported, unfaithful
  - The quoted evidence is only the table header '| Enforced by | Where |', which contains no pairing of context_lineage with any SQL file, so it cannot support the assertion (the substantive row is not quoted).
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced in `012_create-context-lineage.sql`. — unsupported, unfaithful
  - Same table-header-only evidence, and the claim is a restatement of claim 3 differing only in the preposition, so it adds nothing and is not supported by the quote.
- **PASS** In the Context Store, re-ingestion is handled by supersede-and-insert, never by update-in-place.
  - The evidence says re-ingest uses supersede-and-insert and never update-in-place, which is exactly what the claim states; omitting the enforcing method merely says less.
- **PASS** In the Context Store, decay is computed at query time and never written back.
  - The evidence states decay is computed at query time and never written back, and the claim asserts both halves with the same strength.
- **FAIL** In the Context Store, the only `DELETE` path is outside GDPR user cascade. — unsupported, unfaithful
  - The evidence forbids any DELETE path outside the GDPR user cascade (i.e. DELETE exists only within that cascade), while the claim asserts the only DELETE path is outside it, inverting the rule.

**Missed**
- The supersede-and-insert rule is enforced in `ContextRepo.ReplaceSourceAsync`.
- The 'decay computed at query time, never written back' rule is enforced in 04_ACTIVATION (`B_i`) at milestone_02/04_ACTIVATION_00.md.
- The 'no DELETE path outside GDPR user cascade' rule is enforced in `IContextRepo`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** In the Context Store, no claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence is the Second Law sentence verbatim, and the claim restates it including the First-Law-cascade exception, adding only the section's subject.
- **FAIL** In the Context Store, preservation without reachability is a sealed vault, meaning a claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence gives a metaphor plus the equivalence 'unretrievable = deleted in every sense that matters', which explains why reachability matters rather than stating an obligation, so labelling it a Rule is the wrong kind.
- **PASS** In the Context Store's base-level log, the β floor prevents activation from asymptoting to −∞.
  - The table row states the β floor lives in the base-level log and that activation never runs to −∞, which is what the claim says (it simply omits the `B_i` location).
- **PASS** In the Context Store, the ceiling is min(raw, ceiling), which caps how high a claim goes and never pushes it below τ.
  - The row states the ceiling is min(raw, ceiling), capping upward movement and never pushing below τ; the claim asserts exactly that.
- **PASS** In the Context Store, candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The row states candidate generation is unthresholded and union-based so dormant claims still reach scoring, matching the claim without addition.
- **PASS** In the Context Store, an unthresholded deliberate-search path exists alongside gated recall.
  - The row states an unthresholded deliberate-search path exists alongside gated recall, and the claim restates that structural fact (omitting the `SearchCorpusAsync` location).

**Missed**
- The table also gives where each guarantee is enforced: the β floor in `B_i`, the ceiling formula in `ceiling(i)`, unthresholded candidate generation in RECALL_AND_ACTIVATION §3, and the deliberate-search path in `SearchCorpusAsync`; none of the claims record these locations.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the context store, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states the precedence principle verbatim and the claim restates it with only the document's scope prefixed, so nothing is added.
- **PASS** In the context store, laws should be pushed as far up the hierarchy as each one will go.
  - The evidence says laws should be pushed as far up the list as each will go; 'hierarchy' for 'list' is a harmless paraphrase given the list is ranked, and the qualifier is kept.
- **PASS** In the context store, the four enforcement tiers from strongest to weakest are: Tier 1 Impossible (types and absent API surface covering most of the First and Fourth Laws), Tier 2 Detected (Roslyn analyzers covering what the type system cannot express), Tier 3 Reviewed (Law Zero test answered in writing covering judgement calls in the gaps), and Tier 4 Visible (the record itself covering everything after the fact).
  - The table is quoted in full and the claim enumerates exactly the four tiers with their mechanisms, coverage and ordering; it is redundant with claims 3-6 but answers the single question 'what are the four tiers'.
- **PASS** In the context store, Tier 1 Impossible enforcement covers most of the First and Fourth Laws through types and absent API surface.
  - The table row gives tier 1's mechanism (types and absent API surface) and coverage (most of the First and Fourth Laws), and the claim keeps the 'most of' hedge.
- **PASS** In the context store, Tier 2 Detected enforcement covers what the type system cannot express through Roslyn analyzers.
  - The table row gives tier 2's mechanism (Roslyn analyzers) and coverage (what the type system cannot express), which is exactly what the claim asserts.
- **PASS** In the context store, Tier 3 Reviewed enforcement covers judgement calls in the gaps through the Law Zero test answered in writing.
  - The table row gives tier 3's mechanism (the Law Zero test, answered in writing) and coverage (judgement calls in the gaps), matching the claim without addition.
- **PASS** In the context store, Tier 4 Visible enforcement covers everything through the record itself after the fact.
  - The table row gives tier 4's mechanism (the record itself) and coverage ('everything, after the fact'), and the claim preserves the after-the-fact qualifier.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** A tool that claims to encode morality gives whoever controls that encoding authority to redefine what counts as moral, which is a redefinition attack. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted sentence only says the name matters and that "ethics linter" is wrong; the redefinition-attack mechanism the claim asserts is in the following sentence, which was not quoted.
- **FAIL** A linter does not determine correctness, it detects patterns known to precede defects. — wrong kind (should be Behaviour)
  - The quote states verbatim that a linter does not determine correctness and detects patterns known to precede defects, which is exactly the claim.
- **FAIL** A linter is heuristic, false-positive-prone, and suppressible; it never says the code is good, only that something smells. — wrong kind (should be Behaviour)
  - The quote gives the three properties and the 'never says the code is good, only that something smells' line, matching the claim word for word.
- **FAIL** `Continuum.Analyzers` checks Law violations rather than virtue. — wrong kind (should be Behaviour)
  - The quote says Continuum.Analyzers checks Law violations rather than virtue, which is what the claim asserts, though it describes what the subject checks rather than why it exists.
- **FAIL** Diagnostic `CTX0001` detects a `DELETE` against a `continuum.context_*` table outside the cascade. — wrong kind (should be Behaviour)
  - The table row states CTX0001 detects DELETE against continuum.context_* outside the cascade, and the claim asserts only that (dropping the 'First' law mapping).
- **FAIL** Diagnostic `CTX0002` detects an `UPDATE` against `context_lineage`, which is an append-only table. — wrong kind (should be Behaviour)
  - The row gives the detection and its stated reason (context_lineage is append-only), both carried into the claim.
- **FAIL** Diagnostic `CTX0003` detects a decayed or computed activation value written to a column. — wrong kind (should be Behaviour)
  - The row states CTX0003 detects a decayed or computed activation value written to a column, exactly as claimed.
- **FAIL** Diagnostic `CTX0004` detects activation computed without a floor term. — wrong kind (should be Behaviour)
  - The row states CTX0004 detects activation computed without a floor term, matching the claim.
- **FAIL** Diagnostic `CTX0005` detects candidate filtering before scoring, which is the cascade anti-pattern. — wrong kind (should be Behaviour)
  - The row gives the detection plus the stated gloss that this is the cascade anti-pattern, both present in the claim.
- **FAIL** Diagnostic `CTX0006` detects a `RecallResult` consumed for `.Included` alone, with disclosure fields discarded. — wrong kind (should be Behaviour)
  - The row states CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, which is the claim.
- **FAIL** Diagnostic `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags. — wrong kind (should be Behaviour)
  - The row states CTX0007 detects rendering an entry without its ConcretenessDeficit flags, as claimed.
- **FAIL** Diagnostic `CTX0008` detects a write path producing no lineage row. — wrong kind (should be Behaviour)
  - The row states CTX0008 detects a write path producing no lineage row, as claimed.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making `CTX0006` the diagnostic closest to catching a Law Zero violation mechanically. — wrong kind (should be Behaviour)
  - The sentence states both that CTX0006 is closest to catching a Law Zero violation mechanically and the reason (a disclosure does nothing if every caller drops it), and the claim carries both without strengthening.

**Missed**
- The naming decision itself: this tier is a laws analyzer, not a morality/ethics linter — no claim states that 'ethics linter' was rejected as the name.
- The redefinition attack is 'now shipped as a NuGet package and given the authority of a build error' — the same hazard arrives packaged and enforced, which no claim records.
- The Law each diagnostic enforces (CTX0001–CTX0003 → First, CTX0004–CTX0005 → Second, CTX0006 → Third/Zero, CTX0007 → Third, CTX0008 → Fourth) is dropped by every claim.
- The diagnostics are described as candidates ('Candidate diagnostics'), a status qualifier none of the claims keep.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, a Definition of Done requires that a change works end to end, and if it does not work end to end, it is not finished.
  - The heading states the end-to-end requirement verbatim and the claim restates it without additions.
- **PASS** In Continuum Engine, every Definition of Done ends with the end-to-end working item, and no other item substitutes for it.
  - The evidence states every Definition of Done ends with this item and nothing substitutes; the claim asserts exactly that.
- **PASS** In Continuum Engine, built, compiles and tests passing do not count as done.
  - The three negations are quoted verbatim and the claim asserts no more than that they do not count as done.
- **PASS** In Continuum Engine, done means a change was exercised through a real user or workflow path against real services, stores and models, and the result was inspected and is correct.
  - The evidence gives the full meaning of 'done' and the claim restates it, including the inspection and correctness requirement.
- **PASS** In Continuum Engine, every plan's last step is the proof: launch it as the AppHost or Console command a user would run, or run integration tests driving the real path, then show the result.
  - The claim reproduces the plan's-last-step-is-the-proof rule with both the launch options and the 'show the result' step.
- **PASS** In Continuum Engine, after a plan's proof, the documentation it affects must be updated, including each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry (one per feature per day).
  - All three close-out updates and the per-feature-per-day journal granularity are in the evidence, with only a light 'after the proof' ordering inference.
- **FAIL** In Continuum Engine, measured not assumed: a core critical feature has a BenchmarkDotNet benchmark of its functions; a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console; all benchmark code lives in src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints; results are checked in with docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and raw data moves to ../thread-unsafe — not atomic
  - Every quoted rule is stated accurately, but the claim fuses six separate rules (benchmark requirements, project location, Console role, checked-in results, artifact paths, deferral, BRIEF) into one fact.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The claim names the four LOCAL_LLM.md conditions exactly as the evidence lists them.
- **FAIL** In Continuum Engine, if a change could not be run end to end, it must be reported as unfinished: what was not run, why, and what it would take, never rounding 'most of it' up to 'done', and a component with no callers is not a working system. — not atomic
  - The reporting requirement is quoted correctly, but it is bundled with the separate principle that a component with no callers is not a working system.
- **FAIL** To close out a feature, update the documentation it affects, each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry. — unsupported, unfaithful
  - The quoted evidence is only the 'Then close it out:' bullet header, which asserts none of the three updates the claim lists.
- **PASS** When closing a feature, update the documentation it affects and each touched project's README.md.
  - The evidence line states exactly this update requirement, nothing added.
- **PASS** When closing a feature, update docs/arch/FINDINGS.md with what is complete.
  - The evidence states that docs/arch/FINDINGS.md is updated with what is complete, matching the claim.
- **PASS** When closing a feature, update the feature's journal entry; there is one entry per feature per day.
  - The journal-entry update and the one-entry-per-feature-per-day rule both appear in the quoted line.
- **PASS** A core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The text states as a DoD requirement that a core critical feature has a BenchmarkDotNet benchmark, which the claim restates as 'must have'.
- **PASS** A whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark, run from the Console.
  - The evidence requires an end-to-end Console-run benchmark for flows too complex for BenchmarkDotNet, as the claim states.
- **FAIL** All benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints. — not atomic
  - Both sentences are quoted accurately, but they answer two different questions: where benchmark code lives and what the Console is allowed to do.
- **PASS** Benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and the raw data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the checked-in location.
  - The claim reproduces the checked-in result locations, the per-run file path and the raw-data move to ../thread-unsafe without adding anything.
- **PASS** A benchmark may be deferred when the user asks; a missing one goes into docs/arch/FINDINGS.md so it is never silently skipped.
  - Deferral on user request and the FINDINGS.md logging of missing benchmarks, with its 'never silently skipped' reason, are both in the evidence.
- **PASS** A benchmark study follows docs/benchmarks/BRIEF.md: settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The claim lists the BRIEF.md study requirements exactly as the evidence enumerates them.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** In Continuum Engine, the layer dependency direction is Hosts → Services → Repos/Clients → external libs, and no layer skipping is allowed.
  - The evidence states the dependency chain Hosts → Services → Repos/Clients → external libs and 'No layer skipping', exactly what the claim asserts.
- **PASS** In Continuum Engine, repo types never leak past the service layer.
  - The evidence states verbatim that repo types 'never leak past the service layer', and the claim reproduces that prohibition without strengthening it.
- **PASS** In Continuum Engine, services return their own DTOs when the shape diverges from repo types.
  - The evidence says services 'return their own DTOs when the shape diverges', which is what the claim states about how services are structured.
- **FAIL** In Continuum Engine, services may return repo types to the host temporarily when shapes are identical early on. — wrong kind (should be Rule)
  - The evidence grants that 'when shapes are identical early on, services may return repo types temporarily', which the claim states, only making the implicit 'to the host' explicit.
- **PASS** In Continuum Engine, the host must never expose repo types.
  - The evidence states 'the host must never expose them' (repo types), matching the claim's prohibition exactly.
- **PASS** In Continuum Engine, service types (records from Core/Services/) are the domain model.
  - The evidence defines service types as records from Core/Services/ that 'are the domain model', which is precisely the claim.
- **FAIL** In Continuum Engine, hosts consume service types. — wrong kind (should be Design)
  - The evidence says 'Hosts consume these' referring to service types, so the claim is supported, but it is a statement of what hosts depend on, not a requirement.
- **PASS** In Continuum Engine, client types (DTOs from Core/Clients/) are the API contract.
  - The evidence defines client types as DTOs from Core/Clients/ that 'are the API contract', exactly as claimed.
- **PASS** In Continuum Engine, the host is the mapping layer from service types to client DTOs.
  - The evidence states 'The host is the mapping layer: service types → client DTOs', which the claim restates without addition.
- **PASS** In Continuum Engine, hosts return client DTOs from route handlers.
  - The evidence says hosts 'return client DTOs from route handlers', matching the claim.
- **PASS** In Continuum Engine, hosts depend on Clients for shared request/response contracts, and the API and its typed HTTP client use the exact same types with no duplicate DTOs in the host.
  - All three sentences — hosts depend on Clients for shared contracts, the API and typed client use the exact same types, no duplicate DTOs in the host — appear in the evidence and are asserted unchanged.
- **FAIL** In Continuum Engine, enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums. — wrong kind (should be Rule)
  - The evidence places enums in an Enums.cs file in the owning project (typically Core/Repos/ for domain enums), which is the claim, though it is a placement convention rather than a definition of a term.
- **PASS** In Continuum Engine, higher layers reference enums via project dependency.
  - The evidence states 'Higher layers reference them via project dependency', which is what the claim asserts.
- **PASS** In Continuum Engine, route handlers in Hosts/ are responsible for mapping between layers.
  - The evidence states route handlers in Hosts/ map between layers, matching the claim's assignment of mapping responsibility.
- **PASS** In Continuum Engine, services must never reference client DTOs.
  - The evidence states 'Services never reference client DTOs', which the claim restates as a prohibition.
- **PASS** In Continuum Engine, clients must never reference repo types.
  - The evidence states 'Clients never reference repo types', which the claim restates as a prohibition.

**Missed**
- Services consume repo types internally (only their return shapes are constrained).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, build a new feature through the Console first against real stores and models, and once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence is the bullet verbatim — build via the Console against real stores/models, then move the working step into a Temporal workflow that starts after the source lands in Postgres — and the claim adds only 'a new feature', which the 'Building Features' section supplies.
- **FAIL** In Continuum Engine, the Console only parses arguments, composes dependency injection and prints output; the feature logic lives in a Core project and the Console calls it through the service layer, never resolving a repository directly. — wrong kind (should be Rule)
  - The evidence states exactly the Console's limits (parses arguments, composes DI, prints, never resolves a repository) and that logic lives in a Core project reached via the service layer, but it is framed as 'only'/'never' constraints, so it is a Rule rather than a Design description.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls, so what the Console proved is what the workflow runs.
  - The evidence says a Temporal activity is a thin wrapper over the class the Console calls so that what the Console proved is what the workflow runs, and the claim reproduces both the construction and the stated reason.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence is the bullet verbatim, and the claim keeps the hedge 'where that makes sense', so nothing is strengthened or added.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **PASS** In Continuum Engine, Docker Desktop and LM Studio must be running and never shut down as part of a task.
  - The bullet states Continuum needs Docker Desktop and LM Studio running and says never to shut either down as part of a task; the claim restates exactly that without adding conditions.
- **PASS** In Continuum Engine, LM Studio may be shut down for the VRAM-leak restart in docs/models/LOCAL_LLM.md.
  - The evidence names the VRAM-leak restart in docs/models/LOCAL_LLM.md as LM Studio's one exception to the never-shut-down rule, which is what the claim asserts.
- **PASS** In Continuum Engine, Docker is started only with `docker desktop start`, which is idempotent.
  - The bullet says to start Docker only with `docker desktop start` and that it is idempotent, so the claim asserts exactly what is quoted.
- **FAIL** In Continuum Engine, Docker must never be force-killed, and Reset to factory defaults must never be used as it deletes persistent volumes. — not atomic
  - Both prohibitions and the factory-reset reason are in the evidence and faithfully stated, but they are two separate prohibitions that should have been two facts.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, as Docker killed along with its parent exits uncleanly and socket files it leaves crash its next start.
  - The bullet forbids launching Docker from a killable process and gives the unclean-exit/socket-file reason, which the claim reproduces as rule-plus-reason.
- **PASS** In Continuum Engine, a destructive command's path must be asserted as absolute and non-empty, and printed first, never built from a value that could be empty.
  - The bullet's prohibition and its required assertions (absolute, non-empty, printed first) are all in the evidence, and the claim adds nothing beyond them.

**Missed**
- The AppHost's pre-launch step starts Docker detached, for the reason that Docker must not be launched from a killable process (Design/Behaviour).
- A shell's working directory is often the repository root, which is why a destructive command's path must be asserted and printed (rationale for the destructive-path rule).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, code must not target frameworks older than .NET 10.
  - Evidence states the .NET 10 / C# 14.0 target and 'Do not target older frameworks', which is exactly the prohibition the claim states.
- **PASS** In Continuum Engine, SQL must never be concatenated.
  - Evidence says SQL is 'never concatenated', matching the claim's prohibition without strengthening it.
- **PASS** In Continuum Engine, only Dapper and Npgsql are allowed.
  - 'Dapper + Npgsql only' is the exclusivity the claim asserts, no more.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script, never add an update script.
  - The evidence explicitly says schema/seed changes edit the original init script and 'Never add an update script'.
- **FAIL** In Continuum Engine, DbUp journals scripts by name, so an existing database doesn't re-run an edited one; rebuild the dev database to apply it, and its data is disposable and dropped after extraction tests anyway. — not atomic
  - The evidence supports each element, but it bundles the DbUp journaling mechanism with the separate fact that dev data is disposable and dropped after extraction tests — two different answers; the kind Design fits the mechanism part.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states 'The init scripts alone must always build the current database' verbatim in substance.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence states 'Temporal workflows are deterministic' as a hard constraint, which the claim repeats unchanged.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Temporal Activities.
  - 'Non-determinism only inside Activities' is the restriction the claim states.
- **PASS** In Continuum Engine, clients never see Redis keys.
  - Evidence says 'Clients never see Redis keys', exactly the claim's prohibition.
- **PASS** In Continuum Engine, clients see only Gateway URLs and attach tokens.
  - The evidence's 'only Gateway URLs + attach tokens' states what clients are given, which is what the claim reports.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - Evidence states 'Gateways never call inference providers' verbatim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - 'Only Workers execute inference' is the exclusivity the claim states.
- **PASS** In Continuum Engine, when using CommunityToolkit, Span-based overloads are preferred.
  - 'prefer Span-based overloads' is stated as a preference and the claim keeps it as 'preferred' rather than escalating it.
- **PASS** In Continuum Engine, when new code touches hot paths or allocation-sensitive areas, developers must write a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches.
  - The evidence conditions on new code touching hot paths or allocation-sensitive areas and requires a BenchmarkDotNet benchmark in the named project comparing candidate approaches.
- **PASS** In Continuum Engine, use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - The evidence says 'Use [MemoryDiagnoser] + [ShortRunJob] to measure allocations empirically', matching the claim.
- **PASS** In Continuum Engine, commit the benchmark alongside the code so the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible, including the stated reason.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - 'Gut feel is not evidence — numbers are' appears in the evidence and the claim reproduces it without added certainty.
- **PASS** In Continuum Engine, fit on a balanced objective of recall and correct abstention, not recall alone.
  - The evidence instructs fitting on a balanced objective of recall and correct abstention and forbids fitting on recall alone.
- **PASS** In Continuum Engine, recall rises monotonically as a retrieval threshold falls, so fitting on recall alone will drive the threshold until the gate stops firing and the mechanism beneath it dies.
  - The claim restates the evidence's causal explanation of why recall-only fitting fails, with no added steps.
- **PASS** In Continuum Engine, where a mechanism has an invariant, apply it as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence's instruction to apply an invariant as an admissibility filter over the parameter grid rather than judging cells by eye is reproduced exactly.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records the dated rejection for failing cold-start reachability by 0.08 units; the claim says less by dropping the 'judgement call' aside, which is fine.
- **PASS** In Continuum Engine, developers must read the primary source, not summarise it.
  - 'Read the primary source, do not summarise it' is the instruction the claim states.
- **PASS** In Continuum Engine, use pdftotext to read papers, and curl -sk the paper if it is not already in docs/research/.
  - The evidence says pdftotext is available — use it, and curl -sk the paper if it is not already in docs/research/, which is what the claim asserts.
- **PASS** In Continuum Engine, where a source genuinely cannot be read, mark the claim as secondary and say why, so the recheck list already exists when access arrives.
  - The evidence's fallback instruction and its reason (the recheck list exists when access arrives) are both reproduced.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from a worked example.
  - 'Defaults come from the reference manual or the source, never from a worked example' matches the claim.
- **FAIL** In Continuum Engine, multiple secondary sources repeat tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — not standalone, wrong kind (should be Status)
  - The evidence does say secondary sources repeat the tutorial numbers and the error propagates, but this is an observation about the literature rather than a requirement, and the claim leaves 'tutorial numbers' unspecified (which tutorial, which values).
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - 'An evaluation corpus may not contain documents describing the evaluation' is the claim's own wording from the evidence.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work, because the contaminating document is always written after the list.
  - The evidence states exclusion lists do not work because the contaminating document is always written after the list, with the same reason.
- **PASS** In Continuum Engine, enforce it in code: fail the run if any corpus section mentions an arm or probe identifier.
  - 'Enforce it in code: fail the run if any corpus section mentions an arm or probe identifier' is stated in the evidence, and the colon resolves the pronoun.
- **PASS** In Continuum Engine, a results table in docs/research/memory/ overstated recall by 8 points for an entire session.
  - The evidence reports that a results table in docs/research/memory/ overstated recall by 8 points for an entire session, which is the dated event the claim reports.

**Missed**
- The language version pinned alongside the framework is C# 14.0.
- All SQL must be co-located (not only parameterized and never concatenated).
- Span-based overloads are preferred because they are zero-copy with no intermediate byte arrays.
- Existing update scripts must be folded into the init scripts and deleted.
- A search summary is not a citation.
- On 2026-09-21 four primary sources were worked from summaries (no PDF extractor installed) and the re-read overturned five claims, three about this codebase's own activation spec.
- The older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- ACT-R tutorial models set :rt -2, :ans 0.4, :lf 0.63 while the architecture defaults are 0.0, nil and 1.0.
- Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the resulting inflation is invisible.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **FAIL** In Continuum Engine, Directory.Build.props centralizes TFM, nullable, implicit usings, and version, and should not be duplicated in csproj files. — not atomic, wrong kind (should be Behaviour)
  - The bullet states Directory.Build.props centralizes TFM, nullable, implicit usings and Version and says not to duplicate them in csproj, which the claim reproduces, but it bundles the file's contents with a separate prohibition.
- **FAIL** In Continuum Engine, analyzers are treated as errors: AnalysisLevel is latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors are enabled, and any flagged issue must be fixed or suppressed at the site of occurrence with justification, while repo-wide suppressions belong in .editorconfig. — not atomic
  - Every element (latest-recommended, EnforceCodeStyleInBuild, TreatWarningsAsErrors, fix-at-site, escalate to .editorconfig) is in the evidence, but the claim merges the analyzer configuration, the fix rule and the .editorconfig escalation into one fact.
- **PASS** In Continuum Engine, a rule wrong for one site should be suppressed at that site with a justification via [SuppressMessage(...)] or a scoped #pragma, and only a rule wrong for the whole repo belongs in .editorconfig with a comment.
  - The evidence says suppress a site-specific wrong rule at that site with justification via SuppressMessage or scoped pragma, and only repo-wide wrong rules go in .editorconfig with a comment, which is exactly what the claim states.
- **PASS** In Continuum Engine, xUnit tests must pass TestContext.Current.CancellationToken (xUnit1051).
  - The evidence sentence 'Tests pass TestContext.Current.CancellationToken (xUnit1051)' in a coding-rules section states the requirement the claim asserts.
- **FAIL** In Continuum Engine, Directory.Packages.props centralizes all NuGet package version management. — wrong kind (should be Behaviour)
  - The evidence says Directory.Packages.props is central package management and all NuGet versions live there, matching the claim with no addition.
- **FAIL** In Continuum Engine, Test.Build.props auto-imports for test projects and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe, and global using Xunit. — wrong kind (should be Behaviour)
  - The evidence lists the auto-import condition and the packages/settings the file provides, and the claim restates them without adding anything.
- **PASS** In Continuum Engine, developers should not add xunit.v3, NSubstitute, coverlet, OutputType=Exe, or global using Xunit to a test csproj manually.
  - The evidence's 'Do not add these to a test csproj manually' refers back to the listed packages, which the claim correctly resolves and restates as a prohibition.
- **PASS** In Continuum Engine, xUnit v3 test projects are self-executing and require no Microsoft.NET.Test.Sdk or VS runner.
  - The evidence says there is no Microsoft.NET.Test.Sdk and no VS runner because xunit.v3 test projects are self-executing, which the claim states as a design fact with the same reason.
- **FAIL** In Continuum Engine, global.json pins the .NET SDK band and documentation should read it for live SDK values rather than quoting specific versions. — not atomic, wrong kind (should be Rule)
  - Both halves are in the evidence (global.json pins the SDK band; documentation must not quote versions but read the props files), but they answer two different questions about the file and about documentation practice.
- **FAIL** In Continuum Engine, the project prefers the latest stable release of every package and tracks cutting edge deliberately, with bumps only in Directory.Packages.props. — not atomic
  - The evidence states the preference for latest stable, the deliberate cutting-edge tracking, and bumping only in Directory.Packages.props, all of which the claim reflects (it merely omits 'never per-project').
- **FAIL** In Continuum Engine, .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference, and using placement. — wrong kind (should be Behaviour)
  - The evidence enumerates exactly what .editorconfig enforces, including braces as errors, which the claim restates faithfully.
- **PASS** In Continuum Engine, nuget.config configures the NuGet feed.
  - The evidence is a single line stating nuget.config is the NuGet feed configuration, which is all the claim says.
- **PASS** In Continuum Engine, versioning uses pure semver only (`0.1.0`) with no `-dev`, `-rc`, or `-beta` suffixes.
  - The evidence states pure semver only with an example and forbids -dev/-rc/-beta suffixes, exactly as the claim puts it.
- **FAIL** In Continuum Engine, the scripts directory contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/. — wrong kind (should be Behaviour)
  - The evidence names the two scripts and their purpose of syncing upstream reference repos into _ref/, matching the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, the .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names, so `SendPromptAsync` registers as `SendPrompt`, and calling `handle.SignalAsync("SendPromptAsync", ...)` silently drops the signal because no handler matches.
  - The evidence states the SDK strips `Async` from `[WorkflowSignal]` names, gives `SendPromptAsync` → `"SendPrompt"`, and says a call with the suffixed name is silently dropped for lack of a matching handler; the claim asserts exactly that chain.
- **FAIL** In Continuum Engine, the Same convention applies to queries, and Method GetStateAsync registers as GetState. — not standalone, wrong kind (should be Behaviour)
  - The evidence says queries follow the same suffix-stripping convention with `GetStateAsync` → `"GetState"`, but the claim labels it a Rule and carries over the phrase "the Same convention" without naming what that convention is.
- **PASS** In Continuum Engine, signal or query name strings should not be hardcoded at the call site; they must be defined once in a constants class and referenced everywhere.
  - The evidence commands never hardcoding signal/query names and defining them once in a constants class referenced everywhere; the claim restates that directive, dropping only the `ChatConstants`/`AgentConstants` examples.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence mandates the two-arg `(connectionString, namespace)` overload over the options-callback overload for `AddTemporalClient`; the claim states just that, omitting the given reason and the file pointer.
- **FAIL** In Continuum Engine, `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, will not crash the host on failure; errors are only visible in logs. — wrong kind (should be Definition)
  - The evidence explains what `BackgroundServiceExceptionBehavior.Ignore` means (hosted services don't crash the host, errors only in logs), which is an explanation of a setting's meaning rather than something that must or must not happen.
- **PASS** In Continuum Engine, if the Temporal worker starts but never processes workflows, silent connection errors should be checked.
  - The evidence's troubleshooting step — check for silent connection errors if the worker starts but never processes workflows — is restated by the claim as a directive with no added condition or certainty.

**Missed**
- A mis-named signal is still delivered and accepted by the server and remains visible in the event history, with no error and no log at all.
- As a result of the silent drop, the workflow sits on `WaitConditionAsync` forever.
- The constants classes given as examples for signal/query names are `ChatConstants` and `AgentConstants`.
- The `AddTemporalClient` configuration referred to can be found in `TemporalServiceExtensions.cs`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, code never swallows exceptions.
  - The evidence states the prohibition 'Never swallow exceptions' and the claim asserts exactly that prohibition scoped to the Continuum Engine rules.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence states 'API errors return RFC 9457 Problem Details' and the claim repeats that single requirement without addition or softening.
- **FAIL** In Continuum Engine, when a worker fails, the step is marked FAILED in Postgres and an error category is emitted, not a stack trace. — not atomic, wrong kind (should be Rule)
  - The evidence gives the imperative worker-failure procedure (mark step FAILED in Postgres; emit error category, not a stack trace) and the claim states it accurately, but it bundles two distinct requirements — how the failure is persisted and what is emitted — and the imperative form makes it a rule rather than a description of what something does.
- **PASS** In Continuum Engine, sensitive data must never appear in logs or event payloads.
  - The evidence says 'No sensitive data in logs or event payloads' and the claim restates that prohibition verbatim in rule form.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires that all HttpClient calls call EnsureSuccessStatusCode() or check IsSuccessStatusCode, which is exactly what the claim asserts as a requirement.
- **PASS** In Continuum Engine, inside Temporal activities, silent success on HTTP 500 is a correctness bug.
  - The evidence says that inside Temporal activities 'silent success on 500 is a correctness bug', and the claim's only addition is spelling out that the 500 is an HTTP status, which the surrounding HttpClient context establishes.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) and collection-scoped fixtures via ICollectionFixture<T>, and does not use t.Run() compound tests.
  - The evidence is exactly the sentence naming the framework, fixture pattern and the t.Run prohibition, and the claim restates it without addition.
- **FAIL** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder, and the test assembly's reference graph must stay as narrow as the project it covers. — not atomic
  - Both halves are in the evidence and the imperative 'Keep... as narrow as' justifies 'must', but the claim bundles two different questions (where the test project lives, how wide its references may be) and drops the stated reason.
- **PASS** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test.
  - The sentence appears verbatim as the rationale for the narrow-reference rule, so the claim is faithful, though it is a justification restated as a rule and largely duplicates claim 1's content.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests (src/Aspire/), which has one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly.
  - The evidence states the location and the one-project/one-fixture/one-boot consolidation with its reason ('containers start once rather than once per assembly'), which the claim reproduces.
- **PASS** In Continuum Engine, integration tests are shared via [Collection("Platform")].
  - The evidence says to share the platform fixture via [Collection("Platform")], and the claim's rendering ('integration tests are shared via') is a fair reading of joining that collection, with the pronoun resolved.
- **PASS** In Continuum Engine, integration tests require Docker.
  - The evidence contains the bare requirement 'Requires Docker' in the integration-tests paragraph and the claim asserts nothing more.
- **PASS** In Continuum Engine, the dividing line is Docker: if a test needs a live container it is an integration test and belongs in the consolidated project; if it runs on NSubstitute mocks alone it belongs next to its project.
  - The claim tracks both branches of the Docker dividing line, only dropping the 'not layer' qualifier, which weakens rather than overstates the text.
- **FAIL** In Continuum Engine, Continuum.Models.Tests holds every model test, unit and integration, because all model code is one project, and its store tests run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection. — not atomic
  - The Models.Tests exception and its PostgresFixture/ModelStore detail are both in the evidence and the reason is kept, but the claim fuses two answers (what belongs in the project, which fixture store tests use).
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence's last sentence states exactly this carve-out, with the same examples, and the claim adds nothing.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded, and calls Assert.Skip naming the profile to load when it isn't.
  - The evidence prescribes checking the model and calling Assert.Skip with the profile named, which the claim states; it omits the headline 'loads nothing itself' and the LOCAL_LLM U13 tag but asserts nothing extra.
- **FAIL** In Continuum Engine, LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Behaviour)
  - The LM Studio behaviour and its consequence are stated verbatim as the reason for the skip rule, so the claim is sound but is a behaviour of an external tool used as a rationale, not a rule.

**Missed**
- The per-project unit test rule is deliberate because consolidating unit tests historically caused assembly overreach: one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot.
- Continuum.Integration.Tests has a prescribed folder structure: Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, Services/.
- The dividing line between unit and integration tests is explicitly Docker, not architectural layer.
- The Continuum.Models.Tests store tests need only Postgres, which is why they use PostgresFixture rather than the shared Aspire platform.
- The model-loading rule is tracked under the identifier LOCAL_LLM U13.

