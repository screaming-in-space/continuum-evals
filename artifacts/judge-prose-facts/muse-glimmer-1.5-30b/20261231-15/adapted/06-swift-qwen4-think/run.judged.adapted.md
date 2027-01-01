# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **PASS** The laws of the Context Store consist of one governing spirit and four mechanical invariants.
  - The evidence states the laws comprise one governing spirit and four mechanical invariants, and the claim asserts exactly that composition.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence states the laws are ordered by precedence, and the claim asserts only that ordering.
- **PASS** Each law of the Context Store is subordinate to the law above it and is meaningless without that law above it.
  - The evidence states each law is subordinate to the one above and meaningless without it, and the claim asserts exactly that dependency.
- **PASS** Law Zero is not one of the four mechanical invariants of the laws of the Context Store.
  - The evidence states Law Zero is not one of them in the context of the four mechanical invariants, and the claim asserts that exclusion.
- **FAIL** Law Zero governs where the other laws of the Context Store are silent. — wrong kind (should be Behaviour)
  - The evidence states Law Zero governs where they are silent, and the claim asserts that governing role for the other laws.
- **PASS** The status of the laws of the Context Store is Proposed.
  - The evidence gives the status as Proposed, and the claim asserts exactly that status.
- **FAIL** The laws of the Context Store constrain schema, repository, service, retrieval and agent tooling. — wrong kind (should be Behaviour)
  - The evidence lists the laws as constraining schema, repository, service, retrieval and agent tooling, and the claim asserts exactly that scope.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **PASS** A ranking system that weights by authority can be captured.
  - The evidence states that a ranking system that weights by authority can be captured, and the claim asserts exactly that without addition.
- **PASS** The party most able to capture a ranking system that weights by authority is whoever operates it.
  - The evidence identifies whoever operates the system as the party most able to capture it, and the claim restates that identification with the system named in full.
- **PASS** Laws are used rather than principles for the Context Store because guidance does not survive capture, while invariants enforced in code might.
  - The section heading presents laws rather than principles as the choice and the evidence gives the guidance-versus-invariants reason, and the claim states that choice and reason while preserving the qualification that invariants might survive.
- **PASS** Guidance does not survive capture, but invariants enforced in code might.
  - The evidence contrasts guidance not surviving capture with invariants enforced in code possibly surviving, and the claim preserves that contrast and modal qualification.
- **PASS** The critical constraint on drafting the Context Store's laws is that a law must be mechanically checkable.
  - The evidence calls mechanical checkability the critical constraint on drafting the laws, and the claim restates it with the subject named in full.
- **PASS** In the Context Store, "Do not allow false claims to dominate" is unenforceable because nothing there can adjudicate truth.
  - The evidence says the quoted phrasing is unenforceable because nothing there can adjudicate truth, and the claim preserves the example and its reason.
- **PASS** In the Context Store, "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence characterizes the quoted phrasing as a predicate over a query plan, and the claim restates that characterization without addition.
- **PASS** The Context Store's laws do not protect truth.
  - The evidence says the laws do not protect truth, and the claim asserts only that negative scope for the Context Store's laws.
- **PASS** The Context Store's laws protect the process by which a store can be corrected.
  - The evidence says the laws protect the process by which a store can be corrected, and the claim restates that purpose with the subject named in full.
- **PASS** Nothing below the "Why laws rather than principles" heading in CONTEXT_LAWS.md asserts that anything is true.
  - The evidence says nothing below asserts that anything is true, and the claim restates that statement with the heading and file identified from the section context.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The clauses "Be truthful." and "Do no evil." are unusable as written not because they are vague but because they are levers. — wrong kind (should be Definition)
  - The evidence states the two clauses are unusable as written, not because they are vague but because they are levers, exactly as the claim asserts.
- **PASS** The force of lever clauses like "Be truthful." and "Do no evil." depends entirely on who defines the words.
  - The evidence states their force depends entirely on who defines the words, exactly as the claim asserts.
- **PASS** Redefining a word is far cheaper than changing code, so a lever clause's force can be shifted by redefining its words.
  - The evidence states force depends on who defines the words and redefining a word is far cheaper than changing code, supporting the claim that redefinition can shift that force.
- **PASS** A spirit clause launders whatever the current definition happens to be.
  - The evidence explicitly states a spirit clause launders whatever the current definition happens to be, exactly as the claim asserts.
- **FAIL** "We comply with Law Zero" becomes unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence explicitly states the compliance claim becomes unfalsifiable when the definition is controlled by the audited party, exactly as the claim asserts.
- **PASS** "Don't be evil" failed for years before it was removed, while it meant whatever its author said it meant.
  - The evidence states "Don't be evil" failed for years before removal while meaning whatever its author said it meant, exactly as the claim asserts.
- **PASS** When a definition is made to close on itself, such as "good is what we do, and we do good", the principle is not merely weak but actively providing cover.
  - The evidence gives the self-closing example and states the principle is not merely weak but actively provides cover, exactly as the claim asserts.
- **PASS** Law Zero is deliberately not a claim about truth or goodness.
  - The evidence explicitly states Law Zero is deliberately not a claim about truth or goodness, exactly as the claim asserts.
- **PASS** Law Zero is a correspondence property: does what the system shows match what the system holds?
  - The evidence explicitly defines Law Zero as a correspondence property asking whether what the system shows matches what it holds, exactly as the claim asserts.
- **PASS** Law Zero's correspondence property checks whether what the system shows matches what the system holds.
  - The evidence defines the correspondence property by the shows-versus-holds match, which the claim faithfully restates as checking that match.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides, what the system shows and what the system holds, are inspectable.
  - The evidence states the property is much harder to redefine because both sides are inspectable, and the shows/holds identification comes from the preceding definition.
- **FAIL** The Context Store misrepresents a claim when it holds a claim with one corroborating author and thin activation and the interface presents it as settled, whether or not the claim is true and whether or not anyone agrees about what "truth" means. — wrong kind (should be Definition)
  - The evidence gives the one-author, thin-activation, presented-as-settled example as a misrepresentation regardless of truth or agreement on truth, exactly as the claim asserts.
- **PASS** Nobody has to adjudicate the world in order to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence states nobody has to adjudicate the world to adjudicate the mismatch, and the claim faithfully identifies that mismatch as shows versus holds.
- **PASS** The narrowing of Law Zero costs reach and buys teeth.
  - The evidence explicitly states the narrowing costs reach and buys teeth, exactly as the claim asserts.
- **FAIL** Law Zero says nothing about whether the Context Store's contents are good. — wrong kind (should be Definition)
  - The evidence explicitly states Law Zero says nothing about whether the store's contents are good, exactly as the claim asserts.
- **PASS** Law Zero says only that the Context Store may not lie about itself.
  - The evidence explicitly states Law Zero says only that the store may not lie about itself, exactly as the claim asserts.
- **PASS** In the Context Store's Law Zero, the interface must not present a thin retrieval as a confident one.
  - The evidence bullet prohibits presenting a thin retrieval as a confident one, which the claim faithfully restates as a Law Zero rule for the interface.
- **PASS** In the Context Store's Law Zero, the interface must not smooth away uncertainty because the interface looks better without it.
  - The evidence bullet prohibits smoothing away uncertainty because the interface looks better without it, which the claim faithfully restates with that reason.
- **PASS** In the Context Store's Law Zero, the system says "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence bullet requires saying "I do not recall anything relevant" rather than filling with the least-irrelevant thing, exactly as the claim asserts.
- **PASS** A system that cannot express ignorance will confabulate.
  - The evidence explicitly states a system that cannot express ignorance will confabulate, exactly as the claim asserts.
- **PASS** In the Context Store's Law Zero, the system shows the reasoning when asked, including when the reasoning is unflattering.
  - The evidence bullet requires showing the reasoning when asked, including when unflattering, exactly as the claim asserts.
- **PASS** In the Context Store's Law Zero, the interface must not imply more corroboration, more authority, or more currency than the record supports.
  - The evidence bullet prohibits implying more corroboration, authority, or currency than the record supports, exactly as the claim asserts.
- **FAIL** The Context Store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence explicitly states a store can be wrong about the world and still be truthful, exactly as the claim asserts.
- **FAIL** The Context Store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence explicitly states a store cannot be truthful while misrepresenting what it holds, exactly as the claim asserts.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **PASS** Asimov's Zeroth Law protects humanity above protecting any individual.
  - The evidence defines Asimov's Zeroth Law as protecting humanity above any individual, and the claim restates exactly that definition.
- **FAIL** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good. — not atomic
  - The evidence states both that the Zeroth Law was added as an upgrade and that it promptly licensed harming people for the greater good, but the claim combines those distinct historical and effect assertions into one.
- **PASS** A spirit that can override rules is not a spirit.
  - The evidence states verbatim that a spirit that can override rules is not a spirit, and the claim repeats that definition without addition.
- **FAIL** A spirit that can override rules is a rule with unbounded scope, not a spirit. — unsupported, unfaithful
  - The quoted evidence states only that such a spirit is a rule with unbounded scope and will justify anything, while the claim adds the unsupported 'not a spirit' component.
- **PASS** A spirit that can override rules, being a rule with unbounded scope, will be used to justify anything.
  - The evidence states that the overriding spirit is a rule with unbounded scope and will be used to justify anything, and the claim restates that prediction with its identifying characterization.
- **PASS** The Context Store's four laws are binding.
  - The evidence states that the four laws are binding, and the claim restates that with the Context Store qualifier from the section context.
- **PASS** Law Zero never authorises breaking one of the Context Store's four binding laws.
  - The evidence states that Law Zero never authorises breaking one of the laws, and the claim preserves the 'never' prohibition while naming the four laws fully.
