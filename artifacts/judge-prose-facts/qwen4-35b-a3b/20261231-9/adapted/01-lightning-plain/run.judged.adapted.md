# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `qwen4-35b-a3b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **FAIL** A ranking system that weights by authority can be captured, and the party most able to capture it is whoever operates it. — wrong kind (should be Behaviour)
  - The evidence states verbatim that an authority-weighted ranking system can be captured and that its operator is the party best able to capture it, which is exactly what the claim asserts.
- **FAIL** Guidance does not survive the authority-based ranking system; invariants enforced in code might. — not atomic, wrong kind (should be Behaviour)
  - The evidence says guidance does not survive 'that' and code-enforced invariants might; the claim resolves the pronoun to the authority-weighted ranking system, which is a fair reading, but it bundles two contrasting assertions about two different subjects (guidance and code-enforced invariants).
- **PASS** The critical constraint on drafting laws is that a law must be mechanically checkable.
  - The evidence names the critical drafting constraint — a law must be mechanically checkable — and the claim restates it without adding or weakening anything.
- **PASS** "Do not allow false claims to dominate" is unenforceable because nothing here can adjudicate truth.
  - The evidence gives the unenforceable example together with its stated reason (nothing here can adjudicate truth), and the claim reproduces both, so rule-plus-reason stays one answer.
- **PASS** "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence classifies the quoted law as a predicate over a query plan, which is what the claim says, though it drops the surrounding contrast that this example is offered as a mechanically checkable formulation.
- **PASS** The laws protect the process by which a store can be corrected, not truth.
  - The evidence states the laws do not protect truth and protect the correction process instead, and the claim carries both halves with the negation intact.
- **FAIL** Nothing below asserts that anything is true. — not standalone, wrong kind (should be Behaviour)
  - The evidence states that nothing below asserts truth, but the claim's subject is the deictic 'nothing below', which cannot be identified without the document, and it is a descriptive scope statement about the laws rather than an obligation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit

- **FAIL** The first mechanical prohibition of Law Zero is to not misrepresent what you hold. — unsupported, unfaithful
  - The quote gives Law Zero's text ('do not misrepresent what you hold'), but the claim turns it into 'the first mechanical prohibition of Law Zero', whereas the section treats Law Zero as the spirit clause that stands apart from the four mechanical prohibitions.
- **FAIL** Law Zero was previously stated as 'be truthful', but that version was unusable. — wrong kind (should be Decision)
  - The evidence does say an earlier draft stated Law Zero as 'be truthful' and that this version was unusable, which is what the claim asserts, but this is a record of a wording choice rather than how Law Zero is built.
- **PASS** Four mechanical prohibitions are insufficient because rules govern only the cases they reach, and everything else is discretion where a system is actually shaped.
  - The quote gives both the insufficiency of the four prohibitions and its stated reason, and the claim reproduces both without adding to them.
- **PASS** A system can satisfy all four laws and still be dishonest.
  - The evidence states that a store can satisfy all four laws and still be dishonest, and the claim says the same, substituting 'system' for 'store' (a word the section itself uses).
- **FAIL** A system can satisfy the 'nothing deleted' law while ordering the inconvenient thing so it is never seen. — wrong kind (should be Rule)
  - The quoted table row pairs 'Nothing deleted' with 'ordered so the inconvenient thing is never seen', which is what the claim reports as a possible evasion.
- **FAIL** A system can satisfy the 'everything reachable' law while providing a path so obscure that nobody walks it. — wrong kind (should be Rule)
  - The quoted row pairs 'Everything reachable' with 'a path so obscure nobody walks it', matching the claim's restatement.
- **FAIL** A system can satisfy the 'contradiction surfaced' law while framing one side of the contradiction as fringe. — wrong kind (should be Rule)
  - The quoted row pairs 'Contradiction surfaced' with 'one side framed as fringe', which the claim restates accurately.
- **FAIL** A system can satisfy the 'full provenance provided' law while providing provenance in a form nobody can read. — wrong kind (should be Rule)
  - The quoted row pairs 'Full provenance provided' with 'in a form nobody can read', which the claim restates accurately.
- **FAIL** Law Zero forbids malicious compliance, which a rules-only system invites. — not atomic
  - The evidence says malicious compliance is what this is and that Law Zero forbids it, and that a rules-only system invites it, but the claim merges the prohibition with a separate assertion about rules-only systems.
- **FAIL** Law Zero was stated as "be truthful" in an earlier draft. — wrong kind (should be Decision)
  - The evidence supports the bare historical statement, but it is a duplicate of claim 1 and it defines no term, so 'Definition' is the wrong kind.
- **FAIL** The "be truthful" draft of Law Zero was unusable because of the whole difficulty with spirit clauses. — wrong kind (should be Decision)
  - The evidence says the earlier version was unusable and that the reason is 'the whole difficulty with spirit clauses', which the claim reports, but this overlaps claim 1 and is an explanation of a wording choice, not a rule.
- **PASS** In Law Zero, when the letter is satisfied by "Nothing deleted", the spirit is violated because the inconvenient thing is ordered so it is never seen.
  - The quoted row says the letter 'Nothing deleted' is satisfied while the spirit is violated by ordering things so the inconvenient thing is never seen, and the claim restates that (adding a causal 'because' the table does not spell out), though it duplicates claim 4.
- **PASS** In Law Zero, when the letter is satisfied by "Everything reachable", the spirit is violated because everything is reachable by a path so obscure nobody walks it.
  - The quoted row pairs 'Everything reachable' with an obscure path nobody walks, and the claim restates that pairing, though it duplicates claim 5.
- **PASS** In Law Zero, when the letter is satisfied by "Contradiction surfaced", the spirit is violated because one side is framed as fringe.
  - The quoted row pairs 'Contradiction surfaced' with one side framed as fringe, and the claim restates that pairing, though it duplicates claim 6.

