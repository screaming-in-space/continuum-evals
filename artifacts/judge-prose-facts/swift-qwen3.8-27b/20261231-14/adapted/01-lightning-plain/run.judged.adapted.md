# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **FAIL** A ranking system that weights by authority can be captured, and the party most able to capture it is whoever operates it. — not standalone
  - The evidence states the same capture claim and identifies the operator as the best able to capture it, but the claim uses pronouns rather than naming the referent each time.
- **PASS** Guidance does not survive the authority-based ranking system; invariants enforced in code might.
  - The evidence supports the contrast after resolving “that” to the authority-weighted ranking situation, and the claim faithfully preserves the uncertainty in “might.”
- **PASS** The critical constraint on drafting laws is that a law must be mechanically checkable.
  - The evidence directly states that the critical drafting constraint is mechanical checkability, and the claim asserts exactly that.
- **FAIL** "Do not allow false claims to dominate" is unenforceable because nothing here can adjudicate truth. — not standalone
  - The evidence gives the same unenforceability judgment and reason, but the claim’s “here” is a deictic reference that is not standalone.
- **PASS** "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence defines the quoted statement as a predicate over a query plan, and the claim repeats that definition without adding anything.
- **PASS** The laws protect the process by which a store can be corrected, not truth.
  - The evidence says the laws do not protect truth and do protect correction process, and the claim combines those two parts into the same purpose statement.
- **FAIL** Nothing below asserts that anything is true. — not standalone, wrong kind (should be Status)
  - The evidence states the same meta-claim, but “below” depends on the section location and is not a fully standalone subject.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **FAIL** The first mechanical prohibition of Law Zero is to not misrepresent what you hold. — unsupported, unfaithful
  - The evidence gives Law Zero's wording, but it does not call it a first mechanical prohibition.
- **FAIL** Law Zero was previously stated as 'be truthful', but that version was unusable. — not atomic, wrong kind (should be Definition)
  - The evidence states the earlier draft wording and that it was unusable, which is exactly what the claim asserts.
- **FAIL** Four mechanical prohibitions are insufficient because rules govern only the cases they reach, and everything else is discretion where a system is actually shaped. — wrong kind (should be Design)
  - The evidence states both the insufficiency of the four prohibitions and the reason involving rules and discretion.
- **FAIL** A system can satisfy all four laws and still be dishonest. — not standalone, wrong kind (should be Behaviour)
  - The evidence says a store can do this, while the claim broadens the subject to a system and omits the context-store qualifier.
- **FAIL** A system can satisfy the 'nothing deleted' law while ordering the inconvenient thing so it is never seen. — not standalone
  - The table row shows that satisfying the letter of the nothing-deleted law can coexist with an ordering that hides the inconvenient item.
- **FAIL** A system can satisfy the 'everything reachable' law while providing a path so obscure that nobody walks it. — not standalone
  - The table row shows that satisfying the letter of the everything-reachable law can coexist with an obscure path.
- **FAIL** A system can satisfy the 'contradiction surfaced' law while framing one side of the contradiction as fringe. — not standalone
  - The table row shows that satisfying the letter of the contradiction-surfaced law can coexist with framing one side as fringe.
- **FAIL** A system can satisfy the 'full provenance provided' law while providing provenance in a form nobody can read. — not standalone
  - The table row shows that satisfying the letter of the full-provenance law can coexist with unreadable provenance.
- **PASS** Law Zero forbids malicious compliance, which a rules-only system invites.
  - The evidence directly states that a rules-only system invites malicious compliance and that Law Zero forbids it.
- **PASS** Law Zero was stated as "be truthful" in an earlier draft.
  - The evidence directly states that an earlier draft of Law Zero was stated as “be truthful”.
- **FAIL** The "be truthful" draft of Law Zero was unusable because of the whole difficulty with spirit clauses. — wrong kind (should be Design)
  - The evidence states the draft was unusable and gives the difficulty with spirit clauses as the reason.
- **FAIL** In Law Zero, when the letter is satisfied by "Nothing deleted", the spirit is violated because the inconvenient thing is ordered so it is never seen. — wrong kind (should be Behaviour)
  - The table row gives the nothing-deleted example as a case where the letter is satisfied while the spirit is violated.
- **FAIL** In Law Zero, when the letter is satisfied by "Everything reachable", the spirit is violated because everything is reachable by a path so obscure nobody walks it. — wrong kind (should be Behaviour)
  - The table row gives the everything-reachable example as a case where the letter is satisfied while the spirit is violated.
- **FAIL** In Law Zero, when the letter is satisfied by "Contradiction surfaced", the spirit is violated because one side is framed as fringe. — wrong kind (should be Behaviour)
  - The table row gives the contradiction-surfaced example as a case where the letter is satisfied while the spirit is violated.

**Missed**
- Law Zero is the spirit law of the context store.
- Law Zero requires that one not misrepresent what one holds.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** This text explains why Asimov's Zeroth Law is problematic and emphasizes the need for precision regarding the Spirit's precedence over the four laws. — unsupported, unfaithful, not atomic, not standalone
  - The quoted sentence only says the Asimov point is worth precision, not that the text explains the problem or that the issue is the Spirit’s precedence over the four laws.