- **PASS** Law Zero governs the space the Context Store's four laws do not reach.
  - The evidence states that Law Zero governs the space the laws do not reach, and the claim restates that scope without addition.
- **FAIL** When the spirit seems to require violating a Context Store law, that is a signal that the law is wrong. — wrong kind (should be Rule)
  - The evidence states that an apparent spirit-driven need to violate a law signals the law is wrong, and the claim extracts only that diagnostic assertion.
- **PASS** A law the spirit seems to require violating should be amended deliberately and in the open, never circumvented in the name of a higher good.
  - The evidence prescribes amending such a law deliberately and in the open and never circumventing it for a higher good, and the claim preserves both parts of that prescription.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the Context Store's First Law, no claim may be destroyed or altered.
  - The evidence states no claim may be destroyed or altered, and the claim asserts exactly that prohibition under the First Law.
- **PASS** Under the Context Store's First Law, a claim may only be superseded by another claim.
  - The evidence states a claim may only be superseded by another claim, and the claim asserts that restriction without adding detail.
- **PASS** Under the Context Store's First Law, the superseded claim remains queryable forever.
  - The evidence states the superseded claim remains queryable forever, and the claim asserts exactly that permanence.
- **PASS** Under the Context Store's First Law, everything else depends on the record existing.
  - The evidence states everything else depends on the record existing, and the claim preserves that rationale without adding a condition or certainty.
- **PASS** Under the Context Store's First Law, append-only context_lineage enforces the First Law.
  - The table places append-only context_lineage under Enforced by, and the claim asserts that enforcement role without adding detail.
- **PASS** Under the Context Store's First Law, the append-only context_lineage enforcement is located in 012_create-context-lineage.sql.
  - The table row pairs append-only context_lineage with its file in the Where column, and the claim asserts only that location.
- **PASS** Under the Context Store's First Law, re-ingest uses supersede-and-insert, never update-in-place.
  - The evidence states supersede-and-insert on re-ingest, never update-in-place, and the claim asserts exactly that rule.
- **PASS** Under the Context Store's First Law, the supersede-and-insert rule is implemented in ContextRepo.ReplaceSourceAsync.
  - The table row pairs supersede-and-insert on re-ingest with ContextRepo.ReplaceSourceAsync in the Where column, and the claim asserts only that implementation location.
- **PASS** Under the Context Store's First Law, decay is computed at query time, never written back.
  - The evidence states decay is computed at query time, never written back, and the claim asserts exactly that rule.
- **PASS** Under the Context Store's First Law, the query-time-decay rule is documented in 04_ACTIVATION B_i.
  - The table row pairs query-time decay with the 04_ACTIVATION B_i reference in the Where column, and the claim asserts only that documentation location.
- **PASS** Under the Context Store's First Law, no DELETE path is allowed outside the GDPR user cascade.
  - The evidence states there is no DELETE path outside the GDPR user cascade, and the claim asserts exactly that prohibition.
- **PASS** Under the Context Store's First Law, the no-DELETE rule is defined in IContextRepo.
  - The table row pairs the no-DELETE constraint with IContextRepo in the Where column, and the claim asserts only that defining location.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law of Contestability as first drafted covered only contradiction, and that is not enough.
  - Evidence states the first draft covered only contradiction and that this was not enough, and the claim adds only the section-identified law name.
- **PASS** Under the Third Law of Contestability, consensus means several independent authors, grounded in sources, exercised in use.
  - Evidence gives the exact bullet defining consensus with independent authors, sources, and use, which the claim restates.
- **PASS** Under the Third Law of Contestability, unexamined means one person said it once and nobody ever checked.
  - Evidence gives the exact bullet defining unexamined, which the claim restates without addition.
- **FAIL** Consensus and unexamined are opposite epistemic situations and are indistinguishable if the only thing surfaced is conflict. — wrong kind (should be Behaviour)
  - Evidence asserts opposite epistemic situations and indistinguishability when only conflict is surfaced, which describes the effect of that surfacing approach rather than a design part.
- **FAIL** The indistinguishability of consensus and unexamined when only conflict is surfaced is the ordinary confusion between absence of evidence and evidence of absence. — wrong kind (should be Definition)
  - Evidence says 'This is the ordinary confusion between absence of evidence and evidence of absence', identifying the preceding indistinguishability phenomenon with that named confusion.
- **PASS** A Context Store that only flags disagreement will reliably present an unexamined case as if it were the consensus case.
  - Evidence says a store flagging only disagreement reliably presents the second case as the first, and the bullet order identifies those as unexamined and consensus.
- **PASS** R7 requires that concreteness be reported, not assumed.
  - Evidence is the R7 heading stating concreteness is reported, not assumed, which the claim expresses as R7's requirement.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, and never exercised.
  - Evidence states every result carries the four listed deficits under R7, which the claim lists exactly.
- **PASS** Under R7, the deficits a result carries are reported as disclosure, not as a score to be optimised.
  - Evidence contrasts disclosure with a score to be optimised for what R7 requires results to carry, which the claim restates as a rule.
- **PASS** R7's reporting of concreteness is not an additional feature bolted onto Law Zero; it is Law Zero.
  - Evidence says R7's concreteness reporting is not a bolt-on feature but is Law Zero, describing its structural relation to Law Zero.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit forbids.
  - Evidence states verbatim that presenting a thin unexamined claim with corroborated confidence misrepresents the store and is what the spirit forbids.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated.
  - Evidence states verbatim that covering contradiction alone was an under-implementation of a rule already stated.

**Missed**
- An uncontested claim may be either consensus or unexamined.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the store, not everything is equally replaceable.
  - The evidence states not everything in the store is equally replaceable, and the claim repeats that statement without addition.
- **PASS** In the store, the Four Laws treat all content as if it were equally replaceable.
  - The evidence says the Four Laws treat the store as if it were equally replaceable, and the claim restates that treatment for all content.
- **PASS** In the store, content is divided into three tiers by what survives a rebuild.
  - The evidence introduces three tiers by what survives a rebuild, and the claim repeats that division.
- **PASS** In the store's tiering, the Derived tier holds entries and corpus chunked from an ingested document.
  - The table row gives the Derived example as entries and corpus chunked from an ingested document, and the claim repeats it.
- **PASS** In the store's tiering, Derived content is reproducible: re-ingest the document.
  - The table row says Derived content is reproducible by re-ingesting the document, and the claim repeats that mechanism.
- **PASS** In the store's tiering, the Witnessed tier holds a claim extracted from a conversation or a directly typed assertion.
  - The table row gives the Witnessed example as a claim extracted from a conversation or a directly typed assertion, and the claim repeats it.
- **PASS** In the store's tiering, Witnessed content is not reproducible, because the moment happened once.
  - The table row says Witnessed content is not reproducible because the moment happened once, and the claim repeats the property and its reason.
- **PASS** In the store's tiering, the Adjudicated tier holds adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong".
  - The table row lists the Adjudicated examples as superseding, sameness, unreliable source, and wrong claim, and the claim repeats them.
- **PASS** In the store's tiering, Adjudicated content is never reproducible, because it is human judgement.
  - The table row says Adjudicated content is never reproducible because it is human judgement, and the claim repeats the property and its reason.
- **PASS** Derived content is cheap.
  - The evidence states Derived content is cheap, and the claim repeats that statement exactly.
- **PASS** Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence says Derived content is purged and rebuilt when chunking improves, extraction changes, or a bad ingest contaminates the store, and the claim repeats those triggers.
- **PASS** Derived content may be purged and rebuilt freely.
  - The evidence says Derived content should be purgable and rebuildable freely, and the claim restates that freedom as a may.
- **FAIL** Adjudications are the opposite of derived content: they are not cheap and not regenerable. — unsupported, unfaithful, not atomic
  - The quoted evidence only says adjudications are the opposite, without specifying that they are not cheap and not regenerable, so the claim adds two specific properties not in the evidence.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence says adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and the claim repeats that part.
- **PASS** Nothing regenerates adjudications.
  - The evidence states nothing regenerates adjudications, and the claim repeats that with the subject named in full.
