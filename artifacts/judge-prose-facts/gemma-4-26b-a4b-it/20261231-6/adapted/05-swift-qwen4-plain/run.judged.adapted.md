# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `gemma-4-26b-a4b-it`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence directly states the definition of Asimov's laws as provided in the claim.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it.
  - The evidence supports the assertion that the framing leads to a specific kind of system.
- **PASS** A memory store must never become a system that decides what is good for you and does it.
  - The evidence explicitly states that a memory store must not become the system described in the previous claim.
- **PASS** The Hippocratic model fits better than Asimov's laws for the Context Store.
  - The evidence explicitly states that the Hippocratic model is a better fit.
- **PASS** Primum non nocere is a restraint.
  - The evidence directly defines Primum non nocere as a restraint.
- **PASS** The four Context Store laws are restraints.
  - The evidence states that the four laws are restraints.
- **PASS** None of the four Context Store laws tells the store to pursue truth, promote good claims, or suppress bad ones.
  - The evidence directly states that the laws do not include those specific instructions.
- **PASS** Every one of the four Context Store laws is a prohibition, stated as: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The evidence states that every law is a prohibition and provides the quoted text.
- **PASS** The first Context Store law prohibits destroying information.
  - The evidence supports the claim that the first item in the list of prohibitions is to not destroy information.
- **PASS** The second Context Store law prohibits making information unreachable.
  - The evidence supports the claim that the second item in the list of prohibitions is to not make information unreachable.
- **PASS** The third Context Store law prohibits letting information go unchallengeable.
  - The evidence supports the claim that the third item in the list of prohibitions is to not let information go unchallengeable.
- **PASS** The fourth Context Store law prohibits obscuring where information came from.
  - The evidence supports the claim that the fourth item in the list of prohibitions is to not obscure provenance.
- **PASS** The four Context Store laws are a single obligation applied to the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence directly supports the description of the laws as a single obligation applied to four specific ways of loss.
- **PASS** A store that only ever refrains is one that can be corrected.
  - The evidence directly supports the claim about the properties of a store that only refrains.
- **PASS** A store that acts on its own judgement of what is true is one that has to be right.
  - The evidence directly supports the claim about the properties of a store that acts on its own judgement.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence directly quotes the earlier draft mentioned in the text.
- **PASS** The "first, lose nothing" principle was rejected because it is unachievable, and unachievable principles are the ones that get quietly abandoned.
  - The evidence supports the claim that the principle was unachievable and that unachievable principles are abandoned.
- **PASS** The Context Store loses things constantly and by necessity.
  - The evidence directly states that the system loses things constantly and by necessity.
- **PASS** The Context Store loses things because a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - The evidence directly provides the reasons for why the system loses things.
- **PASS** A principle that the Context Store necessarily violates — through context budgets, retention windows, and erasure requests — is a principle nobody can act on.
  - The evidence supports the claim that principles violated by the system's necessity are unactable.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence directly states that Primum non nocere is not a prohibition on harm.
- **FAIL** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm. — unfaithful
  - The evidence provides the fact about surgeons, but the claim asserts the logical implication of that fact which is not in the evidence.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence directly defines Primum non nocere as a priority ordering.
- **PASS** The four Context Store laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence supports the instruction on how the laws should be read.
- **PASS** "Do no harm" gives no guidance when every option harms and there is no null action.
  - The evidence directly states the limitation of the 'do no harm' guidance in specific situations.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The evidence states that the system has trolley cases and provides the context for what a trolley problem is.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The honest problem with spirit clauses

- **FAIL** The "Don't be evil" motto went from being a motto, to being decorative, to being quietly removed. — wrong kind (should be Status)
  - The evidence describes the historical progression of the 'Don't be evil' motto, which is a status of the subject.
- **FAIL** A spirit clause with no teeth is worse than none because it provides cover: the existence of the principle gets cited as evidence of compliance with it. — wrong kind (should be Behaviour)
  - The claim characterizes the effect of spirit clauses, which is a behaviour or status rather than a decision.
- **PASS** Law Zero has two defences, and neither makes Law Zero well-defined.
  - The evidence directly confirms the status of Law Zero's definition and its defences.
- **PASS** Law Zero's first defence is that the test is concrete and must be answered out loud.
  - The evidence identifies the nature of the first defence.
- **FAIL** Law Zero's concrete test is not "does this comply" but "does this leave the reader better informed." — wrong kind (should be Definition)
  - The evidence specifies the content of the concrete test.
- **PASS** Law Zero's first defence must be written down in the journal entry or the PR, where it can be disagreed with later.
  - The evidence specifies the requirement for recording the test.
- **PASS** Law Zero's second defence, the part that does real work, is that the reasoning is itself a claim.
  - The evidence identifies the second defence.
- **PASS** Discretionary decisions made under Law Zero are recorded, and those records are subject to the Four Laws like anything else: preserved, reachable, contestable, attributed.
  - The evidence states the requirements for discretionary decisions and their records.
- **FAIL** A redefinition of "better informed" cannot happen quietly because discretionary decisions under Law Zero are recorded and those records are subject to the Four Laws. — unfaithful
  - The claim includes a causal reason that is not present in the provided evidence quote.