- **PASS** Asimov's Zeroth Law was to protect humanity above protecting any individual.
  - The quote explicitly defines Asimov’s Zeroth Law as protecting humanity above any individual, matching the claim without adding unsupported conditions.
- **FAIL** The author views a spirit that can override rules not as a spirit, but as a rule with unbounded scope that will be used to justify anything. — wrong kind (should be Definition)
  - The quote gives the author’s characterization of a rule-overriding spirit as an unbounded rule that will justify anything, so the claim is supported and is definitional rather than normative.
- **FAIL** The four laws are binding, and Law Zero never authorises breaking one. — not atomic
  - The quote supports both parts, but the claim combines two separate normative assertions about the four laws and Law Zero into one claim.
- **FAIL** Law Zero governs the space that the four laws do not reach. — wrong kind (should be Behaviour)
  - The quote says Law Zero governs the space the laws do not reach, and the section’s prior sentence identifies those laws as the four, making the claim faithful and behavioural rather than a rule.
- **FAIL** If the spirit seems to require violating a law, that is a signal the law is wrong and should be amended deliberately and in the open, and should never be circumvented in the name of a higher good. — not atomic
  - The quote supports the conditional prescription, but the claim combines the signal, the amendment requirement, and the no-circumvention rule in one non-atomic assertion.

**Missed**
- Asimov’s Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **FAIL** In the Context Store, no claim may be destroyed or altered, and a claim may only be superseded by another claim while remaining queryable forever. — not atomic
  - The evidence supports the preservation rule, but the claim packs both the no-destruction prohibition and the superseded-claim queryability rule into one fact.
- **PASS** In the Context Store, when a claim is superseded, the superseded claim remains queryable forever.
  - The evidence explicitly says the superseded claim remains queryable forever, matching the claim.
- **FAIL** In the Context Store, everything else depends on the record existing. — not standalone
  - The evidence gives the dependency that everything else relies on the record existing, which the claim restates as a purpose, but it uses anaphoric “the record” and “everything else” that are not fully named.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced by `012_create-context-lineage.sql`. — unsupported, unfaithful
  - The quoted evidence is only the table header, so it does not state that append-only context_lineage is enforced by the SQL file.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced in `012_create-context-lineage.sql`. — unsupported, unfaithful
  - The quoted evidence is only the table header, so it does not state that append-only context_lineage is enforced in the SQL file.
- **PASS** In the Context Store, re-ingestion is handled by supersede-and-insert, never by update-in-place.
  - The evidence states that re-ingest uses supersede-and-insert and never update-in-place, which the claim faithfully asserts.
- **PASS** In the Context Store, decay is computed at query time and never written back.
  - The evidence states decay is computed at query time and never written back, matching the claim.
- **FAIL** In the Context Store, the only `DELETE` path is outside GDPR user cascade. — unsupported, unfaithful
  - The evidence says there is no DELETE path outside the GDPR user cascade, while the claim reverses this by saying the only DELETE path is outside it.

**Missed**
- The first law of the Context Store is Preservation.
- The supersede-and-insert, never update-in-place behavior on re-ingest is enforced by ContextRepo.ReplaceSourceAsync.
- The decay computed at query time and never written back is specified in milestone_02/04_ACTIVATION_00.md `B_i`.
- The Context Store has no DELETE path outside the GDPR user cascade, enforced by IContextRepo.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** In the Context Store, no claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The quoted law states the prohibition and its user-requested cascade exception, so the claim restates it exactly.
- **FAIL** In the Context Store, preservation without reachability is a sealed vault, meaning a claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence calls unreachable preservation a sealed vault and treats a non-retrievable claim as deleted, which supports the claim's explanatory meaning.
- **FAIL** In the Context Store's base-level log, the β floor prevents activation from asymptoting to −∞. — unsupported, unfaithful
  - The evidence says a β floor in the base-level log makes activation asymptote and never run to −∞, not that it prevents activation from asymptoting to −∞.
- **PASS** In the Context Store, the ceiling is min(raw, ceiling), which caps how high a claim goes and never pushes it below τ.
  - The evidence gives the ceiling formula and both described bounds, matching the claim.
- **PASS** In the Context Store, candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The evidence states that candidate generation is unthresholded and union-based and that a dormant claim therefore reaches scoring.
- **PASS** In the Context Store, an unthresholded deliberate-search path exists alongside gated recall.
  - The evidence states that an unthresholded deliberate-search path exists alongside gated recall.

**Missed**
- The Second Law of the Context Store is Reachability.
- In the base-level log, activation asymptotes and never runs to −∞.
- The β floor is enforced in `B_i`.
- The ceiling is enforced in `ceiling(i)`.
- The unthresholded union-based candidate generation is referenced in RECALL_AND_ACTIVATION §3.
- The unthresholded deliberate-search path is `SearchCorpusAsync`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the context store, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states this comparative principle directly, and the claim restates it as a rule in the context store.
- **PASS** In the context store, laws should be pushed as far up the hierarchy as each one will go.
  - The evidence gives the same directive, and calling the ordered tier list a hierarchy is a faithful restatement of the strongest-first ordering.
