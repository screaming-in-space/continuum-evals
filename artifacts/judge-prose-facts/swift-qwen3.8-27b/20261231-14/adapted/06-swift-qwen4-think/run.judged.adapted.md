# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **PASS** The laws of the Context Store consist of one governing spirit and four mechanical invariants.
  - The evidence states the laws have one governing spirit and four mechanical invariants, so the claim's composition is sound.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence says the laws are ordered by precedence, and the claim asserts exactly that without adding anything.
- **PASS** Each law of the Context Store is subordinate to the law above it and is meaningless without that law above it.
  - The evidence says each law is subordinate to the one above it and meaningless without it, so the claim faithfully restates that relationship.
- **PASS** Law Zero is not one of the four mechanical invariants of the laws of the Context Store.
  - The evidence says Law Zero is not one of them, and in context “them” is the set of four mechanical invariants, so the claim's exclusion is supported.
- **FAIL** Law Zero governs where the other laws of the Context Store are silent. — wrong kind (should be Behaviour)
  - The evidence says Law Zero governs where they are silent, and the claim accurately identifies “they” as the other laws.
- **PASS** The status of the laws of the Context Store is Proposed.
  - The metadata gives Status: Proposed, and the claim asserts exactly that status.
- **FAIL** The laws of the Context Store constrain schema, repository, service, retrieval and agent tooling. — wrong kind (should be Behaviour)
  - The metadata says the laws constrain schema, repository, service, retrieval and agent tooling, so the claim accurately lists that scope.

**Missed**
- The laws of the Context Store are related to 04_ACTIVATION and RECALL_AND_ACTIVATION.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **FAIL** A ranking system that weights by authority can be captured. — wrong kind (should be Status)
  - The evidence states exactly that an authority-weighted ranking system can be captured, and the claim repeats only that capability.
- **FAIL** The party most able to capture a ranking system that weights by authority is whoever operates it. — wrong kind (should be Status)
  - The evidence identifies the operator as the party most able to capture the system, which the claim restates in full.
- **FAIL** Laws are used rather than principles for the Context Store because guidance does not survive capture, while invariants enforced in code might. — unsupported, unfaithful
  - The evidence gives only the contrast between guidance and code-enforced invariants, not the explicit choice of laws over principles, so the decision part is unsupported and added.
- **FAIL** Guidance does not survive capture, but invariants enforced in code might. — wrong kind (should be Status)
  - The evidence says guidance does not survive the referred-to capture while code-enforced invariants might, and the claim faithfully resolves 'that' as capture.
- **PASS** The critical constraint on drafting the Context Store's laws is that a law must be mechanically checkable.
  - The evidence explicitly names mechanical checkability as the critical drafting constraint, which the claim states for Context Store laws.
- **FAIL** In the Context Store, "Do not allow false claims to dominate" is unenforceable because nothing there can adjudicate truth. — wrong kind (should be Status)
  - The evidence says the quoted prohibition is unenforceable because the context cannot adjudicate truth, which the claim restates with the Context Store named.
- **PASS** In the Context Store, "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence explicitly defines the quoted law as a predicate over a query plan, and the claim adds only the section context.
- **PASS** The Context Store's laws do not protect truth.
  - The evidence states that the laws do not protect truth, which the claim restates as a purpose limitation.
- **PASS** The Context Store's laws protect the process by which a store can be corrected.
  - The evidence states that the laws protect the correction process, which the claim restates as their purpose.
- **PASS** Nothing below the "Why laws rather than principles" heading in CONTEXT_LAWS.md asserts that anything is true.
  - The evidence says nothing below asserts truth, and with the section context the claim faithfully scopes that 'below' to the named heading and file.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The clauses "Be truthful." and "Do no evil." are unusable as written not because they are vague but because they are levers. — wrong kind (should be Status)
  - The evidence says the two clauses are unusable as written and gives their being levers as the reason, which is exactly what the claim asserts.
- **FAIL** The force of lever clauses like "Be truthful." and "Do no evil." depends entirely on who defines the words. — unfaithful
  - The evidence states that the force of the named clauses depends entirely on who defines the words, but the claim generalizes that to lever clauses like those examples.
- **FAIL** Redefining a word is far cheaper than changing code, so a lever clause's force can be shifted by redefining its words. — unfaithful
  - The evidence gives that force depends on who defines words and that redefining is cheaper than changing code, but the claim adds the inferred conclusion that force can be shifted by redefining words.
- **PASS** A spirit clause launders whatever the current definition happens to be.
  - The evidence explicitly says a spirit clause launders whatever the current definition happens to be, matching the claim.
- **FAIL** "We comply with Law Zero" becomes unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence says the compliance phrase becomes unfalsifiable when the audited party controls the definition, which is what the claim states.
- **PASS** "Don't be evil" failed for years before it was removed, while it meant whatever its author said it meant.
  - The evidence states that 'Don't be evil' failed for years before removal while meaning whatever its author said, which the claim reproduces.
- **PASS** When a definition is made to close on itself, such as "good is what we do, and we do good", the principle is not merely weak but actively providing cover.
  - The evidence says a self-closing definition makes a principle actively provide cover, and the claim states that with the same example and condition.
- **PASS** Law Zero is deliberately not a claim about truth or goodness.
  - The evidence says Law Zero is deliberately not a claim about truth or goodness, which is exactly the claim.
- **PASS** Law Zero is a correspondence property: does what the system shows match what the system holds?
  - The evidence defines Law Zero as a correspondence property asking whether shown content matches held content, matching the claim.
- **PASS** Law Zero's correspondence property checks whether what the system shows matches what the system holds.
  - The evidence says Law Zero is the correspondence property of shown versus held content, and the claim restates that without adding new content.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides, what the system shows and what the system holds, are inspectable.
  - The evidence says the correspondence property is harder to redefine because both sides are inspectable, which the claim names and asserts.
- **PASS** The Context Store misrepresents a claim when it holds a claim with one corroborating author and thin activation and the interface presents it as settled, whether or not the claim is true and whether or not anyone agrees about what "truth" means.
  - The evidence says that presenting a thinly supported claim as settled is a misrepresentation regardless of truth or consensus, which the claim states.
- **PASS** Nobody has to adjudicate the world in order to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence says the mismatch can be adjudicated without adjudicating the world, and the claim identifies the mismatch as shown versus held content.
- **FAIL** The narrowing of Law Zero costs reach and buys teeth. — wrong kind (should be Design)
  - The evidence says the narrowing costs reach and buys teeth, and the claim restates that as a property of Law Zero's narrowing.
- **FAIL** Law Zero says nothing about whether the Context Store's contents are good. — wrong kind (should be Definition)
  - The evidence says Law Zero says nothing about the goodness of the store's contents, which the claim asserts.
- **PASS** Law Zero says only that the Context Store may not lie about itself.
  - The evidence says Law Zero says only that the store may not lie about itself, which is the same requirement the claim states.
- **FAIL** In the Context Store's Law Zero, the interface must not present a thin retrieval as a confident one. — unfaithful
  - The evidence gives the prohibition not to present a thin retrieval as confident, but it does not name the interface as the obligated actor.
- **FAIL** In the Context Store's Law Zero, the interface must not smooth away uncertainty because the interface looks better without it. — unfaithful
  - The evidence prohibits smoothing away uncertainty for the stated interface-related reason, but it does not say the interface itself must not do the smoothing.
- **PASS** In the Context Store's Law Zero, the system says "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence says to say 'I do not recall anything relevant' rather than fill with the least-irrelevant thing, and the claim assigns that to the system, which matches the store subject.
- **PASS** A system that cannot express ignorance will confabulate.
  - The evidence explicitly says a system that cannot express ignorance will confabulate, matching the claim.
- **PASS** In the Context Store's Law Zero, the system shows the reasoning when asked, including when the reasoning is unflattering.
  - The evidence says to show reasoning when asked, including when unflattering, and the claim restates that with the same condition.
- **FAIL** In the Context Store's Law Zero, the interface must not imply more corroboration, more authority, or more currency than the record supports. — unfaithful
  - The evidence prohibits implying more corroboration, authority, or currency than the record supports, but it does not name the interface as the obligated actor.
- **FAIL** The Context Store can be wrong about the world and still be truthful. — wrong kind (should be Behaviour)
  - The evidence says a store can be wrong about the world and still be truthful, and the claim applies that to the Context Store.
- **PASS** The Context Store cannot be truthful while misrepresenting what it holds.
  - The evidence says a store cannot be truthful while misrepresenting what it holds, which is the same assertion the claim makes.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **PASS** Asimov's Zeroth Law protects humanity above protecting any individual.
  - The evidence defines Asimov's Zeroth Law as protecting humanity above protecting any individual, and the claim asserts exactly that definition.
- **FAIL** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good. — not atomic
  - The evidence says the Zeroth Law was added as an upgrade and that it licensed robots to harm people, so the claim is supported but combines two separable assertions in one fact.
- **PASS** A spirit that can override rules is not a spirit.
  - The evidence directly states that a spirit that can override rules is not a spirit, and the claim restates that definition.
- **FAIL** A spirit that can override rules is a rule with unbounded scope, not a spirit. — unsupported, unfaithful
  - The quoted evidence only says the thing is a rule with unbounded scope, so it does not support the added assertion that it is not a spirit.
