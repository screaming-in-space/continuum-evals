# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **PASS** The laws of the Context Store consist of one governing spirit and four mechanical invariants.
  - The evidence states one governing spirit and four mechanical invariants and the claim restates that composition for the laws of the Context Store without adding anything.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence states that the laws are ordered by precedence and the claim asserts only that ordering for the laws of the Context Store.
- **FAIL** Each law of the Context Store is subordinate to the law above it and is meaningless without that law above it. — not atomic
  - The evidence gives both subordination to the law above and meaninglessness without it, but the claim bundles those two distinct relational assertions into one claim.
- **PASS** Law Zero is not one of the four mechanical invariants of the laws of the Context Store.
  - The evidence says Law Zero is not one of them and the claim identifies that set as the four mechanical invariants from the preceding sentence without adding anything beyond the section.
- **PASS** Law Zero governs where the other laws of the Context Store are silent.
  - The evidence says Law Zero governs where they are silent and the claim restates that governance as applying where the other laws of the Context Store are silent.
- **PASS** The status of the laws of the Context Store is Proposed.
  - The evidence header gives the status as Proposed and the claim asserts only that status for the laws of the Context Store.
- **PASS** The laws of the Context Store constrain schema, repository, service, retrieval and agent tooling.
  - The evidence lists the constraints as schema, repository, service, retrieval and agent tooling and the claim restates that list exactly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **PASS** A ranking system that weights by authority can be captured.
  - The evidence states that an authority-weighted ranking system can be captured and the claim repeats exactly that assertion without adding anything.
- **PASS** The party most able to capture a ranking system that weights by authority is whoever operates it.
  - The evidence states that whoever operates the system is the party most able to capture it and the claim repeats that identification without adding anything.
- **PASS** Laws are used rather than principles for the Context Store because guidance does not survive capture, while invariants enforced in code might.
  - The section heading frames laws versus principles for the Context Store and the evidence gives the capture-survival reason, which the claim combines as the decision and its rationale.
- **PASS** Guidance does not survive capture, but invariants enforced in code might.
  - The evidence states that guidance does not survive capture while invariants enforced in code might and the claim repeats that contrast without strengthening it.
- **PASS** The critical constraint on drafting the Context Store's laws is that a law must be mechanically checkable.
  - The evidence calls mechanical checkability the critical drafting constraint and states that a law must have it, which the claim repeats with the Context Store subject resolved.
- **PASS** In the Context Store, "Do not allow false claims to dominate" is unenforceable because nothing there can adjudicate truth.
  - The evidence calls the quoted formulation unenforceable because nothing there can adjudicate truth and the claim repeats both the judgement and its reason.
- **PASS** In the Context Store, "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence identifies the quoted formulation as a predicate over a query plan and the claim repeats that classification with the Context Store subject resolved.
- **PASS** The Context Store's laws do not protect truth.
  - The evidence states that the laws do not protect truth and the claim repeats that negative purpose without adding anything.
- **PASS** The Context Store's laws protect the process by which a store can be corrected.
  - The evidence states that the laws protect the correction process for a store and the claim repeats that purpose without adding anything.
- **PASS** Nothing below the "Why laws rather than principles" heading in CONTEXT_LAWS.md asserts that anything is true.
  - The evidence states that nothing below asserts that anything is true and the claim repeats that statement with the heading and file from the section context as its location.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The clauses "Be truthful." and "Do no evil." are unusable as written not because they are vague but because they are levers. — wrong kind (should be Design)
  - The evidence states the two clauses are unusable as written because they are levers rather than vague, and the claim restates that mechanism without adding an imperative, so it is sound but describes a mechanism rather than a rule.
- **PASS** The force of lever clauses like "Be truthful." and "Do no evil." depends entirely on who defines the words.
  - The evidence states their force depends entirely on who defines the words, and the claim restates that dependence for the two named clauses, so it is sound.
- **PASS** Redefining a word is far cheaper than changing code, so a lever clause's force can be shifted by redefining its words.
  - The evidence links dependence on definitions with redefinition being cheaper than code change, and the claim restates that link as redefinition shifting force, so it is sound.
- **PASS** A spirit clause launders whatever the current definition happens to be.
  - The evidence states a spirit clause launders whatever the current definition happens to be, and the claim restates that effect, so it is sound.
- **FAIL** "We comply with Law Zero" becomes unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence states the compliance claim becomes unfalsifiable when the audited party controls the definition, and the claim restates that effect rather than imposing a must-never rule, so it is sound as a behaviour claim.
- **PASS** "Don't be evil" failed for years before it was removed, while it meant whatever its author said it meant.
  - The evidence states Don't be evil failed for years before removal while meaning whatever its author said, and the claim restates that timing and meaning, so it is sound.
- **PASS** When a definition is made to close on itself, such as "good is what we do, and we do good", the principle is not merely weak but actively providing cover.
  - The evidence states a self-closing definition makes a principle not merely weak but actively providing cover, and the claim restates that conditional effect, so it is sound.
- **PASS** Law Zero is deliberately not a claim about truth or goodness.
  - The evidence states Law Zero is deliberately not a claim about truth or goodness, and the claim restates that deliberate exclusion, so it is sound.
- **PASS** Law Zero is a correspondence property: does what the system shows match what the system holds?
  - The evidence defines Law Zero as a correspondence property asking whether what the system shows matches what it holds, and the claim restates that definition, so it is sound.
- **PASS** Law Zero's correspondence property checks whether what the system shows matches what the system holds.
  - The evidence gives the correspondence property as whether what the system shows matches what it holds, and the claim restates that test declaratively, so it is sound.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides, what the system shows and what the system holds, are inspectable.
  - The evidence states the property is much harder to redefine because both sides are inspectable, and the claim names those sides from the preceding definition, so it is sound.
- **FAIL** The Context Store misrepresents a claim when it holds a claim with one corroborating author and thin activation and the interface presents it as settled, whether or not the claim is true and whether or not anyone agrees about what "truth" means. — wrong kind (should be Definition)
  - The evidence gives the thin single-author claim presented as settled as misrepresentation regardless of truth or agreement about truth, and the claim restates that conditional definition, so it is sound.
- **PASS** Nobody has to adjudicate the world in order to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence states nobody has to adjudicate the world to adjudicate the mismatch, and the claim restates that by naming the shows-versus-holds mismatch, so it is sound.
- **PASS** The narrowing of Law Zero costs reach and buys teeth.
  - The evidence states the narrowing costs reach and buys teeth, and the claim restates that trade-off, so it is sound.
- **FAIL** Law Zero says nothing about whether the Context Store's contents are good. — wrong kind (should be Definition)
  - The evidence states Law Zero says nothing about whether the store's contents are good, and the claim restates that scope exclusion rather than an imperative, so it is sound as a definition of scope.
- **PASS** Law Zero says only that the Context Store may not lie about itself.
  - The evidence states Law Zero says only that the store may not lie about itself, and the claim restates that sole prohibition, so it is sound.
- **PASS** In the Context Store's Law Zero, the interface must not present a thin retrieval as a confident one.
  - The evidence lists do not present a thin retrieval as a confident one, and the claim restates that prohibition for the interface under Law Zero, so it is sound.
- **PASS** In the Context Store's Law Zero, the interface must not smooth away uncertainty because the interface looks better without it.
  - The evidence lists do not smooth away uncertainty because the interface looks better without it, and the claim restates that prohibition with its stated motive, so it is sound.
- **PASS** In the Context Store's Law Zero, the system says "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence lists saying I do not recall anything relevant rather than filling with the least-irrelevant thing to hand, and the claim restates that prescribed alternative, so it is sound.
- **PASS** A system that cannot express ignorance will confabulate.
  - The evidence states a system that cannot express ignorance will confabulate, and the claim restates that causal behaviour, so it is sound.
- **PASS** In the Context Store's Law Zero, the system shows the reasoning when asked, including when the reasoning is unflattering.
  - The evidence lists showing the reasoning when asked including when it is unflattering, and the claim restates that requirement, so it is sound.
- **PASS** In the Context Store's Law Zero, the interface must not imply more corroboration, more authority, or more currency than the record supports.
  - The evidence lists do not imply more corroboration authority or currency than the record supports, and the claim restates that prohibition, so it is sound.
- **FAIL** The Context Store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence states a store can be wrong about the world and still be truthful, and the claim restates that criterion for truthfulness rather than an imperative, so it is sound.
- **FAIL** The Context Store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence states a store cannot be truthful while misrepresenting what it holds, and the claim restates that criterion for truthfulness rather than a direct imperative, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **PASS** Asimov's Zeroth Law protects humanity above protecting any individual.
  - The evidence defines Asimov's Zeroth Law as protecting humanity above any individual, and the claim repeats that definition without addition.
- **FAIL** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good. — not atomic
  - The evidence states both that the Zeroth Law was added as an upgrade and that it promptly licensed harm, but the claim bundles those distinct historical and effect assertions into one claim.
- **PASS** A spirit that can override rules is not a spirit.
  - The evidence states verbatim that a spirit that can override rules is not a spirit, and the claim repeats that statement.
- **PASS** A spirit that can override rules is a rule with unbounded scope, not a spirit.
  - The evidence context classifies an overriding spirit as a rule with unbounded scope rather than a spirit, and the claim restates that classification.
- **PASS** A spirit that can override rules, being a rule with unbounded scope, will be used to justify anything.
  - The evidence says an overriding spirit is a rule with unbounded scope that will be used to justify anything, and the claim makes that prediction about such a spirit.
- **PASS** The Context Store's four laws are binding.
  - The evidence states that the four laws are binding, and the claim restates that with the Context Store context supplied by the section.
- **PASS** Law Zero never authorises breaking one of the Context Store's four binding laws.
  - The evidence states that Law Zero never authorises breaking one in the bullet about the four laws, and the claim expands that antecedent explicitly.
- **PASS** Law Zero governs the space the Context Store's four laws do not reach.
  - The evidence states that Law Zero governs the space the laws do not reach, and the claim restates that scope with the Context Store's four laws specified.
