# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **PASS** The laws of the Context Store consist of one governing spirit and four mechanical invariants.
  - The evidence directly states the composition of the laws as described in the claim.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence explicitly states that the laws are ordered by precedence.
- **PASS** Each law of the Context Store is subordinate to the law above it and is meaningless without that law above it.
  - The evidence describes the hierarchical relationship and dependency between the laws.
- **PASS** Law Zero is not one of the four mechanical invariants of the laws of the Context Store.
  - The evidence states Law Zero is not part of the group consisting of the spirit and the invariants, which supports the claim that it is not one of the invariants.
- **PASS** Law Zero governs where the other laws of the Context Store are silent.
  - The evidence states that Law Zero governs where 'they' (the other laws/invariants) are silent.
- **PASS** The status of the laws of the Context Store is Proposed.
  - The evidence explicitly identifies the status as 'Proposed'.
- **PASS** The laws of the Context Store constrain schema, repository, service, retrieval and agent tooling.
  - The evidence explicitly lists the elements that the laws constrain.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles

- **PASS** A ranking system that weights by authority can be captured.
  - The evidence directly states that a ranking system weighting by authority can be captured.
- **PASS** The party most able to capture a ranking system that weights by authority is whoever operates it.
  - The evidence explicitly identifies the operator as the party most able to capture the ranking system.
- **PASS** Laws are used rather than principles for the Context Store because guidance does not survive capture, while invariants enforced in code might.
  - The claim synthesizes the heading's question and the body's explanation, which the evidence supports.
- **PASS** Guidance does not survive capture, but invariants enforced in code might.
  - The evidence explicitly states how guidance and code invariants behave regarding capture.
- **PASS** The critical constraint on drafting the Context Store's laws is that a law must be mechanically checkable.
  - The evidence explicitly defines the critical constraint for drafting laws.
- **PASS** In the Context Store, "Do not allow false claims to dominate" is unenforceable because nothing there can adjudicate truth.
  - The evidence provides the specific example and the reason for its unenforceability.
- **PASS** In the Context Store, "No claim may be removed from candidacy" is a predicate over a query plan.
  - The evidence directly defines the technical nature of the quoted string.
- **PASS** The Context Store's laws do not protect truth.
  - The evidence explicitly states that the laws do not protect truth.
- **PASS** The Context Store's laws protect the process by which a store can be corrected.
  - The evidence explicitly states the purpose of the laws is to protect the correction process.
- **PASS** Nothing below the "Why laws rather than principles" heading in CONTEXT_LAWS.md asserts that anything is true.
  - The evidence contains a disclaimer that nothing following it asserts truth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The clauses "Be truthful." and "Do no evil." are unusable as written not because they are vague but because they are levers. — wrong kind (should be Status)
  - The evidence states the reason why these clauses are unusable.
- **PASS** The force of lever clauses like "Be truthful." and "Do no evil." depends entirely on who defines the words.
  - The evidence describes the dependency of the clauses' force on word definition.
- **FAIL** Redefining a word is far cheaper than changing code, so a lever clause's force can be shifted by redefining its words. — unfaithful, wrong kind (should be Behaviour)
  - The claim asserts a causal link between the cost of redefining words and the ability to shift force, which the evidence presents as two separate facts.
- **PASS** A spirit clause launders whatever the current definition happens to be.
  - The evidence states that a spirit clause launders definitions.
- **FAIL** "We comply with Law Zero" becomes unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence provides an example of how "we comply with Law Zero" becomes unfalsifiable.
- **PASS** "Don't be evil" failed for years before it was removed, while it meant whatever its author said it meant.
  - The evidence describes the history and nature of the "Don't be evil" clause.
- **PASS** When a definition is made to close on itself, such as "good is what we do, and we do good", the principle is not merely weak but actively providing cover.
  - The evidence states the consequence of a self-closing definition.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Purpose)
  - The evidence explains what Law Zero is not.
- **PASS** Law Zero is a correspondence property: does what the system shows match what the system holds?
  - The evidence defines Law Zero as a correspondence property.
- **FAIL** Law Zero's correspondence property checks whether what the system shows matches what the system holds. — wrong kind (should be Behaviour)
  - The evidence explains the question the correspondence property answers.
- **PASS** Law Zero's correspondence property is much harder to redefine because both sides, what the system shows and what the system holds, are inspectable.
  - The evidence explains why the property is hard to redefine.
- **FAIL** The Context Store misrepresents a claim when it holds a claim with one corroborating author and thin activation and the interface presents it as settled, whether or not the claim is true and whether or not anyone agrees about what "truth" means. — wrong kind (should be Behaviour)
  - The evidence defines a specific scenario that constitutes misrepresentation.
- **PASS** Nobody has to adjudicate the world in order to adjudicate the mismatch between what the system shows and what the system holds.
  - The evidence states that adjudicating the mismatch does not require adjudicating the world.
- **FAIL** The narrowing of Law Zero costs reach and buys teeth. — wrong kind (should be Design)
  - The evidence directly states the trade-off resulting from the narrowing.
- **FAIL** Law Zero says nothing about whether the Context Store's contents are good. — wrong kind (should be Purpose)
  - The evidence explicitly states Law Zero's limitation regarding goodness.
- **FAIL** Law Zero says only that the Context Store may not lie about itself. — wrong kind (should be Purpose)
  - The evidence defines the scope of Law Zero.
- **PASS** In the Context Store's Law Zero, the interface must not present a thin retrieval as a confident one.
  - The evidence provides a specific rule under the umbrella of Law Zero.
- **PASS** In the Context Store's Law Zero, the interface must not smooth away uncertainty because the interface looks better without it.
  - The evidence provides a rule and its reason.
- **PASS** In the Context Store's Law Zero, the system says "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand.
  - The evidence specifies a required behavior for the system.
- **PASS** A system that cannot express ignorance will confabulate.
  - The evidence states the consequence of an inability to express ignorance.
- **PASS** In the Context Store's Law Zero, the system shows the reasoning when asked, including when the reasoning is unflattering.
  - The evidence provides a specific rule regarding reasoning.
- **PASS** In the Context Store's Law Zero, the interface must not imply more corroboration, more authority, or more currency than the record supports.
  - The evidence provides a rule regarding implications of authority and corroboration.
- **FAIL** The Context Store can be wrong about the world and still be truthful. — wrong kind (should be Behaviour)
  - The evidence states that truthfulness is independent of being correct about the world.
- **FAIL** The Context Store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Behaviour)
  - The evidence states the dependency of truthfulness on correct representation of holdings.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Precedence: Law Zero fills gaps, it does not override

- **PASS** Asimov's Zeroth Law protects humanity above protecting any individual.
  - The evidence explicitly defines Asimov's Zeroth Law as protecting humanity above individuals.
- **PASS** Asimov's Zeroth Law was added as an upgrade and promptly licensed robots to harm people for the greater good.
  - The evidence describes the historical action/effect of Asimov's Zeroth Law.
- **PASS** A spirit that can override rules is not a spirit.
  - The evidence is a direct statement of this definition.
- **FAIL** A spirit that can override rules is a rule with unbounded scope, not a spirit. — unsupported, unfaithful, not atomic
  - The evidence states the subject is a rule with unbounded scope, but it does not support the assertion that it is "not a spirit".
- **PASS** A spirit that can override rules, being a rule with unbounded scope, will be used to justify anything.
  - The claim combines the identity of the subject with its resulting behavior in a single statement.
- **PASS** The Context Store's four laws are binding.
  - The evidence states that the four laws are binding.
- **PASS** Law Zero never authorises breaking one of the Context Store's four binding laws.
  - The evidence states Law Zero does not authorize breaking one (referring to the binding laws).
- **PASS** Law Zero governs the space the Context Store's four laws do not reach.
  - The evidence states Law Zero governs the gaps left by the other laws.
- **PASS** When the spirit seems to require violating a Context Store law, that is a signal that the law is wrong.
  - The evidence defines the signal that a law is wrong.
- **PASS** A law the spirit seems to require violating should be amended deliberately and in the open, never circumvented in the name of a higher good.
  - The evidence provides the instruction for how to handle a law that requires amending.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the Context Store's First Law, no claim may be destroyed or altered.
  - The evidence directly states that no claim may be destroyed or altered, matching the claim.
- **PASS** Under the Context Store's First Law, a claim may only be superseded by another claim.
  - The evidence directly states that a claim may only be superseded by another claim.