- **PASS** A spirit that can override rules, being a rule with unbounded scope, will be used to justify anything.
  - In the section's context, the quoted evidence says the rule with unbounded scope will be used to justify anything, which is the behavioural consequence asserted by the claim.
- **PASS** The Context Store's four laws are binding.
  - The evidence states that the four laws are binding, and the section identifies those laws as the Context Store's laws, so the claim is a clear standalone rule.
- **PASS** Law Zero never authorises breaking one of the Context Store's four binding laws.
  - The evidence says Law Zero never authorises breaking one law, and the claim correctly resolves that to one of the Context Store's four binding laws.
- **PASS** Law Zero governs the space the Context Store's four laws do not reach.
  - The evidence says Law Zero governs the space the laws do not reach, and the claim names that behaviour with the full Context Store subject.
- **FAIL** When the spirit seems to require violating a Context Store law, that is a signal that the law is wrong. — not standalone
  - The evidence says the apparent need to violate a law signals that the law is wrong, but the claim uses the undefined noun phrase 'the spirit' rather than naming Law Zero.
- **FAIL** A law the spirit seems to require violating should be amended deliberately and in the open, never circumvented in the name of a higher good. — not standalone
  - The evidence prescribes deliberate, open amendment and forbids circumvention, but the claim uses 'the spirit' without naming Law Zero for standalone reading.

**Missed**
- Asimov got the precedence part of his Zeroth Law formulation wrong.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the Context Store's First Law, no claim may be destroyed or altered.
  - The evidence states the prohibition directly and the claim asserts exactly that prohibition.
- **PASS** Under the Context Store's First Law, a claim may only be superseded by another claim.
  - The evidence says a claim may only be superseded by another claim, and the claim asserts only that part.
- **PASS** Under the Context Store's First Law, the superseded claim remains queryable forever.
  - The evidence says the superseded claim remains queryable forever, and the claim asserts exactly that.
- **PASS** Under the Context Store's First Law, everything else depends on the record existing.
  - The evidence gives the dependence of everything else on the record existing, which the claim states as the rationale.
- **PASS** Under the Context Store's First Law, append-only context_lineage enforces the First Law.
  - The table row identifies append-only context_lineage as an enforcement mechanism for the First Law, and the claim states that.
- **PASS** Under the Context Store's First Law, the append-only context_lineage enforcement is located in 012_create-context-lineage.sql.
  - The table row gives 012_create-context-lineage.sql as the location for append-only context_lineage, and the claim asserts that location.
- **PASS** Under the Context Store's First Law, re-ingest uses supersede-and-insert, never update-in-place.
  - The table row states the re-ingest enforcement rule as supersede-and-insert, never update-in-place.
- **PASS** Under the Context Store's First Law, the supersede-and-insert rule is implemented in ContextRepo.ReplaceSourceAsync.
  - The table row gives ContextRepo.ReplaceSourceAsync as the location for the supersede-and-insert rule, so the implementation-location reading is sound.
- **PASS** Under the Context Store's First Law, decay is computed at query time, never written back.
  - The table row states that decay is computed at query time and never written back.
- **PASS** Under the Context Store's First Law, the query-time-decay rule is documented in 04_ACTIVATION B_i.
  - The table row points to 04_ACTIVATION B_i as the location for the query-time-decay rule.
- **PASS** Under the Context Store's First Law, no DELETE path is allowed outside the GDPR user cascade.
  - The table row states that there is no DELETE path outside the GDPR user cascade.
- **PASS** Under the Context Store's First Law, the no-DELETE rule is defined in IContextRepo.
  - The table row gives IContextRepo as the location for the no-DELETE rule, so the definition-location reading is sound.

**Missed**
- The First Law of the Context Store is called Preservation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law of Contestability as first drafted covered only contradiction, and that is not enough.
  - The evidence states exactly that the first-drafted law covered only contradiction and was insufficient, and the claim restates that historical status without adding new conditions.
- **PASS** Under the Third Law of Contestability, consensus means several independent authors, grounded in sources, exercised in use.
  - The evidence gives the definition of consensus, and the claim restates it under the named Third Law without changing the meaning.
- **PASS** Under the Third Law of Contestability, unexamined means one person said it once and nobody ever checked.
  - The evidence gives the definition of unexamined, and the claim restates it under the named Third Law without changing the meaning.
- **PASS** Consensus and unexamined are opposite epistemic situations and are indistinguishable if the only thing surfaced is conflict.
  - The evidence says the two situations are opposite and conditionally indistinguishable when only conflict is surfaced, and the claim restates that design-level relationship faithfully.
- **FAIL** The indistinguishability of consensus and unexamined when only conflict is surfaced is the ordinary confusion between absence of evidence and evidence of absence. — wrong kind (should be Definition)
  - The evidence identifies the described indistinguishability as the ordinary confusion between absence of evidence and evidence of absence, and the claim restates that identification.
- **PASS** A Context Store that only flags disagreement will reliably present an unexamined case as if it were the consensus case.
  - The section identifies consensus and unexamined as the two cases, and the evidence says a store that only flags disagreement presents the second as if it were the first, so the claim is a faithful paraphrase of that behaviour.
- **PASS** R7 requires that concreteness be reported, not assumed.
  - The evidence gives R7 as the rule that concreteness is reported, not assumed, and the claim restates that requirement.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, and never exercised.
  - The evidence says every result carries the listed deficits, and the claim restates the list under R7 without adding items.
- **PASS** Under R7, the deficits a result carries are reported as disclosure, not as a score to be optimised.
  - The evidence says the carried deficits are disclosure, not a score to be optimised, and the claim attributes that correctly to R7's deficits.
- **PASS** R7's reporting of concreteness is not an additional feature bolted onto Law Zero; it is Law Zero.
  - The evidence says the concreteness reporting is not an add-on to Law Zero but is Law Zero, and the claim restates that structural identity.
- **FAIL** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit forbids. — not standalone
  - The evidence states that presenting a thin unexamined claim with the same confidence as a corroborated one misrepresents the store and is forbidden by the spirit, and the claim restates that rule, though it leaves the store and spirit unidentified.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated.
  - The evidence says covering contradiction alone was an under-implementation of an already stated rule, and the claim restates that historical judgment.

**Missed**
- The Third Law of Contestability is presented under the heading 'Silence is not agreement'.
- An uncontested claim may be either consensus or unexamined.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the store, not everything is equally replaceable.
  - The evidence states the store's uneven replaceability directly, and the claim repeats that fact without adding anything.
- **PASS** In the store, the Four Laws treat all content as if it were equally replaceable.
  - The evidence says the Four Laws treat the unevenly replaceable store as if it were equally replaceable, which is what the claim states.
- **PASS** In the store, content is divided into three tiers by what survives a rebuild.
  - The evidence identifies three tiers defined by what survives a rebuild, and the claim summarizes that structure without adding a new condition.
- **PASS** In the store's tiering, the Derived tier holds entries and corpus chunked from an ingested document.
  - The table row names the Derived tier's example as entries and corpus chunked from an ingested document, supporting the definition.
- **FAIL** In the store's tiering, Derived content is reproducible: re-ingest the document. — wrong kind (should be Status)
  - The table row says Derived content is reproducible by re-ingesting the document, which is exactly the property and method asserted.
- **PASS** In the store's tiering, the Witnessed tier holds a claim extracted from a conversation or a directly typed assertion.
  - The table row names the Witnessed tier's examples as a claim from a conversation or a directly typed assertion, supporting the definition.
- **PASS** In the store's tiering, Witnessed content is not reproducible, because the moment happened once.
  - The table row says Witnessed content is not reproducible because the moment happened once, and the claim states that fact and reason.
- **PASS** In the store's tiering, the Adjudicated tier holds adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong".
  - The table row gives the Adjudicated tier's examples as those adjudicative statements, supporting the claim's definition.
- **PASS** In the store's tiering, Adjudicated content is never reproducible, because it is human judgement.
  - The table row says Adjudicated content is never reproducible because it is human judgement, which the claim restates.
- **PASS** Derived content is cheap.
  - The evidence explicitly says Derived content is cheap, and the claim says the same.
- **FAIL** Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store. — wrong kind (should be Behaviour)
  - The evidence says derived content is purged and rebuilt in the named cases, so the conditional behavior is supported.
- **PASS** Derived content may be purged and rebuilt freely.
  - The evidence says one should be able to purge and rebuild derived content freely, which supports the claim that it may be done freely.
- **FAIL** Adjudications are the opposite of derived content: they are not cheap and not regenerable. — unsupported, unfaithful, not atomic
  - The quoted evidence only says adjudications are the opposite, while the claim adds that they are not cheap and not regenerable.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence defines adjudications as the accumulated output of the neuromancer's unique job, and the claim repeats that definition.
- **PASS** Nothing regenerates adjudications.
  - The evidence explicitly says nothing regenerates them, and the claim names adjudications as the subject.