- **PASS** When the spirit seems to require violating a Context Store law, that is a signal that the law is wrong.
  - The evidence states that an apparent requirement by the spirit to violate a law signals that the law is wrong, and the claim repeats only that diagnostic part.
- **PASS** A law the spirit seems to require violating should be amended deliberately and in the open, never circumvented in the name of a higher good.
  - The evidence prescribes amending such a law deliberately and in the open while prohibiting circumvention in the name of a higher good, and the claim repeats that prescription.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the Context Store's First Law, no claim may be destroyed or altered.
  - The evidence states no claim may be destroyed or altered and the claim repeats that First Law prohibition without addition, so it is sound.
- **PASS** Under the Context Store's First Law, a claim may only be superseded by another claim.
  - The evidence states a claim may only be superseded by another claim and the claim asserts exactly that restriction, so it is sound.
- **PASS** Under the Context Store's First Law, the superseded claim remains queryable forever.
  - The evidence states the superseded claim remains queryable forever and the claim asserts exactly that permanence, so it is sound.
- **PASS** Under the Context Store's First Law, everything else depends on the record existing.
  - The evidence states everything else depends on the record existing and the claim presents that dependence as the First Law's purpose without addition, so it is sound.
- **PASS** Under the Context Store's First Law, append-only context_lineage enforces the First Law.
  - The evidence lists append-only context_lineage under Enforced by and the claim asserts that mechanism enforces the First Law, so it is sound.
- **PASS** Under the Context Store's First Law, the append-only context_lineage enforcement is located in 012_create-context-lineage.sql.
  - The evidence gives 012_create-context-lineage.sql as the Where entry for append-only context_lineage and the claim asserts that location, so it is sound.
- **PASS** Under the Context Store's First Law, re-ingest uses supersede-and-insert, never update-in-place.
  - The evidence states supersede-and-insert on re-ingest and never update-in-place and the claim repeats that rule, so it is sound.
- **PASS** Under the Context Store's First Law, the supersede-and-insert rule is implemented in ContextRepo.ReplaceSourceAsync.
  - The evidence gives ContextRepo.ReplaceSourceAsync as the Where entry for supersede-and-insert and the claim asserts that implementation location, so it is sound.
- **PASS** Under the Context Store's First Law, decay is computed at query time, never written back.
  - The evidence states decay is computed at query time and never written back and the claim repeats that rule, so it is sound.
- **PASS** Under the Context Store's First Law, the query-time-decay rule is documented in 04_ACTIVATION B_i.
  - The evidence gives 04_ACTIVATION B_i as the Where entry for query-time decay and the claim asserts that documentation location, so it is sound.
- **PASS** Under the Context Store's First Law, no DELETE path is allowed outside the GDPR user cascade.
  - The evidence states there is no DELETE path outside the GDPR user cascade and the claim asserts that prohibition with its exception, so it is sound.
- **PASS** Under the Context Store's First Law, the no-DELETE rule is defined in IContextRepo.
  - The evidence gives IContextRepo as the Where entry for the no-DELETE restriction and the claim asserts that defining location, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law of Contestability as first drafted covered only contradiction, and that is not enough.
  - The evidence states that the first draft covered only contradiction and that this was not enough, which the claim repeats as one assessment of that draft.
- **PASS** Under the Third Law of Contestability, consensus means several independent authors, grounded in sources, exercised in use.
  - The evidence defines consensus as several independent authors, grounded in sources, exercised in use, and the claim reproduces that definition under the Third Law.
- **PASS** Under the Third Law of Contestability, unexamined means one person said it once and nobody ever checked.
  - The evidence defines unexamined as one person said it once and nobody ever checked, and the claim reproduces that definition under the Third Law.
- **PASS** Consensus and unexamined are opposite epistemic situations and are indistinguishable if the only thing surfaced is conflict.
  - The evidence states that consensus and unexamined are opposite epistemic situations indistinguishable when only conflict is surfaced, and the claim reproduces that working of conflict-only surfacing.
- **FAIL** The indistinguishability of consensus and unexamined when only conflict is surfaced is the ordinary confusion between absence of evidence and evidence of absence. — wrong kind (should be Definition)
  - The evidence identifies that situation as the ordinary confusion between absence of evidence and evidence of absence, and the claim restates the identification as a definition of the confusion.
- **PASS** A Context Store that only flags disagreement will reliably present an unexamined case as if it were the consensus case.
  - The evidence says a store that only flags disagreement will reliably present the second case as if it were the first, and the claim correctly expands the second case to unexamined and the first to consensus.
- **PASS** R7 requires that concreteness be reported, not assumed.
  - The evidence heading states R7 as concreteness being reported, not assumed, and the claim restates that as a requirement without adding conditions.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, and never exercised.
  - The evidence states every result carries the listed deficits under R7, and the claim reproduces the complete list without alteration.
- **PASS** Under R7, the deficits a result carries are reported as disclosure, not as a score to be optimised.
  - The evidence contrasts reporting as disclosure with reporting as a score to be optimised, and the claim applies that contrast to the deficits under R7 in context.
- **PASS** R7's reporting of concreteness is not an additional feature bolted onto Law Zero; it is Law Zero.
  - The evidence states this is not an additional feature bolted onto Law Zero but is Law Zero, and the claim reproduces that structural identity.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit forbids.
  - The evidence states presenting a thin, unexamined claim with corroborated-level confidence misrepresents what the store holds and is what the spirit forbids, and the claim reproduces it in substance.
- **FAIL** Covering contradiction alone was an under-implementation of a rule already stated. — not standalone
  - The evidence states covering contradiction alone was an under-implementation of a rule already stated, but the claim retains that fragment without naming the law or rule, so it cannot be read alone.

**Missed**
- An uncontested claim may be either consensus or unexamined.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the store, not everything is equally replaceable.
  - The evidence directly states that not everything in the store is equally replaceable, and the claim asserts only that fact.
- **PASS** In the store, the Four Laws treat all content as if it were equally replaceable.
  - The evidence says the Four Laws treat it as if it were equally replaceable, and the claim paraphrases that treatment as applying to all content.
- **PASS** In the store, content is divided into three tiers by what survives a rebuild.
  - The evidence introduces three tiers by what survives a rebuild, and the claim states the same division.
- **PASS** In the store's tiering, the Derived tier holds entries and corpus chunked from an ingested document.
  - The table gives the Derived example as entries and corpus chunked from an ingested document, and the claim reproduces that example as what the tier holds.
- **PASS** In the store's tiering, Derived content is reproducible: re-ingest the document.
  - The table marks Derived as reproducible by re-ingesting the document, and the claim states the same reproducibility and method.
- **PASS** In the store's tiering, the Witnessed tier holds a claim extracted from a conversation or a directly typed assertion.
  - The table gives the Witnessed example as a claim from a conversation or a directly typed assertion, and the claim reproduces that example.
- **PASS** In the store's tiering, Witnessed content is not reproducible, because the moment happened once.
  - The table marks Witnessed as not reproducible because the moment happened once, and the claim states the same status and reason.
- **PASS** In the store's tiering, the Adjudicated tier holds adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong".
  - The table lists the Adjudicated examples as the four quoted judgements, and the claim reproduces them with 'such as'.
- **PASS** In the store's tiering, Adjudicated content is never reproducible, because it is human judgement.
  - The table marks Adjudicated as never reproducible because it is human judgement, and the claim states the same status and reason.
- **PASS** Derived content is cheap.
  - The evidence directly states that derived content is cheap, and the claim asserts only that.
- **PASS** Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence says to purge and rebuild whenever chunking improves, extraction changes, or a bad ingest contaminates the store, and the claim states those same triggers.
- **PASS** Derived content may be purged and rebuilt freely.
  - The evidence says you should be able to purge and rebuild freely, and the claim states the same free purge and rebuild.
- **FAIL** Adjudications are the opposite of derived content: they are not cheap and not regenerable. — unsupported, unfaithful, not atomic
  - The quoted evidence only says adjudications are the opposite, without stating that they are not cheap and not regenerable, and the claim adds those two distinct negations.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence first defines adjudications as the accumulated output of the neuromancer doing the one job nothing else can do, and the claim reproduces that clause.
- **PASS** Nothing regenerates adjudications.
  - The evidence states that nothing regenerates them, and the claim states the same fact about adjudications.