- **PASS** Under the Context Store's First Law, the superseded claim remains queryable forever.
  - The evidence directly states that superseded claims remain queryable forever.
- **PASS** Under the Context Store's First Law, everything else depends on the record existing.
  - The evidence directly states that everything else depends on the record existing.
- **PASS** Under the Context Store's First Law, append-only context_lineage enforces the First Law.
  - The table column 'Enforced by' identifies 'Append-only context_lineage' as the mechanism for the law.
- **PASS** Under the Context Store's First Law, the append-only context_lineage enforcement is located in 012_create-context-lineage.sql.
  - The table column 'Where' specifies the location of the enforcement as '012_create-context-lineage.sql'.
- **PASS** Under the Context Store's First Law, re-ingest uses supersede-and-insert, never update-in-place.
  - The evidence states that re-ingest uses supersede-and-insert and never updates in-place.
- **PASS** Under the Context Store's First Law, the supersede-and-insert rule is implemented in ContextRepo.ReplaceSourceAsync.
  - The table column 'Where' identifies 'ContextRepo.ReplaceSourceAsync' as the implementation location.
- **PASS** Under the Context Store's First Law, decay is computed at query time, never written back.
  - The evidence states that decay is computed at query time and never written back.
- **PASS** Under the Context Store's First Law, the query-time-decay rule is documented in 04_ACTIVATION B_i.
  - The table column 'Where' provides a reference to '04_ACTIVATION B_i' for the decay rule.
- **PASS** Under the Context Store's First Law, no DELETE path is allowed outside the GDPR user cascade.
  - The evidence states there is no DELETE path outside the GDPR user cascade.
- **PASS** Under the Context Store's First Law, the no-DELETE rule is defined in IContextRepo.
  - The table column 'Where' identifies 'IContextRepo' as the location of the rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Third Law — Contestability > Silence is not agreement

- **PASS** The Third Law of Contestability as first drafted covered only contradiction, and that is not enough.
  - The evidence directly states that the initial draft of the law was limited to contradiction and was insufficient.
- **PASS** Under the Third Law of Contestability, consensus means several independent authors, grounded in sources, exercised in use.
  - The evidence provides the exact definition of consensus stated in the claim.
- **PASS** Under the Third Law of Contestability, unexamined means one person said it once and nobody ever checked.
  - The evidence provides the exact definition of unexamined stated in the claim.
- **FAIL** Consensus and unexamined are opposite epistemic situations and are indistinguishable if the only thing surfaced is conflict. — wrong kind (should be Definition)
  - The evidence defines the relationship between consensus and unexamined as being opposite epistemic situations.
- **FAIL** The indistinguishability of consensus and unexamined when only conflict is surfaced is the ordinary confusion between absence of evidence and evidence of absence. — wrong kind (should be Definition)
  - The evidence links the indistinguishability of the situations to the confusion between absence of evidence and evidence of absence.
- **FAIL** A Context Store that only flags disagreement will reliably present an unexamined case as if it were the consensus case. — unsupported, unfaithful
  - The evidence states that the store presents the second case (consensus/evidence of absence) as the first (unexamined/absence of evidence), which is the reverse of what the claim asserts.
- **PASS** R7 requires that concreteness be reported, not assumed.
  - The evidence explicitly states the requirement of R7 as described.
- **PASS** Under R7, every result carries the deficits of what it returned: ungrounded, uncorroborated, currency unassessed, and never exercised.
  - The evidence lists the specific deficits that every result carries under R7.
- **PASS** Under R7, the deficits a result carries are reported as disclosure, not as a score to be optimised.
  - The evidence specifies that the reporting of deficits is for disclosure rather than optimization.
- **PASS** R7's reporting of concreteness is not an additional feature bolted onto Law Zero; it is Law Zero.
  - The evidence confirms that R7 is not an add-on but is Law Zero itself.
- **PASS** Presenting a thin, unexamined claim with the same confidence as a corroborated one misrepresents what the store holds, which is the one thing the spirit forbids.
  - The evidence directly supports the claim that improper confidence in unexamined claims misrepresents the store and violates the spirit.
- **PASS** Covering contradiction alone was an under-implementation of a rule already stated.
  - The evidence states that the previous implementation was an under-implementation of a rule.

**Missed**
- An uncontested claim is either a consensus or an unexamined situation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the store, not everything is equally replaceable.
  - The evidence directly states that not everything in the store is equally replaceable.
- **PASS** In the store, the Four Laws treat all content as if it were equally replaceable.
  - The evidence states that the Four Laws treat the lack of equal replaceability as if everything were equally replaceable.
- **PASS** In the store, content is divided into three tiers by what survives a rebuild.
  - The evidence defines the existence of three tiers based on what survives a rebuild.
- **PASS** In the store's tiering, the Derived tier holds entries and corpus chunked from an ingested document.
  - The evidence provides the definition for the Derived tier.
- **FAIL** In the store's tiering, Derived content is reproducible: re-ingest the document. — wrong kind (should be Behaviour)
  - The evidence states that Derived content is reproducible via re-ingesting the document.
- **PASS** In the store's tiering, the Witnessed tier holds a claim extracted from a conversation or a directly typed assertion.
  - The evidence defines the Witnessed tier.
- **PASS** In the store's tiering, Witnessed content is not reproducible, because the moment happened once.
  - The evidence states that Witnessed content is not reproducible and provides the reason.
- **PASS** In the store's tiering, the Adjudicated tier holds adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong".
  - The evidence provides examples for the Adjudicated tier.
- **PASS** In the store's tiering, Adjudicated content is never reproducible, because it is human judgement.
  - The evidence states that Adjudicated content is never reproducible and provides the reason.
- **PASS** Derived content is cheap.
  - The evidence explicitly states that derived content is cheap.
- **PASS** Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence describes the conditions under which derived content is purged and rebuilt.
- **PASS** Derived content may be purged and rebuilt freely.
  - The evidence states that one should be able to purge and rebuild derived content freely.
- **PASS** Adjudications are the opposite of derived content: they are not cheap and not regenerable.
  - The evidence states adjudications are the opposite of derived content (which is described as cheap and regenerable).
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence defines adjudications as the output of the neuromancer.
- **PASS** Nothing regenerates adjudications.
  - The evidence explicitly states that nothing regenerates adjudications.
- **PASS** Storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system.
  - The evidence explains the consequence of storing adjudications in the same tables as regenerable content.
- **PASS** Adjudications live apart from regenerable content, in `context_adjudications`.
  - The evidence states adjudications live in a separate table called `context_adjudications`.
- **PASS** The `context_adjudications` table is append-only.
  - The evidence states the `context_adjudications` table is append-only.
- **PASS** The `context_adjudications` table is outside the purge path.
  - The evidence states the `context_adjudications` table is outside the purge path.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new `entry_id` values.
  - The evidence directly states that a purge-and-rebuild mints new entry_id values.
- **PASS** In the adjudication record, any judgement referencing an `entry_id` dangles after a purge-and-rebuild mints new `entry_id` values.
  - The evidence confirms that any judgement referencing an entry_id will dangle when new IDs are minted during a purge-and-rebuild.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence explicitly states what the adjudications anchor on.
- **PASS** Adjudications anchor on content hash plus source path plus section path because that identity is reproduced by a rebuild when the underlying material is unchanged.
  - The evidence provides both the anchoring method and the reason for it.
- **FAIL** A rebuild reproduces that anchor identity when the underlying material is unchanged. — not standalone
  - The claim uses the demonstrative 'that' to refer to an identity not defined within the claim, meaning it cannot be read alone.
- **PASS** When the underlying material has changed, an adjudication's anchor fails to resolve, loudly.
  - The evidence states that the anchor fails to resolve loudly when the material has changed.
- **FAIL** In the adjudication record, an anchor that fails to resolve loudly when the material has changed is correct rather than unfortunate. — wrong kind (should be Status)
  - The evidence states that the described failure to resolve is correct rather than unfortunate.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph.
  - The evidence explicitly states that a neuromancer's judgement does not automatically transfer to a rewritten paragraph.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated, or introduced something new.
  - The evidence provides both the behavior and the reason for the lack of transfer.
- **PASS** A dangling adjudication becomes a queue item reading "this judgement has lost its target, re-examine it".
  - The evidence describes the transformation of a dangling adjudication into the specific queue item text.