- **PASS** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system.
  - The evidence states the same consequence of storing adjudications with regenerable content, and the claim makes the referent explicit.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`.
  - The evidence says adjudications live apart in context_adjudications, and the claim identifies the separation from regenerable content.
- **PASS** The `context_adjudications` table is append-only.
  - The evidence lists append-only as a property of context_adjudications, and the claim states that property.
- **PASS** The `context_adjudications` table is outside the purge path.
  - The evidence lists outside the purge path as a property of context_adjudications, and the claim states that property.

**Missed**
- Adjudications are the opposite of derived content.
- Adjudications are the only irreplaceable thing in the system.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new `entry_id` values.
  - The evidence directly states that a purge-and-rebuild mints new `entry_id` values, so the claim is fully supported.
- **PASS** In the adjudication record, any judgement referencing an `entry_id` dangles after a purge-and-rebuild mints new `entry_id` values.
  - The evidence states that new `entry_id` values from a purge-and-rebuild make any judgement referencing one dangle.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence directly says adjudications anchor on content hash plus source path plus section path.
- **PASS** Adjudications anchor on content hash plus source path plus section path because that identity is reproduced by a rebuild when the underlying material is unchanged.
  - The evidence gives the rebuild reproducibility of that identity as the reason for the content-based anchoring.
- **FAIL** A rebuild reproduces that anchor identity when the underlying material is unchanged. — not standalone
  - The evidence supports the rebuild behaviour, but the claim uses “that anchor identity” without naming the identity in full.
- **PASS** When the underlying material has changed, an adjudication's anchor fails to resolve, loudly.
  - The evidence says that when the material has changed, the anchor fails to resolve loudly.
- **FAIL** In the adjudication record, an anchor that fails to resolve loudly when the material has changed is correct rather than unfortunate. — wrong kind (should be Status)
  - The evidence evaluates the loud anchor failure as correct rather than unfortunate, but that is an assessment of truth rather than a rule.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph.
  - The evidence directly says a neuromancer’s judgement does not automatically transfer to a rewritten paragraph.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated, or introduced something new.
  - The evidence gives the possible fix-or-introduction consequence as the reason the judgement does not automatically transfer.
- **PASS** A dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it".
  - The evidence directly says a dangling adjudication becomes a queue item with that message.
- **FAIL** In the adjudication record, turning a dangling adjudication into a queue item that says the judgement has lost its target and must be re-examined is the honest outcome. — unsupported, unfaithful, wrong kind (should be Status)
  - The evidence supports the queue item and honest outcome, but the claim adds a “must” obligation that the quoted message does not assert as a system rule.
- **FAIL** In the adjudication record, silently re-applying a dangling adjudication would be fabrication, so it is never done silently. — unsupported, unfaithful
  - The evidence says silent re-application would be fabrication, but it does not state that it is never done silently.
- **FAIL** In the adjudication record, silently dropping a dangling adjudication would be loss, so it is never dropped silently. — unsupported, unfaithful
  - The evidence says silent dropping would be loss, but it does not state that it is never dropped silently.

**Missed**
- The adjudication record is anchored by content, not by `entry_id`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **PASS** In Tier 2 of the Context Store's enforcement, "ethics linter" is the wrong name because the moment a tool claims to encode morality, whoever controls that encoding controls what counts as moral.
  - The evidence says the ethics-linter name is wrong and gives the control-over-morality reason, which is the rationale for the naming decision.
- **FAIL** Naming Tier 2 an ethics linter would ship the redefinition attack from "Why this is narrow" as a NuGet package given the authority of a build error. — wrong kind (should be Decision)
  - The evidence links claiming to encode morality with shipping the redefinition attack as a NuGet package with build-error authority, and the section context makes Tier 2 the subject.
- **PASS** A linter does not determine correctness; a linter detects patterns known to precede defects.
  - The evidence defines what a linter does by stating it does not determine correctness and detects defect-preceding patterns.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - The evidence lists heuristic, false-positive-prone, and suppressible as properties of the linter’s detection.
- **FAIL** A linter never says the code is good; a linter only says that something smells. — wrong kind (should be Behaviour)
  - The evidence says a linter never says code is good and only says something smells.
- **PASS** In Tier 2 of the Context Store's enforcement, a linter's posture of never calling code good and only reporting that something smells is exactly the right epistemic posture.
  - The evidence calls that linter posture exactly the right epistemic posture in the Tier 2 context.
- **PASS** Tier 2 of the Context Store's enforcement is `Continuum.Analyzers`, which checks Law violations rather than virtue.
  - The evidence names Continuum.Analyzers as the Tier 2 component checking Law violations rather than virtue.
- **FAIL** CTX0001 detects a `DELETE` against a `continuum.context_*` table outside the cascade, and it maps to the First Law. — wrong kind (should be Behaviour)
  - The table row states CTX0001 detects the specified DELETE pattern and maps it to the First Law.
- **FAIL** CTX0002 detects an `UPDATE` against `context_lineage`, and it maps to the First Law, because `context_lineage` is append-only. — wrong kind (should be Behaviour)
  - The table row states CTX0002 detects UPDATE against context_lineage, gives append-only as the reason, and maps it to the First Law.
- **PASS** The `context_lineage` table is append-only.
  - The table row explicitly says context_lineage is append-only.
- **FAIL** CTX0003 detects a decayed or computed activation value written to a column, and it maps to the First Law. — wrong kind (should be Behaviour)
  - The table row states CTX0003 detects the specified activation-write pattern and maps it to the First Law.
- **FAIL** CTX0004 detects activation computed without a floor term, and it maps to the Second Law. — wrong kind (should be Behaviour)
  - The table row states CTX0004 detects activation computed without a floor term and maps it to the Second Law.
- **FAIL** CTX0005 detects candidate filtering before scoring, and it maps to the Second Law. — wrong kind (should be Behaviour)
  - The table row states CTX0005 detects candidate filtering before scoring and maps it to the Second Law.
- **PASS** The cascade anti-pattern is candidate filtering before scoring.
  - The table row identifies candidate filtering before scoring as the cascade anti-pattern.
- **FAIL** CTX0006 detects a `RecallResult` consumed for `.Included` alone with disclosure fields discarded, and it maps to the Third and Zero Laws. — wrong kind (should be Behaviour)
  - The table row states CTX0006 detects the specified RecallResult consumption pattern and maps it to the Third and Zero Laws.
- **FAIL** CTX0007 detects rendering an entry without its `ConcretenessDeficit` flags, and it maps to the Third Law. — wrong kind (should be Behaviour)
  - The table row states CTX0007 detects rendering without ConcretenessDeficit flags and maps it to the Third Law.
- **FAIL** CTX0008 detects a write path producing no lineage row, and it maps to the Fourth Law. — wrong kind (should be Behaviour)
  - The table row states CTX0008 detects a write path with no lineage row and maps it to the Fourth Law.
- **PASS** CTX0006 is the candidate diagnostic closest to catching a Law Zero violation mechanically.
  - The evidence says CTX0006 is the one closest to catching a Law Zero violation mechanically.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor. — not standalone, wrong kind (should be Behaviour)
  - The evidence states the disclosure does nothing if every caller drops it, but the claim does not identify which disclosure it means.

**Missed**
- CTX0001 through CTX0008 are candidate diagnostics, not final diagnostics.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Under the Context Store's threat model, which parties are hard to tamper with is an answer that is changing.
  - The evidence says the answer about currently hard-to-tamper parties is changing, and the claim states that same changing answer in the Context Store threat model.
- **PASS** Today the reasoner in the Context Store is a partial check.
  - The evidence explicitly says today the reasoner is a partial check, and the claim adds only the Context Store context.
- **FAIL** A hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Status)
  - The evidence states that a hosted frontier model is a party the operator cannot silently modify, but that is a current threat-model status rather than a design fact.
- **FAIL** If the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided. — not standalone
  - The evidence supports the stated model capabilities, but the claim uses context-dependent terms like “the model” and “the store” rather than naming them in full.
- **PASS** The separation of powers between a captured store and an uncaptured model is genuine, if accidental.
  - The evidence calls the described separation genuine if accidental, and the claim names the same separation.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence says “it is temporary,” with the preceding sentence making clear that the reasoner’s partial-check role is the temporary thing.
- **PASS** Today local models are already viable as the reasoner in the Context Store.
  - The evidence says local models are already viable in this setting, and the section’s preceding context makes that setting the Context Store reasoner.
- **PASS** LM Studio is the default provider for the Context Store.
  - The evidence explicitly says LM Studio is the default provider, and the claim supplies the Context Store context from the section.
- **PASS** Local models are expected to get only easier to run well.
  - The evidence says local models will only get easier to run well, and the claim weakens that to an expectation without adding anything false.
- **FAIL** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command. — wrong kind (should be Behaviour)
  - The evidence states exactly what a locally-run model can be modified to do, and the claim reports only that capability.
- **FAIL** Once a locally-run model confabs on command, the operator controls both the record and the reasoner and the separation of powers is gone. — not standalone, wrong kind (should be Behaviour)
  - The evidence supports the consequence of a confabulating local model, but the claim relies on unqualified terms such as “the record” and “the reasoner.”
- **PASS** In the Context Store, no safeguard may depend on model behaviour, because enforcement that leans on "the LLM will notice" evaporates exactly when it is needed.
  - The evidence gives the rule and its reason together, and the claim preserves both without strengthening them.
- **FAIL** The fact that enforcement leaning on the LLM noticing evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer. — wrong kind (should be Design)
  - The evidence says this point is the strongest argument for keeping the Four Laws mechanical and in the data layer, and the claim states that argument alone.
- **PASS** Law Zero is to be a correspondence property rather than a judgement the model is asked to make.
  - The evidence says this point is the strongest argument for Law Zero being a correspondence property rather than a model judgement, and the claim reports that intended character of Law Zero.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The evidence explicitly frames the durable defence as tamper-evidence rather than incorruptibility, which is a choice between alternatives.
- **PASS** The two tamper-evidence mechanisms for the Context Store are not built.
  - The evidence says the two mechanisms are neither built, and the claim names them as the Context Store tamper-evidence mechanisms.
- **PASS** Each `context_lineage` row carries a hash of its predecessor.
  - The evidence states that each context_lineage row carries a hash of its predecessor under the hash-chained lineage mechanism.
- **FAIL** The tamper-evidence mechanism in which each `context_lineage` row carries a hash of its predecessor is called hash-chained lineage. — wrong kind (should be Definition)
  - The evidence labels the described mechanism “Hash-chained lineage,” and the claim defines that term by the described mechanism.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence says retroactive edits stop being silent because the chain breaks, and the claim preserves that cause and effect.
- **FAIL** Under hash-chained lineage an operator can still change the audit, but not invisibly. — wrong kind (should be Behaviour)
  - The evidence says an operator can still change the audit but not invisibly, which is a property of the proposed mechanism rather than a current status.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence explicitly says AuthorKind.Agent should record the model and version, not merely “an agent,” and the claim repeats that intent.
- **PASS** When model identity is recorded as provenance, a model swap or a fine-tune becomes a visible discontinuity.
  - The evidence says a model swap or fine-tune becomes a visible discontinuity once model identity is recorded, and the claim names that condition.
- **PASS** With model identity recorded as provenance, assertions from before and after a model swap stay distinguishable rather than blending together.
  - The evidence says assertions from before and after stay distinguishable rather than blending, and the claim narrows that to a model swap without adding anything.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence says both mechanisms are cheap additions to context_lineage, and the claim names both mechanisms.
- **PASS** Today `context_lineage` is already append-only.
  - The evidence says context_lineage is already append-only, and the claim supplies the present-tense reading of “already.”
- **FAIL** Neither hash-chained lineage nor model identity as provenance prevents capture. — wrong kind (should be Behaviour)
  - The evidence says neither mechanism prevents capture, and the claim names the two mechanisms, but this is a behavioural property of the mechanisms rather than a current status.
- **PASS** Both mechanisms make a capture legible afterwards.
  - The evidence says both mechanisms make capture legible afterwards, and the claim names both mechanisms and the effect.
- **FAIL** Making a capture legible afterwards is the only category of defence that survives the operator being the adversary. — wrong kind (should be Status)
  - The evidence says making capture legible afterwards is the only category of defence that survives the operator being the adversary, and the claim reports that classification.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The Context Store's Precedence resolution rule has three steps, applied in order.
  - The evidence states there are three steps in order, and the section heading identifies them as the Precedence resolution rule.
- **FAIL** The Context Store's Precedence resolution rule replaces "do no harm" where harm is forced. — wrong kind (should be Purpose)
  - The evidence says this three-step rule is what replaces 'do no harm' where harm is forced, which is the claim's assertion.
- **PASS** The first step of the Context Store's Precedence resolution rule is to prefer the reversible harm.
  - The evidence directly names the first step as preferring the reversible harm.
- **FAIL** In the Context Store, omitting an entry from one context is reversible because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence says omission is reversible because the next turn can include the entry, matching the claim.
- **PASS** In the Context Store, deleting a row is not reversible.
  - The evidence says deleting a row is not, in the reversible/irreversible contrast, so the claim is sound.
- **PASS** In the Context Store, pruning an event is not reversible.
  - The evidence says pruning an event is not, in the reversible/irreversible contrast, so the claim is sound.
- **PASS** In the Context Store's Precedence resolution rule, where the choice is between a loss that can be undone and one that cannot, the system takes the reversible one.
  - The evidence prescribes taking the reversible loss when the choice is between reversible and irreversible loss.
- **PASS** In the Context Store's Precedence resolution rule, the reversible loss is taken even when it is larger in the moment.
  - The evidence explicitly says the reversible loss is taken even when it is larger in the moment.
- **FAIL** The prefer-the-reversible-harm principle is already load-bearing elsewhere in the Context Store's design: decay is a view rather than a write, and supersession appends rather than deletes. — not atomic
  - The evidence gives the claim's two examples, but the claim bundles a general design assertion with two separate design facts.
- **PASS** In the Context Store, decay is a view rather than a write.
  - The evidence directly states that decay is a view rather than a write.
- **PASS** In the Context Store, supersession appends rather than deletes.
  - The evidence directly states that supersession appends rather than deletes.
- **FAIL** Precedence makes the prefer-the-reversible-harm principle explicit as the tiebreaker. — not standalone
  - The evidence says Precedence makes the principle explicit as the tiebreaker, but the claim names the subject only as 'Precedence' rather than the full Context Store's Precedence resolution rule.
- **PASS** The second step of the Context Store's Precedence resolution rule is to make the choice visible.
  - The evidence directly names the second step as making the choice visible.
- **PASS** In the Context Store's Precedence resolution rule, the system must never omit silently.
  - The evidence gives 'Never omit silently' as part of the second-step rule, and the surrounding text frames the rule as applying to the system's behavior.
- **FAIL** The system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - The evidence directly states that the system cannot decide which side of a trolley case is better.
- **FAIL** The system can refuse to hide that the system pulled the lever. — wrong kind (should be Behaviour)
  - The evidence directly states that the system can refuse to hide that it pulled the lever.
- **PASS** An assembly that omits must say so: how many candidates cleared threshold, how many were included, and on what ordering.
  - The evidence directly requires an omitting assembly to say how many cleared threshold, how many were included, and the ordering.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - The evidence directly requires a pruning pass to record what it pruned.
- **FAIL** Making the choice visible is Law Zero as a correspondence property doing its actual work: if something was lost, representing the result as complete is a misrepresentation of what is held. — not atomic, wrong kind (should be Definition)
  - The evidence gives both the Law Zero identification and the misrepresentation consequence, so the claim asserts more than one separable fact.
- **PASS** If something was lost, representing the result as complete is a misrepresentation of what is held.
  - The evidence directly states that representing a lost result as complete misrepresents what is held.
- **PASS** The third step of the Context Store's Precedence resolution rule is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The evidence directly states the third step: escalate rather than decide when harm is irreversible and forced.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - The evidence directly states that the system may not make an unrecoverable choice unilaterally.
- **PASS** The system may demand an irreversible decision from explicit configured policy, or from the neuromancer.
  - The evidence says it gets to demand one from explicit configured policy or the neuromancer, matching the claim's 'may demand'.
- **FAIL** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed. — wrong kind (should be Design)
  - The evidence directly states the worst-outcome ranking and its reason, so the claim is faithful though not a deontic rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix or a milestone — ends with the end-to-end item, and no other item substitutes for it.
  - The evidence states that every Definition of Done ends with this item and that no other item substitutes for it, which is exactly what the claim asserts.
- **PASS** In Continuum Engine, a change is not done merely because it is built, merely because it compiles, or merely because tests pass.
  - The evidence lists building, compiling, and passing tests as not done, and the claim asserts only that those conditions do not make a change done.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done in the same terms as the claim: exercised through a real user/workflow path against real services, stores, and models, with the result inspected and correct.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence directly states that every plan's last step is the proof, which matches the claim.
- **FAIL** In Continuum Engine, the proof is carried out by launching the work as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path. — wrong kind (should be Rule)
  - The evidence gives the required proof actions as launching via AppHost or Console, or running integration tests that drive the real path.
- **PASS** In Continuum Engine, after the work is launched as the proof, the result must be shown.
  - The evidence says to show the result after the preceding proof step, and the claim asserts that the result must be shown after launch-based proof.
- **PASS** In Continuum Engine, once the proof is done the work must be closed out.
  - The evidence says to close it out after the proof-related steps, and the claim asserts that closing out is required once the proof is done.
- **PASS** In Continuum Engine, closing out work includes updating the documentation it affects, including each touched project's `README.md`.
  - The evidence lists updating affected documentation, including each touched project's README.md, as part of closeout.
- **PASS** In Continuum Engine, closing out work includes updating `docs/arch/FINDINGS.md` with what is complete.
  - The evidence lists updating docs/arch/FINDINGS.md with what is complete as part of closeout.
- **PASS** In Continuum Engine, closing out work includes updating the feature's journal entry.
  - The evidence lists updating the feature's journal entry as part of closeout.
- **FAIL** In Continuum Engine, a journal has one entry per feature per day, as recorded in `docs/journal/JOURNAL.md`. — unsupported, unfaithful, wrong kind (should be Rule)
  - The evidence says there is one journal entry per feature per day and points to docs/journal/JOURNAL.md, but it does not say that this rule is recorded in that file.
- **FAIL** On 2026-09-25 the requirement that work be measured, not assumed, was added to the Definition of Done in Continuum Engine. — wrong kind (should be Status)
  - The evidence shows that the 'Measured, not assumed' item was added on 2026-09-25 within the Definition of Done section.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence directly states that a core critical feature has a BenchmarkDotNet benchmark of its functions.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console.
  - The evidence directly states that a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console.
- **PASS** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`.
  - The evidence states that all benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks.
