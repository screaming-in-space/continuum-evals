# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **PASS** A ranking system that weights by authority can be captured, and the party most able to capture it is whoever operates it.
  - The evidence states verbatim that an authority-weighted ranking system can be captured by its operator, which is exactly what the claim asserts.
- **PASS** Guidance does not survive the authority-based ranking system; invariants enforced in code might.
  - The evidence states that guidance does not survive the preceding authority-weighted capture scenario while code-enforced invariants might, and the claim makes the same contrast with that referent spelled out.
- **PASS** The critical constraint on drafting laws is that a law must be mechanically checkable.
  - The evidence gives the critical drafting constraint that a law must be mechanically checkable, and the claim restates that same constraint with 'laws' replacing the pronoun.
- **PASS** "Do not allow false claims to dominate" is unenforceable because nothing here can adjudicate truth.
  - The evidence states verbatim that the quoted truth-domination formulation is unenforceable because nothing here can adjudicate truth, and the claim asserts the same example and reason.
- **PASS** "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence states verbatim that the quoted no-removal formulation is a predicate over a query plan, and the claim asserts exactly that classification.
- **PASS** The laws protect the process by which a store can be corrected, not truth.
  - The evidence states the laws do not protect truth but protect the correction process for a store, and the claim restates that same purpose contrast.
- **PASS** Nothing below asserts that anything is true.
  - The evidence states verbatim that nothing below asserts that anything is true, and the claim asserts exactly that same restriction on the laws below.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **FAIL** The first mechanical prohibition of Law Zero is to not misrepresent what you hold. — unsupported, unfaithful
  - The evidence states only 'Do not misrepresent what you hold' and does not call it the first mechanical prohibition of Law Zero, so the claim adds an unsupported classification.
- **FAIL** Law Zero was previously stated as 'be truthful', but that version was unusable. — not atomic, wrong kind (should be Decision)
  - The evidence supports both the earlier 'be truthful' wording and its unusability, but the claim bundles two distinct assertions about prior wording and evaluation.
- **FAIL** Four mechanical prohibitions are insufficient because rules govern only the cases they reach, and everything else is discretion where a system is actually shaped. — wrong kind (should be Purpose)
  - The evidence states the four prohibitions are not enough because rules reach only some cases and discretion shapes the rest, matching the claim's insufficiency and reason.
- **FAIL** A system can satisfy all four laws and still be dishonest. — wrong kind (should be Behaviour)
  - The evidence states a store can satisfy all four laws and still be dishonest, which the claim paraphrases as a system doing so.
- **PASS** A system can satisfy the 'nothing deleted' law while ordering the inconvenient thing so it is never seen.
  - The table row shows 'Nothing deleted' satisfied while ordering hides the inconvenient thing, exactly as the claim states.
- **PASS** A system can satisfy the 'everything reachable' law while providing a path so obscure that nobody walks it.
  - The table row shows 'Everything reachable' satisfied through a path so obscure nobody walks it, matching the claim.
- **PASS** A system can satisfy the 'contradiction surfaced' law while framing one side of the contradiction as fringe.
  - The table row shows 'Contradiction surfaced' satisfied while one side is framed as fringe, matching the claim.
- **PASS** A system can satisfy the 'full provenance provided' law while providing provenance in a form nobody can read.
  - The table row shows 'Full provenance provided' satisfied in a form nobody can read, matching the claim.
- **PASS** Law Zero forbids malicious compliance, which a rules-only system invites.
  - The evidence states malicious compliance is invited by a rules-only system and forbidden by Law Zero, matching the claim as rule and reason.
- **FAIL** Law Zero was stated as "be truthful" in an earlier draft. — wrong kind (should be Status)
  - The evidence supports the earlier-draft wording, but a historical draft state is not a definition of a term.
- **FAIL** The "be truthful" draft of Law Zero was unusable because of the whole difficulty with spirit clauses. — wrong kind (should be Decision)
  - The evidence attributes the 'be truthful' draft's unusability to the difficulty with spirit clauses, matching the claim's rejection reason for an alternative.
- **FAIL** In Law Zero, when the letter is satisfied by "Nothing deleted", the spirit is violated because the inconvenient thing is ordered so it is never seen. — wrong kind (should be Behaviour)
  - The table's first row and column headers show the 'Nothing deleted' letter satisfied while the spirit is violated by hiding the inconvenient thing, matching the claim.
- **FAIL** In Law Zero, when the letter is satisfied by "Everything reachable", the spirit is violated because everything is reachable by a path so obscure nobody walks it. — wrong kind (should be Behaviour)
  - The table's second row shows 'Everything reachable' satisfied via a path so obscure nobody walks it, matching the claim as behaviour rather than a directive.
- **FAIL** In Law Zero, when the letter is satisfied by "Contradiction surfaced", the spirit is violated because one side is framed as fringe. — wrong kind (should be Behaviour)
  - The table's third row shows 'Contradiction surfaced' satisfied while one side is framed as fringe, matching the claim as behaviour rather than a directive.