- **FAIL** Under Law Zero, a redefinition of "better informed" has to be written, cannot be deleted, the old definition stays queryable beside the new one, and both carry the name of whoever wrote them. — not atomic, wrong kind (should be Rule)
  - The claim bundles four separate requirements for redefinition into one assertion.
- **PASS** Law Zero's second defence does not prevent redefinition.
  - The evidence states that redefinition is not prevented by the second defence.
- **PASS** Law Zero's second defence makes redefinition an event.
  - The evidence states the effect of the second defence.
- **FAIL** Making redefinition an event is the same move as decay-as-a-view and supersede-not-delete: the system does not try to be incorruptible, it tries to make corruption leave a mark. — not atomic
  - The claim combines a comparison to other concepts with the description of the system's goal.
- **PASS** The system does not try to be incorruptible; it tries to make corruption leave a mark.
  - The evidence describes the system's design philosophy regarding corruption.
- **PASS** The residual weakness in Law Zero's approach is real and should not be dressed up.
  - The evidence confirms the reality of the residual problem.
- **FAIL** Converting "define good" into "make definitional drift visible and contestable" is a genuine reduction of an unsolvable problem to a tractable one. — wrong kind (should be Purpose)
  - The claim describes the nature of a conversion rather than a choice between alternatives.
- **PASS** Law Zero's conversion of "define good" into making definitional drift visible and contestable is not a solution.
  - The evidence states the status of the conversion as not being a solution.
- **PASS** Someone who controls the code can stop recording, and at that point no internal mechanism helps at all.
  - The evidence describes a limitation in the system's effectiveness under certain conditions.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the First Law of the Context Store, no claim may be destroyed or altered.
  - The claim directly reflects the text of the first sentence in the section.
- **PASS** Under the First Law of the Context Store, a claim may only be superseded by another claim.
  - The claim correctly extracts the first part of the second sentence.
- **PASS** Under the First Law of the Context Store, a superseded claim remains queryable forever.
  - The claim correctly extracts the second part of the second sentence.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The claim accurately captures the dependency stated in the section.
- **PASS** The First Law of the Context Store is enforced by an append-only context_lineage, defined in 012_create-context-lineage.sql.
  - The claim correctly identifies the mechanism and location for enforcing the lineage requirement.
- **PASS** Under the First Law of the Context Store, re-ingest uses supersede-and-insert and never updates in place, implemented in ContextRepo.ReplaceSourceAsync.
  - The claim accurately describes the re-ingest mechanism and its implementation location.
- **PASS** Under the First Law of the Context Store, decay is computed at query time and never written back, as described in 04_ACTIVATION B_i.
  - The claim correctly identifies how decay is handled and its reference location.
- **PASS** Under the First Law of the Context Store, there is no DELETE path outside the GDPR user cascade, enforced in IContextRepo.
  - The claim correctly captures the constraint on deletions and its enforcement point.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** Under the Fourth Law of the Context Store, every claim carries immutable provenance.
  - The evidence explicitly states that every claim carries immutable provenance, making the claim sound.
- **PASS** Under the Fourth Law of the Context Store, every retrieval decision is explainable.
  - The evidence explicitly states that every retrieval decision is explainable, making the claim sound.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence states that 'this' (referring to the previous two points) is required to audit the first three, which the claim correctly expands for clarity.
- **PASS** In the Context Store, context_lineage records who, where, how and when, in append-only fashion.
  - The evidence defines the contents and nature of context_lineage, supporting the claim.
- **PASS** The context_lineage table is created by 012_create-context-lineage.sql.
  - The evidence maps the context_lineage record to a specific SQL file in the 'Where' column, supporting the claim that the file creates it.
- **PASS** In the Context Store, there is no anonymous path; every write produces a lineage row.
  - The evidence explicitly states the rule regarding anonymous paths and lineage rows, supporting the claim.
- **PASS** In the Context Store, ReplaceSourceAsync and CreateLineageAsync ensure that every write produces a lineage row.
  - The evidence lists the specific functions responsible for enforcing the rule, supporting the claim that they ensure it.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence directly states what ActivationTrace returns, making the claim sound.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence states that non-retrieval is answerable, supporting the claim.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded answer why something was not retrieved.
  - The evidence links the ability to answer why something was not retrieved to the specified components, supporting the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The claim provides a general fact about the reputation of Asimov's laws, but this is not a definition of the term itself.
- **PASS** The failure modes of the Context Store's laws should be written down rather than discovered, because the laws will fail.
  - The claim accurately summarizes the recommendation and its reasoning provided in the text.
- **PASS** The Context Store's laws cannot make the store correct.
  - The claim is a direct and faithful statement of a rule/limitation mentioned in the text.
- **PASS** If every claim in the Context Store is wrong, the laws preserve that wrongness faithfully and explain it beautifully.
  - The claim describes the specific behaviour of the laws when faced with incorrect claims, matching the evidence.
- **PASS** The Context Store's laws do not prevent burial of true claims.
  - The claim accurately identifies the limitation/rule regarding the prevention of burial.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The claim is a direct restatement of the provided evidence regarding reachability.