- **PASS** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system.
  - The evidence says storing adjudications with regenerable content risks a purge destroying the only irreplaceable thing, and the claim repeats that consequence.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`.
  - The evidence says adjudications live apart in context_adjudications, in contrast with the same tables as regenerable content, and the claim repeats that separation and location.
- **PASS** The `context_adjudications` table is append-only.
  - The evidence lists context_adjudications as append-only, and the claim repeats that property for the table.
- **PASS** The `context_adjudications` table is outside the purge path.
  - The evidence lists context_adjudications as outside the purge path, and the claim repeats that property for the table.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new `entry_id` values.
  - The evidence states directly that a purge-and-rebuild mints new entry_id values, and the claim repeats only that assertion.
- **PASS** In the adjudication record, any judgement referencing an `entry_id` dangles after a purge-and-rebuild mints new `entry_id` values.
  - The evidence gives both the new entry_id values and the consequence that judgements referencing one dangle, which the claim restates in the adjudication-record context.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence directly states that adjudications anchor on content hash plus source path plus section path, and the claim adds nothing beyond that design.
- **FAIL** Adjudications anchor on content hash plus source path plus section path because that identity is reproduced by a rebuild when the underlying material is unchanged. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence describes reproducibility as a property of the anchor identity, not as a stated reason or purpose for choosing that anchor, so the claim adds a because-purpose the text does not state.
- **FAIL** A rebuild reproduces that anchor identity when the underlying material is unchanged. — not standalone
  - The evidence supports a rebuild reproducing the anchor identity when material is unchanged, but 'that anchor identity' does not name the components on its own.
- **PASS** When the underlying material has changed, an adjudication's anchor fails to resolve, loudly.
  - The evidence directly states that when the material has changed the anchor fails to resolve, loudly, and the claim preserves that condition and manner.
- **PASS** In the adjudication record, an anchor that fails to resolve loudly when the material has changed is correct rather than unfortunate.
  - Reading the preceding sentence resolves 'That' to the loudly failing anchor, and the claim restates its correctness rather than unfortune without adding a prescription beyond the evaluation.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph.
  - The evidence directly states that a neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated, or introduced something new.
  - The evidence gives the non-transfer and the explanatory alternatives that the rewrite may have fixed the issue or introduced something new, so the because form is supported.
- **PASS** A dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it".
  - The evidence directly states that a dangling adjudication becomes a queue item with the quoted wording, and the claim repeats only that transformation.
- **FAIL** In the adjudication record, turning a dangling adjudication into a queue item that says the judgement has lost its target and must be re-examined is the honest outcome. — not atomic, wrong kind (should be Behaviour)
  - The evidence supports the queue-item transformation and its honest-outcome evaluation, but the claim bundles the behaviour and the separate evaluation into one claim.
- **FAIL** In the adjudication record, silently re-applying a dangling adjudication would be fabrication, so it is never done silently. — unsupported, unfaithful, not atomic
  - The evidence only says silent re-applying would be fabrication, not that it is never done silently, so the claim adds an unsupported prohibition and a second assertion.
- **FAIL** In the adjudication record, silently dropping a dangling adjudication would be loss, so it is never dropped silently. — unsupported, unfaithful, not atomic
  - The evidence only says silent dropping would be loss, not that it is never dropped silently, so the claim adds an unsupported prohibition and a second assertion.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **PASS** In Tier 2 of the Context Store's enforcement, "ethics linter" is the wrong name because the moment a tool claims to encode morality, whoever controls that encoding controls what counts as moral.
  - The evidence states that "ethics linter" is the wrong name and gives the control-over-morality reason, and the claim asserts exactly that decision and reason for Tier 2.
- **FAIL** Naming Tier 2 an ethics linter would ship the redefinition attack from "Why this is narrow" as a NuGet package given the authority of a build error. — wrong kind (should be Decision)
  - The evidence links claiming to encode morality to the redefinition attack shipped as a NuGet package with build-error authority, and the claim asserts that naming Tier 2 an ethics linter would do so, which is a naming decision rather than a rule.
- **PASS** A linter does not determine correctness; a linter detects patterns known to precede defects.
  - The evidence states that a linter does not determine correctness but detects patterns known to precede defects, and the claim reproduces that definition without addition.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - In context the evidence describes linter detection as heuristic, false-positive-prone, and suppressible, and the claim asserts those same properties of detection.
- **FAIL** A linter never says the code is good; a linter only says that something smells. — wrong kind (should be Behaviour)
  - The evidence states that a linter never says the code is good and only that something smells, and the claim reproduces that behaviour rather than prescribing a rule.
- **PASS** In Tier 2 of the Context Store's enforcement, a linter's posture of never calling code good and only reporting that something smells is exactly the right epistemic posture.
  - The evidence concludes that the preceding linter posture is exactly the right epistemic posture here, and the claim identifies that posture and evaluation for Tier 2.
- **PASS** Tier 2 of the Context Store's enforcement is `Continuum.Analyzers`, which checks Law violations rather than virtue.
  - The evidence names Tier 2 as `Continuum.Analyzers` checking Law violations rather than virtue, and the claim asserts exactly that identification and function.
- **PASS** CTX0001 detects a `DELETE` against a `continuum.context_*` table outside the cascade, and it maps to the First Law.
  - The table row gives CTX0001 as detecting a DELETE against a `continuum.context_*` table outside the cascade under the First Law, and the claim reproduces that entry.
- **PASS** CTX0002 detects an `UPDATE` against `context_lineage`, and it maps to the First Law, because `context_lineage` is append-only.
  - The table row gives CTX0002 as detecting an UPDATE against `context_lineage` under the First Law and notes that the table is append-only, and the claim reproduces that entry with its stated basis.
- **FAIL** The `context_lineage` table is append-only. — wrong kind (should be Design)
  - The table row states that `context_lineage` is append-only, and the claim asserts that same table property, which is a design property rather than a prescription.
- **PASS** CTX0003 detects a decayed or computed activation value written to a column, and it maps to the First Law.
  - The table row gives CTX0003 as detecting a decayed or computed activation value written to a column under the First Law, and the claim reproduces that entry.
- **PASS** CTX0004 detects activation computed without a floor term, and it maps to the Second Law.
  - The table row gives CTX0004 as detecting activation computed without a floor term under the Second Law, and the claim reproduces that entry.
- **PASS** CTX0005 detects candidate filtering before scoring, and it maps to the Second Law.
  - The table row gives CTX0005 as detecting candidate filtering before scoring under the Second Law, and the claim reproduces that detection and mapping.
- **PASS** The cascade anti-pattern is candidate filtering before scoring.
  - The table row labels candidate filtering before scoring as the cascade anti-pattern, and the claim gives that definition of the term.
- **PASS** CTX0006 detects a `RecallResult` consumed for `.Included` alone with disclosure fields discarded, and it maps to the Third and Zero Laws.
  - The table row gives CTX0006 as detecting a `RecallResult` consumed for `.Included` alone with disclosure fields discarded under Third / Zero, and the claim reproduces that entry.
- **PASS** CTX0007 detects rendering an entry without its `ConcretenessDeficit` flags, and it maps to the Third Law.
  - The table row gives CTX0007 as detecting rendering an entry without its `ConcretenessDeficit` flags under the Third Law, and the claim reproduces that entry.
- **PASS** CTX0008 detects a write path producing no lineage row, and it maps to the Fourth Law.
  - The table row gives CTX0008 as detecting a write path producing no lineage row under the Fourth Law, and the claim reproduces that entry.
- **PASS** CTX0006 is the candidate diagnostic closest to catching a Law Zero violation mechanically.
  - The evidence states that CTX0006 is the one closest to catching a Law Zero violation mechanically, and the claim reproduces that comparative assessment of the candidate diagnostic.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor. — not standalone, wrong kind (should be Behaviour)
  - The evidence states that the disclosure existing does nothing if every caller drops it on the floor, but the claim alone says only "the disclosure" without identifying it as the `RecallResult` disclosure, so it is not fully standalone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Under the Context Store's threat model, which parties are hard to tamper with is an answer that is changing.
  - The evidence says which parties are currently hard to tamper with is an answer that is changing, and the claim preserves that temporal assessment.
- **PASS** Today the reasoner in the Context Store is a partial check.
  - The evidence states 'Today, the reasoner is a partial check' and the claim preserves the today qualifier.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly states a hosted frontier model is a party the operator cannot silently modify.
- **PASS** If the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence gives the conditional model behaviour of declining unsupported assertions or flagging one-sided contexts, exactly as claimed.
- **PASS** The separation of powers between a captured store and an uncaptured model is genuine, if accidental.
  - The evidence calls the separation genuine if accidental in the captured-store versus uncaptured-model situation described by the claim.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence says 'It is temporary' for the reasoner being a partial check, and the claim supplies that referent.
- **PASS** Today local models are already viable as the reasoner in the Context Store.
  - The evidence says local models are already viable here, supporting the claim that they are already viable as the reasoner today.
- **PASS** LM Studio is the default provider for the Context Store.
  - The evidence parenthetically identifies LM Studio as the default provider, supporting the design configuration claim.
- **PASS** Local models are expected to get only easier to run well.
  - The evidence says local models will only get easier to run well, and the claim preserves that future trend without overstating it.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence lists fine-tuning, system-prompting, or weight-editing a locally-run model to confabulate on command, exactly as claimed.
- **PASS** Once a locally-run model confabs on command, the operator controls both the record and the reasoner and the separation of powers is gone.
  - The evidence states that at that point the operator controls both the record and the reasoner and the separation is gone, supporting the claimed consequence.
- **PASS** In the Context Store, no safeguard may depend on model behaviour, because enforcement that leans on "the LLM will notice" evaporates exactly when it is needed.
  - The evidence gives the rule that no safeguard may depend on model behaviour together with the evaporation reason, and the claim keeps rule and reason together.
- **PASS** The fact that enforcement leaning on the LLM noticing evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence calls this the strongest argument for keeping the Four Laws mechanical and in the data layer, with the claim supplying the evaporation antecedent.
- **PASS** Law Zero is to be a correspondence property rather than a judgement the model is asked to make.
  - The evidence states Law Zero should be a correspondence property rather than a judgement the model is asked to make, exactly as claimed.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The evidence explicitly chooses tamper-evidence over incorruptibility as the durable defence.
- **PASS** The two tamper-evidence mechanisms for the Context Store are not built.
  - The evidence introduces two mechanisms as neither built, supporting the claim that the two tamper-evidence mechanisms are not built.
- **PASS** Each `context_lineage` row carries a hash of its predecessor.
  - The evidence defines hash-chained lineage by each context_lineage row carrying a hash of its predecessor, supporting the structural claim.
- **FAIL** The tamper-evidence mechanism in which each `context_lineage` row carries a hash of its predecessor is called hash-chained lineage. — wrong kind (should be Definition)
  - The evidence names the predecessor-hash mechanism 'Hash-chained lineage', so the claim is a naming definition rather than a design description.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence states retroactive edits stop being silent because the chain breaks under hash-chained lineage, matching the claim and its reason.
- **FAIL** Under hash-chained lineage an operator can still change the audit, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence states an operator can still change the audit but not invisibly, supporting the residual claim under hash-chained lineage.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence says AuthorKind.Agent should record which model and version asserted a claim, not merely 'an agent', preserving the should qualifier.
- **PASS** When model identity is recorded as provenance, a model swap or a fine-tune becomes a visible discontinuity.
  - The evidence states a model swap or fine-tune becomes a visible discontinuity when model identity is recorded, exactly as claimed.
- **PASS** With model identity recorded as provenance, assertions from before and after a model swap stay distinguishable rather than blending together.
  - The evidence states assertions before and after stay distinguishable rather than blending together, supporting the second effect claimed.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence states both mechanisms are cheap additions to context_lineage, naming both in the claim.
- **PASS** Today `context_lineage` is already append-only.
  - The evidence says context_lineage is already append-only, supporting the current-state claim.
- **FAIL** Neither hash-chained lineage nor model identity as provenance prevents capture. — wrong kind (should be Behaviour)
  - The evidence states neither mechanism prevents capture, and the claim names the two mechanisms.
- **FAIL** Both mechanisms make a capture legible afterwards. — not standalone
  - The evidence states both mechanisms make capture legible afterwards, supporting the claimed effect.
- **PASS** Making a capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence calls making capture legible afterwards the only category of defence that survives the operator being the adversary.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The Context Store's Precedence resolution rule has three steps, applied in order.
  - The heading and opening line present the Precedence resolution rule as three steps in order, matching the claim with no added detail.
- **FAIL** The Context Store's Precedence resolution rule replaces "do no harm" where harm is forced. — wrong kind (should be Purpose)
  - The evidence says the rule is what replaces 'do no harm' where harm is forced, stating its function rather than its parts or a prohibition.
- **PASS** The first step of the Context Store's Precedence resolution rule is to prefer the reversible harm.
  - The evidence heads step 1 'Prefer the reversible harm', directly supporting the claim that this is the first step.
- **FAIL** In the Context Store, omitting an entry from one context is reversible because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence states omitting an entry is reversible because the next turn can include it, an operational property rather than a structural part.
- **PASS** In the Context Store, deleting a row is not reversible.
  - In context 'Deleting a row is not' completes 'is reversible', supporting the claim that deleting a row is not reversible.
- **PASS** In the Context Store, pruning an event is not reversible.
  - In context 'Pruning an event is not' completes 'is reversible', supporting the claim that pruning an event is not reversible.
- **PASS** In the Context Store's Precedence resolution rule, where the choice is between a loss that can be undone and one that cannot, the system takes the reversible one.
  - The evidence directs taking the reversible loss when choosing between undoable and non-undoable loss, matching the claim without overstating it.
- **PASS** In the Context Store's Precedence resolution rule, the reversible loss is taken even when it is larger in the moment.
  - The evidence explicitly adds 'even when it is larger in the moment', directly supporting the qualified rule.
- **FAIL** The prefer-the-reversible-harm principle is already load-bearing elsewhere in the Context Store's design: decay is a view rather than a write, and supersession appends rather than deletes. — not atomic
  - The evidence gives two distinct design examples, decay as a view and supersession appending, so the claim bundles two separate facts into one.
- **PASS** In the Context Store, decay is a view rather than a write.
  - The evidence states decay is a view rather than a write, directly supporting this single design claim.
- **PASS** In the Context Store, supersession appends rather than deletes.
  - The evidence states supersession appends rather than deletes, directly supporting this single design claim.
- **FAIL** Precedence makes the prefer-the-reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Purpose)
  - The evidence says Precedence makes the principle explicit as the tiebreaker, stating its role or function rather than its internal parts.
- **PASS** The second step of the Context Store's Precedence resolution rule is to make the choice visible.
  - The evidence heads step 2 'Make the choice visible', directly supporting the claim that this is the second step.
- **PASS** In the Context Store's Precedence resolution rule, the system must never omit silently.
  - The evidence states 'Never omit silently', directly supporting the prohibition as phrased in the claim.
- **FAIL** The system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - The evidence states a capability limitation, that the system cannot decide which side is better, not a must or must-never prescription.
- **FAIL** The system can refuse to hide that the system pulled the lever. — wrong kind (should be Behaviour)
  - The evidence states the system can refuse to hide pulling the lever, a capability description rather than a prescription.
- **PASS** An assembly that omits must say so: how many candidates cleared threshold, how many were included, and on what ordering.
  - The evidence requires an omitting assembly to say how many cleared threshold, how many were included, and on what ordering, matching the single disclosure rule.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - The evidence requires a pruning pass to record what it pruned, directly supporting the claim with the pronoun expanded.
- **FAIL** Making the choice visible is Law Zero as a correspondence property doing its actual work: if something was lost, representing the result as complete is a misrepresentation of what is held. — not atomic, wrong kind (should be Definition)
  - The evidence identifies this as Law Zero as a correspondence property and separately states the misrepresentation condition, bundling two distinct assertions.
- **FAIL** If something was lost, representing the result as complete is a misrepresentation of what is held. — wrong kind (should be Definition)
  - The evidence states representing a loss as complete is a misrepresentation, defining when that representation counts as misrepresentation rather than prescribing a must.
- **PASS** The third step of the Context Store's Precedence resolution rule is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The evidence heads step 3 to escalate rather than decide where harm is irreversible and forced, directly supporting the claim.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - The evidence states the system does not get to make an unrecoverable choice unilaterally, a prohibition matching the claim.
- **PASS** The system may demand an irreversible decision from explicit configured policy, or from the neuromancer.
  - The evidence says the system gets to demand such a decision from explicit configured policy or the neuromancer, supporting the permission as phrased.
- **FAIL** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed. — wrong kind (should be Behaviour)
  - The evidence evaluates a silent heuristic irreversible decision as the worst outcome because it is unrecoverable and unattributed, describing its properties rather than stating a must.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix or a milestone — ends with the end-to-end item, and no other item substitutes for it.
  - The evidence states every Definition of Done ends with this end-to-end item and no other item substitutes, and the claim restates that scope and exclusivity.
- **PASS** In Continuum Engine, a change is not done merely because it is built, merely because it compiles, or merely because tests pass.
  - The evidence states built, compiles and tests pass are not done, and the claim restates those three insufficient conditions as one rule.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done as exercising the change through the real user or workflow path against real services, stores and models with an inspected correct result, and the claim restates that definition.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence states every plan's last step is the proof, and the claim restates it without addition.
- **FAIL** In Continuum Engine, the proof is carried out by launching the work as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path. — wrong kind (should be Rule)
  - The evidence instructs launching the work as the AppHost or user Console command or running integration tests driving the real path, and the claim presents those alternatives as how the proof is carried out.
- **PASS** In Continuum Engine, after the work is launched as the proof, the result must be shown.
  - The evidence says 'Then show the result' after launching the proof, and the claim restates showing the result as required after that launch.
- **PASS** In Continuum Engine, once the proof is done the work must be closed out.
  - The evidence says 'Then close it out' after the proof steps, and the claim restates closing out as required once the proof is done.
- **PASS** In Continuum Engine, closing out work includes updating the documentation it affects, including each touched project's `README.md`.
  - The evidence lists updating affected documentation, including each touched project's README.md, under close-out, and the claim restates that item.
- **PASS** In Continuum Engine, closing out work includes updating `docs/arch/FINDINGS.md` with what is complete.
  - The evidence lists updating docs/arch/FINDINGS.md with what is complete, and the claim restates that close-out item.
- **PASS** In Continuum Engine, closing out work includes updating the feature's journal entry.
  - The evidence lists updating the feature's journal entry, and the claim restates that close-out item.
- **PASS** In Continuum Engine, a journal has one entry per feature per day, as recorded in `docs/journal/JOURNAL.md`.
  - The evidence states there is one entry per feature per day and points to docs/journal/JOURNAL.md, and the claim restates that journal structure.
- **PASS** On 2026-09-25 the requirement that work be measured, not assumed, was added to the Definition of Done in Continuum Engine.
  - The evidence labels the measured-not-assumed requirement as added on 2026-09-25 in the Definition of Done, and the claim restates that addition and date.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions, and the claim restates that requirement.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console.
  - The evidence states a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, and the claim restates it.
- **PASS** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`.
  - The evidence states all benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks, and the claim restates that location.