- **FAIL** In the context store, the four enforcement tiers from strongest to weakest are: Tier 1 Impossible (types and absent API surface covering most of the First and Fourth Laws), Tier 2 Detected (Roslyn analyzers covering what the type system cannot express), Tier 3 Reviewed (Law Zero test answered in writing covering judgement calls in the gaps), and Tier 4 Visible (the record itself covering everything after the fact). — not atomic
  - The table defines the four tiers with their mechanisms and coverage, but the claim bundles four separate tier details into one fact.
- **PASS** In the context store, Tier 1 Impossible enforcement covers most of the First and Fourth Laws through types and absent API surface.
  - The table row says Tier 1 uses types and absent API surface to cover most of the First and Fourth Laws, which is what the claim asserts.
- **PASS** In the context store, Tier 2 Detected enforcement covers what the type system cannot express through Roslyn analyzers.
  - The table row says Tier 2 uses Roslyn analyzers to cover what the type system cannot express, which is what the claim asserts.
- **PASS** In the context store, Tier 3 Reviewed enforcement covers judgement calls in the gaps through the Law Zero test answered in writing.
  - The table row says Tier 3 uses the Law Zero test answered in writing to cover judgement calls in the gaps, which is what the claim asserts.
- **PASS** In the context store, Tier 4 Visible enforcement covers everything through the record itself after the fact.
  - The table row says Tier 4 uses the record itself to cover everything after the fact, which is what the claim asserts.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** A tool that claims to encode morality gives whoever controls that encoding authority to redefine what counts as moral, which is a redefinition attack. — unsupported, unfaithful
  - The quoted evidence only says the name matters and 'ethics linter' is wrong, not that encoding morality grants control over moral definitions.
- **FAIL** A linter does not determine correctness, it detects patterns known to precede defects. — wrong kind (should be Behaviour)
  - The quoted evidence directly states that a linter does not determine correctness but detects patterns known to precede defects.
- **FAIL** A linter is heuristic, false-positive-prone, and suppressible; it never says the code is good, only that something smells. — wrong kind (should be Definition)
  - The quoted evidence directly lists the linter as heuristic, false-positive-prone, suppressible, and limited to saying something smells.
- **FAIL** `Continuum.Analyzers` checks Law violations rather than virtue. — wrong kind (should be Behaviour)
  - The quoted evidence directly says `Continuum.Analyzers` checks Law violations rather than virtue.