- **PASS** Ten thousand false claims can bury one true claim without breaking a single one of the Context Store's laws.
  - The claim accurately reflects the scenario described in the text regarding false claims and laws.
- **FAIL** Independence-weighted corroboration (R3) blunts the burial problem but does not solve it. — wrong kind (should be Behaviour)
  - The claim correctly identifies the status of the R3 mechanism's effect on burial.
- **PASS** The Context Store's laws are enforced by code the operator controls.
  - The claim accurately describes the design/enforcement mechanism of the laws.
- **FAIL** A sufficiently determined operator can edit the enforcement of the Context Store's laws. — wrong kind (should be Behaviour)
  - The claim correctly states a capability/behaviour of the operator as described in the text.
- **FAIL** The Context Store's laws are only as strong as the audit trail the Fourth Law produces. — wrong kind (should be Design)
  - The claim is a faithful representation of the limitation mentioned in the text.
- **PASS** An operator who can change the code can change the audit.
  - The claim describes a specific consequence/behaviour of code-changing capability.
- **PASS** The Context Store's laws are deliberately silent on truth.
  - The claim accurately describes the nature/rule of the laws regarding truth.
- **PASS** The Context Store will keep, surface, and let a false claim like 'the Earth is flat' be contested, exactly as it would for any other claim.
  - The claim is a faithful paraphrase of the example provided in the text.
- **PASS** The Context Store's laws will not let a false claim become the only retrievable claim, or let contrary evidence be deleted, hidden, or stripped of attribution.
  - The claim accurately states the prohibitions/rules explicitly mentioned in the text.
- **PASS** The protection the Context Store's laws provide is weaker than one would like, and it is the whole of the protection.
  - The claim correctly identifies the status of the protection provided.
- **PASS** The Context Store's current protection is achievable, unlike the stronger version which is not.
  - The claim accurately captures the comparison between current and stronger protection versions.
- **PASS** The real risk lives in the gap between the four laws of the Context Store, because every failure is a case the rules do not reach.
  - The claim correctly links the risk to the structural gap described in the text.
- **FAIL** Under the Context Store's laws, burial, misleading order, and unreadable provenance are all legal. — wrong kind (should be Rule)
  - The claim accurately lists the specific scenarios that are legal under the laws.
- **PASS** Law Zero governs the gap between the four laws of the Context Store.
  - The claim accurately states the relationship between Law Zero and the gap.
- **FAIL** Law Zero is stated first and cannot be delegated to the code because it governs the gap between the four laws, which is the territory the other laws do not reach. — wrong kind (should be Design)
  - The claim summarizes the reasoning for Law Zero's structure, but this describes the design/reasoning rather than a choice between alternatives.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** The Four Laws treat all content in the Context Store as if it were equally replaceable, even though not everything in the store is equally replaceable.
  - The evidence states that the Four Laws treat everything as equally replaceable despite not everything being so, which the claim correctly asserts.
- **PASS** In the Context Store, entries and corpus chunked from an ingested document are an example of Derived content.
  - The evidence in the table explicitly lists entries and corpus chunked from an ingested document as an example of Derived content.
- **PASS** In the Context Store, Derived content is reproducible by re-ingesting the document.
  - The evidence in the table indicates that Derived content is reproducible by re-ingesting the document.
- **PASS** In the Context Store, a claim extracted from a conversation or a directly typed assertion are examples of Witnessed content.
  - The evidence in the table lists claims from conversations or typed assertions as examples of Witnessed content.
- **PASS** In the Context Store, Witnessed content is not reproducible because the moment happened once.
  - The evidence in the table states Witnessed content is not reproducible because the moment happened once.
- **PASS** In the Context Store, adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong" are examples of Adjudicated content.
  - The evidence in the table provides the specific examples of Adjudicated content mentioned in the claim.
- **PASS** In the Context Store, Adjudicated content is never reproducible because it is human judgement.
  - The evidence in the table states Adjudicated content is never reproducible due to it being human judgement.
- **PASS** In the Context Store, Derived content is cheap.
  - The evidence explicitly states that Derived content is cheap.
- **PASS** In the Context Store, Derived content should be purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence states that one should purge and rebuild Derived content when certain conditions (chunking, extraction, or ingest) change.
- **PASS** In the Context Store, Adjudications are the opposite of Derived content: they are not cheap and not freely purged.
  - The evidence states Adjudications are the opposite of Derived content, which the previous context defines as being cheap and freely purgable.
- **PASS** In the Context Store, Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence describes Adjudications as the output of the neuromancer performing a unique job.
- **PASS** In the Context Store, nothing regenerates Adjudications.
  - The evidence explicitly states that nothing regenerates Adjudications.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Design)
  - The claim accurately reflects the causal statement in the evidence, but the kind 'Rule' is incorrect as the evidence describes a consequence rather than a prescriptive requirement.
- **PASS** In the Context Store, Adjudications live in a separate table called `context_adjudications`.
  - The evidence specifies that Adjudications live in the 'context_adjudications' entity apart from other content.
- **PASS** In the Context Store, the `context_adjudications` table is append-only.
  - The evidence explicitly describes the 'context_adjudications' as append-only.