- **PASS** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system.
  - The evidence says storing them in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing, and the claim reproduces that consequence.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`.
  - The evidence says they live apart in `context_adjudications`, and the claim states the same separation and location.
- **PASS** The `context_adjudications` table is append-only.
  - The evidence describes `context_adjudications` as append-only, and the claim states only that property.
- **PASS** The `context_adjudications` table is outside the purge path.
  - The evidence describes `context_adjudications` as outside the purge path, and the claim states only that placement.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new `entry_id` values.
  - The evidence states that a purge-and-rebuild mints new entry_id values and the claim asserts only that same minting behaviour.
- **PASS** In the adjudication record, any judgement referencing an `entry_id` dangles after a purge-and-rebuild mints new `entry_id` values.
  - The evidence states that a purge-and-rebuild mints new entry_id values so any judgement referencing one dangles and the claim restates that conditional dangling in full.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence names content hash plus source path plus section path as the adjudication anchor and the claim asserts exactly that anchoring design.
- **PASS** Adjudications anchor on content hash plus source path plus section path because that identity is reproduced by a rebuild when the underlying material is unchanged.
  - The evidence presents the anchor as identity a rebuild reproduces when material is unchanged, and the claim gives that reproducibility as the anchoring reason.
- **FAIL** A rebuild reproduces that anchor identity when the underlying material is unchanged. — not standalone
  - The evidence says the anchor identity is reproduced by a rebuild when material is unchanged, but the claim refers to it only as 'that anchor identity' without naming its components.
- **PASS** When the underlying material has changed, an adjudication's anchor fails to resolve, loudly.
  - The evidence says the anchor fails to resolve loudly when material has changed and the claim asserts exactly that behaviour with its condition.
- **PASS** In the adjudication record, an anchor that fails to resolve loudly when the material has changed is correct rather than unfortunate.
  - In context the evidence's 'that' refers to the loud failure when material has changed, and the claim states that failure is correct rather than unfortunate.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph.
  - The evidence states a neuromancer's judgement does not automatically transfer to a rewritten paragraph and the claim asserts only that non-transfer.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated, or introduced something new.
  - The evidence gives non-transfer and the reason that a rewrite may fix the adjudicated issue or introduce something new, and the claim combines that assertion with its reason.
- **PASS** A dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it".
  - The evidence states a dangling adjudication becomes a queue item with that exact wording and the claim asserts only that conversion.
- **PASS** In the adjudication record, turning a dangling adjudication into a queue item that says the judgement has lost its target and must be re-examined is the honest outcome.
  - The evidence states the dangling adjudication becomes a queue item reading re-examine it and calls that the honest outcome, and the claim restates the queue instruction and evaluation.
- **FAIL** In the adjudication record, silently re-applying a dangling adjudication would be fabrication, so it is never done silently. — unsupported, unfaithful
  - The evidence says silently re-applying would be fabrication, but it does not state that silent re-application is never done, so the claim adds an unsupported absolute prohibition.
- **FAIL** In the adjudication record, silently dropping a dangling adjudication would be loss, so it is never dropped silently. — unsupported, unfaithful
  - The evidence says silently dropping would be loss, but it does not state that silent dropping is never done, so the claim adds an unsupported absolute prohibition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **PASS** In Tier 2 of the Context Store's enforcement, "ethics linter" is the wrong name because the moment a tool claims to encode morality, whoever controls that encoding controls what counts as moral.
  - The evidence states that "ethics linter" is the wrong name and that whoever controls a morality encoding controls what counts as moral, and the claim repeats that naming decision and its reason for Tier 2, so it is sound.
- **FAIL** Naming Tier 2 an ethics linter would ship the redefinition attack from "Why this is narrow" as a NuGet package given the authority of a build error. — wrong kind (should be Decision)
  - The evidence links the morality-encoding move to the redefinition attack shipped as a NuGet package with build-error authority, and the claim restates that naming consequence, so it is sound.
- **PASS** A linter does not determine correctness; a linter detects patterns known to precede defects.
  - The evidence defines a linter as not determining correctness but detecting patterns known to precede defects, and the claim repeats both parts of that definition, so it is sound.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - The evidence gives heuristic, false-positive-prone, and suppressible as linter characteristics in the section context, and the claim attributes those same three qualities to a linter's detection, so it is sound.
- **FAIL** A linter never says the code is good; a linter only says that something smells. — wrong kind (should be Behaviour)
  - The evidence states that a linter never says the code is good and only says that something smells, and the claim repeats that never-and-only posture, so it is sound.
- **PASS** In Tier 2 of the Context Store's enforcement, a linter's posture of never calling code good and only reporting that something smells is exactly the right epistemic posture.
  - The evidence calls the preceding linter posture exactly the right epistemic posture here, and the claim names Tier 2 and expands that posture with the never-good and only-smells qualification, so it is sound.
- **PASS** Tier 2 of the Context Store's enforcement is `Continuum.Analyzers`, which checks Law violations rather than virtue.
  - The evidence names Continuum.Analyzers as checking Law violations rather than virtue, and the claim repeats that identity and function for Tier 2, so it is sound.
- **PASS** CTX0001 detects a `DELETE` against a `continuum.context_*` table outside the cascade, and it maps to the First Law.
  - The evidence table row gives CTX0001 as a DELETE against a continuum.context_* table outside the cascade mapped to the First Law, and the claim repeats the detection and mapping, so it is sound.
- **PASS** CTX0002 detects an `UPDATE` against `context_lineage`, and it maps to the First Law, because `context_lineage` is append-only.
  - The evidence row gives CTX0002 as an UPDATE against context_lineage mapped to the First Law with the append-only note, and the claim repeats the detection, mapping, and reason, so it is sound.
- **PASS** The `context_lineage` table is append-only.
  - The evidence row states that the context_lineage table is append-only, and the claim repeats that table property alone, so it is sound.
- **PASS** CTX0003 detects a decayed or computed activation value written to a column, and it maps to the First Law.
  - The evidence row gives CTX0003 as a decayed or computed activation value written to a column mapped to the First Law, and the claim repeats the detection and mapping, so it is sound.
- **PASS** CTX0004 detects activation computed without a floor term, and it maps to the Second Law.
  - The evidence row gives CTX0004 as activation computed without a floor term mapped to the Second Law, and the claim repeats the detection and mapping, so it is sound.
- **PASS** CTX0005 detects candidate filtering before scoring, and it maps to the Second Law.
  - The evidence row gives CTX0005 as candidate filtering before scoring mapped to the Second Law, and the claim repeats the detection and mapping while omitting only the anti-pattern label, so it is sound.
- **PASS** The cascade anti-pattern is candidate filtering before scoring.
  - The evidence row equates candidate filtering before scoring with the cascade anti-pattern, and the claim states that definition, so it is sound.
- **PASS** CTX0006 detects a `RecallResult` consumed for `.Included` alone with disclosure fields discarded, and it maps to the Third and Zero Laws.
  - The evidence row gives CTX0006 as a RecallResult consumed for .Included alone with disclosure fields discarded mapped to Third / Zero, and the claim repeats the detection and mapping, so it is sound.
- **PASS** CTX0007 detects rendering an entry without its `ConcretenessDeficit` flags, and it maps to the Third Law.
  - The evidence row gives CTX0007 as rendering an entry without its ConcretenessDeficit flags mapped to the Third Law, and the claim repeats the detection and mapping, so it is sound.
- **PASS** CTX0008 detects a write path producing no lineage row, and it maps to the Fourth Law.
  - The evidence row gives CTX0008 as a write path producing no lineage row mapped to the Fourth Law, and the claim repeats the detection and mapping, so it is sound.
- **PASS** CTX0006 is the candidate diagnostic closest to catching a Law Zero violation mechanically.
  - The evidence states that CTX0006 is the one closest to catching a Law Zero violation mechanically, and the claim repeats that superlative for the candidate diagnostic, so it is sound.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor. — wrong kind (should be Behaviour)
  - The evidence states that the disclosure existing does nothing if every caller drops it on the floor, and the claim repeats that conditional, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Under the Context Store's threat model, which parties are hard to tamper with is an answer that is changing.
  - The evidence says which currently hard-to-tamper parties are an answer that is changing and the claim restates that changing answer for the Context Store threat model soundly.
- **PASS** Today the reasoner in the Context Store is a partial check.
  - The evidence states today the reasoner is a partial check and the claim asserts exactly that with the Context Store qualifier.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence states a hosted frontier model is a party the operator cannot silently modify and the claim asserts exactly that property.
- **PASS** If the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence gives the conditional that a model, when the store is captured but it is not, can decline unsupported assertions or flag one-sided context and the claim restates that behaviour soundly.
- **PASS** The separation of powers between a captured store and an uncaptured model is genuine, if accidental.
  - The evidence calls the resulting separation of powers genuine if accidental and the claim restates that assessment for a captured store and uncaptured model soundly.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence says the partial-check status is temporary and the claim attaches that temporariness to the reasoner being a partial check soundly.
- **PASS** Today local models are already viable as the reasoner in the Context Store.
  - The evidence says local models are already viable here and the claim asserts that viability today as the Context Store reasoner soundly.
- **PASS** LM Studio is the default provider for the Context Store.
  - The evidence parenthetically identifies LM Studio as the default provider here and the claim asserts that default-provider role for the Context Store soundly.
- **PASS** Local models are expected to get only easier to run well.
  - The evidence says local models will only get easier to run well and the claim restates that trajectory as an expectation soundly.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence lists fine-tuning, system-prompting, or weight-editing a locally-run model to confabulate on command and the claim asserts exactly that capability soundly.
- **PASS** Once a locally-run model confabs on command, the operator controls both the record and the reasoner and the separation of powers is gone.
  - The evidence says at that confabulation point the operator controls both record and reasoner and the separation is gone and the claim restates that consequence soundly.
- **PASS** In the Context Store, no safeguard may depend on model behaviour, because enforcement that leans on "the LLM will notice" evaporates exactly when it is needed.
  - The evidence states no safeguard may depend on model behaviour because reliance on the LLM noticing evaporates when needed and the claim states that rule with its reason soundly.
- **FAIL** The fact that enforcement leaning on the LLM noticing evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer. — wrong kind (should be Decision)
  - The evidence presents keeping the Four Laws mechanical and in the data layer as the strongest-argument choice and the claim restates that choice soundly.
- **FAIL** Law Zero is to be a correspondence property rather than a judgement the model is asked to make. — wrong kind (should be Decision)
  - The evidence presents Law Zero as a correspondence property rather than a model judgement and the claim states that chosen alternative soundly.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The evidence states the durable defence is tamper-evidence not incorruptibility and the claim asserts that choice for the Context Store soundly.
- **PASS** The two tamper-evidence mechanisms for the Context Store are not built.
  - The evidence introduces two mechanisms as neither built and the claim asserts those two Context Store tamper-evidence mechanisms are not built soundly.
- **PASS** Each `context_lineage` row carries a hash of its predecessor.
  - The evidence defines hash-chained lineage by each context_lineage row carrying a hash of its predecessor and the claim asserts exactly that design soundly.
- **FAIL** The tamper-evidence mechanism in which each `context_lineage` row carries a hash of its predecessor is called hash-chained lineage. — wrong kind (should be Definition)
  - The evidence names the hash-of-predecessor design as hash-chained lineage and the claim restates that naming soundly.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence says retroactive edits stop being silent because the chain breaks and the claim states that behaviour under hash-chained lineage soundly.
- **FAIL** Under hash-chained lineage an operator can still change the audit, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence says an operator can still change the audit under hash-chained lineage but not invisibly and the claim restates that behaviour soundly.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence says AuthorKind.Agent should record which model and version asserted a claim rather than merely an agent and the claim states that intent soundly.
- **PASS** When model identity is recorded as provenance, a model swap or a fine-tune becomes a visible discontinuity.
  - The evidence says a model swap or fine-tune becomes a visible discontinuity once model identity is recorded and the claim restates that behaviour soundly.
- **PASS** With model identity recorded as provenance, assertions from before and after a model swap stay distinguishable rather than blending together.
  - The evidence says assertions before and after stay distinguishable rather than blending once identity is recorded and the claim restates that for a model swap soundly.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence says both proposed mechanisms are cheap additions to context_lineage and the claim names and asserts exactly that soundly.
- **PASS** Today `context_lineage` is already append-only.
  - The evidence says context_lineage is already append-only and the claim asserts that current property soundly.
- **FAIL** Neither hash-chained lineage nor model identity as provenance prevents capture. — wrong kind (should be Behaviour)
  - The evidence says neither proposed mechanism prevents capture and the claim asserts exactly that limitation soundly.
- **FAIL** Both mechanisms make a capture legible afterwards. — not standalone
  - The evidence says both mechanisms make capture legible afterwards, but the claim uses only 'Both mechanisms' without naming hash-chained lineage or model identity, so it is not standalone.
- **PASS** Making a capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence calls legibility afterwards the only defence category surviving an operator adversary and the claim restates that only-category principle soundly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The Context Store's Precedence resolution rule has three steps, applied in order.
  - The evidence states there are three steps in order and the claim restates that structure for the Context Store's Precedence resolution rule, so it is sound.
- **FAIL** The Context Store's Precedence resolution rule replaces "do no harm" where harm is forced. — wrong kind (should be Purpose)
  - The evidence states this replaces 'do no harm' where harm is forced and the claim attributes that replacement role to the Precedence resolution rule, so the content is sound as a Purpose claim.
- **PASS** The first step of the Context Store's Precedence resolution rule is to prefer the reversible harm.
  - The evidence heads the first step 'Prefer the reversible harm' and the claim restates it as the first step, so it is sound.
- **PASS** In the Context Store, omitting an entry from one context is reversible because the next turn can include it.
  - The evidence states omitting an entry from one context is reversible because the next turn can include it and the claim restates that mechanism, so it is sound.
- **PASS** In the Context Store, deleting a row is not reversible.
  - In context the evidence's 'Deleting a row is not' denies reversibility and the claim states deleting a row is not reversible, so it is sound.
- **PASS** In the Context Store, pruning an event is not reversible.
  - In context the evidence's 'Pruning an event is not' denies reversibility and the claim states pruning an event is not reversible, so it is sound.
- **PASS** In the Context Store's Precedence resolution rule, where the choice is between a loss that can be undone and one that cannot, the system takes the reversible one.
  - The evidence directs taking the reversible loss where one loss can be undone and one cannot and the claim restates that direction, so it is sound.
- **PASS** In the Context Store's Precedence resolution rule, the reversible loss is taken even when it is larger in the moment.
  - The evidence adds 'even when it is larger in the moment' for the reversible choice and the claim restates that qualifier, so it is sound.
- **FAIL** The prefer-the-reversible-harm principle is already load-bearing elsewhere in the Context Store's design: decay is a view rather than a write, and supersession appends rather than deletes. — not atomic
  - The evidence gives two distinct elsewhere examples, decay as a view and supersession as appends, and the claim bundles both into one assertion, so it is supported and faithful but not atomic.
- **PASS** In the Context Store, decay is a view rather than a write.
  - The evidence states decay is a view rather than a write and the claim restates that design property for the Context Store, so it is sound.
- **PASS** In the Context Store, supersession appends rather than deletes.
  - The evidence states supersession appends rather than deletes and the claim restates that design property for the Context Store, so it is sound.
- **FAIL** Precedence makes the prefer-the-reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Purpose)
  - The evidence states Precedence makes the principle explicit as the tiebreaker and the claim restates that role, so the content is sound as a Purpose claim.
- **PASS** The second step of the Context Store's Precedence resolution rule is to make the choice visible.
  - The evidence heads the second step 'Make the choice visible' and the claim restates it as the second step, so it is sound.
- **PASS** In the Context Store's Precedence resolution rule, the system must never omit silently.
  - The evidence states 'Never omit silently' and the claim restates that prohibition for the Precedence resolution rule, so it is sound.
- **FAIL** The system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - The evidence states the system cannot decide which side of a trolley case is better and the claim restates that capability limit, so the content is sound as Behaviour.
- **FAIL** The system can refuse to hide that the system pulled the lever. — wrong kind (should be Behaviour)
  - The evidence states it can refuse to hide pulling the lever and the claim restates that capability without a pronoun, so the content is sound as Behaviour.
- **PASS** An assembly that omits must say so: how many candidates cleared threshold, how many were included, and on what ordering.
  - The evidence requires an omitting assembly to say how many candidates cleared threshold, how many were included, and on what ordering, and the claim restates that requirement, so it is sound.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - The evidence requires a pruning pass to record what it pruned and the claim restates that requirement, so it is sound.
- **FAIL** Making the choice visible is Law Zero as a correspondence property doing its actual work: if something was lost, representing the result as complete is a misrepresentation of what is held. — not atomic
  - The evidence identifies this with Law Zero as a correspondence property and adds the lost-something misrepresentation principle, and the claim bundles both propositions, so it is supported and faithful but not atomic.
- **PASS** If something was lost, representing the result as complete is a misrepresentation of what is held.
  - The evidence states representing the result as complete after losing something is a misrepresentation of what is held and the claim restates that principle, so it is sound.
- **PASS** The third step of the Context Store's Precedence resolution rule is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The evidence heads the third step to escalate rather than decide where harm is irreversible and forced and the claim restates that step, so it is sound.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - The evidence states the system does not get to make an unrecoverable choice unilaterally and the claim restates that prohibition, so it is sound.
- **PASS** The system may demand an irreversible decision from explicit configured policy, or from the neuromancer.
  - The evidence says the system gets to demand one from explicit configured policy or the neuromancer and the claim restates that permission for an irreversible decision, so it is sound.
- **PASS** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence calls an irreversible decision taken silently by a heuristic the worst available outcome because it is both unrecoverable and unattributed and the claim restates that evaluation and reason, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix or a milestone — ends with the end-to-end item, and no other item substitutes for it.
  - The evidence states every Definition of Done ends with this item and no other item substitutes, and the claim restates that end-to-end requirement faithfully.
- **PASS** In Continuum Engine, a change is not done merely because it is built, merely because it compiles, or merely because tests pass.
  - The evidence lists built, compiles and tests pass as not done, and the claim restates those three insufficiencies faithfully as one rule.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done through real-path exercise against real services and inspected correct results, and the claim restates that definition without addition.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence states every plan's last step is the proof, and the claim restates that statement faithfully.
- **FAIL** In Continuum Engine, the proof is carried out by launching the work as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path. — wrong kind (should be Rule)
  - The evidence gives launching as AppHost or Console command or running real-path integration tests as the proof method, and the claim restates those alternatives faithfully although the imperative form makes it a rule.
- **PASS** In Continuum Engine, after the work is launched as the proof, the result must be shown.
  - The evidence imperatively says then show the result, and the claim restates that required showing faithfully in sequence after the proof.
- **PASS** In Continuum Engine, once the proof is done the work must be closed out.
  - The evidence says then close it out, and the claim restates that required close-out after the proof faithfully.
- **PASS** In Continuum Engine, closing out work includes updating the documentation it affects, including each touched project's `README.md`.
  - The evidence lists updating affected documentation including each touched project's readme, and the claim restates that close-out requirement faithfully.
- **PASS** In Continuum Engine, closing out work includes updating `docs/arch/FINDINGS.md` with what is complete.
  - The evidence lists updating the findings file with what is complete, and the claim restates that close-out requirement faithfully.
- **PASS** In Continuum Engine, closing out work includes updating the feature's journal entry.
  - The evidence lists updating the feature's journal entry, and the claim restates that close-out requirement faithfully.
- **PASS** In Continuum Engine, a journal has one entry per feature per day, as recorded in `docs/journal/JOURNAL.md`.
  - The evidence states one journal entry per feature per day and points to the journal file, and the claim restates that journal structure faithfully.
- **FAIL** On 2026-09-25 the requirement that work be measured, not assumed, was added to the Definition of Done in Continuum Engine. — wrong kind (should be Status)
  - The evidence marks measured not assumed as added on 2026-09-25 under the Definition of Done, and the claim reports that dated addition faithfully rather than prescribing the rule itself.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence requires a BenchmarkDotNet benchmark of a core critical feature's functions, and the claim restates that requirement faithfully.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console.
  - The evidence requires an end-to-end benchmark run from the Console for a whole flow too complex for BenchmarkDotNet, and the claim restates that requirement faithfully.
- **PASS** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`.
  - The evidence states all benchmark code lives in the single named project, and the claim restates that design faithfully.
