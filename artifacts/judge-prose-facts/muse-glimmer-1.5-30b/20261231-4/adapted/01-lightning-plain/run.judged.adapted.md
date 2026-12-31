# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **FAIL** A ranking system that weights by authority can be captured, and the party most able to capture it is whoever operates it. — not atomic
  - The evidence states both that an authority-weighted ranking system can be captured and that its operator is most able to capture it, so the claim is supported and faithful but combines two distinct assertions.
- **FAIL** Guidance does not survive the authority-based ranking system; invariants enforced in code might. — not atomic
  - The evidence contrasts guidance not surviving capture with code-enforced invariants possibly surviving, and the claim preserves that contrast but likewise combines assertions about two different approaches.
- **PASS** The critical constraint on drafting laws is that a law must be mechanically checkable.
  - The evidence states the critical drafting constraint is mechanical checkability, and the claim repeats that requirement without addition.
- **PASS** "Do not allow false claims to dominate" is unenforceable because nothing here can adjudicate truth.
  - The evidence gives the quoted prohibition and its reason that truth cannot be adjudicated, and the claim repeats both as one rule-and-reason assertion.
- **PASS** "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence classifies the quoted law as a predicate over a query plan, and the claim repeats that classification without addition.
- **PASS** The laws protect the process by which a store can be corrected, not truth.
  - The evidence says the laws do not protect truth but protect the correction process, and the claim states that same purpose contrast without addition.
- **FAIL** Nothing below asserts that anything is true. — wrong kind (should be Status)
  - The evidence reports as a present fact that nothing below asserts truth, rather than prescribing a rule, and the claim repeats that statement exactly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **FAIL** The first mechanical prohibition of Law Zero is to not misrepresent what you hold. — unsupported, unfaithful
  - The evidence gives only the bare prohibition 'Do not misrepresent what you hold', while the claim adds that it is the first mechanical prohibition of Law Zero, a classification and order the text does not state and that conflicts with Law Zero being presented as the spirit clause.
- **FAIL** Law Zero was previously stated as 'be truthful', but that version was unusable. — not atomic, wrong kind (should be Status)
  - The evidence supports both the earlier 'be truthful' wording and its unusability, but the claim combines two distinct assertions about prior wording and usability into one fact.
- **FAIL** Four mechanical prohibitions are insufficient because rules govern only the cases they reach, and everything else is discretion where a system is actually shaped. — wrong kind (should be Design)
  - The evidence supports the insufficiency claim and its reason about rules reaching only some cases and discretion shaping the system, which describes how the rule-based approach works rather than imposing a must or must-not.
- **FAIL** A system can satisfy all four laws and still be dishonest. — wrong kind (should be Behaviour)
  - The evidence directly states a store can satisfy all four laws and still be dishonest, and the claim faithfully paraphrases that possibility without adding conditions.
- **PASS** A system can satisfy the 'nothing deleted' law while ordering the inconvenient thing so it is never seen.
  - The table row directly supports satisfying 'Nothing deleted' while ordering the inconvenient thing so it is never seen, with no added claim beyond that example.
- **PASS** A system can satisfy the 'everything reachable' law while providing a path so obscure that nobody walks it.
  - The table row directly supports satisfying 'Everything reachable' through a path so obscure nobody walks it, with no added claim beyond that example.
- **PASS** A system can satisfy the 'contradiction surfaced' law while framing one side of the contradiction as fringe.
  - The table row directly supports satisfying 'Contradiction surfaced' while framing one side as fringe, with no added claim beyond that example.
- **PASS** A system can satisfy the 'full provenance provided' law while providing provenance in a form nobody can read.
  - The table row directly supports satisfying 'Full provenance provided' in a form nobody can read, with no added claim beyond that example.
- **PASS** Law Zero forbids malicious compliance, which a rules-only system invites.
  - The evidence directly states malicious compliance is invited by a rules-only system and forbidden by Law Zero, and the claim faithfully combines that rule with its context.
- **FAIL** Law Zero was stated as "be truthful" in an earlier draft. — wrong kind (should be Status)
  - The evidence directly states Law Zero was stated as 'be truthful' in an earlier draft, and the claim asserts only that historical wording.
- **FAIL** The "be truthful" draft of Law Zero was unusable because of the whole difficulty with spirit clauses. — wrong kind (should be Status)
  - The evidence directly states the 'be truthful' version was unusable and gives the difficulty with spirit clauses as the reason, which the claim faithfully paraphrases.
- **FAIL** In Law Zero, when the letter is satisfied by "Nothing deleted", the spirit is violated because the inconvenient thing is ordered so it is never seen. — wrong kind (should be Behaviour)
  - The table row directly supports the 'Nothing deleted' letter being satisfied while the spirit is violated by ordering the inconvenient thing so it is never seen, as an example of behaviour rather than a must.
- **FAIL** In Law Zero, when the letter is satisfied by "Everything reachable", the spirit is violated because everything is reachable by a path so obscure nobody walks it. — wrong kind (should be Behaviour)
  - The table row directly supports the 'Everything reachable' letter being satisfied while the spirit is violated by a path so obscure nobody walks it, as an example of behaviour rather than a must.