- **PASS** In the Context Store, the `context_adjudications` table is outside the purge path.
  - The evidence explicitly states that 'context_adjudications' is outside the purge path.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **FAIL** In the Context Store's Tier 1 enforcement, making violations structurally impossible is cheaper and stronger than any check. — wrong kind (should be Purpose)
  - The evidence provides a comparison (cheaper and stronger), and the claim correctly attributes this to Tier 1 enforcement as described in the header.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The claim directly restates the property of IContextRepo mentioned in the text.
- **PASS** The First Law cannot be violated through IContextRepo because IContextRepo has no method that deletes outside the GDPR cascade.
  - The claim correctly expands the evidence's pronouns and references to describe why the First Law is protected.
- **PASS** Recall returns RecallResult, never a bare IReadOnlyList<ContextEntry>.
  - The claim directly restates the return type behavior of Recall.
- **PASS** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about.
  - The claim includes both the rule and the reasoning provided in the evidence.
- **PASS** Scoring returns ActivationTrace, never a bare double.
  - The claim directly restates the return type behavior of Scoring.
- **PASS** In the Context Store, an unexplainable ranking is not representable.
  - The claim correctly identifies the representability constraint mentioned in the text.
- **PASS** ContextLineage is init-only.
  - The claim directly restates the property of ContextLineage.
- **PASS** For ContextLineage, append-only is a property of the type, not a convention.
  - The claim directly restates the distinction between a type property and a convention for ContextLineage.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** "Ethics linter" is the wrong name for the Tier 2 enforcement tool because the name matters, implying the tool should be framed as a laws analyzer, not a morality linter. — unsupported, unfaithful
  - The evidence states that the name is wrong and matters, but does not explicitly state the implication that the tool should be framed as a laws analyzer.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The claim correctly defines a linter's function based on the provided text.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - The claim accurately describes the characteristics of a linter's detection as stated in the text.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The claim correctly identifies the linter's behavior regarding code quality assessment.
- **PASS** The linter's epistemic posture is considered exactly the right one for the Context Store's enforcement.
  - The claim correctly identifies the epistemic posture as being appropriate for the context.
- **PASS** Continuum.Analyzers checks for Law violations rather than virtue.
  - The claim accurately states the purpose of Continuum.Analyzers as described.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, which violates the First Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** Diagnostic CTX0002 detects an UPDATE against context_lineage, which is append-only, violating the First Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, which violates the First Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, which violates the Second Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern violating the Second Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, which violates the Third and Zero Laws.
  - The claim correctly maps the diagnostic ID to its detection and corresponding laws.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, which violates the Third Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, which violates the Fourth Law.
  - The claim correctly maps the diagnostic ID to its detection and corresponding law.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically in the Context Store.
  - The claim accurately describes the proximity of CTX0006 to a Law Zero violation as stated.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making mechanical detection important. — unsupported, unfaithful
  - The evidence explains why the diagnostic is close to catching a violation, but does not assert that this makes mechanical detection important.

**Missed**
- Controlling the encoding of morality via a tool allows the controller to define what counts as moral (the redefinition attack).
- The redefinition attack is implemented as a NuGet package with the authority of a build error.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In the Context Store threat model, it is worth being explicit about which parties are currently hard to tamper with because the answer is changing.
  - The claim accurately reflects the introductory sentence's rationale for the section's explicit discussion.
- **PASS** Today, the reasoner is a partial check in the Context Store threat model.
  - The claim directly restates the first bolded sentence of the text.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The claim is a direct quote explaining the status of hosted frontier models.
- **PASS** If the store is captured but the model is not, the model can notice by declining to assert what the retrieval does not support, or by flagging that a context looks one-sided.
  - The claim accurately summarizes the model's potential behavior when the store is captured.
- **PASS** The separation of powers when the store is captured but the model is not is genuine, if accidental.
  - The claim restates the text's description of the current separation of powers.
- **PASS** The reasoner being a partial check is temporary.
  - The claim correctly identifies that the current state of the reasoner is not permanent.
- **PASS** Local models are already viable for the reasoner role, with LM Studio as the default provider, and will only get easier to run well.
  - The claim accurately describes the current and future viability of local models mentioned in the text.
- **FAIL** LM Studio is the default provider for local models in the Context Store. — wrong kind (should be Status)
  - The claim identifies the specific provider mentioned in the text's parenthetical note.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The claim correctly describes the ways a local model can be manipulated as stated in the text.
- **PASS** When a locally-run model is manipulated, the operator controls both the record and the reasoner, and the separation of powers is gone.
  - The claim summarizes the consequences of local model manipulation described in the text.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The claim restates the first consequence listed in the text.
- **PASS** If enforcement leans on the LLM noticing, it evaporates exactly when it is needed.
  - The claim explains the reason behind the rule regarding model-dependent safeguards.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The claim correctly identifies the first part of the argument for the mechanical nature of the Four Laws.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make.
  - The claim correctly identifies the second part of the argument regarding Law Zero.
- **PASS** In the Context Store threat model, the durable defence is tamper-evidence, not incorruptibility.
  - The claim restates the second consequence/conclusion regarding durable defense.