- **PASS** In Continuum Engine, the Console only parses, composes and prints; it does not hold the benchmark code.
  - The evidence, read with the preceding statement that all benchmark code lives in the benchmark project, supports the Console only parsing, composing and printing and not holding benchmark code.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence states benchmark results are checked in as OVERVIEW.md and a RESULTS.md per benchmark so they cannot be lost again, and the claim restates the rule and its reason.
- **PASS** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`.
  - The evidence states a run's files go to docs/benchmarks/<benchmark>/<runtime>/, for example durable-inference/vllm/, and the claim restates that destination.
- **FAIL** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis, while each `RESULTS.md`, summary and note stays in the documentation. — not atomic
  - The evidence states raw data is moved to ../thread-unsafe for analysis while RESULTS.md, summary and note stay here, but the claim combines two distinct file-disposition assertions into one claim.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence states a benchmark may be deferred when the user asks, and the claim restates that permission and condition.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence states a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped, and the claim restates the rule and its reason.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence states a benchmark study follows docs/benchmarks/BRIEF.md, and the claim restates that requirement without adding the listed details.
- **PASS** In Continuum Engine, a benchmark study must have settings matched and every difference written down before the first run.
  - The evidence lists settings matched and every difference written down before the first run, and the claim restates that pre-run settings requirement.
- **FAIL** In Continuum Engine, a benchmark study pins every address to an IP and keeps each runtime alone on the card. — not atomic
  - The evidence lists pinning every address to an IP and keeping each runtime alone on the card, but the claim combines two independent requirements into one assertion.
- **FAIL** In Continuum Engine, a benchmark study keeps loggers running throughout and keeps every run. — not atomic
  - The evidence lists loggers running throughout and every run kept, but the claim combines two independent requirements into one assertion.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence states anything touching a model must pass the four listed conditions in LOCAL_LLM.md, and the claim restates all four as one must-pass-all rule.
- **PASS** In Continuum Engine, if the work could not be run end to end, that must be said.
  - The evidence says if it could not be run end to end, say so, and the claim restates that reporting requirement.
- **PASS** In Continuum Engine, work that could not be run end to end is reported as unfinished, with what was not run, why, and what it would take.
  - The evidence says report unrun work as unfinished with what was not run, why, and what it would take, and the claim restates that reporting rule and details.
- **PASS** In Continuum Engine, "most of it" must never be rounded up to "done".
  - The evidence says never round 'most of it' up to 'done', and the claim restates that prohibition keeping the never qualifier.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence states a component with no callers is not a working system, and the claim restates that negative criterion without addition.

**Missed**
- The Definition of Done is above every other rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, developers apply judgment when using the design principles.
  - The evidence states 'Apply judgment' at the head of the design principles, and the claim faithfully restates that instruction for developers using those principles.
- **PASS** The Continuum Engine design principles describe why, and are used to reason about novel situations.
  - The evidence states that the principles describe why and should be used to reason about novel situations, and the claim restates both points without addition.
- **PASS** In Continuum Engine, the "Async all the way" rule forbids using `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence lists no .Result, .Wait(), or Task.Run(), and the claim faithfully turns that list into a prohibition under the Async all the way rule.
- **PASS** In Continuum Engine, every public method accepts and propagates a `CancellationToken`.
  - The evidence states that every public method accepts and propagates CancellationToken, and the claim restates that requirement exactly.