- **FAIL** In the adjudication record, turning a dangling adjudication into a queue item that says the judgement has lost its target and must be re-examined is the honest outcome. — wrong kind (should be Purpose)
  - The evidence states that this specific transformation is the honest outcome.
- **FAIL** In the adjudication record, silently re-applying a dangling adjudication would be fabrication, so it is never done silently. — unsupported, unfaithful
  - The evidence states that re-applying would be fabrication, but it does not explicitly state that it is never done.
- **FAIL** In the adjudication record, silently dropping a dangling adjudication would be loss, so it is never dropped silently. — unsupported, unfaithful
  - The evidence states that dropping would be loss, but it does not explicitly state that it is never done.

**Missed**
- Silently re-applying a dangling adjudication would be fabrication.
- Silently dropping a dangling adjudication would be loss.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **PASS** In Tier 2 of the Context Store's enforcement, "ethics linter" is the wrong name because the moment a tool claims to encode morality, whoever controls that encoding controls what counts as moral.
  - The evidence provides the specific reasoning for why 'ethics linter' is the incorrect name.
- **FAIL** Naming Tier 2 an ethics linter would ship the redefinition attack from "Why this is narrow" as a NuGet package given the authority of a build error. — unsupported, unfaithful, wrong kind (should be Status)
  - The evidence describes the current state of the redefinition attack rather than a causal consequence of naming the tool.
- **PASS** A linter does not determine correctness; a linter detects patterns known to precede defects.
  - The evidence explicitly defines the function of a linter as detecting patterns rather than determining correctness.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - The evidence lists these specific attributes characterizing a linter's detection.
- **FAIL** A linter never says the code is good; a linter only says that something smells. — wrong kind (should be Behaviour)
  - The evidence directly describes the limitation of what a linter says about code.
- **PASS** In Tier 2 of the Context Store's enforcement, a linter's posture of never calling code good and only reporting that something smells is exactly the right epistemic posture.
  - The evidence confirms that the described linter posture is the correct epistemic posture.
- **PASS** Tier 2 of the Context Store's enforcement is `Continuum.Analyzers`, which checks Law violations rather than virtue.
  - The evidence identifies the tool name and its intended purpose in Tier 2.
- **FAIL** CTX0001 detects a `DELETE` against a `continuum.context_*` table outside the cascade, and it maps to the First Law. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Law.
- **FAIL** CTX0002 detects an `UPDATE` against `context_lineage`, and it maps to the First Law, because `context_lineage` is append-only. — wrong kind (should be Behaviour)
  - The evidence links the detection target, the law, and the characteristic of the table being append-only.
- **FAIL** The `context_lineage` table is append-only. — wrong kind (should be Design)
  - The evidence states that the context_lineage table is append-only.
- **FAIL** CTX0003 detects a decayed or computed activation value written to a column, and it maps to the First Law. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Law.
- **FAIL** CTX0004 detects activation computed without a floor term, and it maps to the Second Law. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Law.
- **FAIL** CTX0005 detects candidate filtering before scoring, and it maps to the Second Law. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Law.
- **PASS** The cascade anti-pattern is candidate filtering before scoring.
  - The evidence associates the term 'cascade anti-pattern' with candidate filtering before scoring.
- **FAIL** CTX0006 detects a `RecallResult` consumed for `.Included` alone with disclosure fields discarded, and it maps to the Third and Zero Laws. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Laws.
- **FAIL** CTX0007 detects rendering an entry without its `ConcretenessDeficit` flags, and it maps to the Third Law. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Law.
- **FAIL** CTX0008 detects a write path producing no lineage row, and it maps to the Fourth Law. — wrong kind (should be Behaviour)
  - The evidence provides the diagnostic ID, its detection target, and the corresponding Law.
- **FAIL** CTX0006 is the candidate diagnostic closest to catching a Law Zero violation mechanically. — wrong kind (should be Behaviour)
  - The evidence directly compares CTX0006 to other diagnostics regarding catching Law Zero violations.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor. — wrong kind (should be Behaviour)
  - The evidence states the specific consequence of callers discarding disclosure fields.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Under the Context Store's threat model, which parties are hard to tamper with is an answer that is changing.
  - The evidence explicitly states that the answer regarding which parties are hard to tamper with is changing.
- **PASS** Today the reasoner in the Context Store is a partial check.
  - The evidence directly states that today the reasoner is a partial check.
- **FAIL** A hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Behaviour)
  - The evidence directly states that a hosted frontier model cannot be silently modified by the operator.
- **PASS** If the store is captured but the model is not, the model can decline to assert what the retrieval does not support, or flag that a context looks one-sided.
  - The evidence describes the model's ability to notice and act when the store is captured.
- **PASS** The separation of powers between a captured store and an uncaptured model is genuine, if accidental.
  - The evidence characterizes the separation of powers as genuine and accidental.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence states that the current state (reasoner as a partial check) is temporary.
- **PASS** Today local models are already viable as the reasoner in the Context Store.
  - The evidence states that local models are already viable for the current purpose.
- **PASS** LM Studio is the default provider for the Context Store.
  - The evidence identifies LM Studio as the default provider in the context of local models.
- **PASS** Local models are expected to get only easier to run well.
  - The evidence predicts that local models will only get easier to run well.
- **FAIL** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command. — wrong kind (should be Behaviour)
  - The evidence lists the ways a locally-run model can be manipulated to confabulate.
- **FAIL** Once a locally-run model confabs on command, the operator controls both the record and the reasoner and the separation of powers is gone. — wrong kind (should be Behaviour)
  - The evidence links model manipulation to the loss of separation of powers and operator control.
- **PASS** In the Context Store, no safeguard may depend on model behaviour, because enforcement that leans on "the LLM will notice" evaporates exactly when it is needed.
  - The evidence provides a rule and its reason for not depending on model behavior.
- **PASS** The fact that enforcement leaning on the LLM noticing evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence identifies the consequence of model-based enforcement as the reason for making laws mechanical.
- **PASS** Law Zero is to be a correspondence property rather than a judgement the model is asked to make.
  - The evidence states the requirement for Law Zero.
- **PASS** The durable defence in the Context Store is tamper-evidence, not incorruptibility.
  - The evidence explicitly defines the durable defence as tamper-evidence.
- **PASS** The two tamper-evidence mechanisms for the Context Store are not built.
  - The evidence states that the two mentioned mechanisms have not yet been built.
- **PASS** Each `context_lineage` row carries a hash of its predecessor.
  - The evidence describes the structure of the hash-chained lineage mechanism.
- **FAIL** The tamper-evidence mechanism in which each `context_lineage` row carries a hash of its predecessor is called hash-chained lineage. — wrong kind (should be Definition)
  - The evidence names the mechanism described by the hash-chaining process.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence explains the consequence of retroactive edits in a hash-chained lineage.
- **PASS** Under hash-chained lineage an operator can still change the audit, but not invisibly.
  - The evidence states that while an audit can be changed, it cannot be changed invisibly under this mechanism.
- **PASS** `AuthorKind.Agent` should record which model and which version asserted a claim, not merely "an agent".
  - The evidence specifies how `AuthorKind.Agent` should be used for provenance.
- **PASS** When model identity is recorded as provenance, a model swap or a fine-tune becomes a visible discontinuity.
  - The evidence states that recording model identity makes changes visible.
- **PASS** With model identity recorded as provenance, assertions from before and after a model swap stay distinguishable rather than blending together.
  - The evidence states that model identity recording makes assertions distinguishable.
- **PASS** Hash-chained lineage and model identity as provenance are both cheap additions to `context_lineage`.
  - The evidence describes the cost of adding these two mechanisms.
- **PASS** Today `context_lineage` is already append-only.
  - The evidence states the current state of the `context_lineage` table.
- **PASS** Neither hash-chained lineage nor model identity as provenance prevents capture.
  - The evidence states that neither mechanism prevents capture.
- **FAIL** Both mechanisms make a capture legible afterwards. — not standalone
  - The evidence states that both mechanisms make capture legible, but the claim uses a pronoun-like phrase 'Both mechanisms' instead of naming them.
- **PASS** Making a capture legible afterwards is the only category of defence that survives the operator being the adversary.
  - The evidence states that making capture legible is the only viable category of defence against an adversarial operator.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **PASS** The Context Store's Precedence resolution rule has three steps, applied in order.
  - The evidence states there are three steps in order, which the claim correctly attributes to the precedence resolution rule described in the section header.