- **PASS** Two mechanisms are proposed for tamper-evidence, and neither is built.
  - The claim accurately reflects the text's introduction to the two proposed mechanisms.
- **FAIL** The first proposed tamper-evidence mechanism is hash-chained lineage. — wrong kind (should be Design)
  - The claim identifies the first mechanism listed in the text.
- **PASS** Each context_lineage row carries a hash of its predecessor.
  - The claim describes the specific implementation of the first mechanism.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The claim describes the behavior resulting from hash-chained lineage.
- **PASS** Under hash-chained lineage, an operator can still change the audit, but not invisibly.
  - The claim explains the limitation of an operator's ability to change the audit under the first mechanism.
- **FAIL** The second proposed tamper-evidence mechanism is model identity as provenance. — wrong kind (should be Design)
  - The claim identifies the second mechanism listed in the text.
- **FAIL** AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent". — wrong kind (should be Design)
  - The claim describes the intended recording capability of AuthorKind.Agent.
- **PASS** Under model identity as provenance, a model swap or fine-tune becomes a visible discontinuity, and assertions from before and after stay distinguishable rather than blending together.
  - The claim describes the observable effect of the second mechanism.
- **PASS** Both tamper-evidence mechanisms are cheap additions to context_lineage, which is already append-only.
  - The claim describes the implementation cost and existing structure related to the mechanisms.
- **PASS** context_lineage is already append-only.
  - The claim states the existing property of context_lineage.
- **PASS** Neither tamper-evidence mechanism prevents capture; both make capture legible afterwards.
  - The claim summarizes the effectiveness and limitation of the proposed mechanisms.
- **PASS** Tamper-evidence mechanisms are the only category of defence that survives the operator being the adversary because they make capture legible afterwards rather than preventing it.
  - The claim explains the rationale for why tamper-evidence is the only surviving category of defense.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the item 'If it does not work end to end, it is not finished', and no other item substitutes for it.
  - The claim and evidence are identical and directly state the rule about the final item in the Definition of Done.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The claim directly quotes the definition provided in the text.
- **PASS** In Continuum Engine, 'built', 'compiles', and 'tests pass' are not considered done because done requires the change to be exercised end to end through the real path and the result inspected and confirmed correct.
  - The claim uses the provided definition to logically assert that simple compilation/testing is insufficient for 'done'.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The claim directly quotes the rule regarding the last step of a plan.
- **PASS** In Continuum Engine, the proof step is carried out by launching the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The claim describes how the 'proof' step is performed, matching the evidence.
- **PASS** In Continuum Engine, the result of the proof step must be shown.
  - The claim asserts the requirement to show the result, which is explicitly stated in the evidence.
- **PASS** In Continuum Engine, closing out a task requires updating the documentation it affects, including each touched project's README.md.
  - The claim describes a requirement for closing out a task, matching the evidence.
- **PASS** In Continuum Engine, closing out a task requires updating docs/arch/FINDINGS.md with what is complete.
  - The claim describes a requirement for closing out a task, matching the evidence.
- **PASS** In Continuum Engine, closing out a task requires updating the feature's journal entry.
  - The claim describes a requirement for closing out a task, matching the evidence.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The claim describes the frequency of journal entries, matching the evidence.
- **PASS** In Continuum Engine, the journal is at docs/journal/JOURNAL.md.
  - The claim identifies the location of the journal, which is provided in the evidence.
- **PASS** The 'Measured, not assumed' rule was added to Continuum Engine's Definition of Done on 2026-09-25.
  - The claim states when the 'Measured, not assumed' rule was added, matching the evidence.
- **PASS** In Continuum Engine, a core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The claim states a requirement for core critical features, matching the evidence.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark run from the Console.
  - The claim states a requirement for complex flows, matching the evidence.
- **PASS** In Continuum Engine, all benchmark code lives in one project: src/Core/Utilities/Continuum.Benchmarks.
  - The claim describes the project structure for benchmark code, matching the evidence.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The claim describes the specific role of the Console, matching the evidence.
- **PASS** In Continuum Engine, benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark, so they can't be lost again.
  - The claim describes where benchmark results are checked in, matching the evidence.
- **PASS** In Continuum Engine, a benchmark run's files go to docs/benchmarks/<benchmark>/<runtime>/, for example durable-inference/vllm/.
  - The claim describes the file path for benchmark runs, matching the evidence.
- **PASS** In Continuum Engine, raw benchmark data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the benchmark's directory.
  - The claim describes where raw data and results are stored, which is a faithful paraphrase of the evidence.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The claim describes when a benchmark may be deferred, matching the evidence.
- **PASS** In Continuum Engine, a missing benchmark goes into docs/arch/FINDINGS.md, so it is never silently skipped.
  - The claim describes where missing benchmarks are recorded, matching the evidence.
- **PASS** In Continuum Engine, a benchmark study must follow docs/benchmarks/BRIEF.md.
  - The claim states the document that governs benchmark studies, matching the evidence.