- **FAIL** In Continuum Engine, the Console only parses, composes and prints; it does not hold the benchmark code. — unsupported, unfaithful, not atomic
  - The evidence only says the Console parses, composes and prints, while the claim adds that it does not hold benchmark code and bundles that added assertion with the function restriction.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence states results are checked in at the named locations so they cannot be lost again, and the claim restates that rule and its reason faithfully.
- **PASS** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`.
  - The evidence gives the run file destination pattern and example, and the claim restates only that destination part faithfully.
- **FAIL** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis, while each `RESULTS.md`, summary and note stays in the documentation. — not atomic
  - The evidence gives both the raw data move and the staying of results, summaries and notes, but the claim bundles those two distinct placements into one assertion.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence states a benchmark may be deferred when the user asks, and the claim restates that permission faithfully.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence states a missing benchmark goes into the findings file so it is never silently skipped, and the claim restates that rule and its reason faithfully.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence states a benchmark study follows the named brief document, and the claim restates only that following requirement faithfully.
- **FAIL** In Continuum Engine, a benchmark study must have settings matched and every difference written down before the first run. — not atomic
  - The evidence lists matched settings and differences written down before the first run as brief requirements, but the claim bundles those two distinct requirements into one assertion.
- **FAIL** In Continuum Engine, a benchmark study pins every address to an IP and keeps each runtime alone on the card. — not atomic
  - The evidence lists pinning addresses to IPs and keeping each runtime alone on the card as brief requirements, but the claim bundles those two distinct requirements into one assertion.
- **FAIL** In Continuum Engine, a benchmark study keeps loggers running throughout and keeps every run. — not atomic
  - The evidence lists loggers running throughout and keeping every run as brief requirements, but the claim bundles those two distinct requirements into one assertion.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence lists the four model conditions for anything touching a model, and the claim restates that requirement and its conditions faithfully.
- **PASS** In Continuum Engine, if the work could not be run end to end, that must be said.
  - The evidence says say so if it could not be run end to end, and the claim restates that required disclosure faithfully.
- **PASS** In Continuum Engine, work that could not be run end to end is reported as unfinished, with what was not run, why, and what it would take.
  - The evidence requires reporting unfinished work with what was not run, why and what it would take, and the claim restates that reporting requirement faithfully.
- **PASS** In Continuum Engine, "most of it" must never be rounded up to "done".
  - The evidence says never round most of it up to done, and the claim restates that prohibition faithfully keeping the never qualifier.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence states a component with no callers is not a working system, and the claim restates that principle faithfully.

**Missed**
- The Definition of Done is above every other rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, developers apply judgment when using the design principles.
  - The evidence says 'Apply judgment' in the Design Principles context and the claim restates that instruction for Continuum Engine developers without adding a condition.
- **PASS** The Continuum Engine design principles describe why, and are used to reason about novel situations.
  - The evidence says the principles describe why and should be used to reason about novel situations, and the claim states that purpose without addition.
- **PASS** In Continuum Engine, the "Async all the way" rule forbids using `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence lists No .Result, .Wait(), Task.Run() under Async all the way, and the claim reproduces that prohibition exactly.
- **PASS** In Continuum Engine, every public method accepts and propagates a `CancellationToken`.
  - The evidence states every public method accepts and propagates CancellationToken, and the claim repeats that requirement unchanged.
