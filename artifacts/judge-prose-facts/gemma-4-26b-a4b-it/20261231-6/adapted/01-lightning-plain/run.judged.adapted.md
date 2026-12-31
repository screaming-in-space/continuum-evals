# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **PASS** A ranking system that weights by authority can be captured, and the party most able to capture it is whoever operates it.
  - The evidence is a verbatim quote of the first sentence, which describes a property of ranking systems, so the claim is sound.
- **FAIL** Guidance does not survive the authority-based ranking system; invariants enforced in code might. — wrong kind (should be Behaviour)
  - The claim resolves the pronoun in the evidence to clearly describe how guidance and invariants behave, so it is sound.
- **PASS** The critical constraint on drafting laws is that a law must be mechanically checkable.
  - The claim is a direct restatement of the constraint on drafting laws, so it is sound.
- **FAIL** "Do not allow false claims to dominate" is unenforceable because nothing here can adjudicate truth. — wrong kind (should be Status)
  - The claim is a direct transcription of the explanation for why a specific phrase is unenforceable, so it is sound.
- **PASS** "No claim may be removed from candidacy" is a predicate over a query plan.
  - The claim is a direct transcription characterizing a specific phrase, so it is sound.
- **PASS** The laws protect the process by which a store can be corrected, not truth.
  - The claim is a faithful summary of the purpose of the laws, so it is sound.
- **FAIL** Nothing below asserts that anything is true. — wrong kind (should be Status)
  - The claim is a direct transcription regarding the truth status of subsequent text, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **FAIL** The first mechanical prohibition of Law Zero is to not misrepresent what you hold. — unsupported, unfaithful
  - The evidence presents Law Zero as 'Do not misrepresent what you hold' but does not identify it as the first mechanical prohibition, making the claim unsupported and unfaithful.
- **FAIL** Law Zero was previously stated as 'be truthful', but that version was unusable. — wrong kind (should be Status)
  - The evidence supports that Law Zero was previously stated as 'be truthful' and that version was unusable.
- **FAIL** Four mechanical prohibitions are insufficient because rules govern only the cases they reach, and everything else is discretion where a system is actually shaped. — wrong kind (should be Status)
  - The evidence supports the claim that mechanical prohibitions are insufficient due to the limited scope of rules and the importance of discretion.
- **FAIL** A system can satisfy all four laws and still be dishonest. — wrong kind (should be Status)
  - The evidence supports the claim that a system can be dishonest even while satisfying all four laws.
- **PASS** A system can satisfy the 'nothing deleted' law while ordering the inconvenient thing so it is never seen.
  - The evidence supports the specific example of satisfying 'nothing deleted' while violating the spirit by ordering the inconvenient thing to be unseen.
- **PASS** A system can satisfy the 'everything reachable' law while providing a path so obscure that nobody walks it.
  - The evidence supports the specific example of satisfying 'everything reachable' while violating the spirit via an obscure path.
- **PASS** A system can satisfy the 'contradiction surfaced' law while framing one side of the contradiction as fringe.
  - The evidence supports the specific example of satisfying 'contradiction surfaced' while violating the spirit by framing one side as fringe.
- **PASS** A system can satisfy the 'full provenance provided' law while providing provenance in a form nobody can read.
  - The evidence supports the specific example of satisfying 'full provenance provided' while violating the spirit by providing unreadable provenance.
- **PASS** Law Zero forbids malicious compliance, which a rules-only system invites.
  - The evidence supports that Law Zero forbids malicious compliance and that rules-only systems invite it.
- **FAIL** Law Zero was stated as "be truthful" in an earlier draft. — wrong kind (should be Status)
  - The evidence supports that Law Zero was previously stated as 'be truthful'.
- **FAIL** The "be truthful" draft of Law Zero was unusable because of the whole difficulty with spirit clauses. — wrong kind (should be Status)
  - The evidence supports the claim that the 'be truthful' draft was unusable because of the difficulty with spirit clauses.