- **PASS** In Continuum Engine, a benchmark study requires settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The claim details the specific requirements of a benchmark study, matching the evidence.
- **PASS** In Continuum Engine, anything that touches a model must pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The claim states the requirements for changes touching a model, matching the evidence.
- **PASS** In Continuum Engine, if a change could not be run end to end, that must be stated.
  - The claim describes the obligation to report if a change cannot be run end to end, matching the evidence.
- **PASS** In Continuum Engine, a change that could not be run end to end must be reported as unfinished, stating what was not run, why, and what it would take.
  - The claim describes how to report an unfinished task, matching the evidence.
- **PASS** In Continuum Engine, 'most of it' must never be rounded up to 'done'.
  - The claim states the rule against rounding up partial work, matching the evidence.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The claim states the rule about components without callers, matching the evidence.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Rejected Patterns

- **PASS** In Continuum Engine, CQRS / IUnitOfWork is rejected because the service creates the connection and transaction and passes them to repositories explicitly.
  - The evidence directly supports the rejection of CQRS / IUnitOfWork and the stated reason.
- **PASS** In Continuum Engine, Entity Framework is rejected in favour of Dapper + Npgsql for full SQL control and no ORM magic.
  - The evidence explicitly supports the rejection of Entity Framework in favor of the specified alternatives and reasons.
- **PASS** In Continuum Engine, DDD ceremony is rejected because there is one developer, and the project favours minimal abstraction and explicit code over clever code.
  - The evidence directly supports the rejection of DDD ceremony and the listed reasons.
- **PASS** In Continuum Engine, Postgres-first output reads is rejected because Redis is the fast path and Postgres is used as fallback only.
  - The evidence supports the rejection of the pattern and the reason provided.
- **PASS** In Continuum Engine, separate CancellationTokens are rejected in favour of one token per operation, avoiding WithCancellation gymnastics.
  - The evidence supports the rejection of the pattern and the provided reason.
- **PASS** In Continuum Engine, `DateTimeOffset` for `TIMESTAMPTZ` is rejected because `DateTime` aligns with Npgsql 6+ defaults.
  - The evidence supports the rejection of the pattern and the reason provided.
- **PASS** In Continuum Engine, multiple types per file is rejected because each type, including records and DTOs, gets its own file.
  - The evidence supports the rejection and explains that each type (including records/DTOs) gets its own file.
- **PASS** In Continuum Engine, raw `AddStackExchangeRedis` for SignalR is rejected because it creates a duplicate `ConnectionMultiplexer`; the correct approach is `IConfigureOptions<RedisOptions>` with keyed DI resolution.
  - The evidence supports the rejection and the suggested alternative approach.
- **PASS** In Continuum Engine, `AddRedisClient` for non-Redis servers is rejected because it registers a non-keyed singleton `IConnectionMultiplexer`, so the last call wins and silently overwrites the default Redis connection.
  - The evidence supports the rejection and the technical reason regarding singleton registration and overwriting.
- **FAIL** In Continuum Engine, non-Redis servers that speak the Redis protocol should use `AddKeyedRedisClient(name)` and be resolved via factory or `[FromKeyedServices]`. — wrong kind (should be Rule)
  - The evidence provides the instruction to use the specified methods, which the claim correctly frames as a requirement.
- **PASS** In Continuum Engine, the failure mode of using `AddRedisClient` for non-Redis servers is that PubSub publishes to the wrong server with zero subscribers.
  - The evidence explicitly states the failure mode as described in the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 / C# 14.0, and older frameworks must not be targeted.
  - The evidence directly states the target frameworks and the prohibition of older ones, which the claim accurately reflects.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used for data access.
  - The evidence explicitly limits the data access tools to Dapper and Npgsql, which the claim asserts.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - The claim accurately mirrors the evidence regarding SQL requirements.
- **PASS** In Continuum Engine, schema and seed changes are applied by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - The claim correctly identifies the rule for schema/seed changes and the specific file paths provided in the evidence.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The claim directly reflects the instruction to never add update scripts.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script; the dev database must be rebuilt to apply it.
  - The claim accurately summarizes the mechanism of DbUp and the necessary action for the developer.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - The claim correctly identifies the status of the dev database data based on the evidence.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The claim accurately reflects the requirement for the init scripts.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and then deleted.
  - The claim accurately describes the consequence of the init script requirement mentioned in the evidence.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The claim is a direct restatement of the evidence regarding Temporal workflows.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The claim accurately captures the restriction on non-determinism.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - The claim correctly identifies what clients can and cannot see based on the evidence.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The claim accurately reflects the restriction on Gateways.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The claim accurately captures the restriction on who can execute inference.
- **PASS** In Continuum Engine, Span-based overloads are preferred for CommunityToolkit.
  - The claim accurately reflects the preference for CommunityToolkit usage.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - The claim accurately captures the technical requirement for CommunityToolkit usage.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written in `src/Core/Utilities/Continuum.Benchmarks` when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - The claim accurately summarizes the rule for when and where to write benchmarks.