**Missed**
- The insufficiency of the four mechanical prohibitions is not due to their incompleteness.
- Law Zero is the spirit clause, distinct from the four mechanical prohibitions.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** This text explains why Asimov's Zeroth Law is problematic and emphasizes the need for precision regarding the Spirit's precedence over the four laws. — unsupported, unfaithful, not atomic, not standalone
  - The evidence only says Asimov got this part wrong and precision is worth it, while the claim adds an explanation of why it is problematic and a precedence emphasis that the quote does not state.
- **PASS** Asimov's Zeroth Law was to protect humanity above protecting any individual.
  - The evidence defines the Zeroth Law as protecting humanity above any individual and the claim states exactly that definition without adding anything.
- **FAIL** The author views a spirit that can override rules not as a spirit, but as a rule with unbounded scope that will be used to justify anything. — wrong kind (should be Definition)
  - The evidence states such a spirit is not a spirit but a rule with unbounded scope that will justify anything and the claim faithfully restates that classification, which is a definition rather than a must/must-not rule.
- **PASS** The four laws are binding, and Law Zero never authorises breaking one.
  - The evidence states both that the four laws are binding and that Law Zero never authorises breaking one, and the claim restates both as a single precedence rule.
- **PASS** Law Zero governs the space that the four laws do not reach.
  - The evidence states Law Zero governs the space the laws do not reach and the claim restates that scope as a precedence rule, adding only the section's 'four' for the laws.
- **PASS** If the spirit seems to require violating a law, that is a signal the law is wrong and should be amended deliberately and in the open, and should never be circumvented in the name of a higher good.
  - The evidence gives the conditional signal, deliberate open amendment, and never-circumvent prohibition and the claim restates that single conditional rule without strengthening it.

**Missed**
- Asimov's Zeroth Law was added as an upgrade.
- Asimov's Zeroth Law promptly licensed robots to harm people for the greater good.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **FAIL** In the Context Store, no claim may be destroyed or altered, and a claim may only be superseded by another claim while remaining queryable forever. — not atomic
  - The evidence contains distinct prohibitions and guarantees about destruction, alteration, supersession, and permanent queryability, and the claim bundles all of them into a single statement.
- **PASS** In the Context Store, when a claim is superseded, the superseded claim remains queryable forever.
  - The evidence includes the statement that a superseded claim remains queryable forever, and the claim states only that guarantee for the Context Store.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The evidence states that everything else depends on the record existing, and the claim repeats that dependence in the Context Store context.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced by `012_create-context-lineage.sql`. — unsupported, unfaithful
  - The quoted evidence is only the table header and mentions neither `context_lineage` nor the `012` file, while the claim reverses the table by making the file the enforcer rather than the location.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced in `012_create-context-lineage.sql`. — unsupported
  - The quoted evidence is only the table header and mentions neither `context_lineage` nor the `012` file, although the claim's location wording matches the table's Where column for that row.
- **PASS** In the Context Store, re-ingestion is handled by supersede-and-insert, never by update-in-place.
  - The evidence states supersede-and-insert on re-ingest and never update-in-place, and the claim restates that single method rule for the Context Store.
- **PASS** In the Context Store, decay is computed at query time and never written back.
  - The evidence states that decay is computed at query time and never written back, and the claim repeats both parts of that rule without addition.
- **FAIL** In the Context Store, the only `DELETE` path is outside GDPR user cascade. — unsupported, unfaithful
  - The evidence says there is no DELETE path outside the GDPR user cascade, meaning any DELETE path is inside that cascade, while the claim reverses this by placing the only DELETE path outside the cascade.

**Missed**
- `ContextRepo.ReplaceSourceAsync` is the location where supersede-and-insert on re-ingest is enforced.
- Decay computed at query time, never written back, is specified by `B_i` in 04_ACTIVATION.
- `IContextRepo` is the location where the rule against a DELETE path outside the GDPR user cascade is enforced.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** In the Context Store, no claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence states the prohibition with the First Law cascade exception verbatim and the claim restates that same rule with the Context Store as subject.
- **FAIL** In the Context Store, preservation without reachability is a sealed vault, meaning a claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence gives the sealed-vault metaphor and the unretrievable-equals-deleted equivalence, which the claim restates as a definitional equivalence rather than a must-never rule.
- **PASS** In the Context Store's base-level log, the β floor prevents activation from asymptoting to −∞.
  - The evidence states the β floor in the base-level log makes activation asymptote and never run to −∞ and the claim restates that mechanism and effect.
- **PASS** In the Context Store, the ceiling is min(raw, ceiling), which caps how high a claim goes and never pushes it below τ.
  - The evidence defines the ceiling as min(raw, ceiling) capping height and never pushing below τ and the claim restates both effects exactly.
- **PASS** In the Context Store, candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The evidence states candidate generation is unthresholded and union-based so a dormant claim still reaches scoring and the claim restates that design and consequence.
- **PASS** In the Context Store, an unthresholded deliberate-search path exists alongside gated recall.
  - The evidence states an unthresholded deliberate-search path exists alongside gated recall and the claim restates that path existence exactly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the context store, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states that an unviolable law beats a merely told-not-to-violate law and the claim preserves that comparison for the context store without adding conditions or strength.