- **PASS** In Continuum Engine, endpoints contain no business logic.
  - The evidence states 'No business logic in endpoints', and the claim faithfully restates that prohibition without adding conditions.
- **PASS** In Continuum Engine, calls flow from endpoints to services to repos/clients, and that boundary is strict.
  - The evidence gives the endpoints to services to repos/clients chain and calls the boundary strict, and the claim faithfully restates that design flow.
- **PASS** In Continuum Engine, multi-step logic in repository operations is unified into a single SQL statement using a CTE or a multi-table UPDATE.
  - The evidence says to unify multi-step logic into single SQL using a CTE or multi-table UPDATE, and the claim faithfully restates that repository rule.
- **PASS** In Continuum Engine, Postgres owns atomicity for repository operations.
  - The evidence says 'Let Postgres own atomicity' under atomic repo operations, and the claim faithfully restates that responsibility for repository operations.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence states that CAS return values are never discarded, and the claim restates that prohibition exactly.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines a false CAS result as meaning the precondition failed, and the claim restates that definition exactly.
- **PASS** In Continuum Engine, when a CAS returns `false`, code must throw or log.
  - The evidence instructs 'Throw or log' when a CAS returns false, and the claim faithfully restates that required response.
- **PASS** In Continuum Engine, failure paths get equal design attention.
  - The evidence states that failure paths get equal design attention, and the claim restates that principle without addition.
- **PASS** In Continuum Engine, every workflow phase is examined for what happens if it fails after the prior phase succeeded, and whether the state is recoverable.
  - The evidence asks for every workflow phase what happens on failure after the prior phase succeeded and whether the state is recoverable, and the claim faithfully restates that examination.
- **PASS** In Continuum Engine, tenant verification happens on every mutation.
  - The evidence states tenant verification on every mutation, and the claim restates that requirement exactly.
- **PASS** In Continuum Engine, each HTTP call is an independent trust boundary, so validation from a prior call is never relied on.
  - The evidence says each HTTP call is an independent trust boundary and not to rely on a prior call's validation, and the claim faithfully restates that rule and its implication.
- **PASS** In Continuum Engine, Redis is the fast path and Postgres is truth.
  - The evidence states that Redis is the fast path and Postgres is truth, and the claim faithfully restates those two architectural roles.
- **PASS** In Continuum Engine, code does not flip to Postgres-first without being asked.
  - The evidence instructs not to flip to Postgres-first without being asked, and the claim faithfully restates that restriction.
- **PASS** In Continuum Engine, when a CAS affects rows (`rowsAffected > 0`), cached projections are invalidated via `SafeRemoveAsync`.
  - The evidence says on rowsAffected > 0 to invalidate cached projections via SafeRemoveAsync, and the claim faithfully restates that condition and action.
- **PASS** In Continuum Engine, cache invalidation via `SafeRemoveAsync` is best-effort and code never blocks on cache failure.
  - The evidence qualifies SafeRemoveAsync invalidation as best-effort and says never to block on cache failure, and the claim faithfully restates both parts.
- **PASS** In Continuum Engine, the gateway does no full-output serialization.
  - The evidence states there is no full-output serialization in the gateway, and the claim restates that prohibition exactly.
- **PASS** In Continuum Engine, the gateway streams Redis straight to the HTTP response.
  - The evidence says to stream Redis to the HTTP response, and the claim faithfully restates that gateway behaviour.
- **PASS** In Continuum Engine, hot loops reuse buffers.
  - The evidence instructs to reuse buffers in hot loops, and the claim restates that rule exactly.
- **PASS** In Continuum Engine, code uses one cancellation token and does not split connect vs. iterate tokens.
  - The evidence states one cancellation token and not to split connect versus iterate tokens, and the claim faithfully restates that single principle.
- **PASS** In Continuum Engine, `[EnumeratorCancellation]` makes `WithCancellation()` additive.
  - The evidence states that EnumeratorCancellation makes WithCancellation additive, and the claim restates that mechanism exactly.
- **PASS** In Continuum Engine, hotpath code folds existence checks into the mutation SQL instead of issuing a separate SELECT.
  - The evidence says to fold existence checks into mutation SQL with no separate SELECT, and the claim faithfully restates that hotpath rule.
- **PASS** In Continuum Engine, streaming paths do no JSONB deserialization and no full-row loads.
  - The evidence prohibits JSONB deserialization and full-row loads on streaming paths, and the claim faithfully restates both prohibitions.
- **PASS** In Continuum Engine, before adding error handling at a higher layer, code verifies that the lower layer doesn't already handle the failure.
  - The evidence says to verify before adding higher-layer error handling that the lower layer does not already handle it, and the claim faithfully restates that check.
- **PASS** In Continuum Engine, after removing an enum variant, code searches for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence lists searching for string literals, comments, mirrored variants in other enums, and documentation after enum removal, and the claim faithfully restates that complete list.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **FAIL** In Continuum Engine, the target is .NET 10 with C# 14.0. — wrong kind (should be Design)
  - The evidence states “.NET 10 / C# 14.0” and the claim restates that target without adding a stronger requirement, so it is sound as a platform statement.
- **PASS** In Continuum Engine, code must never target frameworks older than .NET 10 / C# 14.0.
  - The evidence says “Do not target older frameworks” and the claim restates that prohibition without adding conditions, so it is sound.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used.
  - The evidence says “Dapper + Npgsql only” and the claim restates that exclusivity without adding other tools, so it is sound.
- **FAIL** In Continuum Engine, all SQL must be parameterized and co-located, and must never be concatenated. — not atomic
  - The evidence lists parameterized, co-located, and never concatenated, but the claim bundles three independent SQL properties into a single assertion.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script.
  - The evidence states schema and seed changes edit the original init script and the claim restates that action, so it is sound.