- **PASS** In Law Zero, when the letter is satisfied by "Nothing deleted", the spirit is violated because the inconvenient thing is ordered so it is never seen.
  - The evidence supports the claim that the 'nothing deleted' letter can be satisfied while violating the spirit via specific ordering.
- **PASS** In Law Zero, when the letter is satisfied by "Everything reachable", the spirit is violated because everything is reachable by a path so obscure nobody walks it.
  - The evidence supports the claim that the 'everything reachable' letter can be satisfied while violating the spirit via obscure paths.
- **PASS** In Law Zero, when the letter is satisfied by "Contradiction surfaced", the spirit is violated because one side is framed as fringe.
  - The evidence supports the claim that the 'contradiction surfaced' letter can be satisfied while violating the spirit via framing.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **PASS** This text explains why Asimov's Zeroth Law is problematic and emphasizes the need for precision regarding the Spirit's precedence over the four laws.
  - The evidence states that Asimov got the part wrong and precision is required, which supports the claim that the text's purpose is to explain the problem and emphasize precision.
- **FAIL** Asimov's Zeroth Law was to protect humanity above protecting any individual. — wrong kind (should be Purpose)
  - The evidence explicitly defines the content of Asimov's Zeroth Law.
- **PASS** The author views a spirit that can override rules not as a spirit, but as a rule with unbounded scope that will be used to justify anything.
  - The evidence directly states the author's view on what a spirit that overrides rules actually is.
- **PASS** The four laws are binding, and Law Zero never authorises breaking one.
  - The evidence explicitly states both that the four laws are binding and that Law Zero does not authorize their violation.
- **PASS** Law Zero governs the space that the four laws do not reach.
  - The evidence explicitly defines the scope of Law Zero.
- **PASS** If the spirit seems to require violating a law, that is a signal the law is wrong and should be amended deliberately and in the open, and should never be circumvented in the name of a higher good.
  - The evidence provides the specific conditional instruction to be followed if the spirit appears to require a law violation.

**Missed**
- Asimov's Zeroth Law was added as an upgrade and licensed robots to harm people for the greater good.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **FAIL** In the Context Store, no claim may be destroyed or altered, and a claim may only be superseded by another claim while remaining queryable forever. — not atomic
  - The evidence supports both parts of the rule, but the claim combines two distinct assertions into one.
- **PASS** In the Context Store, when a claim is superseded, the superseded claim remains queryable forever.
  - The evidence explicitly supports the rule that superseded claims remain queryable forever.
- **FAIL** In the Context Store, everything else depends on the record existing. — wrong kind (should be Rule)
  - The evidence is a direct quote of the dependency mentioned in the text.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced by `012_create-context-lineage.sql`. — unsupported
  - The provided evidence is only the table header and does not contain the information required to support the claim.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced in `012_create-context-lineage.sql`. — unsupported
  - The provided evidence is only the table header and does not contain the information required to support the claim.
- **PASS** In the Context Store, re-ingestion is handled by supersede-and-insert, never by update-in-place.
  - The evidence directly supports the rule regarding re-ingestion.
- **PASS** In the Context Store, decay is computed at query time and never written back.
  - The evidence directly supports the rule regarding decay computation.
- **FAIL** In the Context Store, the only `DELETE` path is outside GDPR user cascade. — unsupported, unfaithful
  - The claim logically inverts the meaning of the evidence, stating the only path is outside the cascade rather than no path being outside it.

**Missed**
- Supersede-and-insert on re-ingest is enforced by `ContextRepo.ReplaceSourceAsync`.
- Decay being computed at query time is enforced by `[04_ACTIVATION](milestone_02/04_ACTIVATION_00.md) B_i`.
- The lack of a `DELETE` path outside GDPR user cascade is enforced by `IContextRepo`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** In the Context Store, no claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence is a direct quote of the rule stated in the text.
- **FAIL** In the Context Store, preservation without reachability is a sealed vault, meaning a claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The claim correctly interprets the relationship between the two provided sentences as a definition.
- **FAIL** In the Context Store's base-level log, the β floor prevents activation from asymptoting to −∞. — unfaithful
  - The claim incorrectly asserts that the floor prevents 'asymptoting to -infinity', whereas the text says it asymptotes (to a finite value) and thus never runs to -infinity.