**Missed**
- Law Zero is a spirit clause rather than one of the mechanical rules: the section frames it as 'Law Zero — The Spirit' and contrasts it with the four mechanical prohibitions, distinguishing satisfying the 'letter' from violating the 'spirit'.
- The text explicitly rules out incompleteness as the explanation for why the four mechanical prohibitions are insufficient ('the reason is not that they are incomplete').

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **FAIL** This text explains why Asimov's Zeroth Law is problematic and emphasizes the need for precision regarding the Spirit's precedence over the four laws. — unsupported, unfaithful, not atomic, not standalone
  - The evidence only says this is the part Asimov got wrong and worth being precise about; the claim additionally asserts the text explains *why* the Zeroth Law is problematic and characterises the topic as the Spirit's 'precedence over' the four laws, which is the opposite of the section's thesis that Law Zero does not override, and 'This text' does not name anything.
- **PASS** Asimov's Zeroth Law was to protect humanity above protecting any individual.
  - The evidence states verbatim that Asimov's Zeroth Law was to protect humanity above protecting any individual, which is exactly what the claim asserts.
- **FAIL** The author views a spirit that can override rules not as a spirit, but as a rule with unbounded scope that will be used to justify anything. — wrong kind (should be Definition)
  - The evidence says a spirit that can override rules is not a spirit but a rule with unbounded scope that will be used to justify anything, and the claim repeats this while only adding a hedge ('the author views'), though it states what such a thing amounts to rather than what must or may happen.
- **PASS** The four laws are binding, and Law Zero never authorises breaking one.
  - The evidence states 'The four laws are binding. Law Zero never authorises breaking one.', which is precisely the claim, stated with the same strength.
- **PASS** Law Zero governs the space that the four laws do not reach.
  - The evidence says Law Zero governs the space the laws do not reach, and the claim adds only the numeral 'four', which the section elsewhere establishes and which does not strengthen the statement.
- **PASS** If the spirit seems to require violating a law, that is a signal the law is wrong and should be amended deliberately and in the open, and should never be circumvented in the name of a higher good.
  - The evidence gives the conditional rule that an apparent spirit-requirement to violate a law signals the law is wrong and must be amended deliberately and in the open, never circumvented for a higher good, and the claim reproduces it, dropping only the emphasiser 'ever'.

**Missed**
- Asimov's Zeroth Law was added as an upgrade (and thereby marked him as having got precedence wrong).
- The upgrade promptly licensed robots to harm people for the greater good — the concrete consequence that motivates the 'rule with unbounded scope' argument.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** In the Context Store, no claim may be destroyed or altered, and a claim may only be superseded by another claim while remaining queryable forever.
  - The evidence is the two sentences of the First Law and the claim restates both the prohibition on destroying or altering a claim and the supersede-and-stay-queryable-forever guarantee, adding nothing beyond the section's framing of it as a Context Store law.
- **PASS** In the Context Store, when a claim is superseded, the superseded claim remains queryable forever.
  - The evidence states the superseded claim remains queryable forever and the claim asserts exactly that, though it merely restates the second half of what claim 0 already captured.
- **FAIL** In the Context Store, everything else depends on the record existing. — not standalone
  - The evidence is the sentence verbatim and the claim reproduces it as a rationale for the law, but 'everything else' is left unnamed so the sentence cannot be read alone.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced by `012_create-context-lineage.sql`. — unsupported
  - The quoted evidence is only the table header ('Enforced by | Where'), which does not contain either the append-only `context_lineage` row or the `012_create-context-lineage.sql` file it is being paired with.
- **FAIL** In the Context Store, the append-only `context_lineage` is enforced in `012_create-context-lineage.sql`. — unsupported
  - Same problem as claim 3 and the same fact as claim 3 with 'by' swapped for 'in': the quoted header row does not establish that append-only `context_lineage` is enforced by `012_create-context-lineage.sql`.
- **PASS** In the Context Store, re-ingestion is handled by supersede-and-insert, never by update-in-place.
  - The evidence row states supersede-and-insert on re-ingest and never update-in-place, and the claim asserts precisely that (it simply omits the `ContextRepo.ReplaceSourceAsync` location).
- **PASS** In the Context Store, decay is computed at query time and never written back.
  - The evidence row states decay is computed at query time and never written back, and the claim asserts exactly that without adding the 04_ACTIVATION `B_i` location.
- **FAIL** In the Context Store, the only `DELETE` path is outside GDPR user cascade. — unsupported, unfaithful
  - The evidence says there is no DELETE path outside the GDPR user cascade — i.e. the GDPR cascade is the sole exception — whereas the claim asserts the only DELETE path lies outside the cascade, inverting the exception.

**Missed**
- Supersede-and-insert on re-ingest is enforced in `ContextRepo.ReplaceSourceAsync`.
- The 'decay is computed at query time, never written back' rule is enforced via 04_ACTIVATION's `B_i`.
- The no-DELETE-outside-GDPR-cascade rule is enforced at `IContextRepo`.
- This preservation rule is the First Law of the Context Store and is named 'Preservation'.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** In the Context Store, no claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence is the law's text verbatim and the claim restates it, adding only the document's own scope ('In the Context Store'), including the First-Law cascade exception and keeping the rule's force ('may not').
- **PASS** In the Context Store, preservation without reachability is a sealed vault, meaning a claim that cannot be retrieved has been deleted in every sense that matters.
  - The evidence gives the sealed-vault image and the sentence glossing it as effective deletion, and the claim joins them with 'meaning', which is a fair reading; it is the justification for the Second Law rather than a rule of its own, so it would more naturally sit inside claim 0.
- **PASS** In the Context Store's base-level log, the β floor prevents activation from asymptoting to −∞.
  - The row lists the β floor as the enforcer in the base-level log with the property 'activation asymptotes, never runs to −∞'; the claim asserts only that the floor keeps activation from diverging to −∞, which is what the row says, though it drops the separate point that activation asymptotes (converges) at the floor.
- **PASS** In the Context Store, the ceiling is min(raw, ceiling), which caps how high a claim goes and never pushes it below τ.
  - The evidence states the ceiling formula and both consequences (caps how high a claim goes, never pushes it below τ), and the claim asserts exactly those, adding only the generic 'In the Context Store' where the table names `ceiling(i)`.