- **FAIL** The Context Store's Precedence resolution rule replaces "do no harm" where harm is forced. — wrong kind (should be Purpose)
  - The evidence explicitly states that the described steps replace 'do no harm' where harm is forced.
- **PASS** The first step of the Context Store's Precedence resolution rule is to prefer the reversible harm.
  - The evidence lists 'Prefer the reversible harm' as the first step.
- **FAIL** In the Context Store, omitting an entry from one context is reversible because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence states omitting an entry is reversible because the next turn can include it.
- **PASS** In the Context Store, deleting a row is not reversible.
  - The evidence explicitly states that deleting a row is not reversible.
- **PASS** In the Context Store, pruning an event is not reversible.
  - The evidence explicitly states that pruning an event is not reversible.
- **PASS** In the Context Store's Precedence resolution rule, where the choice is between a loss that can be undone and one that cannot, the system takes the reversible one.
  - The evidence instructs to take the reversible one when choosing between a reversible and non-reversible loss.
- **PASS** In the Context Store's Precedence resolution rule, the reversible loss is taken even when it is larger in the moment.
  - The evidence states to take the reversible one even when it is larger in the moment.
- **PASS** The prefer-the-reversible-harm principle is already load-bearing elsewhere in the Context Store's design: decay is a view rather than a write, and supersession appends rather than deletes.
  - The evidence identifies the principle as load-bearing and provides the specific design examples mentioned.
- **PASS** In the Context Store, decay is a view rather than a write.
  - The evidence explicitly states decay is a view rather than a write.
- **PASS** In the Context Store, supersession appends rather than deletes.
  - The evidence explicitly states supersession appends rather than deletes.
- **PASS** Precedence makes the prefer-the-reversible-harm principle explicit as the tiebreaker.
  - The evidence states that precedence makes the principle explicit as the tiebreaker.
- **PASS** The second step of the Context Store's Precedence resolution rule is to make the choice visible.
  - The evidence lists 'Make the choice visible' as the second step.
- **PASS** In the Context Store's Precedence resolution rule, the system must never omit silently.
  - The evidence states 'Never omit silently' as part of the second step.
- **PASS** The system cannot decide which side of a trolley case is better.
  - The evidence explicitly states the system cannot decide which side of a trolley case is better.
- **FAIL** The system can refuse to hide that the system pulled the lever. — wrong kind (should be Behaviour)
  - The evidence states the system can refuse to hide that it pulled the lever.
- **PASS** An assembly that omits must say so: how many candidates cleared threshold, how many were included, and on what ordering.
  - The evidence specifies what an assembly that omits must say.
- **PASS** A pruning pass must record what the pruning pass pruned.
  - The evidence states a pruning pass must record what it pruned.
- **FAIL** Making the choice visible is Law Zero as a correspondence property doing its actual work: if something was lost, representing the result as complete is a misrepresentation of what is held. — wrong kind (should be Design)
  - The evidence states that making the choice visible is Law Zero acting as a correspondence property.
- **PASS** If something was lost, representing the result as complete is a misrepresentation of what is held.
  - The evidence states that if something is lost, representing the result as complete is a misrepresentation.
- **PASS** The third step of the Context Store's Precedence resolution rule is that where the harm is irreversible and forced, the system escalates rather than decides.
  - The evidence lists escalating rather than deciding as the third step for irreversible forced harm.
- **PASS** The system does not get to make an unrecoverable choice unilaterally.
  - The evidence states the system does not make unrecoverable choices unilaterally.
- **PASS** The system may demand an irreversible decision from explicit configured policy, or from the neuromancer.
  - The evidence states the system can demand a decision from configured policy or the neuromancer.
- **PASS** An irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence describes why an irreversible decision taken silently by a heuristic is the worst outcome.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix or a milestone — ends with the end-to-end item, and no other item substitutes for it.
  - The evidence explicitly states that every Definition of Done must end with the end-to-end item and that no other item can substitute for it.
- **PASS** In Continuum Engine, a change is not done merely because it is built, merely because it compiles, or merely because tests pass.
  - The evidence explicitly lists what does not constitute being 'done'.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence provides the specific definition of what 'done' means in this context.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence states exactly that every plan's last step is the proof.
- **PASS** In Continuum Engine, the proof is carried out by launching the work as the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The evidence specifies the methods for carrying out the proof.
- **PASS** In Continuum Engine, after the work is launched as the proof, the result must be shown.
  - The evidence instructs that the result must be shown following the proof.
- **PASS** In Continuum Engine, once the proof is done the work must be closed out.
  - The evidence uses 'Then close it out' as a instruction following the proof.
- **PASS** In Continuum Engine, closing out work includes updating the documentation it affects, including each touched project's `README.md`.
  - The evidence lists updating documentation (including READMEs) as part of closing out work.
- **PASS** In Continuum Engine, closing out work includes updating `docs/arch/FINDINGS.md` with what is complete.
  - The evidence lists updating `docs/arch/FINDINGS.md` as part of closing out work.
- **PASS** In Continuum Engine, closing out work includes updating the feature's journal entry.
  - The evidence lists updating the feature's journal entry as part of closing out work.
- **PASS** In Continuum Engine, a journal has one entry per feature per day, as recorded in `docs/journal/JOURNAL.md`.
  - The evidence describes the journal entry frequency and location.
- **FAIL** On 2026-09-25 the requirement that work be measured, not assumed, was added to the Definition of Done in Continuum Engine. — wrong kind (should be Status)
  - The evidence includes a timestamped note stating the 'Measured, not assumed' requirement was added on 2026-09-25.
- **PASS** In Continuum Engine, a core critical feature has a BenchmarkDotNet benchmark of its functions.
  - The evidence states that core critical features require a BenchmarkDotNet benchmark.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console.
  - The evidence states that complex flows require an end-to-end benchmark run from the Console.
- **PASS** In Continuum Engine, all benchmark code lives in one project, `src/Core/Utilities/Continuum.Benchmarks`.
  - The evidence specifies the project where all benchmark code must reside.
- **PASS** In Continuum Engine, the Console only parses, composes and prints; it does not hold the benchmark code.
  - The evidence states the Console's role is limited to parsing, composing, and printing, which implies it doesn't hold the code itself.
- **PASS** In Continuum Engine, benchmark results are checked in — `docs/benchmarks/OVERVIEW.md` and a `RESULTS.md` per benchmark — so they can't be lost again.
  - The evidence states benchmark results are checked in to specific files to prevent loss.
- **PASS** In Continuum Engine, a benchmark run's files go to `docs/benchmarks/<benchmark>/<runtime>/`, for example `durable-inference/vllm/`.
  - The evidence specifies the file path structure for benchmark runs.
- **PASS** In Continuum Engine, a benchmark run's raw data is moved to `../thread-unsafe` for analysis, while each `RESULTS.md`, summary and note stays in the documentation.
  - The evidence states where raw data is moved and where results/summaries stay.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence explicitly states a benchmark may be deferred if asked.
- **PASS** In Continuum Engine, a missing benchmark goes into `docs/arch/FINDINGS.md`, so it is never silently skipped.
  - The evidence states that missing benchmarks must be recorded in `docs/arch/FINDINGS.md`.
- **PASS** In Continuum Engine, a benchmark study follows `docs/benchmarks/BRIEF.md`.
  - The evidence states that benchmark studies follow `docs/benchmarks/BRIEF.md`.
- **PASS** In Continuum Engine, a benchmark study must have settings matched and every difference written down before the first run.
  - The evidence lists matched settings and recorded differences as part of the study requirements.
- **PASS** In Continuum Engine, a benchmark study pins every address to an IP and keeps each runtime alone on the card.
  - The evidence lists IP pinning and runtime isolation as part of the study requirements.
- **PASS** In Continuum Engine, a benchmark study keeps loggers running throughout and keeps every run.
  - The evidence lists running loggers and keeping every run as part of the study requirements.
- **PASS** In Continuum Engine, anything that touches a model must also pass the four conditions in `LOCAL_LLM.md`: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence states that model-touching work must pass specific conditions in `LOCAL_LLM.md`.
- **PASS** In Continuum Engine, if the work could not be run end to end, that must be said.
  - The evidence instructs that if end-to-end run was not possible, it must be stated.