- **PASS** In Continuum Engine, endpoints contain no business logic.
  - The evidence heading states no business logic in endpoints, and the claim restates that prohibition without addition.
- **PASS** In Continuum Engine, calls flow from endpoints to services to repos/clients, and that boundary is strict.
  - The evidence gives the Endpoints to services to repos/clients chain with a strict boundary, and the claim describes that architecture without addition.
- **PASS** In Continuum Engine, multi-step logic in repository operations is unified into a single SQL statement using a CTE or a multi-table UPDATE.
  - The evidence instructs unifying multi-step logic into single SQL via CTE or multi-table UPDATE, and the claim states that requirement unchanged.
- **PASS** In Continuum Engine, Postgres owns atomicity for repository operations.
  - The evidence says let Postgres own atomicity under atomic repo operations, and the claim states that delegation for repository operations without addition.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence heading states CAS return values are never discarded, and the claim repeats that prohibition exactly.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines a false CAS result as meaning the precondition failed, and the claim states that definition without addition.
- **PASS** In Continuum Engine, when a CAS returns `false`, code must throw or log.
  - The evidence instructs throw or log after a false result, and the claim states that required response without addition.
- **PASS** In Continuum Engine, failure paths get equal design attention.
  - The evidence heading states failure paths get equal design attention, and the claim repeats that principle exactly.
- **PASS** In Continuum Engine, every workflow phase is examined for what happens if it fails after the prior phase succeeded, and whether the state is recoverable.
  - The evidence asks for every workflow phase what failure after the prior phase means and whether state is recoverable, and the claim states that examination without addition.
- **PASS** In Continuum Engine, tenant verification happens on every mutation.
  - The evidence heading requires tenant verification on every mutation, and the claim repeats that requirement exactly.
- **PASS** In Continuum Engine, each HTTP call is an independent trust boundary, so validation from a prior call is never relied on.
  - The evidence calls each HTTP call an independent trust boundary and forbids relying on prior validation, and the claim states that rule and reason without addition.
- **PASS** In Continuum Engine, Redis is the fast path and Postgres is truth.
  - The evidence assigns Redis the fast path and Postgres truth, and the claim states those roles without addition.
- **PASS** In Continuum Engine, code does not flip to Postgres-first without being asked.
  - The evidence says do not flip to Postgres-first without being asked, and the claim repeats that prohibition exactly.
- **PASS** In Continuum Engine, when a CAS affects rows (`rowsAffected > 0`), cached projections are invalidated via `SafeRemoveAsync`.
  - The evidence requires invalidation via SafeRemoveAsync when rowsAffected is greater than zero, and the claim states that condition and action unchanged.
- **PASS** In Continuum Engine, cache invalidation via `SafeRemoveAsync` is best-effort and code never blocks on cache failure.
  - The evidence qualifies SafeRemoveAsync invalidation as best-effort and forbids blocking on cache failure, and the claim repeats both qualifiers without addition.
- **PASS** In Continuum Engine, the gateway does no full-output serialization.
  - The evidence states no full-output serialization in the gateway, and the claim repeats that prohibition exactly.
- **PASS** In Continuum Engine, the gateway streams Redis straight to the HTTP response.
  - The evidence states stream Redis to HTTP response, and the claim describes that gateway behaviour without adding a different destination.
- **PASS** In Continuum Engine, hot loops reuse buffers.
  - The evidence instructs reuse buffers in hot loops, and the claim repeats that requirement exactly.
- **PASS** In Continuum Engine, code uses one cancellation token and does not split connect vs. iterate tokens.
  - The evidence requires one cancellation token and forbids splitting connect versus iterate tokens, and the claim states both parts without addition.
- **PASS** In Continuum Engine, `[EnumeratorCancellation]` makes `WithCancellation()` additive.
  - The evidence states EnumeratorCancellation makes WithCancellation additive, and the claim reproduces that mechanism unchanged.
- **PASS** In Continuum Engine, hotpath code folds existence checks into the mutation SQL instead of issuing a separate SELECT.
  - The evidence instructs folding existence checks into mutation SQL with no separate SELECT, and the claim states that hotpath requirement unchanged.
- **PASS** In Continuum Engine, streaming paths do no JSONB deserialization and no full-row loads.
  - The evidence forbids JSONB deserialization and full-row loads on streaming paths, and the claim repeats both prohibitions for those paths.
- **PASS** In Continuum Engine, before adding error handling at a higher layer, code verifies that the lower layer doesn't already handle the failure.
  - The evidence requires verifying lower-layer handling before adding higher-layer error handling, and the claim states that check without addition.
- **PASS** In Continuum Engine, after removing an enum variant, code searches for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence lists searching string literals, comments, mirrored variants, and documentation after enum removal, and the claim reproduces that list exactly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 with C# 14.0.
  - Evidence lists '.NET 10 / C# 14.0' and the claim restates that target as the Continuum Engine constraint, adding nothing beyond it.
- **PASS** In Continuum Engine, code must never target frameworks older than .NET 10 / C# 14.0.
  - Evidence says 'Do not target older frameworks' after naming .NET 10 / C# 14.0, and the claim states the same prohibition without adding a condition.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used.
  - Evidence says 'Dapper + Npgsql only' and the claim states the same exclusive pair for Continuum Engine.
- **PASS** In Continuum Engine, all SQL must be parameterized and co-located, and must never be concatenated.
  - Evidence lists SQL as parameterized, co-located and never concatenated, and the claim restates all three as requirements.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script.
  - Evidence states schema and seed changes edit the original init script and the claim repeats that rule.