- **FAIL** Diagnostic `CTX0001` detects a `DELETE` against a `continuum.context_*` table outside the cascade. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0001` detects `DELETE` against a `continuum.context_*` table outside the cascade.
- **FAIL** Diagnostic `CTX0002` detects an `UPDATE` against `context_lineage`, which is an append-only table. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0002` detects `UPDATE` against `context_lineage` and that the table is append-only.
- **FAIL** Diagnostic `CTX0003` detects a decayed or computed activation value written to a column. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0003` detects a decayed or computed activation value written to a column.
- **FAIL** Diagnostic `CTX0004` detects activation computed without a floor term. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0004` detects activation computed without a floor term.
- **FAIL** Diagnostic `CTX0005` detects candidate filtering before scoring, which is the cascade anti-pattern. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0005` detects candidate filtering before scoring and identifies that as the cascade anti-pattern.
- **FAIL** Diagnostic `CTX0006` detects a `RecallResult` consumed for `.Included` alone, with disclosure fields discarded. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0006` detects a `RecallResult` consumed for `.Included` alone with disclosure fields discarded.
- **FAIL** Diagnostic `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags.
- **FAIL** Diagnostic `CTX0008` detects a write path producing no lineage row. — wrong kind (should be Behaviour)
  - The quoted table row directly states that `CTX0008` detects a write path producing no lineage row.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making `CTX0006` the diagnostic closest to catching a Law Zero violation mechanically. — wrong kind (should be Status)
  - The quoted evidence directly calls `CTX0006` the one closest to catching a Law Zero violation mechanically and explains that disclosure is useless if every caller drops it.

**Missed**
- The name 'ethics linter' is the wrong one.
- The redefinition attack is now shipped as a NuGet package and given the authority of a build error.
- A linter-like, non-correctness-determining posture is better suited and exactly the right epistemic posture here.
- The CTX diagnostics listed are candidate diagnostics.
- The candidate diagnostics are mapped to specific Laws: CTX0001–CTX0003 to First, CTX0004–CTX0005 to Second, CTX0006 to Third/Zero, CTX0007 to Third, and CTX0008 to Fourth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, a Definition of Done requires that a change works end to end, and if it does not work end to end, it is not finished.
  - The quoted heading gives the end-to-end failure rule, and the surrounding Definition of Done heading makes it a requirement, so the claim is sound.
- **PASS** In Continuum Engine, every Definition of Done ends with the end-to-end working item, and no other item substitutes for it.
  - The evidence states that every Definition of Done ends with this item and that no other item substitutes for it, matching the claim exactly.
- **PASS** In Continuum Engine, built, compiles and tests passing do not count as done.
  - The evidence lists built, compiles, and tests passing as not done, so the claim accurately asserts that those states are not completion.
- **FAIL** In Continuum Engine, done means a change was exercised through a real user or workflow path against real services, stores and models, and the result was inspected and is correct. — wrong kind (should be Definition)
  - The evidence defines done as exercising the real user or workflow path against real services, stores, and models and inspecting a correct result, which the claim states faithfully.
- **PASS** In Continuum Engine, every plan's last step is the proof: launch it as the AppHost or Console command a user would run, or run integration tests driving the real path, then show the result.
  - The evidence requires the plan's last step to be proof by launching it as the AppHost or Console command, running integration tests, and showing the result, so the claim is supported.
- **PASS** In Continuum Engine, after a plan's proof, the documentation it affects must be updated, including each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry (one per feature per day).
  - The evidence's closing-out list requires updating affected documentation, each touched project's README, FINDINGS, and the daily feature journal entry, matching the claim.
- **FAIL** In Continuum Engine, measured not assumed: a core critical feature has a BenchmarkDotNet benchmark of its functions; a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console; all benchmark code lives in src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints; results are checked in with docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and raw data moves to ../thread-unsafe — not atomic
  - The evidence supports the benchmark requirements and locations, but the claim bundles several distinct benchmark rules and design facts into one non-atomic claim.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence requires model-touching work to pass the four named LOCAL_LLM.md conditions, and the claim lists those conditions accurately.
- **FAIL** In Continuum Engine, if a change could not be run end to end, it must be reported as unfinished: what was not run, why, and what it would take, never rounding 'most of it' up to 'done', and a component with no callers is not a working system. — not atomic
  - The evidence supports the unfinished-reporting rule, but the claim also includes the separate assertion that a component with no callers is not a working system.
- **FAIL** To close out a feature, update the documentation it affects, each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry. — unsupported, unfaithful, not atomic
  - The quoted evidence only says 'Then close it out:' and does not itself state which documentation, README, FINDINGS, or journal updates are required.
- **PASS** When closing a feature, update the documentation it affects and each touched project's README.md.
  - The evidence explicitly requires updating the affected documentation, including each touched project's README.md, so the claim is supported.
- **PASS** When closing a feature, update docs/arch/FINDINGS.md with what is complete.
  - The evidence explicitly requires updating docs/arch/FINDINGS.md with what is complete, which the claim states accurately.
- **PASS** When closing a feature, update the feature's journal entry; there is one entry per feature per day.
  - The evidence requires updating the feature's journal entry and states that there is one entry per feature per day, matching the claim.
- **PASS** A core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence states that a core critical feature has a BenchmarkDotNet benchmark of its functions, which is a Definition of Done requirement and is faithfully rendered as must.
- **PASS** A whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark, run from the Console.
  - The evidence requires an end-to-end benchmark run from the Console for whole flows too complex for BenchmarkDotNet, so the claim is supported.
- **PASS** All benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints.
  - The evidence states that all benchmark code lives in one project and that the Console only parses, composes, and prints, so the design claim is supported.
- **PASS** Benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and the raw data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the checked-in location.
  - The evidence gives the checked-in results locations, the run-file path, the raw-data move, and the persistence of RESULTS.md, summaries, and notes, matching the claim.
- **PASS** A benchmark may be deferred when the user asks; a missing one goes into docs/arch/FINDINGS.md so it is never silently skipped.
  - The evidence allows benchmark deferral when the user asks and requires a missing benchmark to be recorded in docs/arch/FINDINGS.md, so the claim is supported.
- **PASS** A benchmark study follows docs/benchmarks/BRIEF.md: settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The evidence states that a benchmark study follows docs/benchmarks/BRIEF.md and lists the same required study conditions, so the claim is supported.

**Missed**
- The Definition of Done is stated to be above every other rule.
- The measured-not-assumed benchmark rules were added on 2026-09-25.
- Benchmark results are checked in so they cannot be lost again.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** In Continuum Engine, the layer dependency direction is Hosts → Services → Repos/Clients → external libs, and no layer skipping is allowed.
  - The evidence states the exact dependency chain and the no-skipping prohibition, which the claim restates without adding.
- **PASS** In Continuum Engine, repo types never leak past the service layer.
  - The evidence explicitly says repo types never leak past the service layer, matching the claim.
- **FAIL** In Continuum Engine, services return their own DTOs when the shape diverges from repo types. — wrong kind (should be Behaviour)
  - The evidence says services return their own DTOs when shapes diverge, so the claim is a faithful subset.
- **FAIL** In Continuum Engine, services may return repo types to the host temporarily when shapes are identical early on. — wrong kind (should be Rule)
  - The evidence permits temporary return of repo types when shapes are identical early on, and the host-exposure clause implies the host is the destination.
- **PASS** In Continuum Engine, the host must never expose repo types.
  - The evidence contains the exact prohibition that the host must never expose repo types.
- **PASS** In Continuum Engine, service types (records from Core/Services/) are the domain model.
  - The evidence defines service types as records from Core/Services/ and identifies them as the domain model.
- **FAIL** In Continuum Engine, hosts consume service types. — wrong kind (should be Behaviour)
  - The evidence says hosts consume service types, which is a behavioral fact rather than a mandatory rule.
- **PASS** In Continuum Engine, client types (DTOs from Core/Clients/) are the API contract.
  - The evidence defines client types as DTOs from Core/Clients/ and identifies them as the API contract.
- **PASS** In Continuum Engine, the host is the mapping layer from service types to client DTOs.
  - The evidence identifies the host as the mapping layer from service types to client DTOs.
- **PASS** In Continuum Engine, hosts return client DTOs from route handlers.
  - The evidence states that hosts return client DTOs from route handlers.
- **FAIL** In Continuum Engine, hosts depend on Clients for shared request/response contracts, and the API and its typed HTTP client use the exact same types with no duplicate DTOs in the host. — not atomic
  - The evidence supports all parts, but the claim packs dependency, shared types, and a no-duplicate-DTO rule into one fact.
- **FAIL** In Continuum Engine, enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums. — wrong kind (should be Design)
  - The evidence describes enum placement in an Enums.cs file owned by the concept, typically Core/Repos/ for domain enums.
- **PASS** In Continuum Engine, higher layers reference enums via project dependency.
  - The evidence says higher layers reference enums via project dependency.
- **FAIL** In Continuum Engine, route handlers in Hosts/ are responsible for mapping between layers. — wrong kind (should be Behaviour)
  - The evidence says route handlers map between layers, which the claim states as their responsibility rather than a must-rule.
- **PASS** In Continuum Engine, services must never reference client DTOs.
  - The evidence states services never reference client DTOs, a prohibition the claim renders as must-never.
- **PASS** In Continuum Engine, clients must never reference repo types.
  - The evidence states clients never reference repo types, a prohibition the claim renders as must-never.

**Missed**
- Repo types are records from Core/Repos/.
- Services consume repo types internally.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, build a new feature through the Console first against real stores and models, and once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence states the build-first rule and the claim repeats it, adding only the context that it concerns a feature under the Building Features heading.
- **PASS** In Continuum Engine, the Console only parses arguments, composes dependency injection and prints output; the feature logic lives in a Core project and the Console calls it through the service layer, never resolving a repository directly.
  - The evidence states the Console’s limited responsibilities, the Core project location of feature logic, the service-layer call path, and the no-repository prohibition, which the claim restates without changing their force.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls, so what the Console proved is what the workflow runs.
  - The evidence states that a Temporal activity wraps the same class the Console calls and that this makes the workflow run what the Console proved, and the claim asserts exactly that design relationship.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states that a working prototype moves from the Console to a reusable project when that makes sense, and the claim asserts that same rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **FAIL** In Continuum Engine, Docker Desktop and LM Studio must be running and never shut down as part of a task. — unsupported, unfaithful
  - The evidence gives a requirement that Docker Desktop and LM Studio run and not be shut down as part of a task, plus an LM Studio exception, so the claim's unqualified statement is not fully supported.
- **PASS** In Continuum Engine, LM Studio may be shut down for the VRAM-leak restart in docs/models/LOCAL_LLM.md.
  - The evidence gives the LM Studio exception as the VRAM-leak restart, which matches the claim that LM Studio may be shut down for that restart.
- **FAIL** In Continuum Engine, Docker is started only with `docker desktop start`, which is idempotent. — not atomic
  - The evidence supports the rule and idempotence, but combines a rule with a separate behavioural property, so it is not atomic.
- **PASS** In Continuum Engine, Docker must never be force-killed, and Reset to factory defaults must never be used as it deletes persistent volumes.
  - The evidence states both prohibitions and gives the reason that factory reset deletes persistent volumes, so the claim is sound.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, as Docker killed along with its parent exits uncleanly and socket files it leaves crash its next start.
  - The evidence gives the launch prohibition and the stated consequence that a killed Docker exits uncleanly and leaves crashing socket files, matching the claim.
- **PASS** In Continuum Engine, a destructive command's path must be asserted as absolute and non-empty, and printed first, never built from a value that could be empty.
  - The evidence gives the requirement not to build from an empty value and to assert absolute non-empty and print first, so the claim is supported and faithful.

**Missed**
- The AppHost's pre-launch starts Docker detached to avoid Docker being killed with its parent.
- A shell's working directory is often the repository root, which is why destructive command paths must be asserted absolute and printed first.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, code must not target frameworks older than .NET 10.
  - The evidence states the stack is .NET 10 / C# 14.0 and says not to target older frameworks, which supports the claim's ban on older frameworks.
- **PASS** In Continuum Engine, SQL must never be concatenated.
  - The evidence explicitly says all SQL is never concatenated, matching the claim.
- **FAIL** In Continuum Engine, only Dapper and Npgsql are allowed. — unsupported, unfaithful
  - The evidence restricts the SQL stack to Dapper and Npgsql, but the claim omits the SQL context and states a broader dependency rule.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script, never add an update script.
  - The evidence says schema and seed changes edit the original init script and never add an update script, matching the claim.
- **FAIL** In Continuum Engine, DbUp journals scripts by name, so an existing database doesn't re-run an edited one; rebuild the dev database to apply it, and its data is disposable and dropped after extraction tests anyway. — not atomic
  - The evidence gives all of these DbUp and database-lifecycle facts, but the claim combines several distinct assertions into one fact.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence says the init scripts alone must always build the current database, matching the claim.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence says Temporal workflows are deterministic, matching the claim as a hard constraint.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Temporal Activities.
  - The evidence says non-determinism is only inside Activities, matching the claim's restriction.
- **PASS** In Continuum Engine, clients never see Redis keys.
  - The evidence says clients never see Redis keys, matching the claim.
- **PASS** In Continuum Engine, clients see only Gateway URLs and attach tokens.
  - The evidence says clients see only Gateway URLs plus attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence says Gateways never call inference providers, matching the claim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence says only Workers execute inference, matching the claim.
- **PASS** In Continuum Engine, when using CommunityToolkit, Span-based overloads are preferred.
  - The evidence says to prefer Span-based CommunityToolkit overloads, matching the claim.
- **PASS** In Continuum Engine, when new code touches hot paths or allocation-sensitive areas, developers must write a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches.
  - The evidence requires a BenchmarkDotNet benchmark in the stated path when hot or allocation-sensitive code is touched, matching the claim.
- **PASS** In Continuum Engine, use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - The evidence says to use [MemoryDiagnoser] and [ShortRunJob] to measure allocations empirically, matching the claim.
- **FAIL** In Continuum Engine, commit the benchmark alongside the code so the decision is reproducible. — not standalone
  - The evidence supports committing the benchmark with the code for reproducibility, but the claim uses “the benchmark” without naming which benchmark it means.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence states gut feel is not evidence and numbers are, matching the claim.
- **PASS** In Continuum Engine, fit on a balanced objective of recall and correct abstention, not recall alone.
  - The evidence says to fit on a balanced objective of recall and correct abstention rather than recall alone, matching the claim.
- **FAIL** In Continuum Engine, recall rises monotonically as a retrieval threshold falls, so fitting on recall alone will drive the threshold until the gate stops firing and the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence gives this causal explanation, but it is a factual mechanism rather than a required action.
- **PASS** In Continuum Engine, where a mechanism has an invariant, apply it as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence says to apply invariants as an admissibility filter over the parameter grid rather than judging cells by eye, matching the claim.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence reports this dated rejection event, matching the claim.
- **FAIL** In Continuum Engine, developers must read the primary source, not summarise it. — not standalone
  - The evidence commands reading the primary source and not summarising it, matching the claim, but the claim uses the pronoun “it.”
- **FAIL** In Continuum Engine, use pdftotext to read papers, and curl -sk the paper if it is not already in docs/research/. — not standalone
  - The evidence supports using pdftotext and curling a paper into docs/research/, but the claim uses the pronoun “it” and leaves “the paper” unspecified.
- **PASS** In Continuum Engine, where a source genuinely cannot be read, mark the claim as secondary and say why, so the recheck list already exists when access arrives.
  - The evidence says unreadable sources require secondary marking and a reason, matching the claim.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from a worked example.
  - The evidence says defaults come from the reference manual or source, never from a worked example, matching the claim.
- **FAIL** In Continuum Engine, multiple secondary sources repeat tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — not standalone, wrong kind (should be Status)
  - The evidence describes the propagation of ACT-R tutorial numbers, but the claim generalises it and does not identify which tutorial numbers are meant.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence says an evaluation corpus may not contain documents describing the evaluation, matching the claim.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence states that hand-maintained exclusion lists do not work and gives the reason, but this is a factual behaviour with reason rather than a command.
- **FAIL** In Continuum Engine, enforce it in code: fail the run if any corpus section mentions an arm or probe identifier. — not standalone
  - The evidence supports failing runs when corpus sections mention arm or probe identifiers, but the claim says “it” without naming the evaluation-contamination rule being enforced.
- **PASS** In Continuum Engine, a results table in docs/research/memory/ overstated recall by 8 points for an entire session.
  - The evidence reports that a results table overstated recall by 8 points for an entire session, matching the claim.

**Missed**
- Continuum Engine must target .NET 10 and C# 14.0, not merely avoid older .NET frameworks.
- All SQL must be parameterized.
- SQL must be co-located.
- Schema changes edit the CREATE in Continuum.PostgreSql/Scripts/00_init/, and seed changes edit the row in Scripts/01_seed/.
- Existing update scripts get folded in and deleted.
- CommunityToolkit Span-based overloads are zero-copy and avoid intermediate byte arrays.
- Older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- Never fit a parameter on a metric that a weaker setting improves for free.
- A search summary is not a citation.
- On 2026-09-21, four primary sources were worked from summaries because no PDF text extractor was installed; installing pdftotext -layout and re-reading overturned five claims, three about the codebase's activation spec.
- pdftotext is available.
- ACT-R tutorial models set :rt -2, :ans 0.4, and :lf 0.63, while the architecture defaults are 0.0, nil, and 1.0.
- Design docs, result tables, and journal entries about a harness score as gold when that harness searches them, making the inflation invisible.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **FAIL** In Continuum Engine, Directory.Build.props centralizes TFM, nullable, implicit usings, and version, and should not be duplicated in csproj files. — not atomic, wrong kind (should be Rule)
  - The evidence states that Directory.Build.props centralizes those settings and prohibits duplication, while the claim combines a purpose statement with a rule.
- **FAIL** In Continuum Engine, analyzers are treated as errors: AnalysisLevel is latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors are enabled, and any flagged issue must be fixed or suppressed at the site of occurrence with justification, while repo-wide suppressions belong in .editorconfig. — unfaithful, not atomic
  - The evidence gives the analyzer settings and conditional suppression, but the claim broadens suppression to any flagged issue without the one-site condition.
- **PASS** In Continuum Engine, a rule wrong for one site should be suppressed at that site with a justification via [SuppressMessage(...)] or a scoped #pragma, and only a rule wrong for the whole repo belongs in .editorconfig with a comment.
  - The evidence directly states the local suppression requirement and the repo-wide .editorconfig restriction.
- **PASS** In Continuum Engine, xUnit tests must pass TestContext.Current.CancellationToken (xUnit1051).
  - The evidence in the rules section requires tests to pass TestContext.Current.CancellationToken.
- **PASS** In Continuum Engine, Directory.Packages.props centralizes all NuGet package version management.
  - The evidence says Directory.Packages.props is central package management and all NuGet versions live there.
- **FAIL** In Continuum Engine, Test.Build.props auto-imports for test projects and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe, and global using Xunit. — wrong kind (should be Behaviour)
  - The evidence says Test.Build.props auto-imports and provides the listed items, and the claim paraphrases the target as test projects.
- **PASS** In Continuum Engine, developers should not add xunit.v3, NSubstitute, coverlet, OutputType=Exe, or global using Xunit to a test csproj manually.
  - The evidence tells developers not to manually add those items to a test csproj.
- **PASS** In Continuum Engine, xUnit v3 test projects are self-executing and require no Microsoft.NET.Test.Sdk or VS runner.
  - The evidence states xunit.v3 test projects are self-executing with no Microsoft.NET.Test.Sdk or VS runner.
- **FAIL** In Continuum Engine, global.json pins the .NET SDK band and documentation should read it for live SDK values rather than quoting specific versions. — not atomic, wrong kind (should be Rule)
  - The evidence says global.json pins the SDK band and documentation should read live values, but the claim also mixes this rule with the pinning behavior.
- **PASS** In Continuum Engine, the project prefers the latest stable release of every package and tracks cutting edge deliberately, with bumps only in Directory.Packages.props.
  - The evidence states the project prefers latest stable packages and bumps only in Directory.Packages.props.
- **FAIL** In Continuum Engine, .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference, and using placement. — wrong kind (should be Behaviour)
  - The evidence lists what .editorconfig enforces, including braces as errors.
- **PASS** In Continuum Engine, nuget.config configures the NuGet feed.
  - The evidence describes nuget.config as NuGet feed configuration.
- **PASS** In Continuum Engine, versioning uses pure semver only (`0.1.0`) with no `-dev`, `-rc`, or `-beta` suffixes.
  - The evidence states pure semver with no dev, rc, or beta suffixes.
- **PASS** In Continuum Engine, the scripts directory contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/.
  - The evidence identifies scripts/sync-refs.ps1 and sync-refs.sh as synchronizing upstream reference repos into _ref/.

**Missed**
- The analyzer configuration is intended to make the build have zero warnings.
- Test.Build.props is auto-imported specifically for projects named *.Test, *.Tests, or *.Testing.
- Documentation must not quote specific SDK or package versions and should read global.json and Directory.Packages.props for live values.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In Continuum Engine, the .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names, so `SendPromptAsync` registers as `SendPrompt`, and calling `handle.SignalAsync("SendPromptAsync", ...)` silently drops the signal because no handler matches. — unsupported, unfaithful
  - The quoted evidence states the suffix stripping and registration but does not state that the call is silently dropped, so the claim adds an unsupported outcome.
- **FAIL** In Continuum Engine, the Same convention applies to queries, and Method GetStateAsync registers as GetState. — unsupported, unfaithful, not standalone, wrong kind (should be Behaviour)
  - The quoted evidence is incomplete for the registered query name and the claim describes a naming behavior rather than a prescriptive rule.
- **PASS** In Continuum Engine, signal or query name strings should not be hardcoded at the call site; they must be defined once in a constants class and referenced everywhere.
  - The quoted evidence explicitly forbids hardcoding signal/query name strings and requires defining them once in a constants class for use everywhere.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The quoted evidence states that AddTemporalClient must use the two-argument connectionString/namespace overload rather than the options-callback overload.
- **FAIL** In Continuum Engine, `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, will not crash the host on failure; errors are only visible in logs. — wrong kind (should be Definition)
  - The quoted evidence defines BackgroundServiceExceptionBehavior.Ignore as preventing hosted services from crashing the host and limiting error visibility to logs.