- **FAIL** In Continuum Engine, the Console only parses, composes and prints; it does not hold the benchmark code. — unsupported, unfaithful
  - The quoted evidence only says the Console parses, composes, and prints, and does not itself state that the Console does not hold benchmark code.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence states that results are checked in as OVERVIEW.md and per-benchmark RESULTS.md so they cannot be lost again.
- **PASS** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`.
  - The evidence states that a run's files go to docs/benchmarks/<benchmark>/<runtime>/, with durable-inference/vllm/ as an example.
- **FAIL** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis, while each `RESULTS.md`, summary and note stays in the documentation. — not atomic
  - The evidence states both that raw data is moved to ../thread-unsafe for analysis and that RESULTS.md, summaries, and notes stay in the benchmark documentation.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence directly states that a benchmark may be deferred when the user asks.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence directly states that a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence states that a benchmark study follows docs/benchmarks/BRIEF.md, which is exactly the claim's narrower assertion.
- **FAIL** In Continuum Engine, a benchmark study must have settings matched and every difference written down before the first run. — not atomic
  - The evidence includes the requirement that settings be matched and every difference written down before the first run as part of following BRIEF.md.
- **FAIL** In Continuum Engine, a benchmark study pins every address to an IP and keeps each runtime alone on the card. — not atomic
  - The evidence includes both address pinning to an IP and each runtime being alone on the card, which are separate requirements.
- **FAIL** In Continuum Engine, a benchmark study keeps loggers running throughout and keeps every run. — not atomic
  - The evidence includes both loggers running throughout and every run being kept, which are separate requirements.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence states that anything touching a model must pass the four named conditions from LOCAL_LLM.md.
- **PASS** In Continuum Engine, if the work could not be run end to end, that must be said.
  - The evidence says to say so if it could not be run end to end, which matches the claim.
- **PASS** In Continuum Engine, work that could not be run end to end is reported as unfinished, with what was not run, why, and what it would take.
  - The evidence says to report it as unfinished with what was not run, why, and what it would take.
- **PASS** In Continuum Engine, "most of it" must never be rounded up to "done".
  - The evidence directly says never to round 'most of it' up to 'done'.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence directly states that a component with no callers is not a working system.

**Missed**
- In Continuum Engine, if a change does not work end to end, it is not finished.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, developers apply judgment when using the design principles.
  - The evidence is a directive to apply judgment, and the section context makes the design principles the subject of that judgment.
- **PASS** The Continuum Engine design principles describe why, and are used to reason about novel situations.
  - The evidence says these describe why and are to be used to reason about novel situations, which states their purpose.
- **PASS** In Continuum Engine, the "Async all the way" rule forbids using `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence directly forbids `.Result`, `.Wait()`, and `Task.Run()` under the named rule.
- **PASS** In Continuum Engine, every public method accepts and propagates a `CancellationToken`.
  - The evidence explicitly states that every public method accepts and propagates a `CancellationToken`.