- **PASS** In the Context Store, the ceiling is min(raw, ceiling), which caps how high a claim goes and never pushes it below τ.
  - The claim accurately captures the definition and the effect of the ceiling mechanism.
- **PASS** In the Context Store, candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The claim accurately captures the mechanism and the result of candidate generation.
- **PASS** In the Context Store, an unthresholded deliberate-search path exists alongside gated recall.
  - The claim accurately states the existence of the deliberate-search path as described in the text.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the context store, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence directly states the principle of law precedence described in the claim.
- **PASS** In the context store, laws should be pushed as far up the hierarchy as each one will go.
  - The evidence provides the instruction to push laws as high as possible in the list.
- **FAIL** In the context store, the four enforcement tiers from strongest to weakest are: Tier 1 Impossible (types and absent API surface covering most of the First and Fourth Laws), Tier 2 Detected (Roslyn analyzers covering what the type system cannot express), Tier 3 Reviewed (Law Zero test answered in writing covering judgement calls in the gaps), and Tier 4 Visible (the record itself covering everything after the fact). — unsupported, unfaithful, not atomic
  - The evidence (the table) does not contain the 'strongest to weakest' qualifier, and the claim aggregates four separate definitions into one.
- **PASS** In the context store, Tier 1 Impossible enforcement covers most of the First and Fourth Laws through types and absent API surface.
  - The evidence confirms the mechanism and coverage for Tier 1.
- **PASS** In the context store, Tier 2 Detected enforcement covers what the type system cannot express through Roslyn analyzers.
  - The evidence confirms the mechanism and coverage for Tier 2.
- **PASS** In the context store, Tier 3 Reviewed enforcement covers judgement calls in the gaps through the Law Zero test answered in writing.
  - The evidence confirms the mechanism and coverage for Tier 3.
- **PASS** In the context store, Tier 4 Visible enforcement covers everything through the record itself after the fact.
  - The evidence confirms the mechanism and coverage for Tier 4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** A tool that claims to encode morality gives whoever controls that encoding authority to redefine what counts as moral, which is a redefinition attack. — unsupported
  - The provided evidence only states that the name matters and 'ethics linter' is wrong, whereas the claim asserts the specific mechanism of the redefinition attack described in the subsequent sentence.
- **FAIL** A linter does not determine correctness, it detects patterns known to precede defects. — wrong kind (should be Behaviour)
  - The evidence directly states that a linter detects patterns preceding defects rather than determining correctness.
- **FAIL** A linter is heuristic, false-positive-prone, and suppressible; it never says the code is good, only that something smells. — wrong kind (should be Behaviour)
  - The evidence explicitly lists these properties and the epistemic posture of a linter.
- **PASS** `Continuum.Analyzers` checks Law violations rather than virtue.
  - The evidence defines the purpose of Continuum.Analyzers as checking Law violations.
- **FAIL** Diagnostic `CTX0001` detects a `DELETE` against a `continuum.context_*` table outside the cascade. — wrong kind (should be Behaviour)
  - The evidence identifies the specific detection behavior of diagnostic CTX0001.