- **PASS** In Continuum Engine, if the Temporal worker starts but never processes workflows, silent connection errors should be checked.
  - The quoted evidence instructs checking for silent connection errors when the Worker starts but never processes workflows.

**Missed**
- In the signal-name mismatch case, the signal is delivered, accepted by the server, and visible in the event history with no error or log.
- In the signal-name mismatch case, the workflow remains stuck on WaitConditionAsync forever.
- The hosted Temporal worker expects AddTemporalClient to fully configure the client through the two-argument connection string and namespace overload.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, code never swallows exceptions.
  - The evidence states the rule “Never swallow exceptions,” and the claim asserts exactly that prohibition for Continuum Engine code.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence says API errors return RFC 9457 Problem Details, and the claim asserts that same required error format.
- **FAIL** In Continuum Engine, when a worker fails, the step is marked FAILED in Postgres and an error category is emitted, not a stack trace. — wrong kind (should be Rule)
  - The evidence prescribes marking the step FAILED in Postgres and emitting an error category rather than a stack trace on worker failure, which is what the claim states.
- **PASS** In Continuum Engine, sensitive data must never appear in logs or event payloads.
  - The evidence prohibits sensitive data in logs or event payloads, and the claim asserts that same prohibition.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires all HttpClient calls to use EnsureSuccessStatusCode() or check IsSuccessStatusCode, which the claim faithfully restates.