- **PASS** In Continuum Engine, schema changes are made by changing the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`.
  - Evidence gives changing the CREATE in 00_init as the schema alternative and the claim isolates that alternative faithfully.
- **PASS** In Continuum Engine, seed changes are made by changing the row in `Scripts/01_seed/`.
  - Evidence gives changing the row in 01_seed as the seed alternative and the claim isolates that alternative faithfully.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - Evidence says 'Never add an update script' and the claim states the same prohibition.
- **PASS** DbUp journals scripts by name, so an existing database doesn't re-run an edited one.
  - Evidence explains DbUp journals by name so an existing database does not re-run an edited script, and the claim repeats that mechanism.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script (see `Continuum.AppHost/README.md`).
  - Evidence instructs rebuilding the dev database to apply an edited script and cites the AppHost README, as the claim does.
- **PASS** The dev database's data is disposable and is dropped after extraction tests anyway.
  - Evidence says the database data is disposable and is dropped after extraction tests, and the claim repeats both parts with the dev database as subject.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - Evidence requires the init scripts alone always build the current database and the claim repeats that requirement.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - Evidence says existing update scripts get folded in and deleted, and the claim states that folding into the init scripts and deletion.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence states Temporal workflows are deterministic under the hard constraints and the claim repeats that requirement.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - Evidence says non-determinism only inside Activities and the claim states the same exclusive placement.
- **PASS** Clients never see Redis keys; clients get only Gateway URLs and attach tokens.
  - Evidence says clients never see Redis keys and only get Gateway URLs plus attach tokens, and the claim repeats both sides of that boundary.
- **PASS** Gateways never call inference providers.
  - Evidence says Gateways never call inference providers and the claim repeats that prohibition.
- **PASS** Only Workers execute inference.
  - Evidence says only Workers execute inference and the claim repeats that exclusive allocation.
- **PASS** When using CommunityToolkit, Span-based overloads are preferred.
  - Evidence says to prefer Span-based overloads for CommunityToolkit and the claim states the same preference.
- **PASS** CommunityToolkit usage must be zero-copy, with no intermediate byte arrays.
  - Evidence following the CommunityToolkit line requires zero-copy with no intermediate byte arrays and the claim states that requirement for CommunityToolkit usage.
- **PASS** In Continuum Engine, a benchmark is run before assuming.
  - Evidence states 'Benchmark before assuming' and the claim repeats that instruction.
- **PASS** When new code touches hot paths or allocation-sensitive areas (streaming, per-token loops, batching), a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches must be written.
  - Evidence requires a BenchmarkDotNet benchmark in the named location comparing candidate approaches for hot-path or allocation-sensitive work and the claim repeats the requirement and its conditions.
- **PASS** The older suites in `src/Benchmarks/` are meant to move to `src/Core/Utilities/Continuum.Benchmarks` as they're touched.
  - Evidence says the older suites in src/Benchmarks/ move to the named location as they are touched and the claim states that intended relocation.
- **PASS** Benchmarks use `[MemoryDiagnoser]` + `[ShortRunJob]` to measure allocations empirically.
  - Evidence instructs using [MemoryDiagnoser] plus [ShortRunJob] to measure allocations empirically and the claim repeats both tools and purpose.
- **PASS** The benchmark is committed alongside the code so that the decision is reproducible.
  - Evidence says commit the benchmark alongside the code so the decision is reproducible and the claim repeats the rule and its reason.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - Evidence states gut feel is not evidence and numbers are and the claim repeats that principle.
- **PASS** A parameter must never be fitted on a metric that a weaker setting improves for free.
  - Evidence says never fit a parameter on a metric a weaker setting improves for free and the claim repeats that prohibition.
- **PASS** Recall rises monotonically as a retrieval threshold falls.
  - Evidence states recall rises monotonically as a retrieval threshold falls and the claim repeats that behavioural fact.
- **FAIL** Fitting on recall alone drives the threshold until the gate stops firing, so the headline number improves while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - Evidence explains fitting on recall alone drives the threshold until the gate stops firing while the headline improves and the mechanism dies, and the claim repeats that causal behaviour rather than a separate prohibition.
- **PASS** A parameter must be fitted on a balanced objective of recall and correct abstention.
  - Evidence requires fitting on a balanced objective of recall and correct abstention and the claim repeats that requirement.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - Evidence requires applying a mechanism invariant as an admissibility filter over the parameter grid rather than judging cells by eye and the claim repeats it.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - Evidence records the 2026-09-21 rejection of the top-scoring configuration for failing cold-start reachability by 0.08 units and the claim repeats the decision and margin.
- **PASS** As a judgement call, the top-scoring configuration rejected on 2026-09-21 would have been judged wrong.
  - Evidence says as a judgement call it would have been judged wrong and the claim repeats that counterfactual for the rejected configuration.
- **PASS** The primary source must be read, not summarised.
  - Evidence says read the primary source and do not summarise it and the claim repeats that requirement.
- **FAIL** A search summary is not a citation. — wrong kind (should be Definition)
  - Evidence states a search summary is not a citation, defining what counts as a citation, and the claim repeats that exclusion.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - Evidence records four primary sources worked from summaries on 2026-09-21 because no PDF text extractor was installed and the claim repeats that history.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - Evidence says pdftotext -layout was then installed and the re-read overturned five claims, three about the activation spec, and the claim repeats that outcome.
- **FAIL** `pdftotext` is available and must be used to read papers. — not atomic
  - Evidence says pdftotext is available and to use it, but the claim bundles that availability fact with the must-use obligation, so it combines two assertions.
- **PASS** If a paper is not already in `docs/research/`, it must be fetched with `curl -sk`.
  - Evidence says to curl -sk the paper if it is not already in docs/research/ and the claim repeats that conditional instruction.
- **PASS** Where a source genuinely cannot be read, the claim is marked as secondary and the reason is said.
  - Evidence says to mark an unreadable source's claim as secondary and say why and the claim repeats that rule with its genuineness qualifier.
- **PASS** Marking an unreadable source's claim as secondary and saying why means the recheck list already exists when access arrives.
  - Evidence gives marking as secondary and saying why as the means by which the recheck list already exists when access arrives and the claim states that purpose.
- **PASS** An example model's settings must never be quoted as an architecture default.
  - Evidence says never quote an example model's settings as an architecture default and the claim repeats that prohibition.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, `:lf 0.63`.
  - Evidence lists ACT-R tutorial models setting :rt −2, :ans 0.4 and :lf 0.63 and the claim repeats those tutorial values.
- **PASS** The ACT-R architecture defaults are `0.0`, `nil` and `1.0`.
  - Evidence lists the architecture defaults as 0.0, nil and 1.0 and the claim repeats that list without adding a parameter mapping.
- **PASS** Because secondary sources repeat the tutorial numbers as if they were canonical, the error propagates silently into constants that then get fitted around.
  - Evidence says secondary sources repeat tutorial numbers as canonical and the error propagates silently into fitted constants and the claim repeats that causal behaviour.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - Evidence says defaults come from the reference manual or the source and never from a worked example and the claim repeats that source rule.
- **PASS** An evaluation corpus may never contain documents describing the evaluation.
  - Evidence says an evaluation corpus may not contain documents describing the evaluation and the claim repeats that prohibition.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the resulting inflation is invisible.
  - Evidence says design docs, result tables and journal entries about a harness score as gold when searched and inflation is invisible and the claim repeats that behaviour.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - Evidence records a results table in docs/research/memory/ overstating recall by 8 points for an entire session and the claim repeats that historical fact.
- **FAIL** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - Evidence states hand-maintained exclusion lists do not work because the contaminating document is always written after the list, and the claim repeats that explanation of method failure rather than a must-not rule.
- **FAIL** The rule is enforced in code by failing the run if any corpus section mentions an arm or probe identifier. — not standalone
  - Evidence says enforce the corpus rule in code by failing the run on arm or probe identifier mentions, but the claim's subject 'the rule' has no antecedent when read alone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** Relay uses two transports for ephemeral push notifications.
  - Evidence states two transports for ephemeral push notifications and claim restates that count and purpose for Relay in context, with no addition.
- **FAIL** Both of Relay's transports for ephemeral push notifications broadcast the same `RelayEvent`. — wrong kind (should be Behaviour)
  - Evidence states both transports broadcast the same RelayEvent and claim restates that shared broadcast for Relay's transports without addition.
- **PASS** Relay's Raw WebSocket transport, `ContinuumWebSocket<T>`, is client-agnostic, usable from Go, Rust and Python.
  - Evidence lists Raw WebSocket as ContinuumWebSocket<T> and client-agnostic with Go, Rust and Python, and claim restates that compatibility without strengthening it.
- **PASS** Relay's Raw WebSocket transport is implemented by `ContinuumWebSocket<T>`.
  - Evidence pairs the Raw WebSocket name with ContinuumWebSocket<T> and claim identifies that type as its implementation without adding a different fact.
- **PASS** Relay's SignalR transport is convenient for .NET and JS clients via hub groups.
  - Evidence describes SignalR as convenient for .NET / JS via hub groups and claim restates that convenience and mechanism for Relay's SignalR transport.
- **PASS** Relay's SignalR transport is implemented by the `RelayHub` hub.
  - Evidence pairs the SignalR name with RelayHub and claim identifies RelayHub as its implementation without adding a different fact.
- **FAIL** Relay provides best-effort delivery only. — wrong kind (should be Behaviour)
  - Evidence says Relay is best-effort and claim paraphrases that as best-effort delivery only, describing behaviour rather than imposing a must-rule.
- **FAIL** Durability comes from Redis Streams, which provides replay, and from Postgres, which holds the truth. — not standalone
  - Evidence assigns durability to Redis Streams for replay and Postgres for truth, but claim omits that this is Relay's durability so it cannot be read with full subject alone.
- **FAIL** Clients handle reconnection. — not standalone
  - Evidence says clients handle reconnection, but claim omits that these are Relay clients so its subject scope is not fully specified alone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` is a single generic wrapper that lives in `Continuum.Sockets`.
  - The evidence states a single generic wrapper in `Continuum.Sockets`, which matches the claim that `ContinuumWebSocket<T>` is such a wrapper in that location.
- **PASS** In Continuum Engine, the first constructor parameter of `ContinuumWebSocket<T>` is always `ILogger<ContinuumWebSocket<T>>`.
  - The evidence states `ILogger<ContinuumWebSocket<T>>` is always the first constructor parameter, matching the claim exactly.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` uses `WebSocketStream` for all I/O.
  - The evidence directs use of `WebSocketStream` for all I/O, supporting the claim that `ContinuumWebSocket<T>` uses it for all I/O.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` must never use manual `ArrayPool` buffering.
  - The evidence says no manual `ArrayPool` buffering, supporting the claim's prohibition on manual `ArrayPool` buffering.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are derived, not mutated.
  - The evidence states state properties are derived, not mutated, matching the claim without adding a qualifier.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are `IsOpen`, `IsFaulted`, and `NeedsReconnecting`.
  - The evidence lists `IsOpen`, `IsFaulted`, and `NeedsReconnecting` as the state properties, matching the claim's enumeration.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s `Closed` is defined as `Task.WhenAny(_readTask, _writeTask)`.
  - The evidence defines `Closed` as `Task.WhenAny(_readTask, _writeTask)`, matching the claim exactly.