- **PASS** In the context store, laws should be pushed as far up the hierarchy as each one will go.
  - The evidence says laws should be pushed as far up the list as each will go and the claim preserves that should-direction for the context store using hierarchy for the ordered list.
- **FAIL** In the context store, the four enforcement tiers from strongest to weakest are: Tier 1 Impossible (types and absent API surface covering most of the First and Fourth Laws), Tier 2 Detected (Roslyn analyzers covering what the type system cannot express), Tier 3 Reviewed (Law Zero test answered in writing covering judgement calls in the gaps), and Tier 4 Visible (the record itself covering everything after the fact). — not atomic
  - The evidence table gives all four tiers with mechanisms and coverage that the claim reproduces, but the claim packs four separate tier assertions into one statement instead of answering one question.
- **PASS** In the context store, Tier 1 Impossible enforcement covers most of the First and Fourth Laws through types and absent API surface.
  - The evidence row gives Tier 1 Impossible as types and absent API surface covering most of the First and Fourth Laws and the claim states exactly that without extra qualifiers.
- **PASS** In the context store, Tier 2 Detected enforcement covers what the type system cannot express through Roslyn analyzers.
  - The evidence row gives Tier 2 Detected as Roslyn analyzers covering what the type system cannot express and the claim states exactly that without extra qualifiers.
- **PASS** In the context store, Tier 3 Reviewed enforcement covers judgement calls in the gaps through the Law Zero test answered in writing.
  - The evidence row gives Tier 3 Reviewed as the Law Zero test answered in writing covering judgement calls in the gaps and the claim states exactly that without extra qualifiers.
- **PASS** In the context store, Tier 4 Visible enforcement covers everything through the record itself after the fact.
  - The evidence row gives Tier 4 Visible as the record itself covering everything after the fact and the claim states exactly that without extra qualifiers.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** A tool that claims to encode morality gives whoever controls that encoding authority to redefine what counts as moral, which is a redefinition attack. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence only says the name matters and 'ethics linter' is wrong, while the claim asserts the control-and-redefinition-attack consequence found only in the following sentences, so it is unsupported and unfaithful to the quote.
- **FAIL** A linter does not determine correctness, it detects patterns known to precede defects. — wrong kind (should be Definition)
  - The evidence states that a linter does not determine correctness but detects patterns known to precede defects, exactly as the claim asserts, so it is sound.
- **FAIL** A linter is heuristic, false-positive-prone, and suppressible; it never says the code is good, only that something smells. — not atomic, wrong kind (should be Definition)
  - The evidence supports the heuristic, false-positive-prone, suppressible traits and the never-says-good-only-smells posture, but the claim joins two distinct characterizations into one fact.
- **PASS** `Continuum.Analyzers` checks Law violations rather than virtue.
  - The evidence names Continuum.Analyzers as checking Law violations rather than virtue, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0001` detects a `DELETE` against a `continuum.context_*` table outside the cascade. — wrong kind (should be Behaviour)
  - The evidence row states CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0002` detects an `UPDATE` against `context_lineage`, which is an append-only table. — wrong kind (should be Behaviour)
  - The evidence row states CTX0002 detects an UPDATE against context_lineage, described as append-only, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0003` detects a decayed or computed activation value written to a column. — wrong kind (should be Behaviour)
  - The evidence row states CTX0003 detects a decayed or computed activation value written to a column, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0004` detects activation computed without a floor term. — wrong kind (should be Behaviour)
  - The evidence row states CTX0004 detects activation computed without a floor term, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0005` detects candidate filtering before scoring, which is the cascade anti-pattern. — wrong kind (should be Behaviour)
  - The evidence row states CTX0005 detects candidate filtering before scoring, called the cascade anti-pattern, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0006` detects a `RecallResult` consumed for `.Included` alone, with disclosure fields discarded. — wrong kind (should be Behaviour)
  - The evidence row states CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags. — wrong kind (should be Behaviour)
  - The evidence row states CTX0007 detects rendering an entry without its ConcretenessDeficit flags, exactly as the claim asserts, so it is sound.
- **FAIL** Diagnostic `CTX0008` detects a write path producing no lineage row. — wrong kind (should be Behaviour)
  - The evidence row states CTX0008 detects a write path producing no lineage row, exactly as the claim asserts, so it is sound.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making `CTX0006` the diagnostic closest to catching a Law Zero violation mechanically. — wrong kind (should be Behaviour)
  - The evidence states CTX0006 is closest to catching a Law Zero violation mechanically because disclosure does nothing if every caller drops it, exactly as the claim asserts, so it is sound.

**Missed**
- The name matters and 'ethics linter' is the wrong name.
- A morality-encoding tool would ship the redefinition attack as a NuGet package given the authority of a build error.
- The linter approach is better suited anyway and its epistemic posture is exactly right here.
- The eight diagnostics are candidate diagnostics, not established diagnostics.
- Each diagnostic is mapped to a Law: CTX0001–CTX0003 to First, CTX0004–CTX0005 to Second, CTX0006 to Third/Zero, CTX0007 to Third, and CTX0008 to Fourth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, a Definition of Done requires that a change works end to end, and if it does not work end to end, it is not finished.
  - The evidence states that not working end to end means not finished, and the claim faithfully restates that as a Definition of Done requirement.