- **PASS** In Continuum Engine, work that could not be run end to end is reported as unfinished, with what was not run, why, and what it would take.
  - The evidence specifies how to report unfinished work.
- **PASS** In Continuum Engine, "most of it" must never be rounded up to "done".
  - The evidence explicitly forbids rounding 'most of it' up to 'done'.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence explicitly states that a component with no callers is not a working system.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Design Principles

- **PASS** In Continuum Engine, developers apply judgment when using the design principles.
  - The evidence explicitly instructs to apply judgment.
- **PASS** The Continuum Engine design principles describe why, and are used to reason about novel situations.
  - The evidence explicitly states the purpose and usage of the principles.
- **PASS** In Continuum Engine, the "Async all the way" rule forbids using `.Result`, `.Wait()`, and `Task.Run()`.
  - The evidence explicitly forbids these specific methods under the 'Async all the way' rule.
- **PASS** In Continuum Engine, every public method accepts and propagates a `CancellationToken`.
  - The evidence explicitly states this requirement for public methods.
- **PASS** In Continuum Engine, endpoints contain no business logic.
  - The evidence explicitly states that endpoints have no business logic.
- **PASS** In Continuum Engine, calls flow from endpoints to services to repos/clients, and that boundary is strict.
  - The evidence describes the architectural flow and the strictness of the boundary.
- **PASS** In Continuum Engine, multi-step logic in repository operations is unified into a single SQL statement using a CTE or a multi-table UPDATE.
  - The evidence specifies how multi-step logic should be handled in repository operations.
- **PASS** In Continuum Engine, Postgres owns atomicity for repository operations.
  - The evidence explicitly states that Postgres owns atomicity.
- **PASS** In Continuum Engine, CAS return values are never discarded.
  - The evidence explicitly states that CAS return values must not be discarded.
- **PASS** In Continuum Engine, a `false` CAS return value means the precondition failed.
  - The evidence defines what a `false` return value signifies.
- **PASS** In Continuum Engine, when a CAS returns `false`, code must throw or log.
  - The evidence provides the instruction to throw or log when a CAS fails.
- **PASS** In Continuum Engine, failure paths get equal design attention.
  - The evidence explicitly states that failure paths require equal design attention.
- **PASS** In Continuum Engine, every workflow phase is examined for what happens if it fails after the prior phase succeeded, and whether the state is recoverable.
  - The evidence details the specific questions that must be addressed regarding failure paths.
- **PASS** In Continuum Engine, tenant verification happens on every mutation.
  - The evidence explicitly states that tenant verification must occur on every mutation.
- **FAIL** In Continuum Engine, each HTTP call is an independent trust boundary, so validation from a prior call is never relied on. — wrong kind (should be Design)
  - The evidence explains the trust boundary logic and why prior validation is not relied upon.
- **PASS** In Continuum Engine, Redis is the fast path and Postgres is truth.
  - The evidence defines the roles of Redis and Postgres.
- **PASS** In Continuum Engine, code does not flip to Postgres-first without being asked.
  - The evidence forbids flipping to Postgres-first without permission.
- **PASS** In Continuum Engine, when a CAS affects rows (`rowsAffected > 0`), cached projections are invalidated via `SafeRemoveAsync`.
  - The evidence describes the specific condition and action for cache invalidation.
- **PASS** In Continuum Engine, cache invalidation via `SafeRemoveAsync` is best-effort and code never blocks on cache failure.
  - The evidence explicitly states that invalidation is best-effort and should not block.
- **PASS** In Continuum Engine, the gateway does no full-output serialization.
  - The evidence explicitly forbids full-output serialization in the gateway.
- **PASS** In Continuum Engine, the gateway streams Redis straight to the HTTP response.
  - The evidence specifies the streaming path from Redis to the HTTP response.
- **PASS** In Continuum Engine, hot loops reuse buffers.
  - The evidence explicitly instructs to reuse buffers in hot loops.
- **PASS** In Continuum Engine, code uses one cancellation token and does not split connect vs. iterate tokens.
  - The evidence specifies using one token and avoiding splitting connect vs iterate tokens.
- **PASS** In Continuum Engine, `[EnumeratorCancellation]` makes `WithCancellation()` additive.
  - The evidence explains the effect of `[EnumeratorCancellation]`.
- **PASS** In Continuum Engine, hotpath code folds existence checks into the mutation SQL instead of issuing a separate SELECT.
  - The evidence specifies how existence checks should be handled in hotpaths.
- **PASS** In Continuum Engine, streaming paths do no JSONB deserialization and no full-row loads.
  - The evidence specifies what streaming paths must avoid regarding JSONB and full-row loads.
- **PASS** In Continuum Engine, before adding error handling at a higher layer, code verifies that the lower layer doesn't already handle the failure.
  - The evidence describes the requirement to verify lower-layer error handling before adding higher-layer handling.
- **PASS** In Continuum Engine, after removing an enum variant, code searches for string literals, comments, mirrored variants in other enums, and documentation.
  - The evidence lists the specific items to search for after removing an enum variant.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 with C# 14.0.
  - The evidence specifies the versions, and the claim correctly states them as the target within the context of a rules document.
- **PASS** In Continuum Engine, code must never target frameworks older than .NET 10 / C# 14.0.
  - The evidence explicitly states not to target older frameworks, which the claim correctly translates into a rule.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used.
  - The evidence explicitly limits the allowed libraries, which the claim accurately reflects.
- **PASS** In Continuum Engine, all SQL must be parameterized and co-located, and must never be concatenated.
  - The evidence provides specific constraints for SQL usage which the claim summarizes.
- **PASS** In Continuum Engine, schema and seed changes are made by editing the original init script.
  - The evidence describes the required method for schema and seed changes, which the claim correctly identifies.