- **PASS** In Continuum Engine, schema changes are made by changing the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`.
  - The evidence gives changing the CREATE in Continuum.PostgreSql/Scripts/00_init/ as the schema-side option and the claim states that mapping, so it is sound.
- **PASS** In Continuum Engine, seed changes are made by changing the row in `Scripts/01_seed/`.
  - The evidence gives changing the row in Scripts/01_seed/ as the seed-side option and the claim states that mapping, so it is sound.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The evidence says “Never add an update script” and the claim restates that prohibition, so it is sound.
- **PASS** DbUp journals scripts by name, so an existing database doesn't re-run an edited one.
  - The evidence explains DbUp journals scripts by name so an existing database does not re-run an edited one and the claim restates that mechanism, so it is sound.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script (see `Continuum.AppHost/README.md`).
  - The evidence says to rebuild the dev database to apply an edited script and the claim restates that instruction, so it is sound.
- **FAIL** The dev database's data is disposable and is dropped after extraction tests anyway. — not atomic
  - The evidence gives both that the dev database data is disposable and that it is dropped after extraction tests, but the claim bundles those distinct facts together.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence says the init scripts alone must always build the current database and the claim restates that requirement, so it is sound.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - The evidence says existing update scripts get folded in and deleted and the claim restates that disposition, so it is sound.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states Temporal workflows are deterministic and the claim restates that constraint, so it is sound.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The evidence says non-determinism is only inside Activities and the claim restates that restriction, so it is sound.
- **PASS** Clients never see Redis keys; clients get only Gateway URLs and attach tokens.
  - The evidence says clients never see Redis keys and get only Gateway URLs plus attach tokens and the claim restates both sides of that visibility rule, so it is sound.
- **PASS** Gateways never call inference providers.
  - The evidence says Gateways never call inference providers and the claim restates that prohibition, so it is sound.
- **PASS** Only Workers execute inference.
  - The evidence says only Workers execute inference and the claim restates that exclusivity, so it is sound.
- **PASS** When using CommunityToolkit, Span-based overloads are preferred.
  - The evidence says to prefer Span-based CommunityToolkit overloads and the claim restates that preference, so it is sound.
- **PASS** CommunityToolkit usage must be zero-copy, with no intermediate byte arrays.
  - The evidence states zero-copy with no intermediate byte arrays for CommunityToolkit usage and the claim restates that requirement, so it is sound.
- **PASS** In Continuum Engine, a benchmark is run before assuming.
  - The evidence says “Benchmark before assuming” and the claim restates that ordering, so it is sound.
- **PASS** When new code touches hot paths or allocation-sensitive areas (streaming, per-token loops, batching), a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches must be written.
  - The evidence requires a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for hot or allocation-sensitive code and the claim restates that requirement, so it is sound.
- **PASS** The older suites in `src/Benchmarks/` are meant to move to `src/Core/Utilities/Continuum.Benchmarks` as they're touched.
  - The evidence says older suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched and the claim restates that intended move, so it is sound.
- **PASS** Benchmarks use `[MemoryDiagnoser]` + `[ShortRunJob]` to measure allocations empirically.
  - The evidence says to use [MemoryDiagnoser] plus [ShortRunJob] to measure allocations empirically and the claim restates that instruction, so it is sound.
- **PASS** The benchmark is committed alongside the code so that the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible and the claim restates that rule and its reason, so it is sound.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence says gut feel is not evidence and numbers are and the claim restates that principle, so it is sound.
- **PASS** A parameter must never be fitted on a metric that a weaker setting improves for free.
  - The evidence says never fit a parameter on a metric that a weaker setting improves for free and the claim restates that prohibition, so it is sound.
- **PASS** Recall rises monotonically as a retrieval threshold falls.
  - The evidence states recall rises monotonically as a retrieval threshold falls and the claim restates that behaviour, so it is sound.
- **FAIL** Fitting on recall alone drives the threshold until the gate stops firing, so the headline number improves while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence describes fitting on recall alone driving the threshold until the gate stops firing while the headline improves, which is a consequence rather than a must or must-never prescription.
- **PASS** A parameter must be fitted on a balanced objective of recall and correct abstention.
  - The evidence says to fit on a balanced objective of recall and correct abstention and the claim restates that requirement, so it is sound.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence says to apply a mechanism invariant as an admissibility filter over the parameter grid rather than judging cells by eye and the claim restates that requirement, so it is sound.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records that on 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units and the claim restates that decision, so it is sound.
- **PASS** As a judgement call, the top-scoring configuration rejected on 2026-09-21 would have been judged wrong.
  - The evidence says as a judgement call the rejected configuration would have been judged wrong and the claim restates that counterfactual about the decision, so it is sound.
- **PASS** The primary source must be read, not summarised.
  - The evidence says read the primary source and do not summarise it and the claim restates that requirement, so it is sound.
- **FAIL** A search summary is not a citation. — wrong kind (should be Definition)
  - The evidence states a search summary is not a citation, which defines the distinction rather than prescribing an action, so the claim is sound as a definition.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - The evidence records that on 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed and the claim restates that past fact, so it is sound.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - The evidence says after pdftotext -layout was installed the re-read overturned five claims including three about the activation spec and the claim restates that outcome, so it is sound.
- **FAIL** `pdftotext` is available and must be used to read papers. — not atomic
  - The evidence gives both that pdftotext is available and the instruction to use it, but the claim bundles that status fact with the obligation into one assertion.
- **PASS** If a paper is not already in `docs/research/`, it must be fetched with `curl -sk`.
  - The evidence says to curl -sk the paper if it is not already in docs/research/ and the claim restates that conditional instruction, so it is sound.
- **PASS** Where a source genuinely cannot be read, the claim is marked as secondary and the reason is said.
  - The evidence says to mark an unreadable source claim as secondary and say why and the claim restates that handling rule, so it is sound.
- **PASS** Marking an unreadable source's claim as secondary and saying why means the recheck list already exists when access arrives.
  - The evidence gives the recheck-list benefit as the reason for marking secondary and saying why and the claim states that purpose, so it is sound.
- **PASS** An example model's settings must never be quoted as an architecture default.
  - The evidence says never quote an example model settings as an architecture default and the claim restates that prohibition, so it is sound.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, `:lf 0.63`.
  - The evidence lists ACT-R tutorial model settings for :rt, :ans, and :lf and the claim restates that set, so it is sound.
- **PASS** The ACT-R architecture defaults are `0.0`, `nil` and `1.0`.
  - The evidence lists the ACT-R architecture defaults as 0.0, nil, and 1.0 and the claim restates that set, so it is sound.
- **PASS** Because secondary sources repeat the tutorial numbers as if they were canonical, the error propagates silently into constants that then get fitted around.
  - The evidence describes secondary sources repeating tutorial numbers as canonical and the error propagating silently into fitted constants and the claim restates that behaviour, so it is sound.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - The evidence says defaults come from the reference manual or the source and never from a worked example and the claim restates that rule, so it is sound.
- **PASS** An evaluation corpus may never contain documents describing the evaluation.
  - The evidence says an evaluation corpus may not contain documents describing the evaluation and the claim restates that prohibition, so it is sound.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the resulting inflation is invisible.
  - The evidence says design docs, result tables, and journal entries score as gold when searched and the inflation is invisible and the claim restates that mechanism, so it is sound.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - The evidence records that a results table in docs/research/memory/ overstated recall by 8 points for an entire session and the claim restates that past fact, so it is sound.
- **PASS** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list.
  - The evidence says hand-maintained exclusion lists do not work because the contaminating document is always written after the list and the claim restates that rule with its reason, so it is sound.
- **FAIL** The rule is enforced in code by failing the run if any corpus section mentions an arm or probe identifier. — not standalone
  - The evidence says to fail the run in code if a corpus section mentions an arm or probe identifier, but the claim refers only to “the rule” without naming the evaluation-corpus rule, so it is not standalone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** Relay uses two transports for ephemeral push notifications.
  - The evidence states there are two transports for ephemeral push notifications under the Relay heading and the claim asserts exactly that Relay uses two such transports.
- **FAIL** Both of Relay's transports for ephemeral push notifications broadcast the same `RelayEvent`. — wrong kind (should be Behaviour)
  - The evidence states both transports broadcast the same RelayEvent and the claim asserts that shared broadcast for Relay's transports, describing what the transports do.
- **PASS** Relay's Raw WebSocket transport, `ContinuumWebSocket<T>`, is client-agnostic, usable from Go, Rust and Python.
  - The evidence identifies the Raw WebSocket transport as ContinuumWebSocket<T> and describes it as client-agnostic for Go, Rust and Python, and the claim restates that identification and scope.
- **PASS** Relay's Raw WebSocket transport is implemented by `ContinuumWebSocket<T>`.
  - The evidence associates the Raw WebSocket transport with ContinuumWebSocket<T> in parentheses and the claim states that ContinuumWebSocket<T> implements it.
- **PASS** Relay's SignalR transport is convenient for .NET and JS clients via hub groups.
  - The evidence describes SignalR as convenient for .NET and JS via hub groups and the claim restates that convenience and hub-group mechanism for Relay's SignalR transport.
- **PASS** Relay's SignalR transport is implemented by the `RelayHub` hub.
  - The evidence associates the SignalR transport with RelayHub in parentheses and the claim states that RelayHub implements it.
- **FAIL** Relay provides best-effort delivery only. — wrong kind (should be Behaviour)
  - The evidence says Relay is best-effort and the claim restates that as best-effort delivery only, describing the guarantee Relay provides rather than imposing a must requirement.
- **FAIL** Durability comes from Redis Streams, which provides replay, and from Postgres, which holds the truth. — not standalone
  - The evidence attributes durability to Redis Streams for replay and Postgres for truth but the claim omits Relay as the subject whose durability is meant, so it is supported yet not fully standalone.
- **FAIL** Clients handle reconnection. — not standalone
  - The evidence says clients handle reconnection but the claim leaves clients unspecified as Relay clients, so it is supported yet not fully standalone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` is a single generic wrapper that lives in `Continuum.Sockets`.
  - The evidence states `ContinuumWebSocket<T>` is a single generic wrapper in `Continuum.Sockets` and the claim asserts exactly that form and location, so it is sound.
- **FAIL** In Continuum Engine, the first constructor parameter of `ContinuumWebSocket<T>` is always `ILogger<ContinuumWebSocket<T>>`. — wrong kind (should be Design)
  - The evidence states `ILogger<ContinuumWebSocket<T>>` is always the first constructor parameter and the claim asserts the same always-first ordering, so it is sound.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` uses `WebSocketStream` for all I/O.
  - The evidence instructs using `WebSocketStream` for all I/O and the claim asserts `ContinuumWebSocket<T>` uses it for all I/O, so it is sound.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` must never use manual `ArrayPool` buffering.
  - The evidence states there is no manual `ArrayPool` buffering and the claim asserts `ContinuumWebSocket<T>` must never use it, so it is sound.
- **FAIL** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are derived, not mutated. — wrong kind (should be Design)
  - The evidence states state properties are derived, not mutated, and the claim asserts the same derived-not-mutated character, so it is sound.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are `IsOpen`, `IsFaulted`, and `NeedsReconnecting`.
  - The evidence lists the state properties as `IsOpen`, `IsFaulted`, and `NeedsReconnecting` and the claim asserts exactly that list, so it is sound.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s `Closed` is defined as `Task.WhenAny(_readTask, _writeTask)`.
  - The evidence defines `Closed` as `Task.WhenAny(_readTask, _writeTask)` and the claim asserts exactly that definition, so it is sound.