- **PASS** In Continuum Engine, every Definition of Done ends with the end-to-end working item, and no other item substitutes for it.
  - The evidence states every Definition of Done ends with this item and no other item substitutes, and the claim repeats both points.
- **PASS** In Continuum Engine, built, compiles and tests passing do not count as done.
  - The evidence lists built, compiles and tests pass as not done, and the claim faithfully restates that none counts as done.
- **FAIL** In Continuum Engine, done means a change was exercised through a real user or workflow path against real services, stores and models, and the result was inspected and is correct. — wrong kind (should be Definition)
  - The evidence defines done as exercise through a real user or workflow path against real services, stores and models with inspected correct results, and the claim faithfully restates that definition.
- **PASS** In Continuum Engine, every plan's last step is the proof: launch it as the AppHost or Console command a user would run, or run integration tests driving the real path, then show the result.
  - The evidence makes every plan's last step the proof via AppHost or Console launch or real-path integration tests followed by showing the result, and the claim faithfully restates that procedure.
- **FAIL** In Continuum Engine, after a plan's proof, the documentation it affects must be updated, including each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry (one per feature per day). — not atomic
  - The evidence lists documentation and README updates, a FINDINGS update and a journal update, but the claim bundles those three distinct close-out actions into one claim.
- **FAIL** In Continuum Engine, measured not assumed: a core critical feature has a BenchmarkDotNet benchmark of its functions; a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console; all benchmark code lives in src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints; results are checked in with docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and raw data moves to ../thread-unsafe — not atomic
  - The evidence contains many separate benchmark requirements, but the claim bundles at least six distinct benchmark rules and design locations into one claim.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence requires anything touching a model to pass the four listed LOCAL_LLM conditions, and the claim faithfully restates those conditions.
- **FAIL** In Continuum Engine, if a change could not be run end to end, it must be reported as unfinished: what was not run, why, and what it would take, never rounding 'most of it' up to 'done', and a component with no callers is not a working system. — not atomic
  - The evidence gives both a reporting requirement for unrun changes and a separate statement that a callerless component is not a working system, and the claim bundles those two different assertions.
- **FAIL** To close out a feature, update the documentation it affects, each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry. — unsupported, unfaithful, not atomic
  - The quoted evidence contains only the heading Then close it out, so it gives none of the documentation, README, FINDINGS or journal details the claim asserts and the claim also bundles three actions.
- **PASS** When closing a feature, update the documentation it affects and each touched project's README.md.
  - The evidence requires updating affected documentation including each touched project's README.md, and the claim faithfully restates that single close-out action.
- **PASS** When closing a feature, update docs/arch/FINDINGS.md with what is complete.
  - The evidence requires updating docs/arch/FINDINGS.md with what is complete, and the claim faithfully restates that single close-out action.
- **PASS** When closing a feature, update the feature's journal entry; there is one entry per feature per day.
  - The evidence requires updating the feature's journal entry and states one entry per feature per day, and the claim faithfully restates both as one qualified action.
- **PASS** A core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions, and the claim faithfully restates that as a requirement.
- **PASS** A whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark, run from the Console.
  - The evidence states a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, and the claim faithfully restates that as a requirement.
- **PASS** All benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints.
  - The evidence states all benchmark code lives in one named project and the Console only parses, composes and prints, and the claim faithfully restates that design division.
- **PASS** Benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and the raw data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the checked-in location.
  - The evidence specifies checked-in OVERVIEW and RESULTS locations, run-file paths, raw data movement and staying of RESULTS, summaries and notes, and the claim faithfully restates that location scheme.
- **PASS** A benchmark may be deferred when the user asks; a missing one goes into docs/arch/FINDINGS.md so it is never silently skipped.
  - The evidence allows deferral when the user asks and requires a missing benchmark in FINDINGS so it is never silently skipped, and the claim faithfully restates that rule with its reason.
- **PASS** A benchmark study follows docs/benchmarks/BRIEF.md: settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The evidence requires a benchmark study to follow BRIEF.md with the listed settings, IP, runtime, logger and retention conditions, and the claim faithfully restates those conditions.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** In Continuum Engine, the layer dependency direction is Hosts → Services → Repos/Clients → external libs, and no layer skipping is allowed.
  - The evidence states the dependency direction and forbids layer skipping, and the claim restates both as one dependency rule.
- **PASS** In Continuum Engine, repo types never leak past the service layer.
  - The evidence states repo types never leak past the service layer, and the claim restates that prohibition without adding detail.
- **FAIL** In Continuum Engine, services return their own DTOs when the shape diverges from repo types. — wrong kind (should be Behaviour)
  - The evidence states services return their own DTOs when the shape diverges, and the claim restates that service behaviour.
- **FAIL** In Continuum Engine, services may return repo types to the host temporarily when shapes are identical early on. — wrong kind (should be Rule)
  - The evidence permits services to return repo types temporarily when shapes are identical early on, and the claim restates that permission.
- **PASS** In Continuum Engine, the host must never expose repo types.
  - The evidence states the host must never expose repo types, and the claim restates that prohibition.