- **PASS** In Continuum Engine, schema changes are made by changing the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`.
  - The evidence provides a specific location for schema changes, which the claim accurately captures.
- **PASS** In Continuum Engine, seed changes are made by changing the row in `Scripts/01_seed/`.
  - The evidence provides a specific location for seed changes, which the claim accurately captures.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The evidence forbids adding update scripts, which the claim correctly states.
- **PASS** DbUp journals scripts by name, so an existing database doesn't re-run an edited one.
  - The evidence explains how DbUp functions to prevent re-running edited scripts, which is a design detail.
- **PASS** In Continuum Engine, the dev database is rebuilt to apply an edited init script (see `Continuum.AppHost/README.md`).
  - The evidence instructs to rebuild the dev database to apply changes, which the claim identifies as a rule.
- **PASS** The dev database's data is disposable and is dropped after extraction tests anyway.
  - The evidence states the status of the dev database data, which the claim accurately describes.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states that init scripts alone must build the database, which the claim correctly identifies as a rule.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and deleted.
  - The evidence explains how existing update scripts are handled, which the claim accurately describes.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence explicitly states the determinism of Temporal workflows.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The evidence constrains where non-determinism occurs, which the claim correctly states.
- **PASS** Clients never see Redis keys; clients get only Gateway URLs and attach tokens.
  - The evidence describes what clients see and do not see, which the claim summarizes.
- **PASS** Gateways never call inference providers.
  - The evidence states that Gateways do not call inference providers.
- **PASS** Only Workers execute inference.
  - The evidence states that only Workers execute inference.
- **PASS** When using CommunityToolkit, Span-based overloads are preferred.
  - The evidence provides a preference for CommunityToolkit overloads, which the claim captures.
- **PASS** CommunityToolkit usage must be zero-copy, with no intermediate byte arrays.
  - The evidence specifies zero-copy and no intermediate arrays, which the claim correctly asserts as a rule.
- **PASS** In Continuum Engine, a benchmark is run before assuming.
  - The evidence provides a command to benchmark before assuming, which the claim summarizes.
- **PASS** When new code touches hot paths or allocation-sensitive areas (streaming, per-token loops, batching), a BenchmarkDotNet benchmark in `src/Core/Utilities/Continuum.Benchmarks` comparing candidate approaches must be written.
  - The evidence defines when and where to write benchmarks, which the claim accurately summarizes.
- **PASS** The older suites in `src/Benchmarks/` are meant to move to `src/Core/Utilities/Continuum.Benchmarks` as they're touched.
  - The evidence mentions that older suites move to a new location, which the claim correctly identifies as intent.
- **PASS** Benchmarks use `[MemoryDiagnoser]` + `[ShortRunJob]` to measure allocations empirically.
  - The evidence specifies which attributes to use for measuring allocations, which the claim captures.
- **PASS** The benchmark is committed alongside the code so that the decision is reproducible.
  - The evidence states to commit the benchmark with the code, which the claim correctly identifies as a rule.
- **PASS** In Continuum Engine, gut feel is not evidence — numbers are.
  - The evidence provides a philosophical rule about evidence, which the claim accurately captures.
- **PASS** A parameter must never be fitted on a metric that a weaker setting improves for free.
  - The evidence gives a rule against fitting parameters on metrics that improve for free, which the claim states.
- **PASS** Recall rises monotonically as a retrieval threshold falls.
  - The evidence describes a monotonic relationship between recall and threshold, which the claim captures.
- **PASS** Fitting on recall alone drives the threshold until the gate stops firing, so the headline number improves while the mechanism beneath it dies.
  - The evidence explains the consequence of fitting on recall alone, which the claim captures.
- **PASS** A parameter must be fitted on a balanced objective of recall and correct abstention.
  - The evidence instructs to fit on a balanced objective, which the claim correctly identifies as a rule.
- **PASS** Where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence describes how to handle invariants, which the claim correctly identifies as a rule.
- **PASS** On 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records a specific decision made on a specific date, which the claim accurately reflects.
- **PASS** As a judgement call, the top-scoring configuration rejected on 2026-09-21 would have been judged wrong.
  - The evidence provides a judgment about the configuration rejection, which the claim captures.
- **PASS** The primary source must be read, not summarised.
  - The evidence provides a rule about reading primary sources, which the claim correctly states.
- **PASS** A search summary is not a citation.
  - The evidence states that a search summary is not a citation, which the claim captures.
- **PASS** On 2026-09-21 four primary sources were worked from summaries because no PDF text extractor was installed.
  - The evidence states the status of sources on a specific date, which the claim captures.
- **PASS** After `pdftotext -layout` was installed, the re-read of the four primary sources overturned five claims, three of which were about this codebase's own activation spec.
  - The evidence details the outcome after pdftotext was installed, which the claim captures.
- **PASS** `pdftotext` is available and must be used to read papers.
  - The evidence states that pdftotext is available and should be used, which the claim captures.
- **PASS** If a paper is not already in `docs/research/`, it must be fetched with `curl -sk`.
  - The evidence provides a rule for fetching papers, which the claim captures.
- **PASS** Where a source genuinely cannot be read, the claim is marked as secondary and the reason is said.
  - The evidence describes how to handle unreadable sources, which the claim captures.
- **PASS** Marking an unreadable source's claim as secondary and saying why means the recheck list already exists when access arrives.
  - The evidence explains the purpose/consequence of marking unreadable sources, which the claim captures.
- **PASS** An example model's settings must never be quoted as an architecture default.
  - The evidence provides a rule against quoting example settings, which the claim captures.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, `:lf 0.63`.
  - The evidence defines specific values for ACT-R tutorial models.
- **PASS** The ACT-R architecture defaults are `0.0`, `nil` and `1.0`.
  - The evidence defines the ACT-R architecture defaults.
- **PASS** Because secondary sources repeat the tutorial numbers as if they were canonical, the error propagates silently into constants that then get fitted around.
  - The evidence describes how errors propagate due to secondary sources, which the claim captures.
- **PASS** Defaults come from the reference manual or the source, never from a worked example.
  - The evidence provides a rule for where defaults come from, which the claim captures.
- **PASS** An evaluation corpus may never contain documents describing the evaluation.
  - The evidence states that an evaluation corpus may not contain certain documents, which the claim captures.
- **PASS** Design docs, result tables and journal entries about a harness score as gold when that harness searches them, and the resulting inflation is invisible.
  - The evidence describes the inflation caused by documents describing the evaluation, which the claim captures.
- **PASS** A results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - The evidence provides a specific instance of inflation, which the claim captures.
- **PASS** Hand-maintained exclusion lists do not work, because the contaminating document is always written after the list.
  - The evidence explains why hand-maintained exclusion lists fail, which the claim captures.
- **PASS** The rule is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence specifies how the rule is enforced in code, which the claim captures.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Relay (Notification Channel)

- **PASS** Relay uses two transports for ephemeral push notifications.
  - The evidence states that there are two transports for ephemeral push notifications.
- **FAIL** Both of Relay's transports for ephemeral push notifications broadcast the same `RelayEvent`. — wrong kind (should be Behaviour)
  - The evidence confirms that both transports broadcast the same RelayEvent.
- **FAIL** Relay's Raw WebSocket transport, `ContinuumWebSocket<T>`, is client-agnostic, usable from Go, Rust and Python. — wrong kind (should be Behaviour)
  - The evidence describes the Raw WebSocket transport as client-agnostic and lists the specific languages.
- **PASS** Relay's Raw WebSocket transport is implemented by `ContinuumWebSocket<T>`.
  - The evidence associates the name ContinuumWebSocket<T> with the Raw WebSocket transport.
- **FAIL** Relay's SignalR transport is convenient for .NET and JS clients via hub groups. — wrong kind (should be Behaviour)
  - The evidence states that the SignalR transport is convenient for .NET and JS via hub groups.
- **PASS** Relay's SignalR transport is implemented by the `RelayHub` hub.
  - The evidence associates RelayHub with the SignalR transport.
- **FAIL** Relay provides best-effort delivery only. — unfaithful, wrong kind (should be Behaviour)
  - The evidence says Relay is best-effort, but the claim adds the restrictive word 'only'.
- **PASS** Durability comes from Redis Streams, which provides replay, and from Postgres, which holds the truth.
  - The evidence states that durability is achieved via Redis Streams (for replay) and Postgres (for truth).
- **FAIL** Clients handle reconnection. — wrong kind (should be Behaviour)
  - The evidence directly states that clients handle reconnection.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > `ContinuumWebSocket<T>`

- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` is a single generic wrapper that lives in `Continuum.Sockets`.
  - The evidence confirms that the subject is a single generic wrapper and specifies its location.
- **PASS** In Continuum Engine, the first constructor parameter of `ContinuumWebSocket<T>` is always `ILogger<ContinuumWebSocket<T>>`.
  - The evidence directly confirms the identity and order of the first constructor parameter.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` uses `WebSocketStream` for all I/O.
  - The evidence explicitly states that WebSocketStream is used for all I/O.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>` must never use manual `ArrayPool` buffering.
  - The evidence prohibits manual ArrayPool buffering, which is faithfully expressed as a rule.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are derived, not mutated.
  - The evidence confirms the nature of the state properties.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s state properties are `IsOpen`, `IsFaulted`, and `NeedsReconnecting`.
  - The evidence provides the specific names of the state properties.
- **PASS** In Continuum Engine, `ContinuumWebSocket<T>`'s `Closed` is defined as `Task.WhenAny(_readTask, _writeTask)`.
  - The evidence provides the definition of the Closed property.
- **PASS** In Continuum Engine, `ReconnectAsync(WebSocket)` swaps the socket and restarts the loops while preserving channel references.
  - The evidence describes the specific operations and side effects of the ReconnectAsync method.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` requires an explicit connect.
  - The evidence specifies that connection on the client side must be explicit.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` signals failure with `RelayDisconnectedException`.
  - The evidence identifies the exception used to signal failure on the client side.
- **PASS** In Continuum Engine, a client-side `ContinuumWebSocket<T>` never auto-connects.
  - The evidence confirms that there is no auto-connect feature on the client side.
- **PASS** In Continuum Engine, server-side `HandleConnectionAsync` holds the request open via `socket.Closed.WaitAsync(ct)`.
  - The evidence describes how the server-side connection is held open.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** Client-side relay consumption in Continuum Engine follows a three-phase lifecycle: Connect, then Run, then Dispose.
  - The evidence specifies a three-phase lifecycle and the claim accurately describes it.
- **PASS** In Continuum Engine's client-side relay consumption, `Channel<T>` bridges transport callbacks into async processing.
  - The evidence explains what `Channel<T>` does and the claim accurately describes this function.
- **PASS** In Continuum Engine's client-side relay consumption, completion is determined by counting terminal events.
  - The evidence states that terminal events are used to determine completion and the claim asserts this rule.