- **FAIL** In Law Zero, when the letter is satisfied by "Contradiction surfaced", the spirit is violated because one side is framed as fringe. — wrong kind (should be Behaviour)
  - The table row directly supports the 'Contradiction surfaced' letter being satisfied while the spirit is violated by framing one side as fringe, as an example of behaviour rather than a must.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** This text explains why Asimov's Zeroth Law is problematic and emphasizes the need for precision regarding the Spirit's precedence over the four laws. — unsupported, unfaithful, not atomic, not standalone
  - The quoted sentence only says Asimov got this part wrong and precision is needed, while the claim adds that the text explains why and addresses the Spirit's precedence over the four laws, which the evidence does not state.
- **PASS** Asimov's Zeroth Law was to protect humanity above protecting any individual.
  - The evidence directly defines Asimov's Zeroth Law as protecting humanity above any individual, and the claim states only that definition.
- **FAIL** The author views a spirit that can override rules not as a spirit, but as a rule with unbounded scope that will be used to justify anything. — wrong kind (should be Definition)
  - The evidence directly states an override-capable spirit is not a spirit but a rule with unbounded scope that will be used to justify anything, and the claim reproduces that characterization.
- **PASS** The four laws are binding, and Law Zero never authorises breaking one.
  - The evidence directly states the four laws are binding and Law Zero never authorises breaking one, and the claim reproduces both parts without addition.
- **FAIL** Law Zero governs the space that the four laws do not reach. — wrong kind (should be Behaviour)
  - The evidence directly states Law Zero governs the space the laws do not reach, and the claim states the same scope while identifying those laws as the four laws.
- **PASS** If the spirit seems to require violating a law, that is a signal the law is wrong and should be amended deliberately and in the open, and should never be circumvented in the name of a higher good.
  - The evidence directly states a spirit-law conflict signals a wrong law to be amended deliberately in the open and never circumvented for a higher good, and the claim reproduces that conditional rule.

**Missed**
- Asimov's Zeroth Law was added as an upgrade.
- Asimov's Zeroth Law promptly licensed robots to harm people for the greater good.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **FAIL** In the Context Store, no claim may be destroyed or altered, and a claim may only be superseded by another claim while remaining queryable forever. — not atomic
  - The evidence gives the prohibition on destruction or alteration, supersession only by another claim, and perpetual queryability, but the claim bundles those three distinct preservation assertions into one statement.
- **PASS** In the Context Store, when a claim is superseded, the superseded claim remains queryable forever.
  - The evidence states that a superseded claim remains queryable forever, and the claim asserts only that single point for Context Store claims.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The evidence states that everything else depends on the record existing, and the claim restates that dependency without adding a condition or certainty.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced by `012_create-context-lineage.sql`. — unsupported, unfaithful
  - The quoted evidence is only the table header Enforced by and Where, which does not mention append-only context_lineage or 012_create-context-lineage.sql, yet the claim asserts that specific enforcement location.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced in `012_create-context-lineage.sql`. — unsupported, unfaithful
  - The quoted evidence is only the table header Enforced by and Where, which does not mention append-only context_lineage or 012_create-context-lineage.sql, yet the claim asserts that specific enforcement location.
- **PASS** In the Context Store, re-ingestion is handled by supersede-and-insert, never by update-in-place.
  - The evidence states supersede-and-insert on re-ingest and never update-in-place, and the claim restates that single re-ingestion rule without adding a location or other condition.
- **PASS** In the Context Store, decay is computed at query time and never written back.
  - The evidence states that decay is computed at query time and never written back, and the claim restates that single decay rule without adding a location or other condition.
- **FAIL** In the Context Store, the only `DELETE` path is outside GDPR user cascade. — unsupported, unfaithful
  - The evidence states there is no DELETE path outside the GDPR user cascade, but the claim reverses that by asserting the only DELETE path is outside the GDPR user cascade.

**Missed**
- Supersede-and-insert on re-ingest is implemented in `ContextRepo.ReplaceSourceAsync`.
- Decay being computed at query time and never written back is specified in `04_ACTIVATION` via `B_i`.
- There is no `DELETE` path outside the GDPR user cascade, as enforced by `IContextRepo`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** In the Context Store, no claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence states the prohibition with the First Law cascade exception verbatim and the claim reproduces it with the Context Store context, so it is sound.
- **FAIL** In the Context Store, preservation without reachability is a sealed vault, meaning a claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence gives a metaphor and its elaboration that unretrievability amounts to deletion, which the claim reproduces faithfully, but as a conceptual equivalence rather than a must or must-not rule.
- **PASS** In the Context Store's base-level log, the β floor prevents activation from asymptoting to −∞.
  - The evidence attributes to the β floor in the base-level log an activation that asymptotes and never runs to −∞, and the claim restates that boundedness as preventing a run to −∞, so it is sound.
- **PASS** In the Context Store, the ceiling is min(raw, ceiling), which caps how high a claim goes and never pushes it below τ.
  - The evidence states the ceiling formula and its cap and τ effects verbatim and the claim reproduces them, so it is sound.
- **PASS** In the Context Store, candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The evidence states candidate generation is unthresholded and union-based so a dormant claim reaches scoring, and the claim reproduces that mechanism and consequence, so it is sound.
- **PASS** In the Context Store, an unthresholded deliberate-search path exists alongside gated recall.
  - The evidence states an unthresholded deliberate-search path exists alongside gated recall, and the claim reproduces that existence and contrast, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **FAIL** In the context store, a law nobody can violate beats a law everybody is told not to violate. — wrong kind (should be Decision)
  - The evidence gives a comparative preference between impossible and merely instructed laws and the claim repeats it, but it asserts a choice between alternatives rather than a must or may-only rule.