- **PASS** In Continuum Engine, service types (records from Core/Services/) are the domain model.
  - The evidence defines service types from Core/Services/ as the domain model, and the claim restates that definition.
- **FAIL** In Continuum Engine, hosts consume service types. — wrong kind (should be Behaviour)
  - The evidence states hosts consume service types without a must, and the claim restates that consumption as behaviour.
- **PASS** In Continuum Engine, client types (DTOs from Core/Clients/) are the API contract.
  - The evidence defines client types from Core/Clients/ as the API contract, and the claim restates that definition.
- **PASS** In Continuum Engine, the host is the mapping layer from service types to client DTOs.
  - The evidence states the host is the mapping layer from service types to client DTOs, and the claim restates that architectural role.
- **PASS** In Continuum Engine, hosts return client DTOs from route handlers.
  - The evidence states hosts return client DTOs from route handlers, and the claim restates that behaviour.
- **FAIL** In Continuum Engine, hosts depend on Clients for shared request/response contracts, and the API and its typed HTTP client use the exact same types with no duplicate DTOs in the host. — not atomic
  - The evidence gives three separate points about host dependency on Clients, shared exact types, and no duplicate DTOs, and the claim bundles all three into one statement.
- **FAIL** In Continuum Engine, enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums. — wrong kind (should be Design)
  - The evidence states enums live in an Enums.cs file in the owning project, typically Core/Repos/ for domain enums, and the claim restates that placement.
- **PASS** In Continuum Engine, higher layers reference enums via project dependency.
  - The evidence states higher layers reference enums via project dependency, and the claim restates that dependency.
- **PASS** In Continuum Engine, route handlers in Hosts/ are responsible for mapping between layers.
  - The evidence assigns mapping between layers to route handlers in Hosts/, and the claim restates that responsibility.
- **PASS** In Continuum Engine, services must never reference client DTOs.
  - The evidence states services never reference client DTOs, and the claim restates that prohibition.
- **PASS** In Continuum Engine, clients must never reference repo types.
  - The evidence states clients never reference repo types, and the claim restates that prohibition.

**Missed**
- Repo types are records from Core/Repos/.
- Services consume repo types internally.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, build a new feature through the Console first against real stores and models, and once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence states to build through the Console first against real stores and models and then move a working step into a Temporal workflow starting after the source lands in Postgres, matching the claim's single ordered process without added conditions.
- **FAIL** In Continuum Engine, the Console only parses arguments, composes dependency injection and prints output; the feature logic lives in a Core project and the Console calls it through the service layer, never resolving a repository directly. — not atomic
  - The evidence supports the Console's limited duties, Core-project logic and service-layer access and repository prohibition, but the claim bundles several independent architectural assertions into one statement.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls, so what the Console proved is what the workflow runs.
  - The evidence states that a Temporal activity is a thin wrapper over the same class the Console calls and that what the Console proved is what the workflow runs, matching the claim's design and rationale.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states that a prototype that works moves out of the Console into a reusable project where that makes sense, matching the claim and preserving its qualifier.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** In Continuum Engine, Docker Desktop and LM Studio must be running and never shut down as part of a task. — unfaithful, not standalone
  - The evidence states Docker Desktop and LM Studio must run and never be shut down as part of a task but adds LM Studio's VRAM-leak restart exception, which the claim omits while asserting an absolute never.
- **PASS** In Continuum Engine, LM Studio may be shut down for the VRAM-leak restart in docs/models/LOCAL_LLM.md.
  - The evidence gives LM Studio's one exception as the VRAM-leak restart in the referenced LOCAL_LLM document, and the claim states that permission without adding conditions.
- **PASS** In Continuum Engine, Docker is started only with `docker desktop start`, which is idempotent.
  - The evidence states Docker must be started only with `docker desktop start` and that it is idempotent, which the claim repeats exactly.
- **FAIL** In Continuum Engine, Docker must never be force-killed, and Reset to factory defaults must never be used as it deletes persistent volumes. — not atomic
  - The evidence states both prohibitions and the volume-deletion consequence for Reset, but the claim joins two independent prohibitions (force-killing Docker and using Reset) into one assertion.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, as Docker killed along with its parent exits uncleanly and socket files it leaves crash its next start.
  - The evidence prohibits launching Docker from a killable process and gives the unclean exit and socket-file crash as the reason, which the claim preserves as a single rule with its reason.
- **PASS** In Continuum Engine, a destructive command's path must be asserted as absolute and non-empty, and printed first, never built from a value that could be empty.
  - The evidence prohibits building a destructive command's path from a possibly empty value and requires asserting it absolute and non-empty and printing it first, which the claim restates.

**Missed**
- The AppHost's pre-launch starts Docker detached for this reason.
- A shell's working directory is often the repository root.
- Background tasks and tool calls are examples of processes that may be killed from which Docker must not be launched.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, code must not target frameworks older than .NET 10.
  - The evidence states do not target older frameworks under .NET 10, matching the claim's prohibition on older frameworks.
- **PASS** In Continuum Engine, SQL must never be concatenated.
  - The evidence explicitly says SQL is never concatenated, matching the claim exactly.