- **PASS** In Continuum Engine's client-side relay consumption, code must not wait for the channel or transport to close to determine completion.
  - The evidence instructs not to wait for the channel or transport to close and the claim correctly states this rule.
- **PASS** In Continuum Engine's client-side relay consumption, the transport connection owner implements `IAsyncDisposable`.
  - The evidence states that the transport connection owner implements `IAsyncDisposable` and the claim correctly states this rule.
- **PASS** In Continuum Engine's client-side relay consumption, the connection and subscription are stored as fields on the transport connection owner.
  - The evidence instructs to store connection and subscription as fields and the claim correctly states this requirement.
- **FAIL** In Continuum Engine's client-side relay consumption, send and receive are fully decoupled via `Task.WhenAll`, so neither blocks the other. — unfaithful
  - The evidence states that send and receive are decoupled and that neither blocks the other, but the claim adds a causal link ('so') not found in the text.
- **PASS** The reference for client-side relay consumption in Continuum Engine is `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs`.
  - The evidence provides a specific reference and the claim accurately states it.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **PASS** In Continuum Engine, a signal name mismatch is silent and deadly.
  - The evidence states that a signal name mismatch is silent and deadly, which the claim asserts.
- **PASS** The .NET SDK strips the `Async` suffix from `[WorkflowSignal]` method names.
  - The evidence explicitly describes the SDK's behavior regarding the Async suffix, which the claim asserts.
- **PASS** The method `SendPromptAsync` registers as the signal name `"SendPrompt"`.
  - The evidence provides the specific registration result for SendPromptAsync, which the claim asserts.
- **PASS** Calling `handle.SignalAsync("SendPromptAsync", ...)` delivers the signal, which the server accepts and shows in event history, but the signal is silently dropped because no handler matches.
  - The evidence describes the sequence of events when calling the method with the wrong name, which the claim asserts.
- **PASS** A signal that is silently dropped produces no error, no log, and nothing else.
  - The evidence states there is no error or log, which the claim asserts.
- **PASS** The workflow sits on `WaitConditionAsync` forever after the signal is silently dropped.
  - The evidence states the workflow sits on the method forever, which the claim asserts.
- **FAIL** In Continuum Engine, the same `Async`-suffix convention applies to queries as well as signals. — wrong kind (should be Rule)
  - The evidence states that the same convention applies to queries, which the claim asserts.
- **PASS** The method `GetStateAsync` registers as the query name `"GetState"`.
  - The evidence shows the registration result for GetStateAsync, which the claim asserts.
- **FAIL** In Continuum Engine, developers always use constants for signal and query names. — unsupported, unfaithful
  - The evidence is an imperative rule to use constants, while the claim asserts as a fact that developers do so.
- **PASS** In Continuum Engine, signal or query name strings must never be hardcoded at the call site.
  - The evidence states that one should never hardcode strings, which the claim asserts as a rule.
- **PASS** In Continuum Engine, signal and query names are defined once in a constants class such as `ChatConstants` or `AgentConstants` and referenced everywhere.
  - The evidence describes how to define names using constants, which the claim asserts.
- **PASS** In Continuum Engine, `AddTemporalClient` must use the two-arg overload `(connectionString, namespace)`, not the options-callback overload.
  - The evidence specifies which overload must be used, which the claim asserts.
- **PASS** The hosted worker expects the client to be fully configured via the two-arg overload `(connectionString, namespace)` path.
  - The evidence states the worker's expectation for configuration, which the claim asserts.
- **PASS** The `AddTemporalClient` registration is implemented in `TemporalServiceExtensions.cs`.
  - The evidence points to a specific file in the context of the client configuration, which the claim asserts is where it is implemented.
- **PASS** `BackgroundServiceExceptionBehavior.Ignore` means hosted services, including the Temporal worker, won't crash the host on failure.
  - The evidence defines the meaning of BackgroundServiceExceptionBehavior.Ignore, which the claim asserts.
- **PASS** Under `BackgroundServiceExceptionBehavior.Ignore`, errors from hosted services are only visible in logs.
  - The evidence states errors are only visible in logs, which the claim asserts.
- **PASS** If the Worker starts but never processes workflows, check for silent connection errors.
  - The evidence provides a troubleshooting instruction, which the claim asserts.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Debugging

- **PASS** In Continuum Engine debugging, decompose first and never guess.
  - The evidence directly states the principle to decompose first and never guess.
- **PASS** In Continuum Engine, when something isn't working end-to-end, you must not keep restarting the full system hoping for different output.
  - The evidence explicitly instructs against restarting the full system when troubleshooting end-to-end issues.
- **PASS** In Continuum Engine debugging, write the smallest possible integration test that isolates the suspect layer.
  - The evidence contains the specific instruction to write the smallest possible integration test.
- **PASS** In Continuum Engine, the test that finds the bug in 2 seconds is always better than the 47th AppHost restart.
  - The evidence explicitly compares the efficiency of a fast test versus an AppHost restart.
- **PASS** In Continuum Engine, an integration test harness exists and must be used: `Continuum.Integration.Tests`.
  - The evidence states that the harness exists and provides an instruction to use it.
- **PASS** `Continuum.Integration.Tests` has a shared Aspire fixture with live infrastructure.
  - The evidence describes the technical composition of the integration test harness.
- **PASS** In Continuum Engine, write a focused test against the specific layer that is failing.
  - The evidence contains the instruction to write focused tests against failing layers.
- **PASS** In Continuum Engine debugging, run the focused test.
  - The evidence contains the instruction to run the test.
- **PASS** In Continuum Engine debugging, read the assertion failure after running the focused test.
  - The evidence contains the instruction to read the assertion failure.
- **PASS** In Continuum Engine debugging, fix the code after reading the assertion failure.
  - The evidence contains the instruction to fix the code.
- **PASS** In Continuum Engine, when the workflow isn't processing, strip the stack: do not debug through Console → API → Temporal → Worker.
  - The evidence provides instructions on what to avoid when a workflow is not processing.
- **PASS** In Continuum Engine, stripping the stack means connecting a `TemporalClient` directly, then starting, signalling and querying a workflow.
  - The evidence provides the specific steps required to follow the 'strip the stack' instruction.
- **PASS** If the direct `TemporalClient` start, signal and query works, the problem is upstream of the workflow in Continuum Engine.
  - The evidence explains the diagnostic implication of a successful TemporalClient test.
- **PASS** If the direct `TemporalClient` start, signal and query does not work, the problem is in the workflow.
  - The evidence explains the diagnostic implication of a failed TemporalClient test.
- **PASS** In Continuum Engine debugging, use binary search to find the fault rather than full-stack prayer.
  - The evidence provides a comparison between using binary search and 'full-stack prayer'.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In the Continuum Engine, code follows the existing patterns.
  - The evidence explicitly states to follow existing patterns, and the claim correctly identifies this as a rule.
- **PASS** In the Continuum Engine, code carries comments only when they explain non-obvious behavior.
  - The evidence states no comments should be used unless they explain non-obvious behavior, which matches the claim.
- **PASS** In the Continuum Engine, code uses primary constructors where the rest of the codebase does.
  - The evidence explicitly instructs to use primary constructors where the codebase does, which the claim states.
- **PASS** In the Continuum Engine, ConfigureAwait(false) is used only in Core/.
  - The evidence explicitly limits the use of ConfigureAwait(false) to the Core/ directory.
- **PASS** In the Continuum Engine, a comment is one line unless one line genuinely will not do, and a `<summary>` is usually enough.
  - The evidence provides the specific conditions for comment length and the use of <summary> tags.
- **PASS** In the Continuum Engine, a comment uses `<remarks>` only for a trap that will cost someone an afternoon.
  - The evidence states that <remarks> should only be used for significant 'traps', matching the claim.
- **PASS** In the Continuum Engine, code never records history such as "was X until <date>", "renamed from", or what the code used to be.
  - The evidence explicitly forbids recording history in code, including specific examples like 'was X until <date>'.
- **PASS** In the Continuum Engine, git and the journal keep the history of what the code used to be, not the code.
  - The evidence indicates that history management is the responsibility of git and the journal rather than the code.
- **PASS** In the Continuum Engine, comments are never rationale essays that restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence explicitly prohibits rationale essays that restate design or decisions, matching the claim.
- **PASS** In the Continuum Engine, a comment links the doc when the reader needs it.
  - The evidence instructs to link the design doc if a reader needs it, which the claim captures.