- **PASS** In Continuum Engine, endpoints contain no business logic.
  - The evidence states that there is no business logic in endpoints.
- **PASS** In Continuum Engine, calls flow from endpoints to services to repos/clients, and that boundary is strict.
  - The arrow and the phrase "Strict boundary" describe the endpoint-to-services-to-repos/clients flow and its strictness.
- **PASS** In Continuum Engine, multi-step logic in repository operations is unified into a single SQL statement using a CTE or a multi-table UPDATE.
  - The evidence directs unifying multi-step logic into single SQL using a CTE or multi-table UPDATE.
- **FAIL** In Continuum Engine, Postgres owns atomicity for repository operations. — wrong kind (should be Design)
  - The evidence assigns atomicity to Postgres, describing how repository atomicity is handled.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence directly says CAS return values are never discarded.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines a `false` CAS return value as meaning the precondition failed.
- **PASS** In Continuum Engine, when a CAS returns `false`, code must throw or log.
  - The evidence requires throwing or logging when a CAS returns `false`.
- **PASS** In Continuum Engine, failure paths get equal design attention.
  - The evidence directly states that failure paths get equal design attention.
- **PASS** In Continuum Engine, every workflow phase is examined for what happens if it fails after the prior phase succeeded, and whether the state is recoverable.
  - The evidence requires considering, for every workflow phase, failure after the prior phase and recoverability.
- **PASS** In Continuum Engine, tenant verification happens on every mutation.
  - The evidence's heading directly requires tenant verification on every mutation.
- **PASS** In Continuum Engine, each HTTP call is an independent trust boundary, so validation from a prior call is never relied on.
  - The evidence states that each HTTP call is an independent trust boundary and forbids relying on prior validation.
- **PASS** In Continuum Engine, Redis is the fast path and Postgres is truth.
  - The evidence assigns Redis the fast-path role and Postgres the truth role.
- **PASS** In Continuum Engine, code does not flip to Postgres-first without being asked.
  - The evidence forbids flipping to Postgres-first without being asked.
- **PASS** In Continuum Engine, when a CAS affects rows (`rowsAffected > 0`), cached projections are invalidated via `SafeRemoveAsync`.
  - The evidence says that on `rowsAffected > 0`, cached projections are invalidated via `SafeRemoveAsync`.
- **PASS** In Continuum Engine, cache invalidation via `SafeRemoveAsync` is best-effort and code never blocks on cache failure.
  - The parenthetical in the evidence says the cache removal is best-effort and must never block on cache failure.
- **PASS** In Continuum Engine, the gateway does no full-output serialization.
  - The evidence explicitly says there is no full-output serialization in the gateway.
- **PASS** In Continuum Engine, the gateway streams Redis straight to the HTTP response.
  - The evidence says to stream Redis to the HTTP response in the gateway, which states what the gateway does.
- **PASS** In Continuum Engine, hot loops reuse buffers.
  - The evidence instructs reusing buffers in hot loops.
- **PASS** In Continuum Engine, code uses one cancellation token and does not split connect vs. iterate tokens.
  - The evidence says to use one cancellation token and not split connect versus iterate tokens.
- **PASS** In Continuum Engine, `[EnumeratorCancellation]` makes `WithCancellation()` additive.
  - The evidence states how `[EnumeratorCancellation]` affects `WithCancellation()`, describing the mechanism.
- **PASS** In Continuum Engine, hotpath code folds existence checks into the mutation SQL instead of issuing a separate SELECT.
  - The evidence says to fold existence checks into mutation SQL and not issue a separate SELECT.
- **PASS** In Continuum Engine, streaming paths do no JSONB deserialization and no full-row loads.
  - The evidence forbids JSONB deserialization and full-row loads on streaming paths.
- **PASS** In Continuum Engine, before adding error handling at a higher layer, code verifies that the lower layer doesn't already handle the failure.
  - The evidence requires verifying that a lower layer already handles a failure before adding higher-layer handling.
- **PASS** In Continuum Engine, after removing an enum variant, code searches for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence requires searching for string literals, comments, mirrored variants, and documentation after removing an enum variant.

**Missed**
- In Continuum Engine, repository operations are atomic.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **FAIL** In Continuum Engine, the target is .NET 10 with C# 14.0. — wrong kind (should be Status)
  - The evidence states the baseline “.NET 10 / C# 14.0,” and the claim asserts that this is the target.
- **PASS** In Continuum Engine, code must never target frameworks older than .NET 10 / C# 14.0.
  - The evidence gives a hard prohibition against older frameworks, and the claim asserts the same prohibition as a must-never rule.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used.
  - The evidence says “Dapper + Npgsql only,” and the claim asserts that only those technologies are used.
- **FAIL** In Continuum Engine, all SQL must be parameterized and co-located, and must never be concatenated. — not atomic
  - The evidence lists parameterized, co-located, and never concatenated SQL, and the claim compresses three separate SQL constraints into one fact.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script.
  - The evidence explicitly says schema and seed changes edit the original init script, and the claim asserts that rule.