- **PASS** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` are being moved to `src/Core/Utilities/Continuum.Benchmarks` as they are touched.
  - The claim accurately describes the current status of the benchmark suites.
- **PASS** In Continuum Engine benchmarks, `[MemoryDiagnoser]` and `[ShortRunJob]` are used to measure allocations empirically.
  - The claim accurately reflects the tools to be used for empirical measurement.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - The claim accurately describes the requirement for committing benchmarks.
- **PASS** In Continuum Engine, gut feel is not accepted as evidence; only numbers are.
  - The claim accurately reflects the rule regarding evidence.
- **PASS** In Continuum Engine, a parameter must never be fit on a metric that a weaker setting improves for free.
  - The claim is a direct restatement of the rule against fitting on weak metrics.
- **PASS** In Continuum Engine, fitting on recall alone drives the threshold until the gate stops firing, because recall rises monotonically as a retrieval threshold falls, and the headline number improves while the mechanism beneath it dies.
  - The claim accurately captures the reason and outcome of fitting on recall alone.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - The claim accurately reflects the requirement for a balanced objective.
- **PASS** In Continuum Engine, where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The claim accurately describes the application of admissibility filters.
- **PASS** On 2026-09-21 the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units.
  - The evidence provides the specific details of this event, which the claim asserts.
- **PASS** In Continuum Engine, the primary source must be read, not summarised.
  - The claim is a direct restatement of the rule about primary sources.
- **PASS** In Continuum Engine, a search summary is not a citation.
  - The claim is a direct restatement of the definition of a citation.
- **PASS** On 2026-09-21 four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after `pdftotext -layout` was installed, the re-read overturned five claims, three about the codebase's own activation spec.
  - The claim accurately summarizes the historical incident described in the evidence.
- **PASS** In Continuum Engine, `pdftotext` is available and must be used; `curl -sk` should fetch the paper if it is not already in `docs/research/`.
  - The claim accurately reflects the instructions for using pdftotext and curl.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary and the reason is stated, so the recheck list already exists when access arrives.
  - The claim accurately reflects the rule for handling unreadable sources.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - The claim accurately reflects the rule regarding model settings.
- **PASS** The ACT-R architecture defaults are `0.0` for `:rt`, `nil` for `:ans`, and `1.0` for `:lf`.
  - The claim correctly extracts the architecture default values from the evidence.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`, which differ from the architecture defaults.
  - The claim accurately captures the tutorial settings and the fact that they differ from defaults.
- **PASS** Multiple secondary sources repeat ACT-R tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around.
  - The claim accurately reflects the observation about secondary sources and error propagation.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - The claim accurately reflects where defaults should be sourced from.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The claim is a direct restatement of the rule for evaluation corpora.
- **PASS** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in `docs/research/memory/` overstated recall by 8 points for an entire session.
  - The claim accurately describes the cause of inflation and provides the specific example from the evidence.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
  - The claim accurately reflects the rule and the reason regarding exclusion lists.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The claim accurately summarizes how corpus contamination is enforced in code.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > DI Extension Design

- **PASS** The Utility-layer in Continuum Engine (Core/Utilities/) is low-level, single-purpose, and uses explicit infrastructure params.
  - The evidence provides the specific characteristics defining the Utility-layer.
- **PASS** The Service-layer in Continuum Engine (Core/Services/) is opinionated, self-contained, and owns its full dependency chain.
  - The evidence provides the specific characteristics defining the Service-layer.
- **PASS** In Continuum Engine, Add* extensions guarantee their own dependencies.
  - The evidence explicitly states that Add* extensions must guarantee their own dependencies.
- **PASS** In Continuum Engine, underlying extensions use TryAdd for registration.
  - The evidence states that underlying extensions are to use TryAdd.
- **PASS** In Continuum Engine, Service-layer extensions take IHostApplicationBuilder, not IServiceCollection.
  - The evidence specifies the required parameter type for Service-layer extensions.
- **PASS** In Continuum Engine, startup initialization must be done via IHostedService inside the extension, not via static methods in Program.cs.
  - The evidence defines the required method for startup initialization within the rules.
- **PASS** In Continuum Engine, the lifetime of a DI extension matches the most restrictive dependency.
  - The evidence states how the dependency lifetime is determined.
- **PASS** In Continuum Engine, the host Program.cs should be minimal: AddServiceDefaults(), one or two service extensions, and map routes.
  - The evidence specifies the required minimal content for the host Program.cs.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Aspire Conventions

- **PASS** In Continuum Engine's Aspire conventions, Aspire client integration packages are preferred over raw library references.
  - The claim accurately reflects the preference stated in the evidence as a convention.
- **PASS** In Continuum Engine, ResourceNames lives in Continuum.ServiceDefaults.
  - The claim correctly identifies the location of ResourceNames as stated in the evidence.
- **PASS** In Continuum Engine, the AppHost references Continuum.ServiceDefaults with IsAspireProjectResource="false".
  - The claim correctly identifies how the AppHost references Continuum.ServiceDefaults as described in the evidence.
- **PASS** In Continuum Engine, test fixtures extend AspireFixture.
  - The claim accurately states what test fixtures extend according to the evidence.
- **FAIL** In Continuum Engine, test fixtures must use WaitForResourceHealthyAsync before creating clients. — unfaithful
  - The claim adds the word 'must', which introduces a sense of obligation/certainty that is not explicitly stated in the evidence's description of how test fixtures use the method.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence directly states to follow existing patterns, which the claim asserts.