- **FAIL** Diagnostic `CTX0002` detects an `UPDATE` against `context_lineage`, which is an append-only table. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0002 and the nature of the table.
- **FAIL** Diagnostic `CTX0003` detects a decayed or computed activation value written to a column. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0003.
- **FAIL** Diagnostic `CTX0004` detects activation computed without a floor term. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0004.
- **FAIL** Diagnostic `CTX0005` detects candidate filtering before scoring, which is the cascade anti-pattern. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0005 and labels it as an anti-pattern.
- **FAIL** Diagnostic `CTX0006` detects a `RecallResult` consumed for `.Included` alone, with disclosure fields discarded. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0006.
- **FAIL** Diagnostic `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0007.
- **FAIL** Diagnostic `CTX0008` detects a write path producing no lineage row. — wrong kind (should be Behaviour)
  - The evidence identifies the detection behavior of CTX0008.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making `CTX0006` the diagnostic closest to catching a Law Zero violation mechanically. — wrong kind (should be Behaviour)
  - The evidence explains the reason why CTX0006 is closest to catching a Law Zero violation.

**Missed**
- The redefinition attack is shipped as a NuGet package and given the authority of a build error.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, a Definition of Done requires that a change works end to end, and if it does not work end to end, it is not finished.
  - The claim correctly interprets the headline as a requirement for end-to-end functionality.
- **PASS** In Continuum Engine, every Definition of Done ends with the end-to-end working item, and no other item substitutes for it.
  - The claim accurately describes the requirement that the end-to-end item is the final and non-substitutable part of the Definition of Done.
- **PASS** In Continuum Engine, built, compiles and tests passing do not count as done.
  - The claim is a direct restatement of the provided evidence.
- **PASS** In Continuum Engine, done means a change was exercised through a real user or workflow path against real services, stores and models, and the result was inspected and is correct.
  - The claim is a direct restatement of the provided evidence.
- **PASS** In Continuum Engine, every plan's last step is the proof: launch it as the AppHost or Console command a user would run, or run integration tests driving the real path, then show the result.
  - The claim is a direct restatement of the provided evidence.
- **PASS** In Continuum Engine, after a plan's proof, the documentation it affects must be updated, including each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry (one per feature per day).
  - The claim accurately synthesizes the list of closing tasks provided in the evidence.
- **FAIL** In Continuum Engine, measured not assumed: a core critical feature has a BenchmarkDotNet benchmark of its functions; a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console; all benchmark code lives in src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints; results are checked in with docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and raw data moves to ../thread-unsafe — not atomic
  - The claim combines several distinct requirements regarding benchmarks and result storage into a single assertion.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The claim is a direct restatement of the provided evidence.
- **FAIL** In Continuum Engine, if a change could not be run end to end, it must be reported as unfinished: what was not run, why, and what it would take, never rounding 'most of it' up to 'done', and a component with no callers is not a working system. — not atomic
  - The claim combines three distinct rules regarding unfinished tasks, rounding, and working systems.
- **FAIL** To close out a feature, update the documentation it affects, each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry. — unsupported
  - The evidence provided is only the header 'Then close it out:', which does not support the specific list of tasks mentioned in the claim.
- **PASS** When closing a feature, update the documentation it affects and each touched project's README.md.
  - The claim is a direct restatement of a subset of the evidence.
- **PASS** When closing a feature, update docs/arch/FINDINGS.md with what is complete.
  - The claim is a direct restatement of the evidence.
- **PASS** When closing a feature, update the feature's journal entry; there is one entry per feature per day.
  - The claim is a direct restatement of the evidence.
- **PASS** A core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The claim is a direct restatement of the evidence.
- **PASS** A whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark, run from the Console.
  - The claim is a direct restatement of the evidence.
- **FAIL** All benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints. — not atomic
  - The claim combines two separate facts about benchmark code location and Console behavior.
- **FAIL** Benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and the raw data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the checked-in location. — not atomic
  - The claim combines multiple distinct assertions regarding result storage, file paths, and data movement.
- **FAIL** A benchmark may be deferred when the user asks; a missing one goes into docs/arch/FINDINGS.md so it is never silently skipped. — not atomic
  - The claim combines two separate rules: one regarding benchmark deferral and one regarding logging missing benchmarks.
- **PASS** A benchmark study follows docs/benchmarks/BRIEF.md: settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The claim accurately states the rule for following a benchmark study, where the list items define the rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** In Continuum Engine, the layer dependency direction is Hosts → Services → Repos/Clients → external libs, and no layer skipping is allowed.
  - The claim correctly identifies the layer dependency direction and the prohibition of layer skipping as stated in the evidence.
- **PASS** In Continuum Engine, repo types never leak past the service layer.
  - The claim accurately reflects the restriction that repo types cannot pass the service layer.
- **FAIL** In Continuum Engine, services return their own DTOs when the shape diverges from repo types. — wrong kind (should be Behaviour)
  - The claim correctly states the behavior of services returning DTOs when shapes diverge.
- **FAIL** In Continuum Engine, services may return repo types to the host temporarily when shapes are identical early on. — wrong kind (should be Behaviour)
  - The claim accurately describes the exception where services may temporarily return repo types.
- **PASS** In Continuum Engine, the host must never expose repo types.
  - The claim accurately identifies the prohibition of the host exposing repo types.
- **PASS** In Continuum Engine, service types (records from Core/Services/) are the domain model.
  - The claim accurately defines service types as the domain model.
- **FAIL** In Continuum Engine, hosts consume service types. — wrong kind (should be Behaviour)
  - The claim correctly identifies that hosts consume service types.
- **PASS** In Continuum Engine, client types (DTOs from Core/Clients/) are the API contract.
  - The claim correctly defines client types as the API contract.
- **PASS** In Continuum Engine, the host is the mapping layer from service types to client DTOs.
  - The claim correctly describes the host's role in mapping between service types and client DTOs.
- **PASS** In Continuum Engine, hosts return client DTOs from route handlers.
  - The claim accurately states that hosts return client DTOs from route handlers.
- **FAIL** In Continuum Engine, hosts depend on Clients for shared request/response contracts, and the API and its typed HTTP client use the exact same types with no duplicate DTOs in the host. — not atomic
  - The claim is not atomic because it combines three distinct facts regarding host dependencies, type parity, and DTO duplication.
- **FAIL** In Continuum Engine, enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums. — wrong kind (should be Design)
  - The claim correctly states the location and typical usage of enums.
- **PASS** In Continuum Engine, higher layers reference enums via project dependency.
  - The claim correctly identifies how higher layers reference enums.
- **PASS** In Continuum Engine, route handlers in Hosts/ are responsible for mapping between layers.
  - The claim correctly identifies the mapping responsibility of route handlers in Hosts/.
- **PASS** In Continuum Engine, services must never reference client DTOs.
  - The claim correctly states the prohibition against services referencing client DTOs.
- **PASS** In Continuum Engine, clients must never reference repo types.
  - The claim correctly states the prohibition against clients referencing repo types.

**Missed**
- In Continuum Engine, the API and its typed HTTP client use the exact same types.
- In Continuum Engine, there are no duplicate DTOs in the host.
- In Continuum Engine, hosts reference client projects.
- In Continuum Engine, services consume repo types internally.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, build a new feature through the Console first against real stores and models, and once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence explicitly instructs to build through the Console first and then migrate to a Temporal workflow once proven, which the claim captures accurately.
- **PASS** In Continuum Engine, the Console only parses arguments, composes dependency injection and prints output; the feature logic lives in a Core project and the Console calls it through the service layer, never resolving a repository directly.
  - The evidence describes the functional responsibilities and architectural constraints of the Console, which the claim summarizes.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls, so what the Console proved is what the workflow runs.
  - The evidence describes the relationship between Temporal activities and the classes called by the Console, which the claim reflects.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence provides a rule for moving working prototypes out of the Console, which the claim states.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **PASS** In Continuum Engine, Docker Desktop and LM Studio must be running and never shut down as part of a task.
  - The evidence provides a general rule for Docker and LM Studio but the claim omits the specific exception mentioned in the text.
- **PASS** In Continuum Engine, LM Studio may be shut down for the VRAM-leak restart in docs/models/LOCAL_LLM.md.
  - The evidence explicitly identifies an exception to the rule regarding shutting down LM Studio.
- **PASS** In Continuum Engine, Docker is started only with `docker desktop start`, which is idempotent.
  - The evidence specifies the required start command and its idempotent property.
- **PASS** In Continuum Engine, Docker must never be force-killed, and Reset to factory defaults must never be used as it deletes persistent volumes.
  - The evidence prohibits force-killing Docker and using factory resets, including the reason for the latter.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, as Docker killed along with its parent exits uncleanly and socket files it leaves crash its next start.
  - The evidence instructs against launching Docker from killable processes and provides the technical reason.
- **PASS** In Continuum Engine, a destructive command's path must be asserted as absolute and non-empty, and printed first, never built from a value that could be empty.
  - The evidence outlines how to handle destructive command paths to prevent issues related to working directories.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, code must not target frameworks older than .NET 10.
  - The evidence explicitly prohibits targeting frameworks older than .NET 10.
- **PASS** In Continuum Engine, SQL must never be concatenated.
  - The evidence states that SQL must never be concatenated.
- **PASS** In Continuum Engine, only Dapper and Npgsql are allowed.
  - The evidence specifies that only Dapper and Npgsql are to be used.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script, never add an update script.
  - The evidence requires editing original init scripts for schema/seed changes and forbids adding update scripts.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database doesn't re-run an edited one; rebuild the dev database to apply it, and its data is disposable and dropped after extraction tests anyway.
  - The evidence describes the DbUp journaling behavior, the requirement to rebuild the database, and the disposable nature of the data.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states that init scripts alone must build the current database.
- **FAIL** In Continuum Engine, Temporal workflows are deterministic. — wrong kind (should be Behaviour)
  - The evidence states that Temporal workflows are deterministic.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Temporal Activities.
  - The evidence states that non-determinism is restricted to Activities.
- **PASS** In Continuum Engine, clients never see Redis keys.
  - The evidence states that clients never see Redis keys.
- **PASS** In Continuum Engine, clients see only Gateway URLs and attach tokens.
  - The evidence states that clients only see Gateway URLs and attach tokens.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence states that Gateways never call inference providers.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence states that only Workers execute inference.
- **PASS** In Continuum Engine, when using CommunityToolkit, Span-based overloads are preferred.
  - The evidence states a preference for Span-based overloads when using CommunityToolkit.
- **PASS** In Continuum Engine, when new code touches hot paths or allocation-sensitive areas, developers must write a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches.
  - The evidence requires writing BenchmarkDotNet benchmarks in a specific directory when touching hot paths or allocation-sensitive areas.
- **PASS** In Continuum Engine, use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - The evidence instructs using specific attributes to measure allocations empirically.
- **PASS** In Continuum Engine, commit the benchmark alongside the code so the decision is reproducible.
  - The evidence requires committing benchmarks alongside code for reproducibility.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence explicitly states that gut feel is not evidence and numbers are.
- **PASS** In Continuum Engine, fit on a balanced objective of recall and correct abstention, not recall alone.
  - The evidence instructs fitting on a balanced objective of recall and correct abstention.
- **FAIL** In Continuum Engine, recall rises monotonically as a retrieval threshold falls, so fitting on recall alone will drive the threshold until the gate stops firing and the mechanism beneath it dies. — wrong kind (should be Design)
  - The evidence explains the relationship between recall, thresholds, and the mechanism's survival.
- **PASS** In Continuum Engine, where a mechanism has an invariant, apply it as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence instructs applying invariants as admissibility filters over parameter grids.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence provides a specific historical status regarding a configuration rejection on 2026-09-21.
- **PASS** In Continuum Engine, developers must read the primary source, not summarise it.
  - The evidence instructs developers to read primary sources rather than summaries.
- **PASS** In Continuum Engine, use pdftotext to read papers, and curl -sk the paper if it is not already in docs/research/.
  - The evidence suggests using pdftotext and curl -sk to access papers.
- **PASS** In Continuum Engine, where a source genuinely cannot be read, mark the claim as secondary and say why, so the recheck list already exists when access arrives.
  - The evidence provides instructions for marking unreadable sources as secondary.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from a worked example.
  - The evidence specifies that architecture defaults must come from reference manuals or sources.
- **FAIL** In Continuum Engine, multiple secondary sources repeat tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Design)
  - The evidence describes how errors from secondary sources propagate into constants.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence states that evaluation corpora must not include documents describing the evaluation.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work, because the contaminating document is always written after the list.
  - The evidence states that hand-maintained exclusion lists do not work due to timing of document creation.
- **PASS** In Continuum Engine, enforce it in code: fail the run if any corpus section mentions an arm or probe identifier.
  - The evidence instructs enforcing corpus exclusion in code by checking for arm or probe identifiers.
- **PASS** In Continuum Engine, a results table in docs/research/memory/ overstated recall by 8 points for an entire session.
  - The evidence notes a specific historical instance where a results table overstated recall.

**Missed**
- Span-based overloads provide zero-copy and no intermediate byte arrays.
- A re-read using pdftotext overturned five claims, three of which were about the codebase's activation spec.
- ACT-R tutorial model settings (:rt −2, :ans 0.4, :lf 0.63) differ from the architecture defaults (0.0, nil and 1.0).
- Evaluation corpus contamination can occur via design docs, result tables, or journal entries about a harness score.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **PASS** In Continuum Engine, Directory.Build.props centralizes TFM, nullable, implicit usings, and version, and should not be duplicated in csproj files.
  - The evidence states what Directory.Build.props centralizes and provides a prohibition against duplicating it in csproj files, which the claim matches.
- **PASS** In Continuum Engine, analyzers are treated as errors: AnalysisLevel is latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors are enabled, and any flagged issue must be fixed or suppressed at the site of occurrence with justification, while repo-wide suppressions belong in .editorconfig.
  - The claim accurately summarizes the analyzer policy, including the settings and the remediation/suppression rules mentioned in the evidence.
- **PASS** In Continuum Engine, a rule wrong for one site should be suppressed at that site with a justification via [SuppressMessage(...)] or a scoped #pragma, and only a rule wrong for the whole repo belongs in .editorconfig with a comment.
  - The claim is a faithful subset of the analyzer rule, specifically focusing on the suppression instructions.
- **PASS** In Continuum Engine, xUnit tests must pass TestContext.Current.CancellationToken (xUnit1051).
  - The claim correctly identifies the requirement for xUnit tests to pass a cancellation token as described in the evidence.
- **PASS** In Continuum Engine, Directory.Packages.props centralizes all NuGet package version management.
  - The claim matches the evidence stating that Directory.Packages.props handles central package management and NuGet versions.
- **PASS** In Continuum Engine, Test.Build.props auto-imports for test projects and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe, and global using Xunit.
  - The claim accurately describes the auto-importing behavior and the specific components provided by Test.Build.props.
- **PASS** In Continuum Engine, developers should not add xunit.v3, NSubstitute, coverlet, OutputType=Exe, or global using Xunit to a test csproj manually.
  - The claim correctly identifies the rule against manually adding the components provided by Test.Build.props.
- **PASS** In Continuum Engine, xUnit v3 test projects are self-executing and require no Microsoft.NET.Test.Sdk or VS runner.
  - The claim correctly describes the self-executing nature of xUnit v3 projects and their lack of dependency on the SDK/VS runner based on the evidence.
- **PASS** In Continuum Engine, global.json pins the .NET SDK band and documentation should read it for live SDK values rather than quoting specific versions.
  - The claim summarizes the purpose of global.json and the instruction for documentation, although it simplifies the documentation rule.
- **PASS** In Continuum Engine, the project prefers the latest stable release of every package and tracks cutting edge deliberately, with bumps only in Directory.Packages.props.
  - The claim accurately reflects the preference for latest stable releases and the restriction on where package bumps should occur.
- **PASS** In Continuum Engine, .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference, and using placement.
  - The claim correctly lists the styles and preferences enforced by .editorconfig according to the evidence.
- **PASS** In Continuum Engine, nuget.config configures the NuGet feed.
  - The claim matches the evidence regarding nuget.config's role in configuring the NuGet feed.
- **PASS** In Continuum Engine, versioning uses pure semver only (`0.1.0`) with no `-dev`, `-rc`, or `-beta` suffixes.
  - The claim accurately describes the versioning rule using semver and the prohibited suffixes.
- **PASS** In Continuum Engine, the scripts directory contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/.
  - The claim correctly identifies the contents and purpose of the scripts directory as stated in the evidence.

**Missed**
- Documentation should not quote specific SDK or package versions; instead, it should refer to `global.json` and `Directory.Packages.props` for live values.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, the .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names, so `SendPromptAsync` registers as `SendPrompt`, and calling `handle.SignalAsync("SendPromptAsync", ...)` silently drops the signal because no handler matches.
  - The evidence describes the mechanism of suffix stripping and the consequence of a name mismatch, which the claim summarizes as a single causal chain.
- **FAIL** In Continuum Engine, the Same convention applies to queries, and Method GetStateAsync registers as GetState. — wrong kind (should be Behaviour)
  - The evidence describes how the SDK handles query names, but the claim labels this as a rule when it is a statement of behaviour.
- **PASS** In Continuum Engine, signal or query name strings should not be hardcoded at the call site; they must be defined once in a constants class and referenced everywhere.
  - The evidence explicitly instructs developers to use constants and avoid hardcoding, which the claim accurately reflects.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence specifies the required overload for `AddTemporalClient`, which the claim accurately captures.
- **FAIL** In Continuum Engine, `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, will not crash the host on failure; errors are only visible in logs. — wrong kind (should be Behaviour)
  - The evidence explains the effect of a specific setting, but the claim labels this as a rule when it is a description of behaviour.