- **PASS** In Continuum Engine, `ReconnectAsync(WebSocket)` swaps the socket and restarts the loops while preserving channel references.
  - The evidence states `ReconnectAsync(WebSocket)` swaps the socket and restarts loops while preserving channel references, matching all parts of the claim.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` requires an explicit connect.
  - The client-side evidence states explicit connect, supporting the claim that a client-side `ContinuumWebSocket<T>` requires an explicit connect.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` signals failure with `RelayDisconnectedException`.
  - The client-side evidence states `RelayDisconnectedException` signals failure, supporting the claim that client-side failure is signaled with that exception.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` never auto-connects.
  - The client-side evidence states no auto-connect, supporting the claim that a client-side `ContinuumWebSocket<T>` never auto-connects.
- **PASS** In Continuum Engine, server-side `HandleConnectionAsync` holds the request open via `socket.Closed.WaitAsync(ct)`.
  - The server-side evidence states `HandleConnectionAsync` holds the request open via `socket.Closed.WaitAsync(ct)`, matching the claim exactly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** Client-side relay consumption in Continuum Engine follows a three-phase lifecycle: Connect, then Run, then Dispose.
  - The evidence states a three-phase Connect → Run → Dispose lifecycle and the claim asserts exactly that ordered lifecycle for client-side relay consumption in Continuum Engine, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence says Channel<T> bridges transport callbacks into async processing and the claim asserts the same role in client-side relay consumption, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, completion is determined by counting terminal events.
  - The evidence instructs counting terminal events to determine completion and the claim asserts that completion is determined by counting terminal events, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, code must not wait for the channel or transport to close to determine completion.
  - The evidence says not to wait for channel or transport close and the claim asserts code must not wait for either close to determine completion, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, the transport connection owner implements `IAsyncDisposable`.
  - The evidence says the transport connection owner implements IAsyncDisposable and the claim asserts only that implementation requirement, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, the connection and subscription are stored as fields on the transport connection owner.
  - The evidence says to store the connection and subscription as fields and the claim asserts both are stored as fields on the transport connection owner, so it is sound.
- **PASS** In Continuum Engine's client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`, so neither blocks the other.
  - The evidence says send and receive are decoupled via Task.WhenAll and neither blocks the other and the claim asserts the same decoupling and consequence, so it is sound.
- **PASS** The reference for client-side relay consumption in Continuum Engine is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence gives InferenceSignalRDemo.cs as the reference and the claim asserts that same file as the reference for client-side relay consumption, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, a signal name mismatch is silent and deadly.
  - The evidence states that a signal name mismatch is silent and deadly and the claim repeats that characterization without addition.
- **PASS** The .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names.
  - The evidence states the .NET SDK strips the Async suffix from WorkflowSignal method names and the claim asserts exactly that mechanism.
- **PASS** The method `SendPromptAsync` registers as the signal name `"SendPrompt"`.
  - The evidence gives SendPromptAsync registering as SendPrompt and the claim asserts the same registration.
- **PASS** Calling `handle.SignalAsync("SendPromptAsync", ...)` delivers the signal, which the server accepts and shows in event history, but the signal is silently dropped because no handler matches.
  - The evidence describes delivery, server acceptance, event-history visibility and silent dropping for the wrong name and the claim restates that sequence.
- **PASS** A signal that is silently dropped produces no error, no log, and nothing else.
  - The evidence states no error, no log and nothing for the dropped signal and the claim restates that absence of feedback.
- **PASS** The workflow sits on `WaitConditionAsync` forever after the signal is silently dropped.
  - The evidence places the workflow on WaitConditionAsync forever in the dropped-signal sequence and the claim states that consequence.
- **PASS** In Continuum Engine, the same `Async`-suffix convention applies to queries as well as signals.
  - The evidence states the same convention applies to queries and illustrates it with GetStateAsync, and the claim states the convention extends from signals to queries.
- **PASS** The method `GetStateAsync` registers as the query name `"GetState"`.
  - The evidence states GetStateAsync registers as GetState and the claim asserts the same query registration.
- **PASS** In Continuum Engine, developers always use constants for signal and query names.
  - The evidence prescribes always using constants for signal and query names and the claim states that rule.
- **PASS** In Continuum Engine, signal or query name strings must never be hardcoded at the call site.
  - The evidence prohibits hardcoding signal or query name strings at the call site and the claim states that prohibition.
- **PASS** In Continuum Engine, signal and query names are defined once in a constants class such as `ChatConstants` or `AgentConstants` and referenced everywhere.
  - The evidence prescribes defining names once in a constants class such as the examples and referencing them everywhere and the claim states that same prescription.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence requires the two-arg overload and excludes the options-callback overload and the claim states that requirement.
- **PASS** The hosted worker expects the client to be fully configured via the two-arg overload `(connectionString, namespace)` path.
  - The evidence says the hosted worker expects full configuration via this path, where this path is the preceding two-arg overload, and the claim makes that antecedent explicit.
- **FAIL** The `AddTemporalClient` registration is implemented in `TemporalServiceExtensions.cs`. — unsupported, unfaithful
  - The evidence only says to see the referenced file after discussing AddTemporalClient and does not state that the registration is implemented there, so the claim adds an implementation-location assertion the quote does not make.
- **PASS** `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, won't crash the host on failure.
  - The evidence defines BackgroundServiceExceptionBehavior.Ignore as hosted services including the Temporal worker not crashing the host on failure and the claim repeats that definition.
- **PASS** Under `BackgroundServiceExceptionBehavior.Ignore`, errors from hosted services are only visible in logs.
  - The evidence states errors are only visible in logs in the Ignore context and the claim states that visibility limitation under Ignore.
- **PASS** If the Worker starts but never processes workflows, check for silent connection errors.
  - The evidence instructs checking for silent connection errors when the Worker starts but never processes workflows and the claim states that conditional check.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine debugging, decompose first and never guess.
  - The evidence states 'Decompose first, guess never' and the claim reproduces that heading as a debugging rule, so it is sound.
- **PASS** In Continuum Engine, when something isn't working end-to-end, you must not keep restarting the full system hoping for different output.
  - The evidence gives the end-to-end condition and the prohibition on restarting for different output, which the claim restates as a must-not rule, so it is sound.
- **PASS** In Continuum Engine debugging, write the smallest possible integration test that isolates the suspect layer.
  - The evidence directly instructs writing the smallest possible integration test isolating the suspect layer, matching the claim exactly, so it is sound.
- **FAIL** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart. — wrong kind (should be Decision)
  - The evidence compares a 2-second bug-finding test with a 47th AppHost restart as always better, and the claim reproduces that alternative choice without adding an obligation, so its kind is Decision.
- **PASS** In Continuum Engine, an integration test harness exists and must be used: `Continuum.Integration.Tests`.
  - The evidence states the harness exists and says use it, identifying Continuum.Integration.Tests, which the claim restates as a use requirement, so it is sound.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - The evidence states Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure, which the claim reproduces as a design fact, so it is sound.
- **PASS** In Continuum Engine, write a focused test against the specific layer that is failing.
  - The evidence instructs writing a focused test against the specific failing layer, matching the claim, so it is sound.
- **PASS** In Continuum Engine debugging, run the focused test.
  - In section context 'Run it' follows writing the focused test, and the claim names that test as the object, so it is sound.
- **PASS** In Continuum Engine debugging, read the assertion failure after running the focused test.
  - The evidence instructs reading the assertion failure in the step following running the test, and the claim states that sequence, so it is sound.
- **PASS** In Continuum Engine debugging, fix the code after reading the assertion failure.
  - The evidence gives 'Fix the code' as the final step after reading the failure, and the claim states that sequence, so it is sound.
- **PASS** In Continuum Engine, when the workflow isn't processing, strip the stack: do not debug through Console → API → Temporal → Worker.
  - The evidence gives the non-processing workflow condition and forbids debugging through Console, API, Temporal and Worker, which the claim restates, so it is sound.
- **FAIL** In Continuum Engine, stripping the stack means connecting a `TemporalClient` directly, then starting, signalling and querying a workflow. — wrong kind (should be Definition)
  - The evidence lists connecting a TemporalClient directly and starting, signalling and querying a workflow, which the claim presents as what stripping the stack means, so it is a definition.
- **FAIL** If the direct `TemporalClient` start, signal and query works, the problem is upstream of the workflow in Continuum Engine. — wrong kind (should be Behaviour)
  - The evidence says if that direct check works the problem is upstream, contrasted with a workflow fault, and the claim expands the antecedent and upstream location, so it describes the test's diagnostic behaviour.
- **FAIL** If the direct `TemporalClient` start, signal and query does not work, the problem is in the workflow. — wrong kind (should be Behaviour)
  - The evidence says if that direct check does not work the problem is in the workflow, and the claim expands the antecedent, so it describes the test's diagnostic behaviour.
- **PASS** In Continuum Engine debugging, use binary search to find the fault rather than full-stack prayer.
  - The evidence contrasts binary search with full-stack prayer in debugging, and the claim restates that as using binary search to find the fault, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In the Continuum Engine, code follows the existing patterns.
  - The evidence directs 'Follow existing patterns' and the claim asserts exactly that code follows existing patterns in the Continuum Engine.
- **PASS** In the Continuum Engine, code carries comments only when they explain non-obvious behavior.
  - The evidence says 'No comments unless they explain non-obvious behavior' and the claim restates that only-when condition.
- **PASS** In the Continuum Engine, code uses primary constructors where the rest of the codebase does.
  - The evidence says to use primary constructors where the codebase does and the claim asserts the same condition.
- **PASS** In the Continuum Engine, ConfigureAwait(false) is used only in Core/.
  - The evidence places `ConfigureAwait(false)` in `Core/` only and the claim asserts it is used only in `Core/`.
- **FAIL** In the Continuum Engine, a comment is one line unless one line genuinely will not do, and a `<summary>` is usually enough. — not atomic
  - The evidence gives both a one-line rule and a usually-enough `<summary>` rule, but the claim bundles those two distinct directives into one assertion.
- **PASS** In the Continuum Engine, a comment uses `<remarks>` only for a trap that will cost someone an afternoon.
  - The evidence says to reach for `<remarks>` only for a trap that will cost someone an afternoon and the claim states the same restriction.
- **PASS** In the Continuum Engine, code never records history such as "was X until <date>", "renamed from", or what the code used to be.
  - The evidence prohibits history examples such as 'was X until <date>' and 'renamed from' and the claim prohibits the same examples.
- **PASS** In the Continuum Engine, git and the journal keep the history of what the code used to be, not the code.
  - In the no-history context the evidence says that is git's job and the journal's, and the claim states they keep that history rather than the code.
- **PASS** In the Continuum Engine, comments are never rationale essays that restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence prohibits rationale essays that restate the design doc, re-argue a decision, or explain what a rename touched and the claim prohibits the same forms.
- **PASS** In the Continuum Engine, a comment links the doc when the reader needs it.
  - The evidence says to link the doc if the reader needs it in the comments context and the claim states a comment links the doc when needed.
- **PASS** In the Continuum Engine, a comment covers the trap, not the code.
  - The evidence says to comment the trap, not the code and the claim asserts the same focus.
- **PASS** In the Continuum Engine, a comment says nothing when the line it describes reads plainly.
  - The evidence says to say nothing if the line reads plainly and the claim asserts the same plain-line condition.
- **PASS** In the Continuum Engine, `// Redis is the fast path` above a Redis call is noise.
  - The evidence calls the `// Redis is the fast path` comment above a Redis call noise and the claim states the same example is noise.