- **PASS** In Continuum Engine, code should have no comments unless they explain non-obvious behavior.
  - The evidence directly supports the claim that comments are only for non-obvious behavior.
- **PASS** In Continuum Engine, code should use primary constructors where the codebase does.
  - The evidence explicitly instructs to use primary constructors where the codebase does.
- **PASS** In Continuum Engine, ConfigureAwait(false) should be used in Core/ only.
  - The evidence states ConfigureAwait(false) should only be used in Core/.
- **PASS** In Continuum Engine, comments should be simple, succinct, and only when needed.
  - The evidence explicitly defines the qualities of comments as simple, succinct, and only when needed.
- **PASS** In Continuum Engine, a comment should be one line unless one line genuinely will not do.
  - The evidence states that comments should be one line unless that is not possible.
- **PASS** In Continuum Engine, a <summary> is usually enough for a comment.
  - The evidence states that a <summary> is usually enough for a comment.
- **PASS** In Continuum Engine, <remarks> should be used only for a trap that will cost someone an afternoon.
  - The evidence suggests <remarks> should only be used for traps that cost an afternoon.
- **PASS** In Continuum Engine, code comments should contain no history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence specifies that history should not be included in code comments.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not code comments' job.
  - The evidence identifies git and the journal as the responsible parties for history, not the code.
- **PASS** In Continuum Engine, code comments should not contain rationale essays, restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence prohibits rationale essays and other specific types of commentary.
- **PASS** In Continuum Engine, the doc should be linked if the reader needs it, instead of writing a rationale essay in a comment.
  - The evidence instructs to link documents if needed instead of writing essays in comments.
- **PASS** In Continuum Engine, comments should describe the trap, not the code; if the line reads plainly, say nothing.
  - The evidence says to comment the trap rather than the code and to say nothing if the line is plain.
- **PASS** In Continuum Engine, eight lines of doc comment on a const string is always wrong.
  - The evidence uses the specific example that 8 lines of doc comment on a const string is wrong.
- **PASS** In Continuum Engine, if a comment is longer than the thing it describes, the comment should be cut or moved to a doc.
  - The evidence instructs to cut or move comments that are longer than the thing they describe.
- **PASS** In Continuum Engine, braces must always be used and never omitted; single-line uses `if (condition) { statement; }` and multi-line puts braces on separate lines.
  - The evidence mandates the use of braces and specifies their formatting for single and multi-line code.
- **PASS** In Continuum Engine, ILogger<T> is always the first constructor or method parameter.
  - The evidence states ILogger<T> must be the first parameter.
- **PASS** In Continuum Engine, SQL `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence specifies the placement of SQL private static readonly string fields.
- **PASS** In Continuum Engine, SQL INSERT/UPDATE statements should use one column per line for clean diffs.
  - The evidence mandates one column per line in SQL INSERT/UPDATE for clean diffs.
- **PASS** In Continuum Engine, explicit anonymous types should be used for Dapper binding; records/DTOs should never be passed directly.
  - The evidence mandates explicit anonymous types for Dapper binding and forbids passing records/DTOs directly.
- **PASS** In Continuum Engine, JSONB constructor parameters should be named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence provides the specific naming and type convention for JSONB constructor parameters.
- **PASS** In Continuum Engine, computed typed properties deserialize once at construction.
  - The evidence describes how computed typed properties function during construction.
- **PASS** In Continuum Engine, JSONB SQL aliases follow the pattern `metadata AS MetadataJson`.
  - The evidence specifies the SQL alias pattern for JSONB.
- **PASS** In Continuum Engine, JSONB writes bind back to the column name.
  - The evidence states that JSONB writes bind back to the column name.
- **PASS** In Continuum Engine, the repo never touches System.Text.Json.
  - The evidence states that the repository should never use System.Text.Json.
- **PASS** In Continuum Engine, cache logic should be extracted into reusable static helpers with `<T>`.
  - The evidence instructs to extract cache logic into reusable static helpers with <T>.
- **PASS** In Continuum Engine, cache operations are best-effort: return null on read failure, swallow write failure, and log warnings.
  - The evidence defines the best-effort behavior for cache operations.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, exceptions must never be swallowed.
  - The evidence directly commands not to swallow exceptions, which matches the claim.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence specifies that API errors return RFC 9457 Problem Details, which matches the claim.
- **PASS** In Continuum Engine, a worker failure must mark the step FAILED in Postgres and emit an error category, not a stack trace.
  - The evidence provides the two required actions for a worker failure, which the claim combines into one rule.
- **PASS** In Continuum Engine, a worker failure emits an error category, not a stack trace.
  - The evidence confirms that an error category should be emitted instead of a stack trace during a worker failure.
- **PASS** In Continuum Engine, no sensitive data may appear in logs or event payloads.
  - The evidence explicitly forbids sensitive data in logs or event payloads, which the claim asserts.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence prescribes how HttpClient calls must be handled, matching the claim.
- **PASS** In Continuum Engine, silent success on a 500 response inside Temporal activities is a correctness bug.
  - The evidence identifies silent success on 500 in Temporal activities as a bug, which is exactly what the claim states.