- **PASS** In the context store, laws should be pushed as far up the hierarchy as each one will go.
  - The evidence says the laws should be pushed as far up this list as each will go and the claim asserts the same should with list paraphrased as hierarchy, so it is sound.
- **FAIL** In the context store, the four enforcement tiers from strongest to weakest are: Tier 1 Impossible (types and absent API surface covering most of the First and Fourth Laws), Tier 2 Detected (Roslyn analyzers covering what the type system cannot express), Tier 3 Reviewed (Law Zero test answered in writing covering judgement calls in the gaps), and Tier 4 Visible (the record itself covering everything after the fact). — not atomic, wrong kind (should be Design)
  - The evidence table gives all four tiers with mechanisms and coverage and the claim lists them all, but it packs four separate tier assertions into one claim instead of splitting them as in the following claims.
- **PASS** In the context store, Tier 1 Impossible enforcement covers most of the First and Fourth Laws through types and absent API surface.
  - The evidence row gives Tier 1 Impossible through types and absent API surface covering most of the First and Fourth Laws and the claim asserts exactly that, so it is sound.
- **PASS** In the context store, Tier 2 Detected enforcement covers what the type system cannot express through Roslyn analyzers.
  - The evidence row gives Tier 2 Detected through Roslyn analyzers covering what the type system cannot express and the claim asserts exactly that, so it is sound.
- **PASS** In the context store, Tier 3 Reviewed enforcement covers judgement calls in the gaps through the Law Zero test answered in writing.
  - The evidence row gives Tier 3 Reviewed through the Law Zero test answered in writing covering judgement calls in the gaps and the claim asserts exactly that, so it is sound.
- **PASS** In the context store, Tier 4 Visible enforcement covers everything through the record itself after the fact.
  - The evidence row gives Tier 4 Visible through the record itself covering everything after the fact and the claim asserts exactly that, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** A tool that claims to encode morality gives whoever controls that encoding authority to redefine what counts as moral, which is a redefinition attack. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted evidence only says the name matters and "ethics linter" is the wrong one, whereas the claim adds control of the encoding, redefinition of morality, and identification as a redefinition attack.
- **FAIL** A linter does not determine correctness, it detects patterns known to precede defects. — wrong kind (should be Definition)
  - The evidence states verbatim that a linter does not determine correctness and detects patterns known to precede defects, matching the claim without addition.
- **FAIL** A linter is heuristic, false-positive-prone, and suppressible; it never says the code is good, only that something smells. — wrong kind (should be Definition)
  - The evidence states verbatim that a linter is heuristic, false-positive-prone, and suppressible and never says the code is good, only that something smells, matching the claim.
- **PASS** `Continuum.Analyzers` checks Law violations rather than virtue.
  - The evidence names Continuum.Analyzers as checking Law violations rather than virtue, exactly as the claim states.
- **FAIL** Diagnostic `CTX0001` detects a `DELETE` against a `continuum.context_*` table outside the cascade. — wrong kind (should be Behaviour)
  - The table row states CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, exactly as claimed.
- **FAIL** Diagnostic `CTX0002` detects an `UPDATE` against `context_lineage`, which is an append-only table. — wrong kind (should be Behaviour)
  - The table row states CTX0002 detects an UPDATE against context_lineage, described as append-only, exactly as claimed.
- **FAIL** Diagnostic `CTX0003` detects a decayed or computed activation value written to a column. — wrong kind (should be Behaviour)
  - The table row states CTX0003 detects a decayed or computed activation value written to a column, exactly as claimed.
- **FAIL** Diagnostic `CTX0004` detects activation computed without a floor term. — wrong kind (should be Behaviour)
  - The table row states CTX0004 detects activation computed without a floor term, exactly as claimed.
- **FAIL** Diagnostic `CTX0005` detects candidate filtering before scoring, which is the cascade anti-pattern. — wrong kind (should be Behaviour)
  - The table row states CTX0005 detects candidate filtering before scoring, described as the cascade anti-pattern, exactly as claimed.
- **FAIL** Diagnostic `CTX0006` detects a `RecallResult` consumed for `.Included` alone, with disclosure fields discarded. — wrong kind (should be Behaviour)
  - The table row states CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, exactly as claimed.