- **PASS** In Continuum Engine, if the Temporal worker starts but never processes workflows, silent connection errors should be checked.
  - The evidence provides a troubleshooting instruction for a specific symptom, which the claim correctly identifies as a rule.

**Missed**
- A signal name mismatch causes the workflow to sit on `WaitConditionAsync` indefinitely.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, code never swallows exceptions.
  - The evidence explicitly forbids swallowing exceptions, which supports the claim.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence specifies the return format for API errors.
- **FAIL** In Continuum Engine, when a worker fails, the step is marked FAILED in Postgres and an error category is emitted, not a stack trace. — wrong kind (should be Rule)
  - The evidence describes the procedure to follow upon a worker failure.
- **PASS** In Continuum Engine, sensitive data must never appear in logs or event payloads.
  - The evidence directly supports the prohibition of sensitive data in logs and payloads.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence dictates the requirement for handling HttpClient calls.
- **PASS** In Continuum Engine, inside Temporal activities, silent success on HTTP 500 is a correctness bug.
  - The evidence explicitly identifies silent success on 500 in Temporal activities as a bug.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) and collection-scoped fixtures via ICollectionFixture<T>, and does not use t.Run() compound tests.
  - The claim accurately summarizes the testing framework requirements stated in the first line of the text.
- **FAIL** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder, and the test assembly's reference graph must stay as narrow as the project it covers. — not atomic
  - The claim combines two distinct rules: the file structure requirement and the reference graph constraint.