- **FAIL** In Continuum Engine, inside Temporal activities, silent success on HTTP 500 is a correctness bug. — wrong kind (should be Status)
  - The evidence states that inside Temporal activities, silent success on 500 is a correctness bug, and the claim asserts that same characterization.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **FAIL** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) and collection-scoped fixtures via ICollectionFixture<T>, and does not use t.Run() compound tests. — not atomic
  - The evidence gives the xUnit v3 setup, the ValueTask-based IAsyncLifetime requirement, the collection fixture mechanism, and the ban on t.Run compound tests, but these are several separate constraints.
- **FAIL** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder, and the test assembly's reference graph must stay as narrow as the project it covers. — not atomic
  - The evidence states both where the test project lives and that its reference graph must stay narrow, so the claim is supported but combines two separate requirements.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - The evidence explicitly says a unit test project that pulls in half the solution has stopped being a unit test, which defines the boundary for a unit test project.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests (src/Aspire/), which has one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly.
  - The evidence places integration tests in Continuum.Integration.Tests and describes its single fixture/boot organization with the reason for it, forming one coherent rule.
- **FAIL** In Continuum Engine, integration tests are shared via [Collection("Platform")]. — unfaithful
  - The evidence says the shared platform fixture is shared via [Collection("Platform")], not that the integration tests themselves are shared, so the claim imprecisely changes the subject.