- **FAIL** Diagnostic `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags. — wrong kind (should be Behaviour)
  - The table row states CTX0007 detects rendering an entry without its ConcretenessDeficit flags, exactly as claimed.
- **FAIL** Diagnostic `CTX0008` detects a write path producing no lineage row. — wrong kind (should be Behaviour)
  - The table row states CTX0008 detects a write path producing no lineage row, exactly as claimed.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making `CTX0006` the diagnostic closest to catching a Law Zero violation mechanically. — not atomic, not standalone, wrong kind (should be Behaviour)
  - The evidence gives both CTX0006's closeness to catching a Law Zero violation mechanically and the point that disclosure does nothing if callers drop it, but the claim bundles those two distinct assertions and leaves "the disclosure" unnamed.

**Missed**
- "Ethics linter" is the wrong name for Tier 2.
- Calling it an "ethics linter" would ship the morality encoding as a NuGet package given the authority of a build error.
- The heuristic, pattern-detecting linter posture is better suited and is exactly the right epistemic posture for this enforcement.
- The eight diagnostics CTX0001-CTX0008 are candidate diagnostics.
- Each diagnostic is mapped to a specific Law: CTX0001-CTX0003 to the First Law, CTX0004-CTX0005 to the Second, CTX0006 to Third / Zero, CTX0007 to Third, and CTX0008 to the Fourth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, a Definition of Done requires that a change works end to end, and if it does not work end to end, it is not finished.
  - The evidence states if it does not work end to end it is not finished, matching the claim's end-to-end requirement without adding anything.
- **PASS** In Continuum Engine, every Definition of Done ends with the end-to-end working item, and no other item substitutes for it.
  - The evidence states every Definition of Done ends with this item and no other item substitutes, exactly as claimed.
- **PASS** In Continuum Engine, built, compiles and tests passing do not count as done.
  - The evidence lists built, compiles, and tests pass as not done, matching the claim.
- **FAIL** In Continuum Engine, done means a change was exercised through a real user or workflow path against real services, stores and models, and the result was inspected and is correct. — wrong kind (should be Definition)
  - The evidence defines done as exercised through a real user or workflow path against real services, stores and models with inspected correct results, which the claim restates.
- **PASS** In Continuum Engine, every plan's last step is the proof: launch it as the AppHost or Console command a user would run, or run integration tests driving the real path, then show the result.
  - The evidence makes every plan's last step the proof via AppHost or Console launch or real-path integration tests, then showing the result, matching the claim.
- **FAIL** In Continuum Engine, after a plan's proof, the documentation it affects must be updated, including each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry (one per feature per day). — not atomic
  - The evidence lists three separate close-out updates, so the claim is supported but bundles documentation, FINDINGS, and journal updates into one non-atomic claim.
- **FAIL** In Continuum Engine, measured not assumed: a core critical feature has a BenchmarkDotNet benchmark of its functions; a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console; all benchmark code lives in src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints; results are checked in with docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and raw data moves to ../thread-unsafe — not atomic
  - The evidence supports each benchmark assertion, but the claim bundles the benchmark type, project placement, Console role, and results storage into one non-atomic claim.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence requires anything touching a model to pass the four listed LOCAL_LLM.md conditions, matching the claim.
- **FAIL** In Continuum Engine, if a change could not be run end to end, it must be reported as unfinished: what was not run, why, and what it would take, never rounding 'most of it' up to 'done', and a component with no callers is not a working system. — not atomic
  - The evidence supports the unfinished-reporting rule but also adds the independent no-callers principle, making the combined claim non-atomic.
- **FAIL** To close out a feature, update the documentation it affects, each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry. — unsupported, unfaithful, not atomic
  - The quoted evidence is only the 'Then close it out' heading and does not support the detailed documentation, FINDINGS, and journal list asserted in the claim.
- **PASS** When closing a feature, update the documentation it affects and each touched project's README.md.
  - The evidence requires updating affected documentation including each touched project's README.md, matching the claim.
- **PASS** When closing a feature, update docs/arch/FINDINGS.md with what is complete.
  - The evidence requires updating docs/arch/FINDINGS.md with what is complete, matching the claim.
- **PASS** When closing a feature, update the feature's journal entry; there is one entry per feature per day.
  - The evidence requires updating the feature's journal entry and states there is one entry per feature per day, matching the claim.
- **PASS** A core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions, matching the normative claim in this rules context.
- **PASS** A whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark, run from the Console.
  - The evidence states a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, matching the claim.
- **PASS** All benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints.
  - The evidence places all benchmark code in the single Continuum.Benchmarks project and limits the Console to parsing, composing, and printing, matching the design claim.
- **PASS** Benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and the raw data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the checked-in location.
  - The evidence gives the checked-in OVERVIEW.md and RESULTS.md scheme, run-file path, raw-data move, and retention of summaries, matching the claim as one artefact-placement description.
- **PASS** A benchmark may be deferred when the user asks; a missing one goes into docs/arch/FINDINGS.md so it is never silently skipped.
  - The evidence allows deferral when the user asks and requires missing benchmarks to go into FINDINGS.md so they are never silently skipped, matching the rule and its reason.
- **PASS** A benchmark study follows docs/benchmarks/BRIEF.md: settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The evidence requires a benchmark study to follow BRIEF.md with the listed matching, pinning, isolation, logging, and retention conditions, matching the claim.

**Missed**
- Every Definition of Done applies to a task, a feature, a fix, and a milestone.
- Benchmark results are checked in so they cannot be lost again.
- The run-file path example is durable-inference/vllm/.
- The 'Measured, not assumed' rules were added on 2026-09-25.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** In Continuum Engine, the layer dependency direction is Hosts → Services → Repos/Clients → external libs, and no layer skipping is allowed.
  - Evidence gives the dependency order and states no layer skipping; the claim restates both without adding strength.
- **FAIL** In Continuum Engine, repo types never leak past the service layer. — unfaithful
  - Evidence states repo types never leak past the service layer but then allows services to return repo types temporarily, so the unqualified 'never' overstates the qualified rule.
- **FAIL** In Continuum Engine, services return their own DTOs when the shape diverges from repo types. — wrong kind (should be Behaviour)
  - Evidence says services return their own DTOs when the shape diverges; the claim is a conditional action by services, not a structural dependency.
- **FAIL** In Continuum Engine, services may return repo types to the host temporarily when shapes are identical early on. — wrong kind (should be Rule)
  - Evidence permits temporary return of repo types when shapes are identical early on, implying return to the next layer; the claim keeps those qualifiers and states a permitted exception.
- **PASS** In Continuum Engine, the host must never expose repo types.
  - Evidence states the host must never expose them, referring to repo types; the claim unpacks the pronoun without changing strength.
- **PASS** In Continuum Engine, service types (records from Core/Services/) are the domain model.
  - Evidence defines service types from Core/Services/ as the domain model; the claim states only that definition.
- **FAIL** In Continuum Engine, hosts consume service types. — wrong kind (should be Behaviour)
  - Evidence says hosts consume these service types, a descriptive action with no must or never, so it is behaviour rather than a rule.
- **PASS** In Continuum Engine, client types (DTOs from Core/Clients/) are the API contract.
  - Evidence defines client types from Core/Clients/ as the API contract; the claim states only that definition.
- **PASS** In Continuum Engine, the host is the mapping layer from service types to client DTOs.
  - Evidence identifies the host as the mapping layer from service types to client DTOs; the claim restates that architectural role.
- **PASS** In Continuum Engine, hosts return client DTOs from route handlers.
  - Evidence says hosts return client DTOs from route handlers; the claim states that action without adding a modal.
- **FAIL** In Continuum Engine, hosts depend on Clients for shared request/response contracts, and the API and its typed HTTP client use the exact same types with no duplicate DTOs in the host. — not atomic, wrong kind (should be Design)
  - Evidence contains three distinct assertions about host dependence on Clients, shared exact types, and no duplicate DTOs, so bundling them is not atomic, though all are supported and faithfully worded.
- **FAIL** In Continuum Engine, enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums. — wrong kind (should be Design)
  - Evidence gives enum placement in Enums.cs in the owning project, typically Core/Repos/, which is placement design rather than a definition of enums.
- **PASS** In Continuum Engine, higher layers reference enums via project dependency.
  - Evidence says higher layers reference enums via project dependency; the claim restates that dependency mechanism.
- **FAIL** In Continuum Engine, route handlers in Hosts/ are responsible for mapping between layers. — wrong kind (should be Behaviour)
  - Evidence states route handlers in Hosts/ map between layers, an action of route handlers, rather than a must or never prohibition.
- **PASS** In Continuum Engine, services must never reference client DTOs.
  - Evidence states services never reference client DTOs; the claim restates that prohibition with must never.
- **PASS** In Continuum Engine, clients must never reference repo types.
  - Evidence states clients never reference repo types; the claim restates that prohibition with must never.

**Missed**
- Repo types are records from Core/Repos/.
- Services consume repo types internally.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, build a new feature through the Console first against real stores and models, and once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence states to build through the Console first against real stores and models then move a working step into a Temporal workflow after the source lands in Postgres, and the claim restates exactly that sequence without addition.
- **PASS** In Continuum Engine, the Console only parses arguments, composes dependency injection and prints output; the feature logic lives in a Core project and the Console calls it through the service layer, never resolving a repository directly.
  - The evidence states the Console only parses arguments, composes DI and prints, feature logic lives in a Core project called through the service layer and it never resolves a repository, and the claim restates that boundary faithfully.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls, so what the Console proved is what the workflow runs.
  - The evidence states a Temporal activity is a thin wrapper over the same class the Console calls so what the Console proved is what the workflow runs, and the claim restates that design and consequence faithfully.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states a prototype that works moves out of the Console into a reusable project where that makes sense, and the claim restates that conditional move faithfully.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** In Continuum Engine, Docker Desktop and LM Studio must be running and never shut down as part of a task. — unfaithful, not standalone
  - The evidence requires Docker Desktop and LM Studio to stay up with LM Studio's VRAM-leak restart as the one exception, but the claim asserts an unqualified never shut down and drops that exception qualifier.
- **PASS** In Continuum Engine, LM Studio may be shut down for the VRAM-leak restart in docs/models/LOCAL_LLM.md.
  - The evidence makes the VRAM-leak restart LM Studio's exception to the no-shutdown rule, and the claim states only that LM Studio may be shut down for that restart without adding exclusivity or other detail.
- **PASS** In Continuum Engine, Docker is started only with `docker desktop start`, which is idempotent.
  - The evidence prescribes docker desktop start as the only way to start Docker and describes it as idempotent, and the claim restates exactly that rule and property.
- **FAIL** In Continuum Engine, Docker must never be force-killed, and Reset to factory defaults must never be used as it deletes persistent volumes. — not atomic
  - The evidence separately prohibits force-killing Docker and using Reset to factory defaults because that reset deletes persistent volumes, but the claim bundles those two distinct prohibitions into a single assertion.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, as Docker killed along with its parent exits uncleanly and socket files it leaves crash its next start.
  - The evidence prohibits launching Docker from a process that may be killed and gives the unclean-exit and leftover-socket-file reason for the next start failing, and the claim restates that rule together with its reason.
- **PASS** In Continuum Engine, a destructive command's path must be asserted as absolute and non-empty, and printed first, never built from a value that could be empty.
  - The evidence prohibits building a destructive command's path from a value that could be empty and requires asserting that the path is absolute and non-empty and printing it first, and the claim restates those safeguards for the same path.

**Missed**
- The AppHost's pre-launch starts Docker detached to avoid launching it from a process that may be killed.
- A shell's working directory is often the repository root.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, code must not target frameworks older than .NET 10.
  - Evidence states '.NET 10 / C# 14.0. Do not target older frameworks' and the claim faithfully restates the no-older-than-.NET 10 prohibition.
- **PASS** In Continuum Engine, SQL must never be concatenated.
  - Evidence states SQL is 'never concatenated' and the claim restates exactly that prohibition.
- **PASS** In Continuum Engine, only Dapper and Npgsql are allowed.
  - Evidence states 'Dapper + Npgsql only' and the claim faithfully restates the two-allowance restriction.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script, never add an update script.
  - Evidence requires editing the original init script and says 'Never add an update script,' matching both parts of the claim.
- **FAIL** In Continuum Engine, DbUp journals scripts by name, so an existing database doesn't re-run an edited one; rebuild the dev database to apply it, and its data is disposable and dropped after extraction tests anyway. — not atomic
  - Evidence supports DbUp journaling, rebuilding, and disposable data, but the claim packs journaling behaviour, the rebuild instruction, and data disposal into one item.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - Evidence states 'The init scripts alone must always build the current database' and the claim restates it exactly.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence states 'Temporal workflows are deterministic' and the claim restates that requirement without addition.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Temporal Activities.
  - Evidence states 'Non-determinism only inside Activities' and the claim restates the restriction on non-determinism.
- **PASS** In Continuum Engine, clients never see Redis keys.
  - Evidence states 'Clients never see Redis keys' and the claim restates that prohibition.
- **PASS** In Continuum Engine, clients see only Gateway URLs and attach tokens.
  - Evidence states clients see 'only Gateway URLs + attach tokens' and the claim restates that visibility exactly.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - Evidence states 'Gateways never call inference providers' and the claim restates that prohibition.
- **PASS** In Continuum Engine, only Workers execute inference.
  - Evidence states 'Only Workers execute inference' and the claim restates that exclusivity.
- **PASS** In Continuum Engine, when using CommunityToolkit, Span-based overloads are preferred.
  - Evidence says CommunityToolkit should prefer Span-based overloads and the claim restates the preference without adding the zero-copy detail.
- **PASS** In Continuum Engine, when new code touches hot paths or allocation-sensitive areas, developers must write a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches.
  - Evidence requires a BenchmarkDotNet benchmark in Continuum.Benchmarks comparing candidates for hot-path or allocation-sensitive code and the claim restates it.
- **PASS** In Continuum Engine, use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - Evidence says to use '[MemoryDiagnoser]' + '[ShortRunJob]' to measure allocations empirically and the claim restates that use.
- **PASS** In Continuum Engine, commit the benchmark alongside the code so the decision is reproducible.
  - Evidence says to commit the benchmark alongside the code so the decision is reproducible and the claim restates it.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - Evidence states 'Gut feel is not evidence — numbers are' and the claim restates that principle exactly.
- **PASS** In Continuum Engine, fit on a balanced objective of recall and correct abstention, not recall alone.
  - Evidence requires a balanced objective of recall and correct abstention instead of recall alone and the claim restates it.
- **FAIL** In Continuum Engine, recall rises monotonically as a retrieval threshold falls, so fitting on recall alone will drive the threshold until the gate stops firing and the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - Evidence describes recall rising monotonically as the threshold falls and the resulting gate failure, but that causal description is behaviour rather than a must-rule.
- **PASS** In Continuum Engine, where a mechanism has an invariant, apply it as an admissibility filter over the parameter grid rather than judging cells by eye.
  - Evidence requires an invariant to be applied as an admissibility filter over the grid rather than judging by eye and the claim restates it.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - Evidence reports the 2026-09-21 rejection for failing cold-start reachability by 0.08 units and the claim restates that dated event.
- **PASS** In Continuum Engine, developers must read the primary source, not summarise it.
  - Evidence instructs reading the primary source and not summarising it and the claim restates that instruction.
- **FAIL** In Continuum Engine, use pdftotext to read papers, and curl -sk the paper if it is not already in docs/research/. — not atomic
  - Evidence instructs using pdftotext and curl -sk when the paper is absent from docs/research/, but the claim combines two distinct retrieval instructions in one item.
- **PASS** In Continuum Engine, where a source genuinely cannot be read, mark the claim as secondary and say why, so the recheck list already exists when access arrives.
  - Evidence requires marking an unreadable source as secondary with reasons so a recheck list exists, matching the claim's rule and reason.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from a worked example.
  - Evidence says defaults come from the reference manual or source, never a worked example, and the claim restates that rule.
- **FAIL** In Continuum Engine, multiple secondary sources repeat tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - Evidence reports secondary sources repeating tutorial numbers as canonical with silent propagation into fitted constants, but this is descriptive behaviour rather than a must-rule.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - Evidence states an evaluation corpus may not contain documents describing the evaluation and the claim restates that prohibition.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work, because the contaminating document is always written after the list.
  - Evidence says hand-maintained exclusion lists do not work because contaminating documents are written after the list, matching the claim and its reason.
- **FAIL** In Continuum Engine, enforce it in code: fail the run if any corpus section mentions an arm or probe identifier. — not standalone
  - Evidence requires failing the run when a corpus section mentions an arm or probe identifier, but the claim's leading 'enforce it' uses an unresolved pronoun for the corpus rule.
- **PASS** In Continuum Engine, a results table in docs/research/memory/ overstated recall by 8 points for an entire session.
  - Evidence reports a docs/research/memory/ results table overstating recall by 8 points for an entire session and the claim restates that factual report.

**Missed**
- Code must use C# 14.0 as well as .NET 10.
- All SQL must be parameterized and co-located.
- Schema changes edit the CREATE in Continuum.PostgreSql/Scripts/00_init/ and seed changes edit the row in Scripts/01_seed/.
- Existing update scripts must be folded into the init scripts and deleted.
- Span-based CommunityToolkit overloads provide zero-copy behaviour with no intermediate byte arrays.
- Older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- A search summary is not a citation.
- On 2026-09-21 four primary sources were worked from summaries, and re-reading with pdftotext overturned five claims, three about the activation spec.
- ACT-R tutorial models set :rt -2, :ans 0.4 and :lf 0.63, whereas the architecture defaults are 0.0, nil and 1.0.
- Documents describing the evaluation score as gold when the harness searches them and the resulting recall inflation is invisible.
- Parameters must never be fitted on a metric that a weaker setting improves for free.
- The rejected 2026-09-21 configuration would have been judged wrong as a judgement call.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **FAIL** In Continuum Engine, Directory.Build.props centralizes TFM, nullable, implicit usings, and version, and should not be duplicated in csproj files. — not atomic
  - Evidence supports centralisation and the no-duplication prohibition, but the claim combines a function description with a separate prohibition answering different questions.
- **FAIL** In Continuum Engine, analyzers are treated as errors: AnalysisLevel is latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors are enabled, and any flagged issue must be fixed or suppressed at the site of occurrence with justification, while repo-wide suppressions belong in .editorconfig. — not atomic
  - Evidence supports the settings and suppression placement, but the claim bundles settings, fixing, site suppression and repo-wide placement into multiple assertions.
- **PASS** In Continuum Engine, a rule wrong for one site should be suppressed at that site with a justification via [SuppressMessage(...)] or a scoped #pragma, and only a rule wrong for the whole repo belongs in .editorconfig with a comment.
  - Evidence directly gives the site-suppression method and the whole-repo .editorconfig location, forming one placement rule.
- **PASS** In Continuum Engine, xUnit tests must pass TestContext.Current.CancellationToken (xUnit1051).
  - Evidence states tests pass TestContext.Current.CancellationToken under xUnit1051, and the claim adds no unsupported detail beyond the normative context.
- **PASS** In Continuum Engine, Directory.Packages.props centralizes all NuGet package version management.
  - Evidence directly states central package management with all NuGet versions in Directory.Packages.props.
- **FAIL** In Continuum Engine, Test.Build.props auto-imports for test projects and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe, and global using Xunit. — wrong kind (should be Behaviour)
  - Evidence directly states Test.Build.props auto-imports and provides the listed items, so the claim describes what it provides without adding unsupported detail.
- **PASS** In Continuum Engine, developers should not add xunit.v3, NSubstitute, coverlet, OutputType=Exe, or global using Xunit to a test csproj manually.
  - Evidence directly states not to add the listed items to a test csproj manually.
- **PASS** In Continuum Engine, xUnit v3 test projects are self-executing and require no Microsoft.NET.Test.Sdk or VS runner.
  - Evidence directly states no Microsoft.NET.Test.Sdk or VS runner is needed and xunit.v3 test projects are self-executing.
- **FAIL** In Continuum Engine, global.json pins the .NET SDK band and documentation should read it for live SDK values rather than quoting specific versions. — not atomic
  - Evidence supports pinning and the documentation rule, but the claim combines global.json's function with a separate documentation prohibition.
- **FAIL** In Continuum Engine, the project prefers the latest stable release of every package and tracks cutting edge deliberately, with bumps only in Directory.Packages.props. — not atomic
  - Evidence supports preferring latest stable releases and bumping only in Directory.Packages.props, but those are distinct preference and location assertions.
- **FAIL** In Continuum Engine, .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference, and using placement. — wrong kind (should be Behaviour)
  - Evidence directly lists what .editorconfig enforces, and the claim reports that enforcement rather than stating a developer obligation.
- **PASS** In Continuum Engine, nuget.config configures the NuGet feed.
  - Evidence directly identifies nuget.config as NuGet feed configuration.
- **PASS** In Continuum Engine, versioning uses pure semver only (`0.1.0`) with no `-dev`, `-rc`, or `-beta` suffixes.
  - Evidence directly requires pure semver only and forbids the listed suffixes.
- **PASS** In Continuum Engine, the scripts directory contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/.
  - Evidence directly identifies the sync-refs scripts and their purpose of synchronizing upstream reference repos into _ref/.

**Missed**
- The analyzers-as-errors setup means the build has zero warnings.
- Test.Build.props auto-imports specifically for *.Test, *.Tests, and *.Testing projects.
- Documentation should read Directory.Packages.props for live package versions and should not quote specific package versions.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, the .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names, so `SendPromptAsync` registers as `SendPrompt`, and calling `handle.SignalAsync("SendPromptAsync", ...)` silently drops the signal because no handler matches.
  - The evidence states the SDK strips Async, SendPromptAsync registers as SendPrompt, and using the Async name silently drops the signal with no matching handler, matching the claim without added detail.
- **FAIL** In Continuum Engine, the Same convention applies to queries, and Method GetStateAsync registers as GetState. — not standalone, wrong kind (should be Behaviour)
  - The evidence states the same Async-stripping convention applies to queries and gives GetStateAsync as GetState, but the claim's 'Same convention' is anaphoric and does not name the convention when read alone, and it describes behaviour rather than a rule.
- **PASS** In Continuum Engine, signal or query name strings should not be hardcoded at the call site; they must be defined once in a constants class and referenced everywhere.
  - The evidence says always use constants, never hardcode signal or query names, define them once in a constants class, and reference them everywhere, matching the claim's prescriptive rule.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence requires the two-arg AddTemporalClient overload and forbids the options-callback overload, matching the claim, which omits only the stated reason and therefore adds nothing.
- **FAIL** In Continuum Engine, `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, will not crash the host on failure; errors are only visible in logs. — wrong kind (should be Definition)
  - The evidence defines BackgroundServiceExceptionBehavior.Ignore by its effects, that hosted services will not crash the host and errors are only visible in logs, so the claim states a definition of the term rather than a must or must-not rule.