- **PASS** In Continuum Engine, schema changes are made by changing the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`.
  - The evidence says to change the CREATE in the init script as the schema-side edit, and the claim asserts that mapping.
- **PASS** In Continuum Engine, seed changes are made by changing the row in `Scripts/01_seed/`.
  - The evidence says to change the row in the seed script as the seed-side edit, and the claim asserts that mapping.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The evidence says “Never add an update script,” and the claim asserts that prohibition for these changes.
- **PASS** DbUp journals scripts by name, so an existing database doesn't re-run an edited one.
  - The evidence explains DbUp’s name-based journaling and its consequence, and the claim asserts that design mechanism.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script (see `Continuum.AppHost/README.md`).
  - The evidence says to rebuild the dev database to apply an edited script, and the claim asserts that required action.
- **PASS** The dev database's data is disposable and is dropped after extraction tests anyway.
  - The evidence says the dev database’s data is disposable and dropped after extraction tests, and the claim asserts the same current status.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence says the init scripts alone must always build the current database, and the claim asserts that requirement.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - The evidence says existing update scripts get folded in and deleted, and the claim asserts that required treatment.
- **FAIL** In Continuum Engine, Temporal workflows are deterministic. — wrong kind (should be Behaviour)
  - The evidence states that Temporal workflows are deterministic, and the claim asserts that behaviour without adding a requirement.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The evidence says non-determinism belongs only inside Activities, and the claim asserts that restriction.
- **PASS** Clients never see Redis keys; clients get only Gateway URLs and attach tokens.
  - The evidence says clients never see Redis keys and only Gateway URLs plus attach tokens, and the claim asserts the same client-facing restriction.
- **PASS** Gateways never call inference providers.
  - The evidence says Gateways never call inference providers, and the claim asserts the same prohibition.
- **PASS** Only Workers execute inference.
  - The evidence says only Workers execute inference, and the claim asserts that same exclusive role.
- **PASS** When using CommunityToolkit, Span-based overloads are preferred.
  - The evidence says to prefer Span-based CommunityToolkit overloads, and the claim asserts that preference.
- **PASS** CommunityToolkit usage must be zero-copy, with no intermediate byte arrays.
  - The evidence says zero-copy and no intermediate byte arrays, and the claim asserts that as a requirement for CommunityToolkit usage.
- **PASS** In Continuum Engine, a benchmark is run before assuming.
  - The evidence says “Benchmark before assuming,” and the claim asserts that benchmarking requirement.
- **PASS** When new code touches hot paths or allocation-sensitive areas (streaming, per-token loops, batching), a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches must be written.
  - The evidence requires a BenchmarkDotNet benchmark in the named location for hot or allocation-sensitive code, and the claim asserts that rule.
- **PASS** The older suites in `src/Benchmarks/` are meant to move to `src/Core/Utilities/Continuum.Benchmarks` as they're touched.
  - The evidence says older benchmark suites move to the new location as they’re touched, and the claim asserts that intended migration.
- **PASS** Benchmarks use `[MemoryDiagnoser]` + `[ShortRunJob]` to measure allocations empirically.
  - The evidence says to use the named attributes to measure allocations empirically, and the claim asserts that benchmark practice.
- **FAIL** The benchmark is committed alongside the code so that the decision is reproducible. — not standalone
  - The evidence says to commit the benchmark with the code so the decision is reproducible, and the claim asserts that rule, though it refers only to “the benchmark.”
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence says gut feel is not evidence and numbers are, and the claim asserts the same principle.
- **PASS** A parameter must never be fitted on a metric that a weaker setting improves for free.
  - The evidence prohibits fitting a parameter on a metric that a weaker setting improves for free, and the claim asserts that prohibition.
- **PASS** Recall rises monotonically as a retrieval threshold falls.
  - The evidence states the monotonic relationship between falling retrieval threshold and rising recall, and the claim asserts that behaviour.
- **FAIL** Fitting on recall alone drives the threshold until the gate stops firing, so the headline number improves while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence describes what happens when fitting on recall alone, and the claim asserts that consequence rather than a normative rule.
- **PASS** A parameter must be fitted on a balanced objective of recall and correct abstention.
  - The evidence says to fit on a balanced objective of recall and correct abstention, and the claim asserts that requirement.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence says to apply an invariant as an admissibility filter over the parameter grid, and the claim asserts that rule.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records that the top-scoring configuration was rejected for a stated reason, and the claim asserts that decision.
- **PASS** As a judgement call, the top-scoring configuration rejected on 2026-09-21 would have been judged wrong.
  - The evidence says a judgement call would have judged the configuration wrong, and the claim asserts that hypothetical decision outcome.
- **PASS** The primary source must be read, not summarised.
  - The evidence says to read the primary source and not summarise it, and the claim asserts that rule.
- **FAIL** A search summary is not a citation. — wrong kind (should be Definition)
  - The evidence defines a search summary as not being a citation, and the claim asserts that definitional distinction.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - The evidence records that four primary sources were worked from summaries because no PDF extractor was installed, and the claim asserts that dated status.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - The evidence records that the re-read after installing pdftotext overturned five claims, three about the activation spec, and the claim asserts that status.
- **FAIL** `pdftotext` is available and must be used to read papers. — not atomic
  - The evidence says pdftotext is available and should be used, and the claim combines an availability status with a usage rule.
- **PASS** If a paper is not already in `docs/research/`, it must be fetched with `curl -sk`.
  - The evidence says to curl the paper if it is not already in docs/research, and the claim asserts that fetching rule.
- **PASS** Where a source genuinely cannot be read, the claim is marked as secondary and the reason is said.
  - The evidence says to mark an unreadable source’s claim as secondary and say why, and the claim asserts that rule.
- **PASS** Marking an unreadable source's claim as secondary and saying why means the recheck list already exists when access arrives.
  - The evidence gives the purpose of marking a claim secondary: the recheck list exists when access arrives, and the claim asserts that purpose.
- **PASS** An example model's settings must never be quoted as an architecture default.
  - The evidence prohibits quoting an example model’s settings as an architecture default, and the claim asserts that prohibition.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, `:lf 0.63`.
  - The evidence states the ACT-R tutorial model settings, and the claim defines those tutorial values.
- **PASS** The ACT-R architecture defaults are `0.0`, `nil` and `1.0`.
  - The evidence states the ACT-R architecture defaults, and the claim defines those default values.
- **PASS** Because secondary sources repeat the tutorial numbers as if they were canonical, the error propagates silently into constants that then get fitted around.
  - The evidence describes how repeated tutorial numbers propagate into fitted constants, and the claim asserts that behaviour with its cause.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - The evidence says defaults come from the reference manual or source, never a worked example, and the claim asserts that rule.
- **PASS** An evaluation corpus may never contain documents describing the evaluation.
  - The evidence says an evaluation corpus may not contain documents describing the evaluation, and the claim asserts that prohibition.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the resulting inflation is invisible.
  - The evidence describes how contaminating evaluation documents score as gold and hide inflation, and the claim asserts that behaviour.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - The evidence records a specific results table overstating recall by eight points, and the claim asserts that dated status.
- **FAIL** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence states that hand-maintained exclusion lists do not work because the contaminating document is written later, and the claim asserts that factual behaviour.
- **FAIL** The rule is enforced in code by failing the run if any corpus section mentions an arm or probe identifier. — not standalone
  - The evidence says to enforce the corpus rule in code by failing on arm or probe identifiers, and the claim asserts that enforcement rule, though it calls it only “the rule.”

**Missed**
- Existing update scripts must be folded into the init scripts so the init scripts alone can build the current database.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** Relay uses two transports for ephemeral push notifications.
  - The quoted section states that there are two transports for ephemeral push notifications, and the section subject is Relay.
- **FAIL** Both of Relay's transports for ephemeral push notifications broadcast the same `RelayEvent`. — wrong kind (should be Behaviour)
  - The quote explicitly says both transports broadcast the same RelayEvent.
- **PASS** Relay's Raw WebSocket transport, `ContinuumWebSocket<T>`, is client-agnostic, usable from Go, Rust and Python.
  - The bullet identifies the Raw WebSocket transport as ContinuumWebSocket<T> and describes it as client-agnostic for Go, Rust, and Python.
- **PASS** Relay's Raw WebSocket transport is implemented by `ContinuumWebSocket<T>`.
  - The bullet associates Raw WebSocket with the type ContinuumWebSocket<T>.
- **PASS** Relay's SignalR transport is convenient for .NET and JS clients via hub groups.
  - The bullet says SignalR is convenient for .NET and JS through hub groups.
- **PASS** Relay's SignalR transport is implemented by the `RelayHub` hub.
  - The bullet associates SignalR with RelayHub, and the context makes it the hub implementation.
- **FAIL** Relay provides best-effort delivery only. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quote says Relay is best-effort, but it does not state that best-effort delivery is the only mode.
- **FAIL** Durability comes from Redis Streams, which provides replay, and from Postgres, which holds the truth. — not standalone
  - The quote states that durability comes from Redis Streams for replay and Postgres for truth, but the claim omits the Relay qualifier.
- **FAIL** Clients handle reconnection. — not standalone
  - The quote directly states that clients handle reconnection, but the claim does not specify that they are Relay clients.

**Missed**
- Relay is a notification channel.
- Relay's two transports are Raw WebSocket and SignalR.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **FAIL** In Continuum Engine, `ContinuumWebSocket<T>` is a single generic wrapper that lives in `Continuum.Sockets`. — wrong kind (should be Definition)
  - The evidence says it is a single generic wrapper in Continuum.Sockets, and the claim restates that identity and location without adding unsupported detail.
- **PASS** In Continuum Engine, the first constructor parameter of `ContinuumWebSocket<T>` is always `ILogger<ContinuumWebSocket<T>>`.
  - The evidence explicitly says the logger type is always the first constructor parameter, so the claim is a direct restatement.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` uses `WebSocketStream` for all I/O.
  - The evidence commands using WebSocketStream for all I/O, which matches the claim's assertion.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` must never use manual `ArrayPool` buffering.
  - The evidence says no manual ArrayPool buffering, which supports the claim's prohibition.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are derived, not mutated.
  - The evidence says state properties are derived, not mutated, exactly the claim's assertion.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are `IsOpen`, `IsFaulted`, and `NeedsReconnecting`.
  - The evidence names IsOpen, IsFaulted, and NeedsReconnecting as the derived state properties, so the claim lists those properties.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s `Closed` is defined as `Task.WhenAny(_readTask, _writeTask)`.
  - The evidence defines Closed as Task.WhenAny(_readTask, _writeTask), and the claim restates that definition.
- **PASS** In Continuum Engine, `ReconnectAsync(WebSocket)` swaps the socket and restarts the loops while preserving channel references.
  - The evidence says ReconnectAsync swaps the socket, restarts loops, and preserves channel references, matching the claim's described behavior.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` requires an explicit connect.
  - The evidence labels client-side usage as Explicit connect, supporting the claim that an explicit connect is required.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` signals failure with `RelayDisconnectedException`.
  - The evidence says RelayDisconnectedException signals failure, matching the claim.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` never auto-connects.
  - The evidence states No auto-connect, supporting the claim that the client never auto-connects.