- **PASS** In the Continuum Engine, a comment covers the trap, not the code.
  - The evidence explicitly states to comment the trap rather than the code, matching the claim.
- **PASS** In the Continuum Engine, a comment says nothing when the line it describes reads plainly.
  - The evidence states that if a line reads plainly, no comment should be added.
- **PASS** In the Continuum Engine, `// Redis is the fast path` above a Redis call is noise.
  - The evidence provides a specific example of a comment that is considered noise.
- **PASS** In the Continuum Engine, eight lines of doc comment on a `const string` is always wrong.
  - The evidence explicitly states that an eight-line comment on a const string is wrong.
- **PASS** In the Continuum Engine, a comment longer than the thing it describes is cut or moved to a doc.
  - The evidence provides the instruction to cut or move comments that are longer than the item they describe.
- **PASS** In the Continuum Engine, braces are always used and never omitted.
  - The evidence explicitly states to always use braces and never omit them.
- **PASS** In the Continuum Engine, a single-line statement is written as `if (condition) { statement; }`.
  - The evidence provides the exact format for single-line brace usage.
- **PASS** In the Continuum Engine, braces in a multi-line statement go on separate lines.
  - The evidence describes the required brace placement for multi-line statements.
- **PASS** In the Continuum Engine, `ILogger<T>` is always the first constructor or method parameter.
  - The evidence states that ILogger<T> must always be the first parameter.
- **PASS** In the Continuum Engine, `private static readonly string` SQL fields are placed directly above the first method that uses them.
  - The evidence dictates the placement of specific SQL fields relative to their usage.
- **PASS** In the Continuum Engine, INSERT/UPDATE statements put one column per line, for clean diffs.
  - The evidence describes the formatting requirement for INSERT/UPDATE columns for clean diffs.
- **PASS** In the Continuum Engine, explicit anonymous types are used for Dapper binding.
  - The evidence requires explicit anonymous types for Dapper binding.
- **PASS** In the Continuum Engine, records and DTOs are never passed directly for Dapper binding.
  - The evidence explicitly forbids passing records/DTOs directly for Dapper binding.
- **PASS** In the Continuum Engine, constructor parameters for Dapper mapping are named `{Property}Json` and typed `string?`.
  - The evidence specifies the naming and typing requirements for Dapper mapping constructor parameters.
- **PASS** In the Continuum Engine, the computed typed properties deserialize once, at construction.
  - The evidence explains how computed typed properties are handled during construction.
- **PASS** In the Continuum Engine, SQL aliases a JSONB column with the Json suffix, for example `metadata AS MetadataJson`.
  - The evidence and the section header confirm the use of the Json suffix pattern for SQL aliases.
- **PASS** In the Continuum Engine, writes bind back to the column name.
  - The evidence states that writes bind back to the column name.
- **PASS** In the Continuum Engine, the repo never touches `System.Text.Json`.
  - The evidence explicitly states that the repo should not touch System.Text.Json.
- **PASS** In the Continuum Engine, caching is extracted into reusable `static` helpers with `<T>`.
  - The evidence instructs to extract caching into reusable static helpers with generics.
- **PASS** In the Continuum Engine, caching is best-effort and returns null on read failure.
  - The evidence states that on read failure, the cache should return null as part of a best-effort approach.
- **PASS** In the Continuum Engine, caching swallows a write failure and logs warnings.
  - The evidence states that write failures should be swallowed and warnings should be logged.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Testing

- **PASS** In Continuum Engine, tests use xUnit v3 with the ValueTask-based IAsyncLifetime.
  - The evidence directly states the version and implementation of xUnit and IAsyncLifetime used.
- **PASS** In Continuum Engine, collection-scoped fixtures are provided via ICollectionFixture<T>.
  - The evidence specifies the mechanism for collection-scoped fixtures.
- **PASS** In Continuum Engine, tests never use t.Run() compound tests.
  - The evidence explicitly forbids using t.Run() compound tests.
- **PASS** In Continuum Engine, unit tests live with their project.
  - The evidence explicitly states where unit tests should be located.
- **PASS** In Continuum Engine, a project Continuum.Foo gets a sibling Continuum.Foo.Tests project in the same folder.
  - The evidence provides the specific naming and location convention for sibling test projects.
- **PASS** In Continuum Engine, a test assembly's reference graph is kept as narrow as the project it covers, because a unit test project that pulls in half the solution has stopped being a unit test.
  - The evidence provides the rule for reference graphs and the reason for that rule.
- **PASS** In Continuum Engine, keeping unit tests with their projects is deliberate, because consolidating unit tests caused assembly overreach.
  - The evidence states that the decision was deliberate and provides the reason.
- **PASS** In Continuum Engine, assembly overreach meant one test project transitively referenced everything, so a change anywhere rebuilt and re-ran the lot.
  - The evidence explains what assembly overreach means in this context.
- **PASS** In Continuum Engine, integration tests live in Continuum.Integration.Tests, in src/Aspire/.
  - The evidence specifies the location and project name for integration tests.
- **PASS** In Continuum Engine, integration tests are one project with one PlatformFixture and one Aspire platform boot, so containers start once rather than once per assembly.
  - The evidence describes the setup of the integration test project and the resulting benefit.
- **PASS** In Continuum Engine, the PlatformFixture is shared via [Collection("Platform")].
  - The evidence specifies how the PlatformFixture is shared.
- **PASS** In Continuum Engine, integration tests require Docker.
  - The evidence states that Docker is a requirement for integration tests.
- **PASS** In Continuum Engine, Continuum.Integration.Tests is organised into Infrastructure/ (fixtures, credentials, null doubles), Repos/, Clients/ and Services/ folders.
  - The evidence provides the specific folder structure used by the integration tests.
- **PASS** In Continuum Engine, the dividing line is Docker, not layer: a test that needs a live container is an integration test and belongs in the consolidated project.
  - The evidence defines the criterion for integration tests and where they belong.
- **PASS** In Continuum Engine, a test that runs on NSubstitute mocks alone belongs next to its project.
  - The evidence defines where tests using NSubstitute mocks should live.
- **PASS** In Continuum Engine, Continuum.Models.Tests is the one exception: it holds every model test, unit and integration, because all model code is one project.
  - The evidence explains the exception for Continuum.Models.Tests and the reason for it.
- **PASS** Continuum.Models.Tests' store tests need only Postgres, so they run on the shared PostgresFixture from Continuum.Aspire.Testing in their own ModelStore collection.
  - The evidence describes the requirements and setup for store tests in the models project.
- **PASS** In Continuum Engine, a test that drives hosts or Temporal, such as the extraction or agent end-to-end tests, still belongs in Continuum.Integration.Tests.
  - The evidence states where specific types of tests (hosts/Temporal) belong.
- **PASS** In Continuum Engine, a test that needs a model loads nothing itself (LOCAL_LLM U13).
  - The evidence explicitly states that tests needing a model should not load anything themselves.
- **FAIL** In Continuum Engine, such a test checks the model is loaded and calls Assert.Skip naming the profile to load when it isn't. — not standalone
  - The evidence describes the test behavior, but the claim is not standalone because it uses the phrase 'such a test'.
- **PASS** In Continuum Engine, a test calls Assert.Skip when its model is not loaded because LM Studio answers a request for an unloaded model with whatever is loaded, so a missing model would otherwise pass silently.
  - The evidence provides the rule for using Assert.Skip and the specific reason related to LM Studio.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** In the Continuum Engine benchmarks extraction corpus, the `_ref/` directory contains upstream reference repos. — wrong kind (should be Design)
  - The evidence confirms that the `_ref/` directory contains upstream reference repos.
- **PASS** In the Continuum Engine benchmarks extraction corpus, the upstream reference repos in `_ref/` are synchronized via `scripts/sync-refs.ps1`.
  - The evidence specifies the script used to synchronize the repositories.
- **PASS** In the Continuum Engine benchmarks extraction corpus, files under `_ref/` must never be modified, because the upstream reference repos are read-only reference material.
  - The evidence forbids modifying files in the directory because they are read-only.
- **FAIL** The upstream reference repos under `_ref/` are read-only reference material. — wrong kind (should be Status)
  - The evidence states that the repositories are read-only reference material.
- **PASS** The full list of reference repos in `_ref/` and their upstream sources is documented in `docs/REFS.md`.
  - The evidence points to a specific file for the full list and upstream sources.