- **PASS** In Continuum Engine, if the Temporal worker starts but never processes workflows, silent connection errors should be checked.
  - The evidence directs checking for silent connection errors if the worker starts but never processes workflows, matching the claim as a conditional troubleshooting instruction without added certainty.

**Missed**
- A mismatched signal call is delivered, accepted by the server, and visible in the event history despite being silently dropped, with no error or log.
- When a signal name is mismatched, the workflow sits on WaitConditionAsync forever.
- The hosted worker expects the Temporal client to be fully configured via the two-arg AddTemporalClient overload.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, code never swallows exceptions.
  - The evidence states 'Never swallow exceptions' and the claim restates that prohibition for Continuum Engine without adding conditions or reasons.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence states 'API errors return RFC 9457 Problem Details' and the claim repeats exactly that requirement without strengthening it.
- **PASS** In Continuum Engine, when a worker fails, the step is marked FAILED in Postgres and an error category is emitted, not a stack trace.
  - The evidence prescribes marking the step FAILED in Postgres and emitting an error category rather than a stack trace on worker failure and the claim restates both parts of that single failure response.
- **PASS** In Continuum Engine, sensitive data must never appear in logs or event payloads.
  - The evidence states 'No sensitive data in logs or event payloads' and the claim restates that prohibition as 'must never appear' without adding scope.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires all HttpClient calls to use EnsureSuccessStatusCode() or check IsSuccessStatusCode and the claim restates that requirement without adding the Temporal qualification.