- **PASS** In the Context Store, candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The evidence states candidate generation is unthresholded and union-based with the stated consequence that a dormant claim still reaches scoring, and the claim reproduces both the property and its reason without strengthening them.
- **PASS** In the Context Store, an unthresholded deliberate-search path exists alongside gated recall.
  - The evidence states an unthresholded deliberate-search path exists alongside gated recall, and the claim says exactly that, adding only the document-level scope rather than the table's location `SearchCorpusAsync`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first

- **PASS** In the context store, a law nobody can violate beats a law everybody is told not to violate.
  - The evidence states verbatim that a law nobody can violate beats a law everybody is told not to violate, and the claim restates that ranking without adding anything, in the context-store section the document is about.
- **PASS** In the context store, laws should be pushed as far up the hierarchy as each one will go.
  - The evidence says the laws should be pushed as far up 'this list' as each one will go, and the claim keeps the 'should' plus the 'as each one will go' qualifier, reading 'list' as the tier list.
- **FAIL** In the context store, the four enforcement tiers from strongest to weakest are: Tier 1 Impossible (types and absent API surface covering most of the First and Fourth Laws), Tier 2 Detected (Roslyn analyzers covering what the type system cannot express), Tier 3 Reviewed (Law Zero test answered in writing covering judgement calls in the gaps), and Tier 4 Visible (the record itself covering everything after the fact). — not atomic, wrong kind (should be Design)
  - The table plus heading do support each tier's name, mechanism and coverage and the 'strongest first' ordering, but the claim bundles four separate tier facts (already stated individually as claims 3–6) into one item, and the content is a description of how enforcement is structured rather than the meaning of a term.
- **PASS** In the context store, Tier 1 Impossible enforcement covers most of the First and Fourth Laws through types and absent API surface.
  - The Tier 1 row gives the mechanism 'types and absent API surface' and coverage 'most of the First and Fourth Laws', exactly what the claim asserts, with the qualifier 'most' preserved.
- **PASS** In the context store, Tier 2 Detected enforcement covers what the type system cannot express through Roslyn analyzers.
  - The Tier 2 row gives the mechanism 'Roslyn analyzers' and coverage 'what the type system cannot express', which is precisely the claim's assertion.
- **PASS** In the context store, Tier 3 Reviewed enforcement covers judgement calls in the gaps through the Law Zero test answered in writing.
  - The Tier 3 row gives the mechanism 'the Law Zero test, answered in writing' and coverage 'judgement calls in the gaps', matching the claim including the 'in writing' detail.
- **PASS** In the context store, Tier 4 Visible enforcement covers everything through the record itself after the fact.
  - The Tier 4 row gives the mechanism 'the record itself' and coverage 'everything, after the fact', and the claim keeps the 'after the fact' qualifier rather than overstating coverage as unconditional.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** A tool that claims to encode morality gives whoever controls that encoding authority to redefine what counts as moral, which is a redefinition attack. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted line only rejects the label 'ethics linter'; the mechanism the claim asserts (whoever controls the encoding controls what counts as moral, and that this is a redefinition attack) sits in the following, unquoted sentence, so the quote does not carry the claim.
- **FAIL** A linter does not determine correctness, it detects patterns known to precede defects. — wrong kind (should be Behaviour)
  - The quote states verbatim that a linter does not determine correctness and detects patterns known to precede defects, which is exactly what the claim says; it is a description of what a linter does, not an obligation.
- **FAIL** A linter is heuristic, false-positive-prone, and suppressible; it never says the code is good, only that something smells. — wrong kind (should be Behaviour)
  - The quote gives the three adjectives and the 'never says the code is good' statement that the claim restates unchanged, though as descriptive characterisation rather than a rule.
- **PASS** `Continuum.Analyzers` checks Law violations rather than virtue.
  - The quote is the section's own formulation of what `Continuum.Analyzers` is for, and the claim reproduces it, including the 'rather than virtue' contrast.
- **PASS** Diagnostic `CTX0001` detects a `DELETE` against a `continuum.context_*` table outside the cascade.
  - The table row matches the claim's detection description exactly, with the 'First' Law column simply left out (which says less, not more).
- **PASS** Diagnostic `CTX0002` detects an `UPDATE` against `context_lineage`, which is an append-only table.
  - The row states the UPDATE-against-`context_lineage` detection and the append-only gloss the claim reproduces.
- **PASS** Diagnostic `CTX0003` detects a decayed or computed activation value written to a column.
  - The row and the claim state the same detection, a decayed or computed activation value written to a column.
- **PASS** Diagnostic `CTX0004` detects activation computed without a floor term.
  - The row and the claim state the same detection, activation computed without a floor term.
- **PASS** Diagnostic `CTX0005` detects candidate filtering before scoring, which is the cascade anti-pattern.
  - The row states the candidate-filtering-before-scoring detection and its 'cascade anti-pattern' gloss, both of which the claim keeps.
- **PASS** Diagnostic `CTX0006` detects a `RecallResult` consumed for `.Included` alone, with disclosure fields discarded.
  - The row and the claim state the same detection, a `RecallResult` read for `.Included` alone with disclosure fields discarded.
- **PASS** Diagnostic `CTX0007` detects rendering an entry without its `ConcretenessDeficit` flags.
  - The row and the claim state the same detection, rendering an entry without its `ConcretenessDeficit` flags.
- **PASS** Diagnostic `CTX0008` detects a write path producing no lineage row.
  - The row and the claim state the same detection, a write path producing no lineage row.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making `CTX0006` the diagnostic closest to catching a Law Zero violation mechanically. — not standalone, wrong kind (should be Behaviour)
  - The sentence supports both halves — `CTX0006` being closest to catching a Law Zero violation mechanically, and the reason that a disclosure does nothing if callers drop it — but the claim's opening 'the disclosure' does not name which disclosure, so it cannot be read alone.

**Missed**
- The table's third column maps each candidate diagnostic to the Law it enforces: CTX0001–CTX0003 to Law First, CTX0004–CTX0005 to Law Second, CTX0006 to Law Third/Zero, CTX0007 to Law Third, CTX0008 to Law Fourth.
- The diagnostics are explicitly 'candidate' diagnostics — proposed checks, not necessarily implemented ones — a status qualifier absent from every claim.
- The redefinition attack becomes materially worse when such an encoding is shipped as a NuGet package and given the authority of a build error.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, a Definition of Done requires that a change works end to end, and if it does not work end to end, it is not finished.
  - The quoted headline states that anything not working end to end is not finished, which is exactly what the claim asserts and nothing is added.