- **PASS** In Continuum Engine, `ReconnectAsync(WebSocket)` swaps the socket and restarts the loops while preserving channel references.
  - The evidence states `ReconnectAsync(WebSocket)` swaps the socket, restarts the loops, and preserves channel references and the claim asserts all three effects, so it is sound.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` requires an explicit connect.
  - The evidence under the client-side heading states explicit connect and the claim asserts a client-side `ContinuumWebSocket<T>` requires an explicit connect, so it is sound.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` signals failure with `RelayDisconnectedException`.
  - The evidence states `RelayDisconnectedException` signals failure in the client-side context and the claim asserts a client-side `ContinuumWebSocket<T>` signals failure with it, so it is sound.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` never auto-connects.
  - The evidence under the client-side heading states no auto-connect and the claim asserts a client-side `ContinuumWebSocket<T>` never auto-connects, so it is sound.
- **PASS** In Continuum Engine, server-side `HandleConnectionAsync` holds the request open via `socket.Closed.WaitAsync(ct)`.
  - The evidence states server-side `HandleConnectionAsync` holds the request open via `socket.Closed.WaitAsync(ct)` and the claim asserts exactly that, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** Client-side relay consumption in Continuum Engine follows a three-phase lifecycle: Connect, then Run, then Dispose.
  - The evidence states the three-phase lifecycle Connect → Run → Dispose and the claim asserts exactly that ordered lifecycle for client-side relay consumption in Continuum Engine, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence states that Channel<T> bridges transport callbacks into async processing and the claim asserts the same bridging role in the same context, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, completion is determined by counting terminal events.
  - The evidence instructs counting terminal events to determine completion and the claim asserts that completion is determined that way, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, code must not wait for the channel or transport to close to determine completion.
  - The evidence says not to wait for channel/transport close and the claim asserts the corresponding prohibition on waiting for close to determine completion, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, the transport connection owner implements `IAsyncDisposable`.
  - The evidence states the transport connection owner implements IAsyncDisposable and the claim asserts only that implementation requirement, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, the connection and subscription are stored as fields on the transport connection owner.
  - The evidence instructs storing the connection and subscription as fields and the claim asserts exactly that storage arrangement on the transport connection owner, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`, so neither blocks the other.
  - The evidence states send and receive are fully decoupled via Task.WhenAll and neither blocks the other, and the claim asserts both the mechanism and the non-blocking consequence, so it is sound.
- **PASS** The reference for client-side relay consumption in Continuum Engine is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence gives InferenceSignalRDemo.cs as the reference and the claim asserts exactly that reference for client-side relay consumption, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, a signal name mismatch is silent and deadly.
  - The quoted heading states directly that a signal name mismatch is silent and deadly, and the claim adds only the section's Continuum Engine context.
- **PASS** The .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names.
  - The evidence states directly that the .NET SDK strips the Async suffix from [WorkflowSignal] method names, matching the claim without addition.
- **PASS** The method `SendPromptAsync` registers as the signal name `"SendPrompt"`.
  - The evidence states directly that SendPromptAsync registers as "SendPrompt", matching the claim exactly.
- **PASS** Calling `handle.SignalAsync("SendPromptAsync", ...)` delivers the signal, which the server accepts and shows in event history, but the signal is silently dropped because no handler matches.
  - The evidence describes the single wrong-name scenario as delivered, accepted, visible in history, and silently dropped because no handler matches, which the claim restates as one causal sequence.
- **PASS** A signal that is silently dropped produces no error, no log, and nothing else.
  - In the bullet's sequence, "No error, no log, nothing" refers to the silently dropped signal, which the claim identifies as its subject without adding strength.
- **PASS** The workflow sits on `WaitConditionAsync` forever after the signal is silently dropped.
  - The evidence states the workflow sits on WaitConditionAsync forever in the bullet following the dropped-signal description, supporting the claim's temporal placement without asserting an unstated cause.
- **PASS** In Continuum Engine, the same `Async`-suffix convention applies to queries as well as signals.
  - The evidence states the same convention applies to queries, and the preceding bullet establishes that convention for signals, supporting the claim's comparison.
- **PASS** The method `GetStateAsync` registers as the query name `"GetState"`.
  - The evidence states directly that GetStateAsync registers as "GetState", matching the claim exactly.
- **PASS** In Continuum Engine, developers always use constants for signal and query names.
  - The evidence gives the imperative rule "Always use constants for signal/query names," which the claim restates as a rule at the same strength.
- **PASS** In Continuum Engine, signal or query name strings must never be hardcoded at the call site.
  - The evidence states "Never hardcode signal or query name strings at the call site," matching the claim's must-never formulation.
- **PASS** In Continuum Engine, signal and query names are defined once in a constants class such as `ChatConstants` or `AgentConstants` and referenced everywhere.
  - The evidence says to define the names once in a constants class such as ChatConstants or AgentConstants and reference them everywhere, which the claim preserves including the examples.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence states directly that AddTemporalClient must use the two-arg (connectionString, namespace) overload and not the options-callback overload.
- **PASS** The hosted worker expects the client to be fully configured via the two-arg overload `(connectionString, namespace)` path.
  - The evidence says the hosted worker expects full configuration via "this path," whose antecedent in the bullet is the two-arg overload, which the claim names explicitly.
- **FAIL** The `AddTemporalClient` registration is implemented in `TemporalServiceExtensions.cs`. — unsupported, unfaithful
  - The quoted evidence only says "See TemporalServiceExtensions.cs"; it does not state that the AddTemporalClient registration is implemented in that file, so the claim adds an unsupported implementation location.
- **PASS** `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, won't crash the host on failure.
  - The evidence defines BackgroundServiceExceptionBehavior.Ignore in exactly the terms the claim uses, including hosted services and the Temporal worker not crashing the host.
- **PASS** Under `BackgroundServiceExceptionBehavior.Ignore`, errors from hosted services are only visible in logs.
  - In context, "Errors are only visible in logs" follows the statement about Ignore, supporting the claim's attribution of log-only visibility to that setting.
- **PASS** If the Worker starts but never processes workflows, check for silent connection errors.
  - The evidence gives the same conditional instruction to check for silent connection errors when the Worker starts but never processes workflows.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine debugging, decompose first and never guess.
  - The evidence states the heading 'Decompose first, guess never' and the claim restates that principle without adding conditions or strength.
- **PASS** In Continuum Engine, when something isn't working end-to-end, you must not keep restarting the full system hoping for different output.
  - The evidence prohibits keeping restarting the full system hoping for different output when something is not working end-to-end and the claim preserves that condition and prohibition.
- **PASS** In Continuum Engine debugging, write the smallest possible integration test that isolates the suspect layer.
  - The evidence directs writing the smallest possible integration test that isolates the suspect layer and the claim reproduces that directive exactly.
- **FAIL** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart. — wrong kind (should be Decision)
  - The evidence compares the 2-second test favourably with the 47th AppHost restart and the claim preserves that comparison as a choice between alternatives.
- **PASS** In Continuum Engine, an integration test harness exists and must be used: `Continuum.Integration.Tests`.
  - The evidence says the integration test harness exists and to use it and names Continuum.Integration.Tests, which the claim reproduces as an obligation.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - The evidence states Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure and the claim states only that design fact.
- **PASS** In Continuum Engine, write a focused test against the specific layer that is failing.
  - The evidence directs writing a focused test against the specific failing layer and the claim preserves that directive.
- **PASS** In Continuum Engine debugging, run the focused test.
  - The evidence's 'Run it' follows the instruction to write a focused test, so reading it in context supports running that focused test as claimed.
- **PASS** In Continuum Engine debugging, read the assertion failure after running the focused test.
  - The evidence places 'Read the assertion failure' after running the test, and the claim preserves that sequence without adding a new condition.
- **PASS** In Continuum Engine debugging, fix the code after reading the assertion failure.
  - The evidence places 'Fix the code' after reading the assertion failure, and the claim preserves that sequence without adding a new condition.
- **PASS** In Continuum Engine, when the workflow isn't processing, strip the stack: do not debug through Console → API → Temporal → Worker.
  - The evidence says to strip the stack and not debug through Console to API to Temporal to Worker when the workflow is not processing, which the claim preserves.
- **FAIL** In Continuum Engine, stripping the stack means connecting a `TemporalClient` directly, then starting, signalling and querying a workflow. — wrong kind (should be Definition)
  - The evidence lists connecting a TemporalClient directly then starting, signalling and querying a workflow, and the claim presents those steps as what stripping the stack means.
- **FAIL** If the direct `TemporalClient` start, signal and query works, the problem is upstream of the workflow in Continuum Engine. — wrong kind (should be Design)
  - The evidence says if the direct check works the problem is upstream, and the claim spells out the direct TemporalClient check and the workflow as the upstream reference.
- **FAIL** If the direct `TemporalClient` start, signal and query does not work, the problem is in the workflow. — wrong kind (should be Design)
  - The evidence says if the direct check does not work the problem is in the workflow, and the claim spells out that direct check without adding strength.
- **PASS** In Continuum Engine debugging, use binary search to find the fault rather than full-stack prayer.
  - The evidence contrasts binary search with full-stack prayer, and the claim presents binary search as the prescribed debugging method instead.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In the Continuum Engine, code follows the existing patterns.
  - The evidence states to follow existing patterns and the claim restates that as a Continuum Engine coding rule without adding anything.
- **PASS** In the Continuum Engine, code carries comments only when they explain non-obvious behavior.
  - The evidence allows comments only when they explain non-obvious behavior and the claim restates that restriction without strengthening it.
- **PASS** In the Continuum Engine, code uses primary constructors where the rest of the codebase does.
  - The evidence directs use of primary constructors where the codebase does and the claim preserves that conditional without adding a broader requirement.
- **PASS** In the Continuum Engine, ConfigureAwait(false) is used only in Core/.
  - The evidence places ConfigureAwait(false) in Core/ only and the claim restates that as use only in Core/.
- **FAIL** In the Continuum Engine, a comment is one line unless one line genuinely will not do, and a `<summary>` is usually enough. — not atomic
  - The evidence gives both the one-line limit and the usual sufficiency of <summary>, but the claim combines two distinct comment rules into one assertion.
- **PASS** In the Continuum Engine, a comment uses `<remarks>` only for a trap that will cost someone an afternoon.
  - The evidence reserves <remarks> for a trap that will cost someone an afternoon and the claim preserves that only-for condition.
- **PASS** In the Continuum Engine, code never records history such as "was X until <date>", "renamed from", or what the code used to be.
  - The evidence prohibits history examples such as was X until a date and renamed from and the claim restates that single prohibition with its examples.
- **PASS** In the Continuum Engine, git and the journal keep the history of what the code used to be, not the code.
  - The evidence identifies git and the journal as the place for history in the no-history context and the claim restates that allocation without adding a new requirement.
- **PASS** In the Continuum Engine, comments are never rationale essays that restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence prohibits rationale essays that restate design docs, re-argue decisions, or explain renames and the claim restates that single prohibition.
- **PASS** In the Continuum Engine, a comment links the doc when the reader needs it.
  - The evidence says to link the doc if the reader needs it and the claim restates that conditional directive.
- **PASS** In the Continuum Engine, a comment covers the trap, not the code.
  - The evidence states to comment the trap, not the code and the claim restates only that part without adding the separate say-nothing rule.
- **PASS** In the Continuum Engine, a comment says nothing when the line it describes reads plainly.
  - The evidence says to say nothing when the line reads plainly and the claim restates that condition directly.
- **PASS** In the Continuum Engine, `// Redis is the fast path` above a Redis call is noise.
  - The evidence calls the Redis fast-path comment above a Redis call noise and the claim restates that example exactly.