- **PASS** In Continuum Engine, inside Temporal activities, silent success on HTTP 500 is a correctness bug.
  - The evidence states that silent success on 500 inside Temporal activities is a correctness bug and the claim restates that classification with HTTP as contextually implied by HttpClient.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **FAIL** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) and collection-scoped fixtures via ICollectionFixture<T>, and does not use t.Run() compound tests. — not atomic
  - Evidence gives the framework, lifetime, fixture pattern and no-t.Run prohibition, but the claim bundles several distinct prescriptions into one assertion.
- **FAIL** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder, and the test assembly's reference graph must stay as narrow as the project it covers. — not atomic
  - Evidence gives both the sibling location and the narrow reference-graph requirement, but the claim bundles two distinct placement and design rules.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - Evidence states verbatim that pulling in half the solution means a unit test project has stopped being a unit test, and the claim restates only that criterion.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests (src/Aspire/), which has one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly.
  - Evidence gives the single consolidated project, PlatformFixture and single Aspire boot with the once-rather-than-per-assembly reason, and the claim restates that consolidation faithfully.
- **PASS** In Continuum Engine, integration tests are shared via [Collection("Platform")].
  - Evidence says to share the fixture via [Collection("Platform")], and the claim restates that sharing mechanism faithfully.
- **FAIL** In Continuum Engine, integration tests require Docker. — wrong kind (should be Design)
  - Evidence states the integration-test project requires Docker as a dependency, and the claim restates only that dependency.