- **PASS** In Continuum Engine, server-side `HandleConnectionAsync` holds the request open via `socket.Closed.WaitAsync(ct)`.
  - The evidence says server-side HandleConnectionAsync holds the request open via socket.Closed.WaitAsync(ct), matching the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** Client-side relay consumption in Continuum Engine follows a three-phase lifecycle: Connect, then Run, then Dispose.
  - The evidence explicitly states the three-phase lifecycle as Connect, Run, Dispose, and the claim asserts exactly that lifecycle for the named subject.
- **PASS** In Continuum Engine's client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence says `Channel<T>` bridges transport callbacks into async processing, and the claim restates that role for the named subject.
- **PASS** In Continuum Engine's client-side relay consumption, completion is determined by counting terminal events.
  - The evidence instructs counting terminal events to determine completion, and the claim asserts that completion is determined by counting terminal events.
- **PASS** In Continuum Engine's client-side relay consumption, code must not wait for the channel or transport to close to determine completion.
  - The evidence explicitly says not to wait for channel/transport close, and the claim asserts that code must not wait for close to determine completion.
- **PASS** In Continuum Engine's client-side relay consumption, the transport connection owner implements `IAsyncDisposable`.
  - The evidence states that the transport connection owner implements `IAsyncDisposable`, and the claim asserts that requirement for the named subject.
- **PASS** In Continuum Engine's client-side relay consumption, the connection and subscription are stored as fields on the transport connection owner.
  - The evidence says to store connection and subscription as fields, and the claim asserts that those items are stored as fields on the transport connection owner.
- **PASS** In Continuum Engine's client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`, so neither blocks the other.
  - The evidence states that send and receive are fully decoupled via `Task.WhenAll` and that neither blocks the other, which the claim restates for the named subject.
- **PASS** The reference for client-side relay consumption in Continuum Engine is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence provides a reference file path, and the claim asserts that path as the reference for the named subject.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, a signal name mismatch is silent and deadly.
  - The quote explicitly calls signal name mismatch silent and deadly, so the claim restates that characterization without adding anything.
- **FAIL** The .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names. — wrong kind (should be Behaviour)
  - The quote states the .NET SDK strips the Async suffix from [WorkflowSignal] method names, so the factual content is sound, though it is behaviour rather than design.
- **PASS** The method `SendPromptAsync` registers as the signal name `"SendPrompt"`.
  - The quote directly says SendPromptAsync registers as SendPrompt, so the claim is a faithful restatement.
- **PASS** Calling `handle.SignalAsync("SendPromptAsync", ...)` delivers the signal, which the server accepts and shows in event history, but the signal is silently dropped because no handler matches.
  - The quote describes the full sequence—delivery, server acceptance, event-history visibility, and silent drop due to no matching handler—so the claim is supported.
- **PASS** A signal that is silently dropped produces no error, no log, and nothing else.
  - The quote says the dropped signal yields no error, log, or anything else, so the claim is faithful.
- **PASS** The workflow sits on `WaitConditionAsync` forever after the signal is silently dropped.
  - The quote states the workflow sits on WaitConditionAsync forever in the mismatch scenario, so the claim is supported.
- **PASS** In Continuum Engine, the same `Async`-suffix convention applies to queries as well as signals.
  - The quote says the same convention applies to queries, and the preceding signal context makes the Async-suffix convention the referent.
- **PASS** The method `GetStateAsync` registers as the query name `"GetState"`.
  - The quote directly says GetStateAsync registers as GetState, so the claim is a faithful restatement.
- **PASS** In Continuum Engine, developers always use constants for signal and query names.
  - The quote mandates always using constants for signal and query names, so the rule is supported.
- **PASS** In Continuum Engine, signal or query name strings must never be hardcoded at the call site.
  - The quote forbids hardcoding signal or query name strings at the call site, so the rule is supported.
- **PASS** In Continuum Engine, signal and query names are defined once in a constants class such as `ChatConstants` or `AgentConstants` and referenced everywhere.
  - The quote requires defining names once in a constants class and referencing them everywhere, so the claim is faithful.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The quote requires the two-argument AddTemporalClient overload and excludes the options-callback overload, so the rule is supported.
- **PASS** The hosted worker expects the client to be fully configured via the two-arg overload `(connectionString, namespace)` path.
  - The quote says the hosted worker expects the client to be fully configured via the two-argument path, so the claim is supported.
- **FAIL** The `AddTemporalClient` registration is implemented in `TemporalServiceExtensions.cs`. — unsupported, unfaithful
  - The quote only points to TemporalServiceExtensions.cs and does not state that the registration is implemented there, so the claim adds an unsupported location.
- **PASS** `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, won't crash the host on failure.
  - The quote defines BackgroundServiceExceptionBehavior.Ignore as preventing hosted services, including the Temporal worker, from crashing the host.
- **PASS** Under `BackgroundServiceExceptionBehavior.Ignore`, errors from hosted services are only visible in logs.
  - The quote states errors are only visible in logs under the Ignore behavior, so the claim is supported.
- **PASS** If the Worker starts but never processes workflows, check for silent connection errors.
  - The quote instructs checking for silent connection errors when the Worker starts but never processes workflows, so the rule is supported.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine debugging, decompose first and never guess.
  - The evidence gives the explicit headline rule “Decompose first, guess never,” and the claim restates that same rule for Continuum Engine debugging.
- **PASS** In Continuum Engine, when something isn't working end-to-end, you must not keep restarting the full system hoping for different output.
  - The evidence prohibits repeatedly restarting the full system when end-to-end behavior fails, matching the claim’s must-not framing.
- **PASS** In Continuum Engine debugging, write the smallest possible integration test that isolates the suspect layer.
  - The evidence explicitly instructs writing the smallest possible integration test that isolates the suspect layer.
- **PASS** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart.
  - The evidence states that a test finding the bug in 2 seconds is always better than the 47th AppHost restart, which the claim repeats.
- **PASS** In Continuum Engine, an integration test harness exists and must be used: `Continuum.Integration.Tests`.
  - The evidence says the integration test harness exists and should be used, and names Continuum.Integration.Tests as the relevant fixture host.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - The evidence directly states that Continuum.Integration.Tests has a shared Aspire fixture with live infrastructure.
- **PASS** In Continuum Engine, write a focused test against the specific layer that is failing.
  - The evidence explicitly instructs writing a focused test against the specific layer that is failing.
- **PASS** In Continuum Engine debugging, run the focused test.
  - The evidence says “Run it,” where “it” refers back to the focused test introduced in the same procedure.
- **PASS** In Continuum Engine debugging, read the assertion failure after running the focused test.
  - The evidence says “Read the assertion failure” immediately after the instruction to run the focused test.
- **PASS** In Continuum Engine debugging, fix the code after reading the assertion failure.
  - The evidence says “Fix the code” immediately after the instruction to read the assertion failure.
- **PASS** In Continuum Engine, when the workflow isn't processing, strip the stack: do not debug through Console → API → Temporal → Worker.
  - The evidence says not to debug through Console → API → Temporal → Worker when the workflow isn’t processing.
- **FAIL** In Continuum Engine, stripping the stack means connecting a `TemporalClient` directly, then starting, signalling and querying a workflow. — wrong kind (should be Definition)
  - The evidence gives the direct TemporalClient start, signal, and query procedure as the concrete action for stripping the stack.
- **PASS** If the direct `TemporalClient` start, signal and query works, the problem is upstream of the workflow in Continuum Engine.
  - The evidence says that if the direct workflow check works, the problem is upstream, which the claim reasonably specifies as upstream of the workflow.
- **PASS** If the direct `TemporalClient` start, signal and query does not work, the problem is in the workflow.
  - The evidence says that if the direct workflow check does not work, the problem is in the workflow.
- **PASS** In Continuum Engine debugging, use binary search to find the fault rather than full-stack prayer.
  - The evidence contrasts binary search with full-stack prayer as the debugging approach to use.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In the Continuum Engine, code follows the existing patterns.
  - The evidence states the general coding rule to follow existing patterns, and the claim asserts exactly that.
- **PASS** In the Continuum Engine, code carries comments only when they explain non-obvious behavior.
  - The evidence says comments are allowed only to explain non-obvious behavior, which matches the claim.
- **PASS** In the Continuum Engine, code uses primary constructors where the rest of the codebase does.
  - The evidence requires primary constructors where the codebase does, and the claim is a faithful paraphrase.
- **PASS** In the Continuum Engine, ConfigureAwait(false) is used only in Core/.
  - The evidence restricts `ConfigureAwait(false)` to `Core/`, and the claim states the same restriction.
- **FAIL** In the Continuum Engine, a comment is one line unless one line genuinely will not do, and a `<summary>` is usually enough. — not atomic
  - The evidence gives two related comment conventions, and the claim combines them into a single fact.
- **PASS** In the Continuum Engine, a comment uses `<remarks>` only for a trap that will cost someone an afternoon.
  - The evidence allows `<remarks>` only for a significant trap, which is what the claim asserts.
- **PASS** In the Continuum Engine, code never records history such as "was X until <date>", "renamed from", or what the code used to be.
  - The evidence forbids historical comments such as renames and prior behavior, matching the claim.
- **PASS** In the Continuum Engine, git and the journal keep the history of what the code used to be, not the code.
  - The evidence says that historical what-used-to-be information is git’s and the journal’s job, and the claim asserts that division of responsibility.
- **PASS** In the Continuum Engine, comments are never rationale essays that restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence forbids rationale essays with the listed examples, and the claim restates that prohibition.
- **PASS** In the Continuum Engine, a comment links the doc when the reader needs it.
  - The evidence says to link the doc if the reader needs it, and the claim states the same rule.
- **PASS** In the Continuum Engine, a comment covers the trap, not the code.
  - The evidence says to comment the trap rather than the code, and the claim asserts that principle.
- **PASS** In the Continuum Engine, a comment says nothing when the line it describes reads plainly.
  - The evidence says that plainly readable lines should not be commented, which the claim states.
- **PASS** In the Continuum Engine, `// Redis is the fast path` above a Redis call is noise.
  - The evidence gives the Redis comment as noise, and the claim asserts the same specific example.