- **PASS** In the Continuum Engine, eight lines of doc comment on a `const string` is always wrong.
  - The evidence says eight lines of doc comment on a `const string` is always wrong and the claim asserts the same.
- **PASS** In the Continuum Engine, a comment longer than the thing it describes is cut or moved to a doc.
  - The evidence says a comment longer than the thing it describes should be cut or moved to a doc and the claim states the same remedy.
- **PASS** In the Continuum Engine, braces are always used and never omitted.
  - The evidence says always use braces and never omit them and the claim asserts the same requirement.
- **PASS** In the Continuum Engine, a single-line statement is written as `if (condition) { statement; }`.
  - The evidence gives the single-line format `if (condition) { statement; }` and the claim asserts the same format.
- **PASS** In the Continuum Engine, braces in a multi-line statement go on separate lines.
  - The evidence says multi-line braces go on separate lines and the claim asserts the same placement.
- **PASS** In the Continuum Engine, `ILogger<T>` is always the first constructor or method parameter.
  - The evidence says `ILogger<T>` is always the first constructor/method parameter and the claim asserts the same position.
- **PASS** In the Continuum Engine, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence places `private static readonly string` fields directly above the first method that uses them and the claim states the same placement.
- **PASS** In the Continuum Engine, INSERT/UPDATE statements put one column per line, for clean diffs.
  - The evidence requires one column per line in INSERT/UPDATE for clean diffs and the claim includes both the rule and its reason.
- **PASS** In the Continuum Engine, explicit anonymous types are used for Dapper binding.
  - The evidence requires explicit anonymous types for Dapper binding and the claim asserts the same requirement.
- **PASS** In the Continuum Engine, records and DTOs are never passed directly for Dapper binding.
  - The evidence says never to pass records/DTOs directly for Dapper binding and the claim asserts the same prohibition.
- **PASS** In the Continuum Engine, constructor parameters for Dapper mapping are named `{Property}Json` and typed `string?`.
  - The evidence names Dapper-mapping constructor parameters `{Property}Json` with type `string?` and the claim asserts the same name and type.
- **PASS** In the Continuum Engine, the computed typed properties deserialize once, at construction.
  - The evidence says computed typed properties deserialize once at construction and the claim asserts the same timing and frequency.
- **PASS** In the Continuum Engine, SQL aliases a JSONB column with the Json suffix, for example `metadata AS MetadataJson`.
  - Under the Json Suffix Pattern the evidence gives the alias `metadata AS MetadataJson` and the claim describes that Json-suffix aliasing with the same example.
- **PASS** In the Continuum Engine, writes bind back to the column name.
  - The evidence says writes bind back to column name and the claim asserts the same write target.
- **PASS** In the Continuum Engine, the repo never touches `System.Text.Json`.
  - The evidence says the repo never touches `System.Text.Json` and the claim asserts the same prohibition.
- **PASS** In the Continuum Engine, caching is extracted into reusable `static` helpers with `<T>`.
  - The evidence says to extract caching into reusable `static` helpers with `<T>` and the claim asserts the same structure.
- **FAIL** In the Continuum Engine, caching is best-effort and returns null on read failure. — not atomic
  - The evidence lists the best-effort policy and the null-on-read-failure behavior as distinct items, but the claim bundles both into one assertion.
- **FAIL** In the Continuum Engine, caching swallows a write failure and logs warnings. — not atomic
  - The evidence lists swallowing a write failure and logging warnings as distinct behaviors, but the claim bundles both into one assertion.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** In Continuum Engine, tests use xUnit v3 with the ValueTask-based IAsyncLifetime.
  - The evidence states xUnit v3 with ValueTask-based IAsyncLifetime and the claim asserts exactly that test setup, so it is sound.
- **PASS** In Continuum Engine, collection-scoped fixtures are provided via ICollectionFixture<T>.
  - The evidence states collection-scoped fixtures use ICollectionFixture<T> and the claim asserts the same mechanism, so it is sound.
- **PASS** In Continuum Engine, tests never use t.Run() compound tests.
  - The evidence states there are no t.Run() compound tests and the claim asserts tests never use them, so it is sound.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence states unit tests live with their project and the claim asserts the same placement, so it is sound.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests project in the same folder.
  - The evidence states Continuum.Foo gets a sibling Continuum.Foo.Tests in the same folder and the claim asserts that same sibling arrangement, so it is sound.
- **PASS** In Continuum Engine, a test assembly's reference graph is kept as narrow as the project it covers, because a unit test project that pulls in half the solution has stopped being a unit test.
  - The evidence states the reference graph should stay as narrow as the covered project and that pulling in half the solution means it has stopped being a unit test, and the claim asserts the same rule with that rationale, so it is sound.
- **PASS** In Continuum Engine, keeping unit tests with their projects is deliberate, because consolidating unit tests caused assembly overreach.
  - The evidence states this approach is deliberate because consolidating unit tests caused assembly overreach and the claim asserts that deliberate choice against consolidation, so it is sound.
- **PASS** In Continuum Engine, assembly overreach meant one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot.
  - The evidence states assembly overreach involved one test project transitively referencing everything and a change anywhere rebuilding and re-running the lot, and the claim asserts that same description, so it is sound.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, in src/Aspire/.
  - The evidence states integration tests live in Continuum.Integration.Tests in src/Aspire and the claim asserts that same location, so it is sound.
- **PASS** In Continuum Engine, integration tests are one project with one PlatformFixture and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence states there is one project, one PlatformFixture and one Aspire boot so containers start once rather than once per assembly, and the claim asserts that same consolidation, so it is sound.
- **FAIL** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")]. — wrong kind (should be Design)
  - The evidence gives the sharing mechanism as the Collection Platform attribute and the claim asserts that mechanism for PlatformFixture, so its expected kind is Design.
- **FAIL** In Continuum Engine, integration tests require Docker. — wrong kind (should be Design)
  - The evidence states Docker is required in the integration-tests paragraph and the claim asserts that dependency, so its expected kind is Design rather than Rule.
- **PASS** In Continuum Engine, Continuum.Integration.Tests is organised into Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/ and Services/ folders.
  - The evidence lists Infrastructure, Repos, Clients and Services folders with Infrastructure containing fixtures, credentials and null doubles, and the claim asserts that same structure, so it is sound.
- **PASS** In Continuum Engine, the dividing line is Docker, not layer: a test that needs a live container is an integration test and belongs in the consolidated project.
  - The evidence states Docker rather than layer is the dividing line and a live-container test belongs in the consolidated project, and the claim asserts that same rule, so it is sound.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence states a test running on NSubstitute mocks alone belongs next to its project and the claim asserts that same placement, so it is sound.
- **PASS** In Continuum Engine, Continuum.Models.Tests is the one exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence states Continuum.Models.Tests is the one exception holding every unit and integration model test because all model code is one project, and the claim asserts that same exception, so it is sound.
- **PASS** Continuum.Models.Tests' store tests need only Postgres, so they run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection.
  - The evidence states the store tests need only Postgres and run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection, and the claim asserts that same setup, so it is sound.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence states a test driving hosts or Temporal, such as extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests, and the claim asserts that same placement, so it is sound.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence states a test that needs a model loads nothing itself under LOCAL_LLM U13 and the claim asserts that same prohibition, so it is sound.
- **FAIL** In Continuum Engine, such a test checks the model is loaded and calls Assert.Skip naming the profile to load when it isn't. — not standalone
  - The evidence describes the model-needing test checking the loaded state and calling Assert.Skip naming the profile, but the claim's subject is only 'such a test' without naming the model-needing qualifier, so it is not standalone.
- **PASS** In Continuum Engine, a test calls Assert.Skip when its model is not loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently.
  - The evidence states the test calls Assert.Skip when the model is not loaded because LM Studio returns whatever is loaded and a missing model would otherwise pass silently, and the claim asserts that same rule with its reason, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **PASS** In the Continuum Engine benchmarks extraction corpus, the `_ref/` directory contains upstream reference repos.
  - The evidence states that `_ref/` contains upstream reference repos and the claim asserts only that containment without adding the synchronization detail.
- **PASS** In the Continuum Engine benchmarks extraction corpus, the upstream reference repos in `_ref/` are synchronized via `scripts/sync-refs.ps1`.
  - The evidence states the repos are synchronized via `scripts/sync-refs.ps1` and the claim asserts exactly that mechanism.
- **PASS** In the Continuum Engine benchmarks extraction corpus, files under `_ref/` must never be modified, because the upstream reference repos are read-only reference material.
  - The evidence calls the material read-only and says not to modify files under `_ref/`, and the claim asserts that prohibition with that reason.
- **PASS** The upstream reference repos under `_ref/` are read-only reference material.
  - The evidence describes these repos as read-only reference material and the claim states that same characterization in full.
- **PASS** The full list of reference repos in `_ref/` and their upstream sources is documented in `docs/REFS.md`.
  - The evidence points to `docs/REFS.md` for the full list and upstream sources and the claim asserts that same documentation location.