- **PASS** In Continuum Engine, the dividing line is Docker: if a test needs a live container it is an integration test and belongs in the consolidated project; if it runs on NSubstitute mocks alone it belongs next to its project.
  - Evidence gives the Docker dividing line with both the live-container and NSubstitute-mock branches, and the claim restates both branches faithfully as one classification rule.
- **FAIL** In Continuum Engine, Continuum.Models.Tests holds every model test, unit and integration, because all model code is one project, and its store tests run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection. — not atomic
  - Evidence gives both the Models.Tests exception and the separate store-test PostgresFixture/ModelStore arrangement, but the claim bundles two distinct facts.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - Evidence states hosts- or Temporal-driving tests, such as extraction or agent end-to-end tests, still belong in Continuum.Integration.Tests, and the claim restates only that.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded, and calls Assert.Skip naming the profile to load when it isn't.
  - Evidence states a model-needing test checks that the model is loaded and calls Assert.Skip naming the profile when it is not, and the claim restates that procedure faithfully.
- **FAIL** In Continuum Engine, LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Behaviour)
  - Evidence describes LM Studio answering for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently, and the claim restates that behaviour rather than a rule.

**Missed**
- Consolidating unit tests caused assembly overreach: one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot.
- Continuum.Integration.Tests uses the folder structure Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
- Continuum.Models.Tests store tests need only Postgres.
- A test that needs a model loads nothing itself.