- **PASS** In the Continuum Engine, eight lines of doc comment on a `const string` is always wrong.
  - The evidence says an eight-line doc comment on a `const string` is always wrong, and the claim repeats that.
- **PASS** In the Continuum Engine, a comment longer than the thing it describes is cut or moved to a doc.
  - The evidence says overlong comments should be cut or moved to a doc, and the claim states that.
- **PASS** In the Continuum Engine, braces are always used and never omitted.
  - The evidence requires braces and forbids omitting them, which is exactly what the claim asserts.
- **FAIL** In the Continuum Engine, a single-line statement is written as `if (condition) { statement; }`. — unsupported, unfaithful, not standalone
  - The evidence specifies the single-line form only for an `if` statement, while the claim drops that qualifier and states it for any single-line statement.
- **PASS** In the Continuum Engine, braces in a multi-line statement go on separate lines.
  - The evidence says multi-line braces go on separate lines, and the claim states that formatting rule.
- **PASS** In the Continuum Engine, `ILogger<T>` is always the first constructor or method parameter.
  - The evidence makes `ILogger<T>` the first constructor or method parameter, and the claim states the same rule.
- **PASS** In the Continuum Engine, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence places SQL string fields directly above the first method using them, and the claim states that placement rule.
- **PASS** In the Continuum Engine, INSERT/UPDATE statements put one column per line, for clean diffs.
  - The evidence requires one column per line in INSERT/UPDATE for clean diffs, and the claim asserts that.
- **PASS** In the Continuum Engine, explicit anonymous types are used for Dapper binding.
  - The evidence requires explicit anonymous types for Dapper binding, and the claim states that rule.
- **PASS** In the Continuum Engine, records and DTOs are never passed directly for Dapper binding.
  - The evidence forbids passing records or DTOs directly to Dapper, and the claim states that prohibition.
- **FAIL** In the Continuum Engine, constructor parameters for Dapper mapping are named `{Property}Json` and typed `string?`. — wrong kind (should be Rule)
  - The evidence gives the required naming and nullable string typing for Dapper mapping constructor parameters, and the claim states that convention.
- **FAIL** In the Continuum Engine, the computed typed properties deserialize once, at construction. — wrong kind (should be Behaviour)
  - The evidence says computed typed properties deserialize once at construction, and the claim states that behavior.
- **FAIL** In the Continuum Engine, SQL aliases a JSONB column with the Json suffix, for example `metadata AS MetadataJson`. — wrong kind (should be Rule)
  - The evidence gives the SQL alias pattern using the Json suffix, and the claim states that convention with the same example.
- **FAIL** In the Continuum Engine, writes bind back to the column name. — wrong kind (should be Behaviour)
  - The evidence says writes bind back to the column name, and the claim asserts that behavior.
- **PASS** In the Continuum Engine, the repo never touches `System.Text.Json`.
  - The evidence forbids the repository from touching `System.Text.Json`, and the claim states that prohibition.
- **FAIL** In the Continuum Engine, caching is extracted into reusable `static` helpers with `<T>`. — wrong kind (should be Rule)
  - The evidence requires cache logic to be extracted into reusable static generic helpers, and the claim states that rule.
- **PASS** In the Continuum Engine, caching is best-effort and returns null on read failure.
  - The evidence says cache behavior is best-effort and returns null on read failure, and the claim states that.
- **PASS** In the Continuum Engine, caching swallows a write failure and logs warnings.
  - The evidence says cache write failure is swallowed and warnings are logged, and the claim states those handling rules.

**Missed**
- Comments are meant to be simple and succinct.
- Comment length must earn itself.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** In Continuum Engine, tests use xUnit v3 with the ValueTask-based IAsyncLifetime.
  - The evidence states the test framework and lifetime style, and the claim asserts the same for tests.
- **PASS** In Continuum Engine, collection-scoped fixtures are provided via ICollectionFixture<T>.
  - The evidence says collection-scoped fixtures use ICollectionFixture<T>, which the claim restates.
- **PASS** In Continuum Engine, tests never use t.Run() compound tests.
  - The evidence prohibits t.Run() compound tests, and the claim restates that prohibition.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence states that unit tests live with their project, and the claim asserts that rule.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests project in the same folder.
  - The evidence gives the sibling test-project naming and location, and the claim restates it.
- **PASS** In Continuum Engine, a test assembly's reference graph is kept as narrow as the project it covers, because a unit test project that pulls in half the solution has stopped being a unit test.
  - The evidence requires a narrow reference graph and explains why overbroad unit tests stop being unit tests.
- **FAIL** In Continuum Engine, keeping unit tests with their projects is deliberate, because consolidating unit tests caused assembly overreach. — wrong kind (should be Purpose)
  - The evidence says the arrangement is deliberate because consolidation caused assembly overreach, and the claim restates that rationale.
- **FAIL** In Continuum Engine, assembly overreach meant one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot. — wrong kind (should be Definition)
  - The evidence defines assembly overreach as a test project transitively referencing everything and causing broad rebuilds and reruns.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, in src/Aspire/.
  - The evidence states where integration tests live, and the claim restates that location.
- **PASS** In Continuum Engine, integration tests are one project with one PlatformFixture and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence describes the single-project, single-fixture, single-boot integration setup and its container-start consequence.
- **PASS** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")].
  - The evidence says the shared platform arrangement is exposed via [Collection("Platform")], and the claim attributes that to the PlatformFixture.
- **PASS** In Continuum Engine, integration tests require Docker.
  - The evidence says integration tests require Docker, and the claim restates that requirement.
- **PASS** In Continuum Engine, Continuum.Integration.Tests is organised into Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/ and Services/ folders.
  - The evidence lists the integration-test folder structure, and the claim restates it for Continuum.Integration.Tests.
- **FAIL** In Continuum Engine, the dividing line is Docker, not layer: a test that needs a live container is an integration test and belongs in the consolidated project. — not standalone
  - The evidence states that Docker, not layer, is the dividing line and that live-container tests are integration tests in the consolidated project.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence says tests using only NSubstitute mocks belong next to their project, and the claim restates that rule.
- **PASS** In Continuum Engine, Continuum.Models.Tests is the one exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence names Continuum.Models.Tests as the exception and gives the reason all model tests are held there.
- **PASS** Continuum.Models.Tests' store tests need only Postgres, so they run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection.
  - The evidence describes the store-test dependency on Postgres and the shared PostgresFixture collection arrangement.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence says host- or Temporal-driving tests still belong in Continuum.Integration.Tests, and the claim restates that rule.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence states that a test needing a model loads nothing itself, and the claim restates that rule.
- **FAIL** In Continuum Engine, such a test checks the model is loaded and calls Assert.Skip naming the profile to load when it isn't. — not standalone
  - The evidence describes the check-and-skip behaviour, but the claim uses 'such a test' and cannot be read alone.
- **PASS** In Continuum Engine, a test calls Assert.Skip when its model is not loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently.
  - The evidence gives the skip rule and its LM Studio reason, and the claim restates that rule with the reason while omitting the profile-naming detail.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** In the Continuum Engine benchmarks extraction corpus, the `_ref/` directory contains upstream reference repos. — wrong kind (should be Design)
  - The evidence states that the `_ref/` directory contains upstream reference repos, and the claim asserts exactly that with the corpus context.
- **PASS** In the Continuum Engine benchmarks extraction corpus, the upstream reference repos in `_ref/` are synchronized via `scripts/sync-refs.ps1`.
  - The evidence says the repos are synchronized via `scripts/sync-refs.ps1`, and the claim asserts that synchronization mechanism without adding extra conditions.
- **PASS** In the Continuum Engine benchmarks extraction corpus, files under `_ref/` must never be modified, because the upstream reference repos are read-only reference material.
  - The evidence gives a prohibition against modifying files under `_ref/` and characterizes the material as read-only, supporting the rule and its implied reason.
- **PASS** The upstream reference repos under `_ref/` are read-only reference material.
  - The evidence directly says the upstream reference repos are read-only reference material, and the claim restates that characterization.
- **PASS** The full list of reference repos in `_ref/` and their upstream sources is documented in `docs/REFS.md`.
  - The evidence points to `docs/REFS.md` for the full list and upstream sources, and the claim says that documentation is located there.