- **PASS** In the Continuum Engine, eight lines of doc comment on a `const string` is always wrong.
  - The evidence says eight lines of doc comment on a const string is always wrong and the claim preserves that example and its always qualifier.
- **PASS** In the Continuum Engine, a comment longer than the thing it describes is cut or moved to a doc.
  - The evidence says to cut or move a comment longer than the thing it describes to a doc and the claim restates both options.
- **PASS** In the Continuum Engine, braces are always used and never omitted.
  - The evidence requires braces and forbids omitting them and the claim restates that single formatting rule.
- **PASS** In the Continuum Engine, a single-line statement is written as `if (condition) { statement; }`.
  - The evidence gives the single-line if example with braces and the claim presents that example as the single-line format without changing it.
- **PASS** In the Continuum Engine, braces in a multi-line statement go on separate lines.
  - The evidence puts braces on separate lines for multi-line statements and the claim restates that placement rule.
- **PASS** In the Continuum Engine, `ILogger<T>` is always the first constructor or method parameter.
  - The evidence makes ILogger<T> always the first constructor or method parameter and the claim preserves that position and always qualifier.
- **PASS** In the Continuum Engine, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence places private static readonly string SQL fields directly above the first method using them and the claim restates that placement.
- **PASS** In the Continuum Engine, INSERT/UPDATE statements put one column per line, for clean diffs.
  - The evidence requires one column per line in INSERT and UPDATE for clean diffs and the claim preserves both the rule and its reason.
- **PASS** In the Continuum Engine, explicit anonymous types are used for Dapper binding.
  - The evidence requires explicit anonymous types for Dapper binding and the claim restates that requirement without adding the separate records prohibition.
- **PASS** In the Continuum Engine, records and DTOs are never passed directly for Dapper binding.
  - The evidence forbids passing records or DTOs directly for Dapper binding and the claim restates that prohibition.
- **PASS** In the Continuum Engine, constructor parameters for Dapper mapping are named `{Property}Json` and typed `string?`.
  - The evidence specifies constructor parameters named with the Json suffix and typed string? for Dapper mapping and the claim restates that single parameter specification.
- **PASS** In the Continuum Engine, the computed typed properties deserialize once, at construction.
  - The evidence says computed typed properties deserialize once at construction and the claim restates that timing and count exactly.
- **PASS** In the Continuum Engine, SQL aliases a JSONB column with the Json suffix, for example `metadata AS MetadataJson`.
  - The evidence gives metadata AS MetadataJson as the SQL alias example and the claim describes that as the Json-suffix alias pattern without adding a different example.
- **PASS** In the Continuum Engine, writes bind back to the column name.
  - The evidence says writes bind back to the column name and the claim restates that write behavior directly.
- **PASS** In the Continuum Engine, the repo never touches `System.Text.Json`.
  - The evidence says the repo never touches System.Text.Json and the claim restates that prohibition directly.
- **PASS** In the Continuum Engine, caching is extracted into reusable `static` helpers with `<T>`.
  - The evidence extracts caching into reusable static helpers with <T> and the claim restates that design choice directly.
- **PASS** In the Continuum Engine, caching is best-effort and returns null on read failure.
  - The evidence lists best-effort handling with null on read failure and the claim asserts exactly that read-failure combination.
- **FAIL** In the Continuum Engine, caching swallows a write failure and logs warnings. — not atomic
  - The evidence lists both swallowing write failures and logging warnings, but the claim combines two separate failure-handling behaviors into one assertion.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** In Continuum Engine, tests use xUnit v3 with the ValueTask-based IAsyncLifetime.
  - The evidence lists xUnit v3 and ValueTask-based IAsyncLifetime, and the claim restates that test stack without adding anything.
- **PASS** In Continuum Engine, collection-scoped fixtures are provided via ICollectionFixture<T>.
  - The evidence gives collection-scoped fixtures via ICollectionFixture<T>, and the claim states the same mechanism.
- **PASS** In Continuum Engine, tests never use t.Run() compound tests.
  - The evidence says no t.Run() compound tests, and the claim restates that prohibition as never using them.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence states unit tests live with their project, and the claim repeats that placement rule.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests project in the same folder.
  - The evidence states a Continuum.Foo project gets a sibling Continuum.Foo.Tests in the same folder, and the claim repeats that rule.
- **PASS** In Continuum Engine, a test assembly's reference graph is kept as narrow as the project it covers, because a unit test project that pulls in half the solution has stopped being a unit test.
  - The evidence requires keeping the reference graph as narrow as the covered project and explains that pulling in half the solution stops being a unit test, and the claim preserves both parts.
- **PASS** In Continuum Engine, keeping unit tests with their projects is deliberate, because consolidating unit tests caused assembly overreach.
  - The evidence says keeping tests with their projects is deliberate because consolidating them caused assembly overreach, and the claim captures that deliberate choice.
- **PASS** In Continuum Engine, assembly overreach meant one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot.
  - The evidence defines the overreach as one test project transitively referencing everything so a change anywhere rebuilt and re-ran the lot, and the claim restates that effect.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, in src/Aspire/.
  - The evidence states integration tests live in Continuum.Integration.Tests in src/Aspire/, and the claim repeats that placement.
- **PASS** In Continuum Engine, integration tests are one project with one PlatformFixture and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence gives one project, one PlatformFixture and one Aspire boot so containers start once rather than once per assembly, and the claim restates that consolidation.
- **FAIL** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")]. — wrong kind (should be Design)
  - The evidence says to share the PlatformFixture via the Platform collection, and the claim states that sharing mechanism, which describes how it works.
- **FAIL** In Continuum Engine, integration tests require Docker. — wrong kind (should be Design)
  - The evidence says integration tests require Docker, and the claim states that dependency, which describes what they depend on.
- **PASS** In Continuum Engine, Continuum.Integration.Tests is organised into Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/ and Services/ folders.
  - The evidence lists Infrastructure/ with fixtures, credentials and null doubles plus Repos/, Clients/ and Services/, and the claim repeats that folder structure.
- **PASS** In Continuum Engine, the dividing line is Docker, not layer: a test that needs a live container is an integration test and belongs in the consolidated project.
  - The evidence makes Docker not layer the dividing line and puts live-container tests in the consolidated project, and the claim preserves both parts.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence says a test running on NSubstitute mocks alone belongs next to its project, and the claim repeats that placement rule.
- **PASS** In Continuum Engine, Continuum.Models.Tests is the one exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence makes Continuum.Models.Tests the one exception holding every model test because all model code is one project, and the claim repeats that exception and reason.
- **PASS** Continuum.Models.Tests' store tests need only Postgres, so they run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection.
  - The evidence says store tests need only Postgres and run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection, and the claim states the same arrangement.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence puts tests driving hosts or Temporal, such as extraction or agent end-to-end tests, in Continuum.Integration.Tests, and the claim repeats that rule.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence states a test that needs a model loads nothing itself under LOCAL_LLM U13, and the claim repeats that rule with its reference.
- **FAIL** In Continuum Engine, such a test checks the model is loaded and calls Assert.Skip naming the profile to load when it isn't. — not standalone
  - The evidence gives checking that the model is loaded and calling Assert.Skip naming the profile when it is not, but the claim refers only to such a test without naming the model-needing test subject on its own.
- **PASS** In Continuum Engine, a test calls Assert.Skip when its model is not loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently.
  - The evidence gives calling Assert.Skip when the model is not loaded because LM Studio returns whatever is loaded and a missing model would otherwise pass silently, and the claim preserves that rule and reason.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **PASS** In the Continuum Engine benchmarks extraction corpus, the `_ref/` directory contains upstream reference repos.
  - The evidence states that `_ref/` contains upstream reference repos, and the claim asserts only that containment with full context.
- **PASS** In the Continuum Engine benchmarks extraction corpus, the upstream reference repos in `_ref/` are synchronized via `scripts/sync-refs.ps1`.
  - The evidence states the repos are synchronized via the sync script, and the claim asserts exactly that mechanism.
- **PASS** In the Continuum Engine benchmarks extraction corpus, files under `_ref/` must never be modified, because the upstream reference repos are read-only reference material.
  - The evidence states the material is read-only and says not to modify files under `_ref/`, and the claim states that prohibition with its read-only reason.
- **PASS** The upstream reference repos under `_ref/` are read-only reference material.
  - The evidence describes the material as read-only reference material, and the claim states that characterization for the repos under `_ref/` without adding conditions.
- **PASS** The full list of reference repos in `_ref/` and their upstream sources is documented in `docs/REFS.md`.
  - The evidence points to the REFS document for the full list and upstream sources, and the claim asserts that the document provides both.