- **PASS** In Continuum Engine, every Definition of Done ends with the end-to-end working item, and no other item substitutes for it.
  - The evidence says every Definition of Done ends with this item and no other item substitutes for it, and the claim repeats both halves without extra conditions.
- **PASS** In Continuum Engine, built, compiles and tests passing do not count as done.
  - The three short sentences deny that built, compiling and passing tests count as done, and the claim states the same three negatives and no more.
- **PASS** In Continuum Engine, done means a change was exercised through a real user or workflow path against real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done as being exercised through the path a real user or workflow takes against real services, stores and models with the result inspected and correct, which the claim restates verbatim in substance.
- **PASS** In Continuum Engine, every plan's last step is the proof: launch it as the AppHost or Console command a user would run, or run integration tests driving the real path, then show the result.
  - The evidence states that the plan's last step is the proof, names launching as the AppHost or Console command or running the integration tests that drive the real path, then showing the result, all of which the claim reproduces.
- **FAIL** In Continuum Engine, after a plan's proof, the documentation it affects must be updated, including each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry (one per feature per day). — not atomic
  - The evidence gives three separate close-out updates (affected documentation including each touched project's README.md, docs/arch/FINDINGS.md, and the journal entry), and the claim fuses all three into one bundled rule instead of one fact each.
- **FAIL** In Continuum Engine, measured not assumed: a core critical feature has a BenchmarkDotNet benchmark of its functions; a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console; all benchmark code lives in src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints; results are checked in with docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and raw data moves to ../thread-unsafe — not atomic
  - The evidence is the whole seven-bullet "Measured, not assumed" block, and the claim reproduces six of those bullets as a single rule covering benchmark obligations, code location, Console role, result filing and data movement.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence names the four LOCAL_LLM.md conditions (preflight and warmup, real model, request verified on the wire, output read) and the claim lists the same four with no additions.
- **FAIL** In Continuum Engine, if a change could not be run end to end, it must be reported as unfinished: what was not run, why, and what it would take, never rounding 'most of it' up to 'done', and a component with no callers is not a working system. — not atomic
  - The evidence contains both the report-as-unfinished procedure and the separate assertion that a component with no callers is not a working system, and the claim merges the two into one rule.
- **FAIL** To close out a feature, update the documentation it affects, each touched project's README.md, docs/arch/FINDINGS.md with what is complete, and the feature's journal entry. — unsupported, unfaithful
  - The quoted evidence is only the "Then close it out:" heading and contains none of README.md, docs/arch/FINDINGS.md or the journal entry that the claim asserts.
- **PASS** When closing a feature, update the documentation it affects and each touched project's README.md.
  - The evidence states the update of affected documentation including each touched project's README.md, and the claim asserts exactly that.
- **PASS** When closing a feature, update docs/arch/FINDINGS.md with what is complete.
  - The evidence states that docs/arch/FINDINGS.md is updated with what is complete, which is all the claim says.
- **PASS** When closing a feature, update the feature's journal entry; there is one entry per feature per day.
  - The evidence states that the feature's journal entry is updated and that there is one entry per feature per day, both of which the claim keeps and nothing more.
- **PASS** A core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence requires a BenchmarkDotNet benchmark of a core critical feature's functions inside the Definition of Done list, and the claim's "must" matches that standing.
- **PASS** A whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark, run from the Console.
  - The evidence requires an end-to-end benchmark run from the Console for a whole flow too complex for BenchmarkDotNet, and the claim states only that.
- **FAIL** All benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks; the Console only parses, composes and prints. — not atomic, wrong kind (should be Rule)
  - The evidence supports both sentences, but they are two constraints answering different questions (where benchmark code lives, and what the Console may do), and as restrictions in a rules list they are Rules rather than a description of construction.
- **FAIL** Benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark; a run's files go to docs/benchmarks/<benchmark>/<runtime>/ and the raw data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the checked-in location. — wrong kind (should be Rule)
  - The evidence gives the checked-in results files, the per-run folder layout and the move of raw data to ../thread-unsafe, and the claim restates them all, though they are required filing actions (a Rule) rather than a description of how something is built.
- **PASS** A benchmark may be deferred when the user asks; a missing one goes into docs/arch/FINDINGS.md so it is never silently skipped.
  - The evidence permits deferral only when the user asks and requires a missing benchmark to be recorded in docs/arch/FINDINGS.md so it is never silently skipped, exactly as the claim states.
- **PASS** A benchmark study follows docs/benchmarks/BRIEF.md: settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The evidence states that a benchmark study follows docs/benchmarks/BRIEF.md and lists the same conditions the claim lists, without added certainty.

**Missed**
- The section heading places Definition of Done "above every other rule", i.e. the end-to-end requirement outranks any competing coding rule.
- The "Measured, not assumed" requirement was added on 2026-09-25.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Layer Isolation

- **PASS** In Continuum Engine, the layer dependency direction is Hosts → Services → Repos/Clients → external libs, and no layer skipping is allowed.
  - The quote states the chain `Hosts → Services → Repos/Clients → external libs` plus "No layer skipping", which is exactly what the claim asserts.
- **PASS** In Continuum Engine, repo types never leak past the service layer.
  - The evidence opens with "Repo types ... never leak past the service layer", the prohibition the claim restates.
- **FAIL** In Continuum Engine, services return their own DTOs when the shape diverges from repo types. — wrong kind (should be Rule)
  - The evidence says services "return their own DTOs when the shape diverges", which the claim restates accurately, but this is a conditional obligation rather than a description of how something is built.
- **FAIL** In Continuum Engine, services may return repo types to the host temporarily when shapes are identical early on. — wrong kind (should be Rule)
  - The evidence permits returning repo types temporarily when shapes are identical early on, and "to the host" is entailed by the following clause about the host exposing them; the claim drops the host prohibition, which is permitted, but a permission is a rule, not a design fact.
- **PASS** In Continuum Engine, the host must never expose repo types.
  - The clause "but the host must never expose them" states precisely the prohibition the claim asserts.
- **PASS** In Continuum Engine, service types (records from Core/Services/) are the domain model.
  - The evidence defines service types as records from `Core/Services/` that are the domain model, matching the claim.
- **FAIL** In Continuum Engine, hosts consume service types. — wrong kind (should be Design)
  - The evidence states "Hosts consume these", a declarative statement of which layer hosts depend on rather than an obligation, so the Rule kind overstates its modal force.
- **PASS** In Continuum Engine, client types (DTOs from Core/Clients/) are the API contract.
  - The evidence defines client types as DTOs from `Core/Clients/` that are the API contract, which the claim reproduces.
- **PASS** In Continuum Engine, the host is the mapping layer from service types to client DTOs.
  - The evidence says "The host is the mapping layer: service types → client DTOs", which is the structural role the claim describes.
- **PASS** In Continuum Engine, hosts return client DTOs from route handlers.
  - The evidence states hosts "return client DTOs from route handlers", which is what the claim says the host does.
- **FAIL** In Continuum Engine, hosts depend on Clients for shared request/response contracts, and the API and its typed HTTP client use the exact same types with no duplicate DTOs in the host. — not atomic
  - All three statements appear in the evidence, but they answer different questions — the host's dependency on Clients, the fact that the API and its typed HTTP client share types, and the prohibition on duplicate DTOs in the host — so they should have been separate facts.
- **FAIL** In Continuum Engine, enums live in an Enums.cs file in the project that owns the concept, typically Core/Repos/ for domain enums. — wrong kind (should be Rule)
  - The evidence says where enums live (an `Enums.cs` in the owning project, typically `Core/Repos/`), which is a placement convention rather than an explanation of what a term means.
- **PASS** In Continuum Engine, higher layers reference enums via project dependency.
  - The evidence states "Higher layers reference them via project dependency", which is how higher layers reach enums — a structural fact, as claimed.
- **PASS** In Continuum Engine, route handlers in Hosts/ are responsible for mapping between layers.
  - The evidence assigns layer mapping to route handlers in `Hosts/`, which the claim states as that responsibility in a rules document.
- **PASS** In Continuum Engine, services must never reference client DTOs.
  - The evidence states "Services never reference client DTOs", the prohibition the claim asserts.
- **PASS** In Continuum Engine, clients must never reference repo types.
  - The evidence states "Clients never reference repo types", the prohibition the claim asserts.

**Missed**
- Repo types are records defined in `Core/Repos/` (the counterpart to the service-type and client-type definitions).
- Services are permitted to consume repo types internally, even though those types must not leak outward.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, build a new feature through the Console first against real stores and models, and once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence is the bullet verbatim, giving both the 'Console first, against real stores and models' directive and the follow-up move into a Temporal workflow that starts after the source has landed in Postgres, and the claim asserts exactly those two ordered steps with no addition.
- **FAIL** In Continuum Engine, the Console only parses arguments, composes dependency injection and prints output; the feature logic lives in a Core project and the Console calls it through the service layer, never resolving a repository directly. — unfaithful
  - The evidence states the Console only parses arguments, composes DI and prints, that logic lives in a Core project called through the service layer, and that 'It never resolves a repository', but the claim adds the word 'directly', which is not in the text and implies indirect resolution would be acceptable.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls, so what the Console proved is what the workflow runs.
  - The evidence states the Temporal activity is a thin wrapper over the class the Console calls and gives the reason that what the Console proved is what the workflow runs; the claim restates both the structure and the stated rationale without strengthening them.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states that a working prototype moves out of the Console into a reusable project 'where that makes sense', and the claim keeps both the directive and that limiting condition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > The Machine

- **PASS** In Continuum Engine, Docker Desktop and LM Studio must be running and never shut down as part of a task.
  - The evidence states Continuum needs Docker Desktop and LM Studio running and says never to shut either down as part of a task, which is exactly what the claim asserts (it simply omits the exception, which claim 1 carries).
- **PASS** In Continuum Engine, LM Studio may be shut down for the VRAM-leak restart in docs/models/LOCAL_LLM.md.
  - The evidence names the VRAM-leak restart in `docs/models/LOCAL_LLM.md` as LM Studio's one exception to the never-shut-down rule, which supports saying LM Studio may be shut down for that restart.
- **PASS** In Continuum Engine, Docker is started only with `docker desktop start`, which is idempotent.
  - The evidence says to start Docker only with `docker desktop start` and that it is idempotent, matching the claim exactly.
- **FAIL** In Continuum Engine, Docker must never be force-killed, and Reset to factory defaults must never be used as it deletes persistent volumes. — not atomic
  - Both prohibitions and the reason for the reset ban are in the evidence, but they are two distinct rules (never force-kill Docker; never use Reset to factory defaults) fused into one statement.
- **PASS** In Continuum Engine, Docker must never be launched from a process that may be killed, as Docker killed along with its parent exits uncleanly and socket files it leaves crash its next start.
  - The evidence forbids launching Docker from a process that may be killed and gives the unclean-exit and stale-socket-files consequences, which is the rule-plus-reason the claim states.
- **PASS** In Continuum Engine, a destructive command's path must be asserted as absolute and non-empty, and printed first, never built from a value that could be empty.
  - The evidence forbids building a destructive command's path from a possibly empty value and requires asserting it is absolute and non-empty and printing it first, as the claim says.

**Missed**
- The AppHost's pre-launch starts Docker detached (because Docker must not be launched from a process that may be killed).
- A shell's working directory is often the repository root, which is why the destructive-path value must be asserted absolute and non-empty and printed first.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, code must not target frameworks older than .NET 10.
  - The evidence states the stack is .NET 10 / C# 14.0 and forbids older frameworks; the claim restates only the prohibition, which the sentence does support.
- **PASS** In Continuum Engine, SQL must never be concatenated.
  - The evidence explicitly says SQL is 'never concatenated', and the claim asserts exactly that prohibition.
- **PASS** In Continuum Engine, only Dapper and Npgsql are allowed.
  - 'Dapper + Npgsql only' is an exclusive restriction on the data-access libraries, which is what the claim asserts.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script, never add an update script.
  - The evidence commands editing the original init script (the CREATE in 00_init/ or the row in 01_seed/) and says 'Never add an update script', matching the claim.
- **FAIL** In Continuum Engine, DbUp journals scripts by name, so an existing database doesn't re-run an edited one; rebuild the dev database to apply it, and its data is disposable and dropped after extraction tests anyway. — not atomic
  - The evidence does say DbUp journals by name and that the dev database must be rebuilt with disposable data, but the claim bundles the mechanism, the instruction and the disposability fact into one item.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states verbatim that 'the init scripts alone must always build the current database', and the claim asserts exactly that.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states 'Temporal workflows are deterministic' as a hard constraint, and the claim restates it with no added strength.
- **PASS** In Continuum Engine, non-determinism is only allowed inside Temporal Activities.
  - The evidence says 'Non-determinism only inside Activities', an exclusivity constraint the claim reproduces, naming them as Temporal Activities.
- **PASS** In Continuum Engine, clients never see Redis keys.
  - The evidence states 'Clients never see Redis keys', which is precisely the prohibition claimed.
- **PASS** In Continuum Engine, clients see only Gateway URLs and attach tokens.
  - The evidence's 'only Gateway URLs + attach tokens' supports the claim that clients are given just those, describing what clients receive.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence states 'Gateways never call inference providers' verbatim, matching the claim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence states 'Only Workers execute inference', an exclusivity the claim reproduces without strengthening.
- **PASS** In Continuum Engine, when using CommunityToolkit, Span-based overloads are preferred.
  - The evidence says 'CommunityToolkit: prefer Span-based overloads' and the claim restates that preference, weakening nothing.
- **PASS** In Continuum Engine, when new code touches hot paths or allocation-sensitive areas, developers must write a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches.
  - The evidence conditions writing a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks on new code touching hot paths or allocation-sensitive areas, exactly as claimed.
- **PASS** In Continuum Engine, use `[MemoryDiagnoser]` and `[ShortRunJob]` to measure allocations empirically.
  - The evidence instructs 'Use [MemoryDiagnoser] + [ShortRunJob] to measure allocations empirically', which is the claim's instruction.
- **PASS** In Continuum Engine, commit the benchmark alongside the code so the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible, and the claim keeps both the rule and its stated reason.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence ends with 'Gut feel is not evidence — numbers are', a normative principle the claim quotes without change.
- **PASS** In Continuum Engine, fit on a balanced objective of recall and correct abstention, not recall alone.
  - The evidence commands fitting on a balanced objective of recall and correct abstention after warning against recall alone, which is what the claim asserts.
- **FAIL** In Continuum Engine, recall rises monotonically as a retrieval threshold falls, so fitting on recall alone will drive the threshold until the gate stops firing and the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence does state the monotonic recall/threshold relationship and its consequence, but the claim reports a causal fact rather than anything that must or must not happen.
- **PASS** In Continuum Engine, where a mechanism has an invariant, apply it as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence instructs applying a mechanism's invariant as an admissibility filter over the parameter grid rather than judging cells by eye, exactly as claimed.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records that on 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units, a dated fact of the kind Status covers.
- **PASS** In Continuum Engine, developers must read the primary source, not summarise it.
  - The evidence's heading instruction 'Read the primary source, do not summarise it' is exactly the rule claimed.
- **PASS** In Continuum Engine, use pdftotext to read papers, and curl -sk the paper if it is not already in docs/research/.
  - The evidence says pdftotext is available and to use it, plus 'curl -sk the paper if it is not already in docs/research/', which is the single obtain-and-read directive claimed.
- **PASS** In Continuum Engine, where a source genuinely cannot be read, mark the claim as secondary and say why, so the recheck list already exists when access arrives.
  - The evidence instructs marking unreadable sources' claims as secondary with a reason so the recheck list exists, and the claim reproduces rule and reason.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from a worked example.
  - The evidence states 'Defaults come from the reference manual or the source, never from a worked example', which is the claim's rule.
- **FAIL** In Continuum Engine, multiple secondary sources repeat tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — not standalone, wrong kind (should be Status)
  - The evidence does say secondary sources repeat the tutorial numbers as canonical and the error propagates into fitted constants, but this is an observation about the world rather than a constraint, and the claim drops which tutorial (ACT-R) the numbers come from.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence's opening sentence is verbatim that an evaluation corpus may not contain documents describing the evaluation.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Design)
  - The evidence does assert hand-maintained exclusion lists do not work because the contaminating document is written after the list, but that is an explanation of a failure mechanism, not a statement of what must or must not happen.
- **FAIL** In Continuum Engine, enforce it in code: fail the run if any corpus section mentions an arm or probe identifier. — not standalone
  - The evidence commands 'Enforce it in code: fail the run if any corpus section mentions an arm or probe identifier', but the claim opens with a dangling 'it' whose antecedent (the corpus rule) is never named.
- **PASS** In Continuum Engine, a results table in docs/research/memory/ overstated recall by 8 points for an entire session.
  - The evidence records that a results table in docs/research/memory/ overstated recall by 8 points for an entire session, a past fact of the kind Status covers.

**Missed**
- The stack is pinned to .NET 10 with C# 14.0; claim 0 keeps only the framework half and drops the language version.
- All SQL must be parameterized and co-located, not merely never concatenated.
- Existing update scripts must be folded into the init scripts and deleted.
- The older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed, and after installing pdftotext -layout the re-read overturned five claims, three of them about this codebase's own activation spec.
- ACT-R tutorial models set :rt −2, :ans 0.4 and :lf 0.63, whereas the architecture defaults are 0.0, nil and 1.0.
- Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the resulting inflation is invisible.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Build Infrastructure

- **FAIL** In Continuum Engine, Directory.Build.props centralizes TFM, nullable, implicit usings, and version, and should not be duplicated in csproj files. — not atomic, wrong kind (should be Behaviour)
  - The bullet says Directory.Build.props centralizes TFM, nullable, implicit usings and <Version> and that these must not be duplicated in csproj files; the claim states both accurately, but the file's contents and the prohibition answer different questions, and what a file centralizes is behaviour rather than purpose.
- **FAIL** In Continuum Engine, analyzers are treated as errors: AnalysisLevel is latest-recommended, EnforceCodeStyleInBuild and TreatWarningsAsErrors are enabled, and any flagged issue must be fixed or suppressed at the site of occurrence with justification, while repo-wide suppressions belong in .editorconfig. — unfaithful, not atomic
  - The bullet gives three build settings, the instruction to fix what a rule flags, and the site-versus-.editorconfig suppression rule; the claim merges all of these into one fact and states that any flagged issue may be fixed or suppressed with justification, dropping the text's restriction that suppression is for a rule wrong at one site.
- **PASS** In Continuum Engine, a rule wrong for one site should be suppressed at that site with a justification via [SuppressMessage(...)] or a scoped #pragma, and only a rule wrong for the whole repo belongs in .editorconfig with a comment.
  - The bullet says a rule wrong for one site is suppressed there with a justification via SuppressMessage or a scoped pragma, and only a whole-repo-wrong rule goes in .editorconfig with a comment; the claim states exactly that.
- **PASS** In Continuum Engine, xUnit tests must pass TestContext.Current.CancellationToken (xUnit1051).
  - The bullet states 'Tests pass TestContext.Current.CancellationToken (xUnit1051)' inside a list of coding rules, and the claim renders that as a requirement on xUnit tests, which the rules-list framing supports.
- **PASS** In Continuum Engine, Directory.Packages.props centralizes all NuGet package version management.
  - The bullet says Directory.Packages.props provides central package management and that all NuGet versions live there, and the claim asserts no more than that.
- **PASS** In Continuum Engine, Test.Build.props auto-imports for test projects and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe, and global using Xunit.
  - The bullet says Test.Build.props is auto-imported for *.Test / *.Tests / *.Testing and provides xunit.v3, NSubstitute, coverlet, OutputType=Exe and global using Xunit; the claim reproduces this, rendering the naming globs as 'test projects'.
- **PASS** In Continuum Engine, developers should not add xunit.v3, NSubstitute, coverlet, OutputType=Exe, or global using Xunit to a test csproj manually.
  - The bullet's 'Do not add these to a test csproj manually' refers to the packages and settings just listed, which is precisely the prohibition the claim states.
- **PASS** In Continuum Engine, xUnit v3 test projects are self-executing and require no Microsoft.NET.Test.Sdk or VS runner.
  - The bullet states there is no Microsoft.NET.Test.Sdk and no VS runner because xunit.v3 test projects are self-executing, which is the relationship the claim asserts.
- **FAIL** In Continuum Engine, global.json pins the .NET SDK band and documentation should read it for live SDK values rather than quoting specific versions. — not atomic, wrong kind (should be Design)
  - The bullet says global.json pins the SDK band and that documentation must not quote specific SDK or package versions but read global.json and Directory.Packages.props for live values; the claim restates this, but it merges the file's role with a rule about documentation.
- **FAIL** In Continuum Engine, the project prefers the latest stable release of every package and tracks cutting edge deliberately, with bumps only in Directory.Packages.props. — not atomic
  - The bullet instructs preferring the latest stable release, gives 'tracks cutting edge deliberately' as the reason, and restricts bumps to Directory.Packages.props and never per-project; the claim restates all of it, but 'what to prefer' and 'where to bump' are two different questions.
- **FAIL** In Continuum Engine, .editorconfig enforces indent style, braces as errors, file-scoped namespaces, var preference, and using placement. — wrong kind (should be Behaviour)
  - The bullet lists what .editorconfig enforces (indent style, braces as errors, file-scoped namespaces, var preference, using placement), which the claim reproduces, but it describes what the file does rather than stating what must or must not happen.
- **PASS** In Continuum Engine, nuget.config configures the NuGet feed.
  - The bullet describes nuget.config as NuGet feed configuration and the claim says only that.
- **PASS** In Continuum Engine, versioning uses pure semver only (`0.1.0`) with no `-dev`, `-rc`, or `-beta` suffixes.
  - The bullet states pure semver only (0.1.0) and no -dev, -rc or -beta suffixes, which is exactly the claim.
- **PASS** In Continuum Engine, the scripts directory contains sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/.
  - The bullet says scripts/ holds sync-refs.ps1 and sync-refs.sh for synchronizing upstream reference repos into _ref/, which is what the claim asserts.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, the .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names, so `SendPromptAsync` registers as `SendPrompt`, and calling `handle.SignalAsync("SendPromptAsync", ...)` silently drops the signal because no handler matches.
  - The bullet states that the SDK strips the `Async` suffix from `[WorkflowSignal]` method names, that `SendPromptAsync` registers as `SendPrompt`, and that a mismatched `SignalAsync` call is silently dropped with no matching handler — exactly the chain the claim asserts.
- **FAIL** In Continuum Engine, the Same convention applies to queries, and Method GetStateAsync registers as GetState. — not standalone, wrong kind (should be Behaviour)
  - The evidence does say the suffix convention applies to queries and gives `GetStateAsync` → `GetState`, which the claim restates, but it imposes no obligation and refers anaphorically to 'the Same convention', which the claim never names.
- **PASS** In Continuum Engine, signal or query name strings should not be hardcoded at the call site; they must be defined once in a constants class and referenced everywhere.
  - The bullet's 'Never hardcode signal or query name strings at the call site' and 'define them once in a constants class and reference everywhere' are restated, if slightly weakened, by the claim.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence mandates the two-arg `(connectionString, namespace)` overload over the options-callback overload, and the claim states only that, omitting the reason and the file pointer without adding anything.
- **FAIL** In Continuum Engine, `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, will not crash the host on failure; errors are only visible in logs. — wrong kind (should be Definition)
  - The evidence says `BackgroundServiceExceptionBehavior.Ignore` stops hosted services (including the Temporal worker) from crashing the host and leaves errors only in logs, which is what the claim says, but it describes what the setting means rather than imposing an obligation.
- **PASS** In Continuum Engine, if the Temporal worker starts but never processes workflows, silent connection errors should be checked.
  - The bullet's troubleshooting step 'If the Worker starts but never processes workflows, check for silent connection errors' is carried over without added conditions or certainty.

**Missed**
- A signal sent under the wrong name still gets delivered, accepted by the server and recorded in the event history, so the history does not reveal the mismatch.
- With no matching handler, the workflow blocks on `WaitConditionAsync` forever.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, code never swallows exceptions.
  - The bullet states the prohibition 'Never swallow exceptions', and the claim restates exactly that as a rule for Continuum Engine code, with no added scope or force.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The second half of the same bullet says 'API errors return RFC 9457 Problem Details', which is precisely what the claim asserts.
- **FAIL** In Continuum Engine, when a worker fails, the step is marked FAILED in Postgres and an error category is emitted, not a stack trace. — wrong kind (should be Rule)
  - The evidence is an imperative directive about what must happen on worker failure (mark FAILED in Postgres, emit error category not stack trace), so the content is right but it is a requirement rather than a description of behaviour.
- **PASS** In Continuum Engine, sensitive data must never appear in logs or event payloads.
  - 'No sensitive data in logs or event payloads' is a prohibition, and the claim restates it unchanged as a must-never rule.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The bullet requires 'EnsureSuccessStatusCode()' or a check of 'IsSuccessStatusCode' on all HttpClient calls, and the claim states exactly that requirement without adding a rationale.
- **PASS** In Continuum Engine, inside Temporal activities, silent success on HTTP 500 is a correctness bug.
  - The text says 'silent success on 500 is a correctness bug' inside Temporal activities, and the claim's only addition, 'HTTP' before 500, is forced by the surrounding HttpClient context, so nothing stronger or extra is asserted.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **FAIL** Continuum Engine uses xUnit v3 with IAsyncLifetime (ValueTask-based) and collection-scoped fixtures via ICollectionFixture<T>, and does not use t.Run() compound tests. — not atomic
  - The evidence line states the framework, async/fixture conventions and the t.Run() prohibition verbatim, and the claim repeats them without addition, but it bundles three separate conventions (xUnit v3 + IAsyncLifetime, ICollectionFixture<T> scoping, no t.Run()) that answer different questions.
- **FAIL** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder, and the test assembly's reference graph must stay as narrow as the project it covers. — not atomic
  - The evidence gives the sibling `Continuum.Foo.Tests` placement and the 'keep the reference graph as narrow as the project it covers' imperative, both of which the claim states (rendering 'Keep' as 'must' is fair), but they are two rules - where the test project lives and how wide its references may be - so they should be separate facts.
- **FAIL** In Continuum Engine, a unit test project that pulls in half the solution has stopped being a unit test. — wrong kind (should be Definition)
  - The evidence contains this exact clause as the justification for the narrow-reference rule, and the claim asserts nothing beyond it; it is however a definition of what still counts as a unit test rather than a rule about what must happen, and it stands apart from claim 1 as that rule's rationale.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests (src/Aspire/), which has one project, one PlatformFixture, and one Aspire platform boot so containers start once rather than once per assembly.
  - The evidence states the project location, the single project/PlatformFixture/Aspire boot, and the reason 'so containers start once rather than once per assembly', and the claim carries all of it with rule-plus-reason kept as one answer.
- **FAIL** In Continuum Engine, integration tests are shared via [Collection("Platform")]. — unfaithful
  - The evidence says 'Share it via [Collection("Platform")]', where 'it' is the single PlatformFixture / one Aspire platform boot, but the claim says the integration tests themselves are shared, which changes the object being shared.
- **PASS** In Continuum Engine, integration tests require Docker.
  - The evidence states 'Requires Docker.' in the integration-test paragraph and the claim asserts exactly that, with no added condition.
- **PASS** In Continuum Engine, the dividing line is Docker: if a test needs a live container it is an integration test and belongs in the consolidated project; if it runs on NSubstitute mocks alone it belongs next to its project.
  - The evidence gives both halves of the Docker dividing line (live container -> consolidated integration project; NSubstitute mocks alone -> next to its project), and the claim states them without strengthening, only dropping the 'not layer' gloss, which is permitted.
- **FAIL** In Continuum Engine, Continuum.Models.Tests holds every model test, unit and integration, because all model code is one project, and its store tests run on the shared PostgresFixture (Continuum.Aspire.Testing) in their own ModelStore collection. — not atomic
  - Every element - the exception project holding all model tests, the one-project reason, the shared `PostgresFixture` from `Continuum.Aspire.Testing` and the `ModelStore` collection - appears in the evidence, but it answers two questions (which project holds model tests and why, and what fixture/collection store tests run on) and drops the 'need only Postgres' reason.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence's final sentence assigns tests that drive hosts or Temporal (extraction, agent end-to-end) to `Continuum.Integration.Tests`, and the claim reproduces that including the 'still' qualifier.
- **PASS** In Continuum Engine, a test that needs a model checks the model is loaded, and calls Assert.Skip naming the profile to load when it isn't.
  - The evidence says a model-dependent test checks the model is loaded and calls `Assert.Skip` naming the profile to load, which the claim states, but it omits the headline rule that such a test loads nothing itself and the LM Studio reason attached to it.
- **FAIL** In Continuum Engine, LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently. — wrong kind (should be Behaviour)
  - The evidence states the LM Studio behaviour and the silent-pass consequence verbatim and the claim adds nothing, but it describes what a tool does rather than what the codebase must do, so it is behaviour serving as the rule's rationale, not a rule itself.

**Missed**
- The narrow-reference rule is deliberate because consolidating unit tests caused assembly overreach: one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot.
- Continuum.Integration.Tests has a defined folder structure: `Infrastructure/` (fixtures, credentials, null doubles), `Repos/`, `Clients/`, `Services/`.
- A test that needs a model loads nothing itself, marked as LOCAL_LLM U13 (claim 9 states only the check-and-skip mechanism).
- Model store tests need only Postgres, which is why they run on the PostgresFixture rather than the full platform.