- **PASS** In Continuum Engine, integration tests require Docker.
  - The evidence explicitly says the integration tests require Docker.
- **PASS** In Continuum Engine, the dividing line is Docker: if a test needs a live container it is an integration test and belongs in the consolidated project; if it runs on NSubstitute mocks alone it belongs next to its project.
  - The evidence gives the Docker-based division with both the live-container branch and the NSubstitute-only branch, and the claim faithfully omits only the phrase 'not layer'.
- **FAIL** In Continuum Engine, Continuum.Models.Tests holds every model test, unit and integration, because all model code is one project, and its store tests run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection. — not atomic
  - The evidence states both the exception for all model tests and the separate arrangement for model store tests, so the claim bundles two placement facts.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence explicitly assigns tests that drive hosts or Temporal, such as extraction or agent end-to-end tests, to Continuum.Integration.Tests.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded, and calls Assert.Skip naming the profile to load when it isn't.
  - The evidence states the required model check and Assert.Skip behaviour, and the claim says less by omitting the 'loads nothing itself' rule and the LM Studio reason.
- **FAIL** In Continuum Engine, LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Behaviour)
  - The evidence describes LM Studio's behaviour for an unloaded model and the resulting silent pass, which is a behavioural fact rather than a rule.

**Missed**
- Consolidating unit tests caused assembly overreach, where one test project transitively referenced everything and a change anywhere rebuilt and re-ran the lot.
- The integration test folder structure is Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/, and Services/.
- Model store tests need only Postgres.
- A test that needs a model loads nothing itself.