- **PASS** In Continuum Engine, only Dapper and Npgsql are allowed.
  - The evidence says Dapper + Npgsql only, supporting the claim that only those two are allowed.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script, never add an update script.
  - The evidence requires editing the original init script and forbids adding an update script, matching both parts of the single rule.
- **FAIL** In Continuum Engine, DbUp journals scripts by name, so an existing database doesn't re-run an edited one; rebuild the dev database to apply it, and its data is disposable and dropped after extraction tests anyway. — not atomic
  - The evidence supports DbUp journaling and rebuilding, but the claim also adds disposable data dropped after extraction tests, answering separate questions in one claim.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states the init scripts alone must always build the current database, matching the claim.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states Temporal workflows are deterministic, matching the claim as a constraint.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Temporal Activities.
  - The evidence states non-determinism is only inside Activities, matching the claim's restriction to Temporal Activities in context.
- **PASS** In Continuum Engine, clients never see Redis keys.
  - The evidence states clients never see Redis keys, matching the claim exactly.
- **PASS** In Continuum Engine, clients see only Gateway URLs and attach tokens.
  - The evidence says clients see only Gateway URLs + attach tokens, describing client-visible behaviour as claimed.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence states Gateways never call inference providers, matching the claim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence states only Workers execute inference, matching the claim.
- **PASS** In Continuum Engine, when using CommunityToolkit, Span-based overloads are preferred.
  - The evidence says to prefer Span-based CommunityToolkit overloads, matching the claim's preference.
- **PASS** In Continuum Engine, when new code touches hot paths or allocation-sensitive areas, developers must write a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches.
  - The evidence requires a BenchmarkDotNet benchmark in the named location comparing candidate approaches for hot or allocation-sensitive code, matching the claim.
- **PASS** In Continuum Engine, use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - The evidence instructs using [MemoryDiagnoser] + [ShortRunJob] to measure allocations empirically, matching the claim.
- **PASS** In Continuum Engine, commit the benchmark alongside the code so the decision is reproducible.
  - The evidence instructs committing the benchmark alongside the code for reproducibility, matching the claim.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence states gut feel is not evidence and numbers are, matching the claim.
- **PASS** In Continuum Engine, fit on a balanced objective of recall and correct abstention, not recall alone.
  - The evidence requires fitting on a balanced objective of recall and correct abstention, matching the claim's rejection of recall alone.
- **FAIL** In Continuum Engine, recall rises monotonically as a retrieval threshold falls, so fitting on recall alone will drive the threshold until the gate stops firing and the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence describes recall rising monotonically as threshold falls and fitting on recall driving the gate to stop firing, a behavioural explanation rather than a prescription.
- **PASS** In Continuum Engine, where a mechanism has an invariant, apply it as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence requires applying an invariant as an admissibility filter over the parameter grid rather than judging cells by eye, matching the claim.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence reports the dated rejection for failing cold-start reachability by 0.08 units, matching the claim including date and amount.
- **PASS** In Continuum Engine, developers must read the primary source, not summarise it.
  - The evidence instructs reading the primary source and not summarising it, matching the claim.
- **FAIL** In Continuum Engine, use pdftotext to read papers, and curl -sk the paper if it is not already in docs/research/. — not atomic
  - The evidence supports using pdftotext and curl -sk when the paper is absent from docs/research/, but the claim joins two distinct tool actions into one fact.
- **PASS** In Continuum Engine, where a source genuinely cannot be read, mark the claim as secondary and say why, so the recheck list already exists when access arrives.
  - The evidence requires marking an unreadable source's claim as secondary with a reason so the recheck list exists, matching the rule and its reason together.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from a worked example.
  - The evidence states defaults come from the reference manual or source and never from a worked example, matching the claim.
- **FAIL** In Continuum Engine, multiple secondary sources repeat tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - The evidence reports secondary sources repeating tutorial numbers as canonical and the error propagating into fitted constants, a factual behaviour rather than a prescription.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence states an evaluation corpus may not contain documents describing the evaluation, matching the claim.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Status)
  - The evidence states hand-maintained exclusion lists do not work because the contaminating document is written after the list, a factual assessment with its reason rather than a prescription.
- **FAIL** In Continuum Engine, enforce it in code: fail the run if any corpus section mentions an arm or probe identifier. — not standalone
  - The evidence requires failing the run when a corpus section mentions an arm or probe identifier, but the claim's pronoun it does not name the prohibition it refers to.
- **PASS** In Continuum Engine, a results table in docs/research/memory/ overstated recall by 8 points for an entire session.
  - The evidence reports the docs/research/memory/ results table overstated recall by 8 points for an entire session, matching the claim including amount and duration.