- **PASS** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test.
  - The claim correctly identifies the definition of a unit test provided in the text.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests (src/Aspire/), which has one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly.
  - The claim summarizes the location and single-boot design of the integration test project.
- **PASS** In Continuum Engine, integration tests are shared via [Collection("Platform")].
  - The claim correctly states the mechanism for sharing the platform fixture.
- **PASS** In Continuum Engine, integration tests require Docker.
  - The claim correctly states the requirement for Docker in integration tests.
- **PASS** In Continuum Engine, the dividing line is Docker: if a test needs a live container it is an integration test and belongs in the consolidated project; if it runs on NSubstitute mocks alone it belongs next to its project.
  - The claim correctly describes the rule for distinguishing between unit and integration tests.
- **FAIL** In Continuum Engine, Continuum.Models.Tests holds every model test, unit and integration, because all model code is one project, and its store tests run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection. — not atomic
  - The claim combines the rule regarding the Models.Tests exception with the specific setup for its store tests.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The claim correctly identifies which tests must belong in the consolidated integration project.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded, and calls Assert.Skip naming the profile to load when it isn't.
  - The claim correctly states the rule for handling tests that require a model to be loaded.
- **FAIL** In Continuum Engine, LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Behaviour)
  - The claim correctly identifies the external behavior of LM Studio that necessitates the model-loading rule.

**Missed**
- The integration test project uses a specific folder structure: Infrastructure/, Repos/, Clients/, and Services/.
- A test that needs a model must load nothing itself (LOCAL_LLM U13).