**Missed**
- Code must use C# 14.0.
- All SQL must be parameterized.
- SQL must be co-located.
- Schema changes edit the CREATE in Continuum.PostgreSql/Scripts/00_init/ and seed changes edit the row in Scripts/01_seed/.
- Existing update scripts must be folded into the init scripts and deleted.
- Span-based CommunityToolkit overloads are zero-copy with no intermediate byte arrays.
- Older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- A search summary is not a citation.
- On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed, and re-reading with pdftotext overturned five claims, three about the codebase's own activation spec.
- ACT-R tutorial models set :rt −2, :ans 0.4 and :lf 0.63, whereas the architecture defaults are 0.0, nil and 1.0.
- Design docs, result tables and journal entries about a harness score as gold when that harness searches them, making the resulting inflation invisible.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **PASS** In Continuum Engine, Directory.Build.props centralizes TFM, nullable, implicit usings, and version, and should not be duplicated in csproj files.
  - The evidence says Directory.Build.props centralizes TFM, nullable, implicit usings and Version and must not be duplicated in csproj files, and the claim restates that centralization scope and prohibition.
- **FAIL** In Continuum Engine, analyzers are treated as errors: AnalysisLevel is latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors are enabled, and any flagged issue must be fixed or suppressed at the site of occurrence with justification, while repo-wide suppressions belong in .editorconfig. — not atomic
  - The evidence gives analyzer settings plus separate fix, site-suppression and repo-wide .editorconfig rules, while the claim bundles the settings and both suppression-placement rules into one assertion.
- **PASS** In Continuum Engine, a rule wrong for one site should be suppressed at that site with a justification via [SuppressMessage(...)] or a scoped #pragma, and only a rule wrong for the whole repo belongs in .editorconfig with a comment.
  - The evidence states site suppression with justification by SuppressMessage or scoped pragma and repo-wide suppression only in .editorconfig with a comment, and the claim restates that single placement rule.
- **PASS** In Continuum Engine, xUnit tests must pass TestContext.Current.CancellationToken (xUnit1051).
  - The evidence under the analyzers-are-errors rule states tests pass TestContext.Current.CancellationToken for xUnit1051, and the claim states that same token requirement.
- **PASS** In Continuum Engine, Directory.Packages.props centralizes all NuGet package version management.
  - The evidence says Directory.Packages.props provides central package management with all NuGet versions living there, and the claim restates that centralization.
- **FAIL** In Continuum Engine, Test.Build.props auto-imports for test projects and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe, and global using Xunit. — wrong kind (should be Behaviour)
  - The evidence says Test.Build.props auto-imports for test-project patterns and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe and global using Xunit, and the claim restates that auto-import and provision.
- **PASS** In Continuum Engine, developers should not add xunit.v3, NSubstitute, coverlet, OutputType=Exe, or global using Xunit to a test csproj manually.
  - The evidence says not to add xunit.v3, NSubstitute, coverlet, OutputType=Exe or global using Xunit to a test csproj manually, and the claim restates that prohibition.
- **PASS** In Continuum Engine, xUnit v3 test projects are self-executing and require no Microsoft.NET.Test.Sdk or VS runner.
  - The evidence says there is no Microsoft.NET.Test.Sdk or VS runner because xunit.v3 test projects are self-executing, and the claim restates self-execution and the absence of that SDK and runner.
- **PASS** In Continuum Engine, global.json pins the .NET SDK band and documentation should read it for live SDK values rather than quoting specific versions.
  - The evidence says global.json pins the SDK band and documentation should read global.json and Directory.Packages.props rather than quote specific versions, and the claim restates the pin and the documentation reading for SDK values.
- **PASS** In Continuum Engine, the project prefers the latest stable release of every package and tracks cutting edge deliberately, with bumps only in Directory.Packages.props.
  - The evidence says to prefer the latest stable release of every package deliberately and bump only in Directory.Packages.props, and the claim restates both the preference and the single bump location.
- **FAIL** In Continuum Engine, .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference, and using placement. — wrong kind (should be Behaviour)
  - The evidence says .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference and using placement, and the claim restates that enforcement list.
- **PASS** In Continuum Engine, nuget.config configures the NuGet feed.
  - The evidence describes nuget.config as NuGet feed configuration, and the claim states that nuget.config configures the NuGet feed.
- **PASS** In Continuum Engine, versioning uses pure semver only (`0.1.0`) with no `-dev`, `-rc`, or `-beta` suffixes.
  - The evidence says versioning is pure semver only with an example and no -dev, -rc or -beta suffixes, and the claim restates that restriction.
- **PASS** In Continuum Engine, the scripts directory contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/.
  - The evidence says scripts contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref, and the claim restates the scripts and their purpose.

**Missed**
- The build has zero warnings because analyzers are errors and warnings are treated as errors.
- Documentation should read Directory.Packages.props for live package values rather than quoting specific package versions.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, the .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names, so `SendPromptAsync` registers as `SendPrompt`, and calling `handle.SignalAsync("SendPromptAsync", ...)` silently drops the signal because no handler matches.
  - The evidence states the SDK strips the Async suffix, registers SendPromptAsync as SendPrompt, and silently drops a call using SendPromptAsync because no handler matches, which is exactly what the claim asserts.
- **FAIL** In Continuum Engine, the Same convention applies to queries, and Method GetStateAsync registers as GetState. — wrong kind (should be Behaviour)
  - The evidence states the same convention applies to queries and that GetStateAsync registers as GetState, which is exactly what the claim asserts, although it describes SDK behaviour rather than a rule.
- **PASS** In Continuum Engine, signal or query name strings should not be hardcoded at the call site; they must be defined once in a constants class and referenced everywhere.
  - The evidence directs always using constants, never hardcoding names, defining them once in a constants class and referencing them everywhere, which the claim faithfully restates as a rule.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence requires the two-arg AddTemporalClient overload and prohibits the options-callback overload, which is exactly what the claim asserts.
- **FAIL** In Continuum Engine, `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, will not crash the host on failure; errors are only visible in logs. — wrong kind (should be Behaviour)
  - The evidence states BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker will not crash the host and errors are only visible in logs, which the claim faithfully restates as behaviour rather than a rule.
- **PASS** In Continuum Engine, if the Temporal worker starts but never processes workflows, silent connection errors should be checked.
  - The evidence advises checking for silent connection errors if the worker starts but never processes workflows, which the claim faithfully restates.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, code never swallows exceptions.
  - The evidence states 'Never swallow exceptions' and the claim faithfully restates that as a never-swallow rule for Continuum Engine code.
- **FAIL** In Continuum Engine, API errors return RFC 9457 Problem Details. — wrong kind (should be Behaviour)
  - The evidence describes API errors returning RFC 9457 Problem Details and the claim restates that behaviour exactly without adding a modal must-never requirement.
- **PASS** In Continuum Engine, when a worker fails, the step is marked FAILED in Postgres and an error category is emitted, not a stack trace.
  - The evidence states that on worker failure the step is marked FAILED in Postgres and an error category is emitted not a stack trace, and the claim restates both parts exactly.
- **PASS** In Continuum Engine, sensitive data must never appear in logs or event payloads.
  - The evidence states no sensitive data in logs or event payloads and the claim faithfully restates that as a must-never rule.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires all HttpClient calls to use EnsureSuccessStatusCode() or check IsSuccessStatusCode and the claim faithfully restates that requirement.
- **PASS** In Continuum Engine, inside Temporal activities, silent success on HTTP 500 is a correctness bug.
  - The evidence states silent success on 500 inside Temporal activities is a correctness bug and the claim faithfully restates that prohibition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **FAIL** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) and collection-scoped fixtures via ICollectionFixture<T>, and does not use t.Run() compound tests. — not atomic
  - The evidence prescribes xUnit v3 with ValueTask-based IAsyncLifetime, ICollectionFixture collection fixtures, and a ban on compound tests, but the claim bundles those distinct framework mandates into one assertion.
- **FAIL** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder, and the test assembly's reference graph must stay as narrow as the project it covers. — not atomic
  - The evidence requires both a sibling Continuum.Foo.Tests in the same folder and a narrow reference graph, but the claim bundles two different placement and dependency rules into one assertion.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - The evidence states that a unit test project pulling in half the solution has stopped being a unit test, and the claim restates that single boundary without addition.
- **FAIL** In Continuum Engine, integration tests live in Continuum.Integration.Tests (src/Aspire/), which has one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly. — not atomic
  - The evidence places integration tests in Continuum.Integration.Tests and describes one project, one PlatformFixture, and one Aspire boot starting containers once, but the claim bundles placement with the single-fixture design.
- **PASS** In Continuum Engine, integration tests are shared via [Collection("Platform")].
  - The evidence says to share the fixture via the Platform collection attribute, and the claim restates that single sharing mechanism without addition.
- **FAIL** In Continuum Engine, integration tests require Docker. — wrong kind (should be Design)
  - The evidence states that the integration test setup requires Docker, and the claim restates that single dependency without addition.
- **PASS** In Continuum Engine, the dividing line is Docker: if a test needs a live container it is an integration test and belongs in the consolidated project; if it runs on NSubstitute mocks alone it belongs next to its project.
  - The evidence defines Docker as the dividing line with live-container tests going to the consolidated project and NSubstitute-only tests staying beside their project, and the claim restates that single classification rule.
- **FAIL** In Continuum Engine, Continuum.Models.Tests holds every model test, unit and integration, because all model code is one project, and its store tests run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection. — not atomic
  - The evidence gives both the Continuum.Models.Tests exception holding all model tests and the store tests running on the shared PostgresFixture in the ModelStore collection, but the claim bundles two different rules.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence states that host- or Temporal-driving tests, such as extraction or agent end-to-end tests, still belong in Continuum.Integration.Tests, and the claim restates that single placement rule.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded, and calls Assert.Skip naming the profile to load when it isn't.
  - The evidence prescribes checking that the needed model is loaded and calling Assert.Skip naming the profile when it is not, and the claim restates that single conditional procedure.
- **FAIL** In Continuum Engine, LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Behaviour)
  - The evidence describes LM Studio returning whatever model is loaded for an unloaded-model request, making a missing model pass silently, and the claim restates that single behaviour and consequence.

**Missed**
- Consolidating unit tests caused assembly overreach, where one test project transitively referenced everything and a change anywhere rebuilt and re-ran the lot.
- Continuum.Integration.Tests folder structure is Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
- The dividing line between unit and integration tests is Docker, not layer.
- Continuum.Models.Tests store tests need only Postgres.
- A test that needs a model loads nothing itself.

