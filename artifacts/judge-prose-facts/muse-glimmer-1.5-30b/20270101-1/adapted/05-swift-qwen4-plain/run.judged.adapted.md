# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence states that Asimov's laws are action-directing and that a robot must act to prevent harm, and the claim repeats that exactly.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it.
  - The evidence says that framing invites a system that decides what is good for you and does it, and the claim repeats that invitation without adding to it.
- **PASS** A memory store must never become a system that decides what is good for you and does it.
  - The evidence calls such a system exactly what a memory store must not become, and the claim restates that prohibition as must never become.
- **PASS** The Hippocratic model fits better than Asimov's laws for the Context Store.
  - The evidence says the Hippocratic model fits better in context contrasting it with Asimov and for the Context Store laws, and the claim states that choice explicitly.
- **PASS** Primum non nocere is a restraint.
  - The evidence says Primum non nocere is a restraint, and the claim repeats that definition.
- **PASS** The four Context Store laws are restraints.
  - The evidence says restraint is what these four are, and the claim identifies them as the four Context Store laws are restraints.
- **FAIL** None of the four Context Store laws tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence says none of them tells the store to pursue truth, promote good claims, or suppress bad ones, and the claim repeats that without adding a prescription.
- **PASS** Every one of the four Context Store laws is a prohibition, stated as: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The evidence presents every law as a prohibition followed by the imperatives lose nothing silently, lose nothing irreversibly, and where you must lose say so, and the claim reproduces that.
- **FAIL** The first Context Store law prohibits destroying information. — unsupported, unfaithful
  - The evidence gives only 'Do not destroy it' without numbering any law, while the claim labels it the first Context Store law, so the ordinal is unsupported and added.
- **FAIL** The second Context Store law prohibits making information unreachable. — unsupported, unfaithful
  - The evidence gives only 'Do not make it unreachable' without numbering any law, while the claim labels it the second Context Store law, so the ordinal is unsupported and added.
- **FAIL** The third Context Store law prohibits letting information go unchallengeable. — unsupported, unfaithful
  - The evidence gives only 'Do not let it go unchallengeable' without numbering any law, while the claim labels it the third Context Store law, so the ordinal is unsupported and added.
- **FAIL** The fourth Context Store law prohibits obscuring where information came from. — unsupported, unfaithful
  - The evidence gives only 'Do not obscure where it came from' without numbering any law, while the claim labels it the fourth Context Store law, so the ordinal is unsupported and added.
- **PASS** The four Context Store laws are a single obligation applied to the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence says the four laws are that single obligation applied to the four ways information gets lost, namely deletion, burial, silencing, and laundering, and the claim repeats that structure.
- **PASS** A store that only ever refrains is one that can be corrected.
  - The evidence states that a store that only ever refrains is one that can be corrected, and the claim repeats that exactly.
- **PASS** A store that acts on its own judgement of what is true is one that has to be right.
  - The evidence states that a store that acts on its own judgement of what is true is one that has to be right, and the claim repeats that exactly.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence says an earlier draft said simply 'first, lose nothing', and the claim identifies that draft in the Context Store laws section context.
- **PASS** The "first, lose nothing" principle was rejected because it is unachievable, and unachievable principles are the ones that get quietly abandoned.
  - The evidence calls 'first, lose nothing' unachievable and says unachievable principles get quietly abandoned, and the section replaces that draft with the four laws, so the claim states that rejection and reason.
- **FAIL** The Context Store loses things constantly and by necessity. — wrong kind (should be Behaviour)
  - The evidence says this system loses things constantly and by necessity, and the claim restates that present behaviour for the Context Store.
- **PASS** The Context Store loses things because a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - The evidence lists a context budget forcing omission, retention windows pruning events, and erasure requests destroying rows as loss causes, and the claim repeats those three mechanisms.
- **PASS** A principle that the Context Store necessarily violates — through context budgets, retention windows, and erasure requests — is a principle nobody can act on.
  - The evidence says a principle those mechanisms all violate is a principle nobody can act on, and the claim expands those to the named mechanisms with necessity from the preceding sentence.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence states that Primum non nocere is not a prohibition on harm, and the claim repeats that exactly.
- **PASS** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm.
  - The evidence gives surgeons cut people open immediately after stating that primum non nocere is not a prohibition on harm, and the claim presents that example as showing the conclusion.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence says it is a priority ordering, a thumb on the scale against intervention and not a ban on it, and the claim repeats that definition.
- **PASS** The four Context Store laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence says the four laws should be read the same way as strong prohibitions with a defined resolution when they collide, and the claim repeats that reading rule.
- **PASS** "Do no harm" gives no guidance when every option harms and there is no null action.
  - The evidence says 'do no harm' gives no guidance when every option harms and there is no null action, and the claim repeats that situation.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The evidence says the system has trolley cases immediately after defining the situation where every option harms and there is no null action, and the claim combines those points.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The honest problem with spirit clauses

- **PASS** The "Don't be evil" motto went from being a motto, to being decorative, to being quietly removed.
  - The evidence gives the motto's progression from motto to decorative to quietly removed and the claim restates that progression without addition.
- **FAIL** A spirit clause with no teeth is worse than none because it provides cover: the existence of the principle gets cited as evidence of compliance with it. — wrong kind (should be Behaviour)
  - The evidence gives an evaluation that a toothless spirit clause is worse because it provides cover, with no choice between alternatives being made, so the claim text is sound but its kind is Behaviour rather than Decision.
- **PASS** Law Zero has two defences, and neither makes Law Zero well-defined.
  - The evidence gives Law Zero having two defences neither of which makes it well-defined and the claim restates that status without addition.
- **PASS** Law Zero's first defence is that the test is concrete and must be answered out loud.
  - The section presents the concrete test answered out loud as the first defence, and the claim restates that defence without addition.
- **PASS** Law Zero's concrete test is not "does this comply" but "does this leave the reader better informed."
  - The evidence gives the test as 'does this leave the reader better informed' rather than 'does this comply', and the claim restates that test without addition.
- **PASS** Law Zero's first defence must be written down in the journal entry or the PR, where it can be disagreed with later.
  - The evidence gives writing down in the journal entry or PR so it can be disagreed with later, and the claim restates that requirement for the first defence without addition.
- **PASS** Law Zero's second defence, the part that does real work, is that the reasoning is itself a claim.
  - The evidence gives the second defence, noted as doing real work, as the reasoning itself being a claim, and the claim restates it without addition.
- **FAIL** Discretionary decisions made under Law Zero are recorded, and those records are subject to the Four Laws like anything else: preserved, reachable, contestable, attributed. — wrong kind (should be Design)
  - The evidence describes decisions being recorded and records depending on the Four Laws rather than stating a must-rule, so the claim text is sound but its kind is Design rather than Rule.
- **PASS** A redefinition of "better informed" cannot happen quietly because discretionary decisions under Law Zero are recorded and those records are subject to the Four Laws.
  - The preceding sentence and 'So' give that recording under the Four Laws makes quiet redefinition impossible, and the claim restates that effect with its reason without addition.
- **FAIL** Under Law Zero, a redefinition of "better informed" has to be written, cannot be deleted, the old definition stays queryable beside the new one, and both carry the name of whoever wrote them. — wrong kind (should be Rule)
  - The evidence gives a redefinition as having to be written, undeletable, with the old definition queryable beside the new and both attributed, so the claim text is sound but its must/cannot wording makes it a Rule rather than Behaviour.
- **PASS** Law Zero's second defence does not prevent redefinition.
  - The context makes 'That' the second defence and the evidence gives that it does not prevent redefinition, and the claim restates that status without addition.
- **PASS** Law Zero's second defence makes redefinition an event.
  - The context makes 'It' the second defence and the evidence gives that it makes redefinition an event, and the claim restates that behaviour without addition.
- **PASS** Making redefinition an event is the same move as decay-as-a-view and supersede-not-delete: the system does not try to be incorruptible, it tries to make corruption leave a mark.
  - The evidence gives the same-move comparison to decay-as-a-view and supersede-not-delete with the system's mark-leaving approach, and the claim restates it without addition.
- **PASS** The system does not try to be incorruptible; it tries to make corruption leave a mark.
  - The evidence gives the system as not trying to be incorruptible but trying to make corruption leave a mark, and the claim restates that design principle without addition.
- **PASS** The residual weakness in Law Zero's approach is real and should not be dressed up.
  - The evidence gives the residual as real and not to be dressed up in the context of Law Zero's approach, and the claim restates that status without addition.
- **PASS** Converting "define good" into "make definitional drift visible and contestable" is a genuine reduction of an unsolvable problem to a tractable one.
  - The evidence gives the conversion from 'define good' to making drift visible and contestable as a genuine reduction of an unsolvable problem to a tractable one, and the claim restates that choice without addition.
- **PASS** Law Zero's conversion of "define good" into making definitional drift visible and contestable is not a solution.
  - The context makes 'It' the conversion and the evidence gives that it is not a solution, and the claim restates that status without addition.
- **PASS** Someone who controls the code can stop recording, and at that point no internal mechanism helps at all.
  - The evidence gives that someone controlling the code can stop recording and then no internal mechanism helps, and the claim restates that status without addition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the First Law of the Context Store, no claim may be destroyed or altered.
  - The evidence states no claim may be destroyed or altered, and the claim asserts exactly that prohibition under the First Law.
- **PASS** Under the First Law of the Context Store, a claim may only be superseded by another claim.
  - The evidence states a claim may only be superseded by another claim, and the claim asserts exactly that may-only restriction.
- **PASS** Under the First Law of the Context Store, a superseded claim remains queryable forever.
  - The evidence states the superseded claim remains queryable forever, and the claim asserts exactly that preservation requirement.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The evidence states everything else depends on the record existing, and the claim restates that dependency for the Context Store.
- **PASS** The First Law of the Context Store is enforced by an append-only context_lineage, defined in 012_create-context-lineage.sql.
  - The evidence lists an append-only context_lineage in 012_create-context-lineage.sql under enforcement, and the claim asserts that same enforcement mechanism and location.
- **FAIL** Under the First Law of the Context Store, re-ingest uses supersede-and-insert and never updates in place, implemented in ContextRepo.ReplaceSourceAsync. — wrong kind (should be Design)
  - The evidence lists supersede-and-insert on re-ingest, never update-in-place, in ContextRepo.ReplaceSourceAsync as enforcement, and the claim reports that implementation mechanism rather than an abstract rule, so its expected kind is Design.
- **FAIL** Under the First Law of the Context Store, decay is computed at query time and never written back, as described in 04_ACTIVATION B_i. — wrong kind (should be Design)
  - The evidence lists decay computed at query time and never written back with a reference to 04_ACTIVATION B_i as enforcement, and the claim reports that implementation mechanism rather than an abstract rule, so its expected kind is Design.
- **FAIL** Under the First Law of the Context Store, there is no DELETE path outside the GDPR user cascade, enforced in IContextRepo. — wrong kind (should be Design)
  - The evidence lists no DELETE path outside the GDPR user cascade in IContextRepo as enforcement, and the claim reports that interface-level restriction mechanism rather than an abstract rule, so its expected kind is Design.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** Under the Fourth Law of the Context Store, every claim carries immutable provenance.
  - The bold law statement directly says every claim carries immutable provenance, and the claim adds only the Fourth Law context from the heading.
- **PASS** Under the Fourth Law of the Context Store, every retrieval decision is explainable.
  - The bold law statement directly says every retrieval decision is explainable, and the claim adds only the Fourth Law context from the heading.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The sentence after the bold law says without 'this' audit of the first three is impossible, and 'this' refers to the immutable-provenance and explainable-decision requirement stated in that bold law.
- **PASS** In the Context Store, context_lineage records who, where, how and when, in append-only fashion.
  - The table row directly states context_lineage records who, where, how and when and is append-only, which the claim paraphrases without addition.
- **PASS** The context_lineage table is created by 012_create-context-lineage.sql.
  - The row locates the context_lineage enforcement in the 012_create-context-lineage.sql file, whose create-named migration supports that it creates the lineage object.
- **PASS** In the Context Store, there is no anonymous path; every write produces a lineage row.
  - The table row directly states there is no anonymous path and every write produces a lineage row, matching the claim.
- **PASS** In the Context Store, ReplaceSourceAsync and CreateLineageAsync ensure that every write produces a lineage row.
  - The Enforced-by/Where row pairs ReplaceSourceAsync and CreateLineageAsync with the every-write lineage-row requirement, supporting them jointly as the enforcement mechanism.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The table row directly states ActivationTrace returns the full decomposition for every candidate scored, matching the claim.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The table row directly states why something was not retrieved is answerable, not just why it was, matching the claim.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded answer why something was not retrieved.
  - The row pairs ActivationTrace.Retrieved and ValidityExcluded as the where for answerability about non-retrieval, supporting the claim that they provide that answer.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states Asimov's laws are chiefly remembered through failure stories, so the claim is verbatim but describes present remembrance rather than defining a term.
- **FAIL** The failure modes of the Context Store's laws should be written down rather than discovered, because the laws will fail. — wrong kind (should be Rule)
  - The evidence states the laws will fail too and their failure modes should be written down rather than discovered, so the claim preserves the prescription and its reason.
- **FAIL** The Context Store's laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The evidence states the laws cannot make the store correct, so the claim repeats a behavioural limitation rather than a must or must-never rule.
- **PASS** If every claim in the Context Store is wrong, the laws preserve that wrongness faithfully and explain it beautifully.
  - The evidence states that if every claim is wrong the laws preserve that wrongness faithfully and explain it beautifully, so the claim repeats it without strengthening it.
- **FAIL** The Context Store's laws do not prevent burial of true claims. — wrong kind (should be Behaviour)
  - The evidence states the laws do not prevent burial and reachability only guarantees findability, so the claim restates a behavioural limitation for true claims rather than a prescription.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence states reachability guarantees a true claim remains findable not found, so the claim repeats that distinction exactly.
- **PASS** Ten thousand false claims can bury one true claim without breaking a single one of the Context Store's laws.
  - The evidence states ten thousand false claims can bury one true claim without breaking a single law, so the claim supplies the Context Store context without adding facts.
- **FAIL** Independence-weighted corroboration (R3) blunts the burial problem but does not solve it. — wrong kind (should be Behaviour)
  - The evidence states independence-weighted corroboration (R3) blunts this burial problem but does not solve it, so the claim preserves the partial effect as behaviour.
- **PASS** The Context Store's laws are enforced by code the operator controls.
  - The evidence states the laws are enforced by code the operator controls, so the claim repeats that enforcement structure and dependency.
- **FAIL** A sufficiently determined operator can edit the enforcement of the Context Store's laws. — wrong kind (should be Behaviour)
  - The evidence states a sufficiently determined operator edits the enforcement, so the claim restates that operator capability as behaviour rather than as a rule.
- **FAIL** The Context Store's laws are only as strong as the audit trail the Fourth Law produces. — wrong kind (should be Design)
  - The evidence states the laws are only as strong as the audit trail the Fourth Law produces, so the claim repeats a dependency rather than a prescription.
- **PASS** An operator who can change the code can change the audit.
  - The evidence states an operator who can change the code can change the audit, so the claim repeats that capability exactly.
- **FAIL** The Context Store's laws are deliberately silent on truth. — wrong kind (should be Behaviour)
  - The evidence states the laws are deliberately silent on truth, so the claim repeats that non-adjudication as behaviour rather than as a must or must-never rule.
- **PASS** The Context Store will keep, surface, and let a false claim like 'the Earth is flat' be contested, exactly as it would for any other claim.
  - The evidence states the store will keep, surface and let an Earth-is-flat assertion be contested exactly as any other claim, so the claim repeats those actions without adding a different treatment.
- **PASS** The Context Store's laws will not let a false claim become the only retrievable claim, or let contrary evidence be deleted, hidden, or stripped of attribution.
  - The evidence states the store will not let that claim become the only retrievable one or let contrary evidence be deleted, hidden or stripped of attribution, so the claim repeats those prohibitions.
- **FAIL** The protection the Context Store's laws provide is weaker than one would like, and it is the whole of the protection. — not atomic
  - The evidence gives both that this is the whole of the protection and that it is weaker than one would like, but the claim joins scope and strength judgments that answer different questions.
- **PASS** The Context Store's current protection is achievable, unlike the stronger version which is not.
  - The evidence states it is also achievable, which the stronger version is not, so the claim restates that comparative achievability as a present-state fact.
- **PASS** The real risk lives in the gap between the four laws of the Context Store, because every failure is a case the rules do not reach.
  - The evidence states the real risk lives in the gap between the four laws because failures above are cases the rules do not reach, so the claim repeats the gap and its reason.
- **FAIL** Under the Context Store's laws, burial, misleading order, and unreadable provenance are all legal. — wrong kind (should be Rule)
  - The evidence lists burial, misleading order and unreadable provenance as legal cases the rules do not reach, so the claim restates their permissibility as a rule.
- **FAIL** Law Zero governs the gap between the four laws of the Context Store. — wrong kind (should be Purpose)
  - The evidence states the gap is exactly the territory Law Zero governs, so the claim states Law Zero's governing role as what it is for rather than its parts or dependencies.
- **FAIL** Law Zero is stated first and cannot be delegated to the code because it governs the gap between the four laws, which is the territory the other laws do not reach. — not atomic
  - The evidence links Law Zero governing the gap to its being stated first and not delegable to code, but the claim joins two distinct ordering and delegation decisions into one claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **FAIL** The Four Laws treat all content in the Context Store as if it were equally replaceable, even though not everything in the store is equally replaceable. — not atomic, wrong kind (should be Behaviour)
  - The evidence gives both the unequal replaceability of store content and the Four Laws treating it as if equally replaceable, but the claim bundles those two separate assertions into one statement.
- **PASS** In the Context Store, entries and corpus chunked from an ingested document are an example of Derived content.
  - The evidence lists entries and corpus chunked from an ingested document as the Derived example, and the claim restates only that example.
- **PASS** In the Context Store, Derived content is reproducible by re-ingesting the document.
  - The evidence marks Derived as reproducible by re-ingesting the document, and the claim states exactly that behaviour.
- **PASS** In the Context Store, a claim extracted from a conversation or a directly typed assertion are examples of Witnessed content.
  - The evidence lists a claim extracted from a conversation and a directly typed assertion as Witnessed examples, and the claim restates only those examples.
- **PASS** In the Context Store, Witnessed content is not reproducible because the moment happened once.
  - The evidence marks Witnessed as not reproducible because the moment happened once, and the claim states that property with its reason.
- **PASS** In the Context Store, adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong" are examples of Adjudicated content.
  - The evidence lists the four adjudication phrases as Adjudicated examples, and the claim restates only those examples.
- **PASS** In the Context Store, Adjudicated content is never reproducible because it is human judgement.
  - The evidence marks Adjudicated as never reproducible because it is human judgement, and the claim states that property with its reason.
- **FAIL** In the Context Store, Derived content is cheap. — wrong kind (should be Definition)
  - The evidence states Derived content is cheap, and the claim restates only that defining characterization, not a temporal status claim.
- **PASS** In the Context Store, Derived content should be purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence gives purge and rebuild whenever those three conditions occur and a should-be-able-to-freely qualifier, and the claim restates the purge rule without adding conditions.
- **FAIL** In the Context Store, Adjudications are the opposite of Derived content: they are not cheap and not freely purged. — unsupported, unfaithful, not atomic, not standalone
  - The evidence only says Adjudications are the opposite, while the claim adds the unsupported specifics that they are not cheap and not freely purged and uses the pronoun they.
- **PASS** In the Context Store, Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence states Adjudications are the neuromancer's accumulated output for a job nothing else can do, and the claim restates only that part.
- **PASS** In the Context Store, nothing regenerates Adjudications.
  - The evidence states nothing regenerates the adjudications, and the claim states only that behaviour.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence states storing adjudications with regenerable content risks destroying the only irreplaceable thing on purge, and the claim restates that consequence rather than a must or must-not rule.
- **PASS** In the Context Store, Adjudications live in a separate table called `context_adjudications`.
  - The evidence says adjudications live apart in context_adjudications, and the claim states only that separate-table design.
- **PASS** In the Context Store, the `context_adjudications` table is append-only.
  - The evidence lists context_adjudications as append-only, and the claim states only that design property.
- **PASS** In the Context Store, the `context_adjudications` table is outside the purge path.
  - The evidence lists context_adjudications as outside the purge path, and the claim states only that design property.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **PASS** In the Context Store's Tier 1 enforcement, making violations structurally impossible is cheaper and stronger than any check.
  - The evidence states structural enforcement is cheaper and stronger than any check and the heading identifies this as Tier 1, so the claim faithfully restates that comparison as a choice for Tier 1 enforcement.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The evidence directly states IContextRepo exposes no delete outside the GDPR cascade, matching the claim's interface assertion without adding conditions.
- **PASS** The First Law cannot be violated through IContextRepo because IContextRepo has no method that deletes outside the GDPR cascade.
  - The evidence states the First Law cannot be violated through the repository because no method does it, and the preceding sentence identifies the missing method as a delete outside the GDPR cascade, so the claim faithfully combines that consequence and reason.
- **PASS** Recall returns RecallResult, never a bare IReadOnlyList<ContextEntry>.
  - The evidence directly states Recall returns RecallResult and never a bare IReadOnlyList<ContextEntry>, exactly as the claim asserts.
- **PASS** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about.
  - The evidence states entries cannot be obtained without holding OmittedForBudget and the deficit flags because the disclosure is attached, matching the claim's assertion and reason.
- **PASS** Scoring returns ActivationTrace, never a bare double.
  - The evidence directly states Scoring returns ActivationTrace and never a bare double, exactly as the claim asserts.
- **PASS** In the Context Store, an unexplainable ranking is not representable.
  - The evidence directly states an unexplainable ranking is not representable, and the section context scopes that property to the Context Store as the claim does.
- **PASS** ContextLineage is init-only.
  - The evidence directly states ContextLineage is init-only, exactly as the claim asserts.
- **PASS** For ContextLineage, append-only is a property of the type, not a convention.
  - The evidence directly states append-only is a property of the type not a convention, and the preceding sentence identifies ContextLineage as the claim does.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **PASS** "Ethics linter" is the wrong name for the Tier 2 enforcement tool because the name matters, implying the tool should be framed as a laws analyzer, not a morality linter.
  - The evidence says the name matters and 'ethics linter' is wrong, while the section frames Tier 2 as a laws analyzer rather than a morality linter, so the decision claim is sound.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The evidence states verbatim that a linter does not determine correctness but detects patterns known to precede defects, so the definition claim is sound.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - The evidence lists heuristic, false-positive-prone, and suppressible detection exactly, so the claim faithfully describes how linter detection works.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The evidence describes what a linter does and does not say rather than imposing a must or must-never obligation on a reader, so the expected kind is Behaviour although the wording itself is faithful.
- **PASS** The linter's epistemic posture is considered exactly the right one for the Context Store's enforcement.
  - The evidence calls the posture exactly the right one here, and the Tier 2 context supports reading 'here' as the Context Store enforcement choice without adding stronger content.
- **PASS** Continuum.Analyzers checks for Law violations rather than virtue.
  - The evidence names Continuum.Analyzers as checking Law violations rather than virtue, matching the purpose claim.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, which violates the First Law.
  - The table row associates CTX0001 with a DELETE against continuum.context_* tables outside the cascade and the First Law, matching the claim.
- **PASS** Diagnostic CTX0002 detects an UPDATE against context_lineage, which is append-only, violating the First Law.
  - The table row associates CTX0002 with an UPDATE against the append-only context_lineage table and the First Law, matching the claim.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, which violates the First Law.
  - The table row associates CTX0003 with a decayed or computed activation value written to a column and the First Law, matching the claim.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, which violates the Second Law.
  - The table row associates CTX0004 with activation computed without a floor term and the Second Law, matching the claim.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern violating the Second Law.
  - The table row associates CTX0005 with candidate filtering before scoring as the cascade anti-pattern and the Second Law, matching the claim.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, which violates the Third and Zero Laws.
  - The table row associates CTX0006 with a RecallResult consumed for .Included alone with disclosure fields discarded and the Third and Zero Laws, matching the claim.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, which violates the Third Law.
  - The table row associates CTX0007 with rendering an entry without its ConcretenessDeficit flags and the Third Law, matching the claim.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, which violates the Fourth Law.
  - The table row associates CTX0008 with a write path producing no lineage row and the Fourth Law, matching the claim.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically in the Context Store.
  - The evidence identifies CTX0006 as the one closest to catching a Law Zero violation mechanically, so the claim is sound in its Context Store context.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making mechanical detection important. — unsupported, unfaithful, not atomic, not standalone
  - The evidence supports that disclosure does nothing if callers drop it, but the claim combines that observation with a separate unstated importance inference for mechanical detection generally and leaves 'the disclosure' unspecified as RecallResult disclosure.

**Missed**
- A morality-encoding tool would let whoever controls the encoding control what counts as moral, presenting the redefinition attack as a NuGet package with build-error authority.
- The eight CTX diagnostics are candidates rather than established diagnostics.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In the Context Store threat model, it is worth being explicit about which parties are currently hard to tamper with because the answer is changing.
  - The evidence states it is worth being explicit about hard-to-tamper parties because the answer is changing, and the claim restates that purpose with the Context Store context.
- **PASS** Today, the reasoner is a partial check in the Context Store threat model.
  - The evidence headed “Today, the reasoner is a partial check” directly supports the claim, which preserves the today qualifier.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly states that a hosted frontier model is a party the operator cannot silently modify, and the claim restates that property.
- **PASS** If the store is captured but the model is not, the model can notice by declining to assert what the retrieval does not support, or by flagging that a context looks one-sided.
  - The evidence gives the conditional that the model can notice by declining unsupported assertions or flagging one-sided context, and the claim restates both examples.
- **PASS** The separation of powers when the store is captured but the model is not is genuine, if accidental.
  - The evidence calls the antecedent arrangement a genuine, if accidental, separation of powers, and the claim attaches the preceding store-captured but model-not condition.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence says “It is temporary” referring to the reasoner being a partial check, and the claim resolves that pronoun while preserving the temporariness.
- **FAIL** Local models are already viable for the reasoner role, with LM Studio as the default provider, and will only get easier to run well. — not atomic
  - The evidence bundles local viability, LM Studio as default provider, and easier future operation, while the claim packs those distinct facts into one assertion.
- **FAIL** LM Studio is the default provider for local models in the Context Store. — wrong kind (should be Design)
  - The evidence parenthetically identifies LM Studio as the default provider in the local-model context, so the claim states a runtime configuration fact rather than a definition.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence states a locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command, and the claim states only that capability.
- **PASS** When a locally-run model is manipulated, the operator controls both the record and the reasoner, and the separation of powers is gone.
  - The evidence states that at the manipulation point the operator controls both the record and the reasoner and the separation is gone, and the claim restates that consequence.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The evidence states that no safeguard may depend on model behaviour, and the claim copies that prohibition.
- **FAIL** If enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states that enforcement leaning on the LLM noticing evaporates exactly when needed, but the claim states that descriptive consequence rather than a must or may rule.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence calls evaporation the strongest argument for keeping the Four Laws mechanical and in the data layer, and the claim isolates that Four Laws half.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make.
  - The evidence also calls evaporation the strongest argument for Law Zero being a correspondence property rather than a model judgement, and the claim isolates that Law Zero half.
- **PASS** In the Context Store threat model, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence states the durable defence is tamper-evidence, not incorruptibility, and the claim restates that choice between alternatives.
- **PASS** Two mechanisms are proposed for tamper-evidence, and neither is built.
  - The evidence introduces two mechanisms, neither built, under the tamper-evidence consequence, and the claim states their count and unbuilt status.
- **PASS** The first proposed tamper-evidence mechanism is hash-chained lineage.
  - The first bullet under the neither-built mechanisms is hash-chained lineage, so the claim correctly identifies it as the first proposed mechanism.
- **PASS** Each context_lineage row carries a hash of its predecessor.
  - The evidence states each context_lineage row carries a hash of its predecessor, and the claim copies that design detail.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence states retroactive edits stop being silent because the chain breaks, and the claim states both the effect and its reason.
- **PASS** Under hash-chained lineage, an operator can still change the audit, but not invisibly.
  - The evidence under hash-chained lineage says an operator can still change the audit but not invisibly, and the claim restates that residual effect.
- **PASS** The second proposed tamper-evidence mechanism is model identity as provenance.
  - The second bullet under the neither-built mechanisms is model identity as provenance, so the claim correctly identifies it as the second proposed mechanism.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence says AuthorKind.Agent should record which model and version asserted a claim rather than merely “an agent”, and the claim copies that intended recording behaviour.
- **PASS** Under model identity as provenance, a model swap or fine-tune becomes a visible discontinuity, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states a model swap or fine-tune then becomes a visible discontinuity and before-and-after assertions stay distinguishable, and the claim restates that under the proposed mechanism.
- **FAIL** Both tamper-evidence mechanisms are cheap additions to context_lineage, which is already append-only. — not atomic
  - The evidence combines the cheap-additions fact with the separate fact that context_lineage is already append-only, while the claim packs both assertions into one claim.
- **PASS** context_lineage is already append-only.
  - The evidence states context_lineage is already append-only, and the claim isolates that current property.
- **PASS** Neither tamper-evidence mechanism prevents capture; both make capture legible afterwards.
  - The evidence states neither mechanism prevents capture and both make it legible afterwards, and the claim restates that paired effect.
- **PASS** Tamper-evidence mechanisms are the only category of defence that survives the operator being the adversary because they make capture legible afterwards rather than preventing it.
  - The evidence states making capture legible rather than preventing it is the only defence category that survives the operator being the adversary, and the claim restates that choice and contrast.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the item 'If it does not work end to end, it is not finished', and no other item substitutes for it.
  - The evidence states that every Definition of Done ends with the end-to-end item and that no other item substitutes for it, exactly as the claim asserts.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done as exercising the change through the real user path against real services, stores and models with the inspected result correct, matching the claim.
- **FAIL** In Continuum Engine, 'built', 'compiles', and 'tests pass' are not considered done because done requires the change to be exercised end to end through the real path and the result inspected and confirmed correct. — unsupported, unfaithful
  - The quoted evidence states only the real-path definition of done, but the claim adds that 'built', 'compiles' and 'tests pass' are not done, so those additions are unsupported by the quote.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence states directly that every plan's last step is the proof, which is the claim's assertion.
- **PASS** In Continuum Engine, the proof step is carried out by launching the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The evidence says to launch the AppHost or the user-run Console command or run integration tests driving the real path, matching the claim's description of the proof step.
- **PASS** In Continuum Engine, the result of the proof step must be shown.
  - The evidence imperatively says 'Then show the result' after the proof step, supporting the claim that the result must be shown.
- **PASS** In Continuum Engine, closing out a task requires updating the documentation it affects, including each touched project's README.md.
  - The evidence requires updating affected documentation including each touched project's README.md at close-out, matching the claim.
- **PASS** In Continuum Engine, closing out a task requires updating docs/arch/FINDINGS.md with what is complete.
  - The evidence requires updating docs/arch/FINDINGS.md with what is complete, matching the claim.
- **PASS** In Continuum Engine, closing out a task requires updating the feature's journal entry.
  - The evidence requires updating the feature's journal entry at close-out, matching the claim.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The evidence states there is one entry per feature per day, matching the claim's limiting rule.
- **PASS** In Continuum Engine, the journal is at docs/journal/JOURNAL.md.
  - The evidence points to docs/journal/JOURNAL.md for the journal, supporting the claim's statement of the journal's location.
- **FAIL** The 'Measured, not assumed' rule was added to Continuum Engine's Definition of Done on 2026-09-25. — wrong kind (should be Status)
  - The evidence gives the addition date 2026-09-25 for 'Measured, not assumed', and the claim reports that temporal fact rather than prescribing behaviour.
- **PASS** In Continuum Engine, a core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions under the Measured rule, matching the claim's requirement.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark run from the Console.
  - The evidence states a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, matching the claim.
- **PASS** In Continuum Engine, all benchmark code lives in one project: src/Core/Utilities/Continuum.Benchmarks.
  - The evidence states all benchmark code lives in the single project src/Core/Utilities/Continuum.Benchmarks, matching the claim.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The evidence states the Console only parses, composes and prints, matching the claim's description of what the Console does.
- **PASS** In Continuum Engine, benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark, so they can't be lost again.
  - The evidence states results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark so they cannot be lost, matching the claim including its reason.
- **PASS** In Continuum Engine, a benchmark run's files go to docs/benchmarks/<benchmark>/<runtime>/, for example durable-inference/vllm/.
  - The evidence states a run's files go to docs/benchmarks/<benchmark>/<runtime>/ with durable-inference/vllm/ as example, matching the claim.
- **PASS** In Continuum Engine, raw benchmark data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the benchmark's directory.
  - The evidence states raw data is moved to ../thread-unsafe for analysis while each RESULTS.md, summary and note stays in place, matching the claim's file disposition.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence states a benchmark may be deferred when the user asks, matching the claim.
- **PASS** In Continuum Engine, a missing benchmark goes into docs/arch/FINDINGS.md, so it is never silently skipped.
  - The evidence states a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped, matching the claim including its reason.
- **PASS** In Continuum Engine, a benchmark study must follow docs/benchmarks/BRIEF.md.
  - The evidence states a benchmark study follows docs/benchmarks/BRIEF.md, matching the claim's requirement to follow it.
- **FAIL** In Continuum Engine, a benchmark study requires settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept. — not atomic
  - The evidence lists five distinct study requirements and the claim bundles matched settings, pinned addresses, sole card use, loggers and keeping every run into one assertion, so it is not atomic.
- **PASS** In Continuum Engine, anything that touches a model must pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence states anything touching a model must pass the four LOCAL_LLM.md conditions, and the claim lists that single named set of four conditions.
- **PASS** In Continuum Engine, if a change could not be run end to end, that must be stated.
  - The evidence says to say so if it could not be run end to end, matching the claim that this must be stated.
- **PASS** In Continuum Engine, a change that could not be run end to end must be reported as unfinished, stating what was not run, why, and what it would take.
  - The evidence requires reporting it as unfinished with what was not run, why, and what it would take, matching the claim.
- **PASS** In Continuum Engine, 'most of it' must never be rounded up to 'done'.
  - The evidence says never round 'most of it' up to 'done', matching the claim.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The evidence states a component with no callers is not a working system under the Definition of Done, matching the claim as a criterion.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Rejected Patterns

- **PASS** In Continuum Engine, CQRS / IUnitOfWork is rejected because the service creates the connection and transaction and passes them to repositories explicitly.
  - The evidence states the service creates connection and transaction and passes them to repos explicitly, which matches the claim's rejection reason for CQRS / IUnitOfWork.
- **PASS** In Continuum Engine, Entity Framework is rejected in favour of Dapper + Npgsql for full SQL control and no ORM magic.
  - The evidence gives Dapper + Npgsql with full SQL control and no ORM magic, matching the claim's stated alternative and reasons for rejecting Entity Framework.
- **PASS** In Continuum Engine, DDD ceremony is rejected because there is one developer, and the project favours minimal abstraction and explicit code over clever code.
  - The evidence lists one developer, minimal abstraction, and explicit over clever, matching the claim's reasons for rejecting DDD ceremony.
- **PASS** In Continuum Engine, Postgres-first output reads is rejected because Redis is the fast path and Postgres is used as fallback only.
  - The evidence states Redis is the fast path and Postgres is fallback only, matching the claim's reason for rejecting Postgres-first output reads.
- **PASS** In Continuum Engine, separate CancellationTokens are rejected in favour of one token per operation, avoiding WithCancellation gymnastics.
  - The evidence prescribes one token per operation with no WithCancellation gymnastics, matching the claim's stated alternative for rejecting separate CancellationTokens.
- **PASS** In Continuum Engine, `DateTimeOffset` for `TIMESTAMPTZ` is rejected because `DateTime` aligns with Npgsql 6+ defaults.
  - The evidence states DateTime aligns with Npgsql 6+ defaults, matching the claim's reason for rejecting DateTimeOffset for TIMESTAMPTZ.
- **PASS** In Continuum Engine, multiple types per file is rejected because each type, including records and DTOs, gets its own file.
  - The evidence prescribes one type per file with records and DTOs in their own files, matching the claim's stated alternative for rejecting multiple types per file.
- **PASS** In Continuum Engine, raw `AddStackExchangeRedis` for SignalR is rejected because it creates a duplicate `ConnectionMultiplexer`; the correct approach is `IConfigureOptions<RedisOptions>` with keyed DI resolution.
  - The evidence states raw AddStackExchangeRedis creates a duplicate ConnectionMultiplexer and to use IConfigureOptions<RedisOptions> with keyed DI resolution, matching the claim's rejection reason and alternative.
- **PASS** In Continuum Engine, `AddRedisClient` for non-Redis servers is rejected because it registers a non-keyed singleton `IConnectionMultiplexer`, so the last call wins and silently overwrites the default Redis connection.
  - The evidence states AddRedisClient registers a non-keyed singleton IConnectionMultiplexer, last call wins, and silently overwrites the default Redis connection, matching the claim's rejection reason.
- **PASS** In Continuum Engine, non-Redis servers that speak the Redis protocol should use `AddKeyedRedisClient(name)` and be resolved via factory or `[FromKeyedServices]`.
  - The evidence instructs using AddKeyedRedisClient(name) and resolving via factory or [FromKeyedServices] for Redis-protocol non-Redis servers, matching the claim's prescription.
- **PASS** In Continuum Engine, the failure mode of using `AddRedisClient` for non-Redis servers is that PubSub publishes to the wrong server with zero subscribers.
  - The evidence gives the failure mode as PubSub publishing to the wrong server with zero subscribers, matching the claim's stated failure mode for AddRedisClient.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 / C# 14.0, and older frameworks must not be targeted.
  - The evidence states the .NET 10 / C# 14.0 target and prohibits older frameworks, and the claim repeats both without addition.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used for data access.
  - The evidence states Dapper plus Npgsql only, and the claim restates that exclusivity for data access without adding a condition.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - The evidence requires SQL to be parameterized, co-located and never concatenated, and the claim repeats all three requirements.
- **PASS** In Continuum Engine, schema and seed changes are applied by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - The evidence directs schema and seed changes to edit the CREATE in 00_init or the row in 01_seed, and the claim repeats that direction.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The evidence says never to add an update script in the schema and seed context, and the claim repeats that prohibition with that context.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script; the dev database must be rebuilt to apply it.
  - The evidence explains DbUp journals by name so edited scripts are not re-run and the dev database must be rebuilt, and the claim repeats both parts.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - The evidence says the dev database data is disposable and dropped after extraction tests, and the claim repeats both facts.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence requires the init scripts alone to build the current database, and the claim repeats that requirement.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and then deleted.
  - The evidence says existing update scripts get folded in and deleted so init scripts alone suffice, and the claim repeats that disposition.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states Temporal workflows are deterministic, and the claim repeats that requirement.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The evidence restricts non-determinism to Activities only, and the claim repeats that restriction.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - The evidence says clients never see Redis keys and see only Gateway URLs and attach tokens, and the claim repeats both sides.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence states Gateways never call inference providers, and the claim repeats that prohibition.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence states only Workers execute inference, and the claim repeats that exclusivity.
- **PASS** In Continuum Engine, Span-based overloads are preferred for CommunityToolkit.
  - The evidence says to prefer Span-based overloads for CommunityToolkit, and the claim repeats that preference.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - The evidence in the CommunityToolkit bullet states zero-copy with no intermediate byte arrays, and the claim restates that requirement in that context.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written in `src/Core/Utilities/Continuum.Benchmarks` when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - The evidence requires a BenchmarkDotNet benchmark in the stated location for hot or allocation-sensitive code, and the claim repeats that trigger and location while omitting only the comparison detail.
- **FAIL** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` are being moved to `src/Core/Utilities/Continuum.Benchmarks` as they are touched. — wrong kind (should be Intent)
  - The evidence says the older suites in src/Benchmarks move to the new location as they are touched, and the claim repeats that conditional migration.
- **PASS** In Continuum Engine benchmarks, `[MemoryDiagnoser]` and `[ShortRunJob]` are used to measure allocations empirically.
  - The evidence directs use of MemoryDiagnoser and ShortRunJob to measure allocations empirically, and the claim repeats that direction.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - The evidence requires committing the benchmark alongside the code so the decision is reproducible, and the claim repeats the action and its reason.
- **PASS** In Continuum Engine, gut feel is not accepted as evidence; only numbers are.
  - The evidence says gut feel is not evidence and numbers are, and the claim repeats that evidence standard.
- **PASS** In Continuum Engine, a parameter must never be fit on a metric that a weaker setting improves for free.
  - The evidence prohibits fitting a parameter on a metric a weaker setting improves for free, and the claim repeats that prohibition.
- **FAIL** In Continuum Engine, fitting on recall alone drives the threshold until the gate stops firing, because recall rises monotonically as a retrieval threshold falls, and the headline number improves while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence describes recall rising as thresholds fall and recall-only fitting driving the gate off while the headline improves, and the claim repeats that mechanism.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - The evidence directs fitting on a balanced objective of recall and correct abstention, and the claim repeats that objective.
- **PASS** In Continuum Engine, where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence directs applying an invariant as an admissibility filter over the grid rather than judging cells by eye, and the claim repeats that direction.
- **PASS** On 2026-09-21 the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records rejection of the top-scoring configuration on 2026-09-21 for failing cold-start reachability by 0.08 units, and the claim repeats that decision.
- **PASS** In Continuum Engine, the primary source must be read, not summarised.
  - The evidence directs reading the primary source and not summarising it, and the claim repeats that direction.
- **FAIL** In Continuum Engine, a search summary is not a citation. — wrong kind (should be Definition)
  - The evidence states a search summary is not a citation, and the claim repeats that classification.
- **FAIL** On 2026-09-21 four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after `pdftotext -layout` was installed, the re-read overturned five claims, three about the codebase's own activation spec. — not atomic, wrong kind (should be Status)
  - The evidence records four sources worked from summaries, installation of pdftotext -layout and a re-read overturning five claims including three on the activation spec, but the claim bundles those distinct facts into one assertion.
- **PASS** In Continuum Engine, `pdftotext` is available and must be used; `curl -sk` should fetch the paper if it is not already in `docs/research/`.
  - The evidence states pdftotext is available to use and directs curl -sk when the paper is not in docs/research, and the claim repeats both instructions.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary and the reason is stated, so the recheck list already exists when access arrives.
  - The evidence directs marking unreadable-source claims as secondary with the reason so a recheck list exists, and the claim repeats the rule and its reason.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - The evidence prohibits quoting an example model's settings as an architecture default, and the claim repeats that prohibition.
- **PASS** The ACT-R architecture defaults are `0.0` for `:rt`, `nil` for `:ans`, and `1.0` for `:lf`.
  - The evidence lists architecture defaults as 0.0, nil and 1.0 in the order of :rt, :ans and :lf, and the claim repeats that mapping.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`, which differ from the architecture defaults.
  - The evidence lists tutorial values for :rt, :ans and :lf alongside different architecture defaults, and the claim repeats the tutorial values and the difference.
- **FAIL** Multiple secondary sources repeat ACT-R tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - The evidence states secondary sources repeat tutorial numbers as canonical and the error propagates silently into fitted constants, and the claim repeats that chain.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - The evidence states defaults come from the reference manual or source and never from a worked example, and the claim repeats that source rule.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence prohibits an evaluation corpus containing documents describing the evaluation, and the claim repeats that prohibition.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in `docs/research/memory/` overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - The evidence describes harness-related documents scoring as gold with invisible inflation and a specific results table overstating recall by 8 points, but the claim bundles the general mechanism with that distinct historical example.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - The evidence states hand-maintained exclusion lists do not work because contaminating documents are written after the list, and the claim repeats the assessment and its reason.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence directs enforcing contamination in code by failing a run when a corpus section mentions an arm or probe identifier, and the claim repeats that enforcement.

**Missed**
- Benchmarks for hot paths or allocation-sensitive code must compare candidate approaches.
- Rejecting the top-scoring configuration would have been judged wrong as a judgement call without the admissibility filter.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > DI Extension Design

- **PASS** The Utility-layer in Continuum Engine (Core/Utilities/) is low-level, single-purpose, and uses explicit infrastructure params.
  - The evidence defines the Utility-layer with those exact attributes and the claim repeats them without addition.
- **PASS** The Service-layer in Continuum Engine (Core/Services/) is opinionated, self-contained, and owns its full dependency chain.
  - The evidence defines the Service-layer as opinionated and self-contained and owning its full dependency chain and the claim repeats that definition.
- **PASS** In Continuum Engine, Add* extensions guarantee their own dependencies.
  - The evidence states that Add* extensions guarantee their own dependencies and the claim asserts exactly that as a rule.
- **PASS** In Continuum Engine, underlying extensions use TryAdd for registration.
  - The evidence states that underlying extensions use TryAdd and the claim asserts the same within the DI registration context.
- **PASS** In Continuum Engine, Service-layer extensions take IHostApplicationBuilder, not IServiceCollection.
  - The evidence states service-layer extensions take IHostApplicationBuilder not IServiceCollection and the claim asserts the same choice.
- **PASS** In Continuum Engine, startup initialization must be done via IHostedService inside the extension, not via static methods in Program.cs.
  - The evidence directs startup initialization via IHostedService inside the extension rather than static Program.cs methods and the claim asserts the same rule.
- **PASS** In Continuum Engine, the lifetime of a DI extension matches the most restrictive dependency.
  - The evidence states lifetime matches the most restrictive dependency in the DI extension context and the claim asserts that matching rule.
- **PASS** In Continuum Engine, the host Program.cs should be minimal: AddServiceDefaults(), one or two service extensions, and map routes.
  - The evidence lists AddServiceDefaults, one or two service extensions, and route mapping for a minimal host Program.cs and the claim repeats that specification.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Aspire Conventions

- **PASS** In Continuum Engine's Aspire conventions, Aspire client integration packages are preferred over raw library references.
  - The evidence states 'Prefer Aspire client integration packages over raw library references' and the claim restates that preference in Continuum Engine's Aspire conventions without adding a stronger obligation.
- **PASS** In Continuum Engine, ResourceNames lives in Continuum.ServiceDefaults.
  - The evidence places ResourceNames in Continuum.ServiceDefaults and the claim asserts only that location without adding the parenthetical AppHost detail.
- **PASS** In Continuum Engine, the AppHost references Continuum.ServiceDefaults with IsAspireProjectResource="false".
  - The evidence states the AppHost referenced Continuum.ServiceDefaults with IsAspireProjectResource set to false and the claim restates that reference and setting.
- **PASS** In Continuum Engine, test fixtures extend AspireFixture.
  - The evidence states test fixtures extend AspireFixture and the claim asserts only that inheritance without adding the separate waiting requirement.
- **PASS** In Continuum Engine, test fixtures must use WaitForResourceHealthyAsync before creating clients.
  - The evidence in the coding-rules list states fixtures use WaitForResourceHealthyAsync before creating clients and the claim restates that ordering as a requirement.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence gives the instruction to follow existing patterns and the claim restates that instruction for Continuum Engine code without added scope.
- **PASS** In Continuum Engine, code should have no comments unless they explain non-obvious behavior.
  - The evidence prohibits comments except for non-obvious behavior and the claim states the same conditional prohibition.
- **PASS** In Continuum Engine, code should use primary constructors where the codebase does.
  - The evidence directs using primary constructors where the codebase does and the claim preserves that condition.
- **PASS** In Continuum Engine, ConfigureAwait(false) should be used in Core/ only.
  - The evidence limits ConfigureAwait(false) to Core/ only and the claim preserves that exclusive scope.
- **PASS** In Continuum Engine, comments should be simple, succinct, and only when needed.
  - The evidence describes comments as simple, succinct, and only when needed and the claim repeats those three qualities as a rule.
- **PASS** In Continuum Engine, a comment should be one line unless one line genuinely will not do.
  - The evidence states one line unless one line genuinely will not do and the claim preserves that exception.
- **PASS** In Continuum Engine, a <summary> is usually enough for a comment.
  - The evidence says a <summary> is usually enough and the claim preserves the qualifier usually.
- **PASS** In Continuum Engine, <remarks> should be used only for a trap that will cost someone an afternoon.
  - The evidence reserves <remarks> only for a trap that will cost someone an afternoon and the claim states that same restriction.
- **PASS** In Continuum Engine, code comments should contain no history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence lists forbidden history forms in code and the claim reproduces those forms as a prohibition.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not code comments' job.
  - The evidence assigns history tracking to git and the journal after prohibiting history in code and the claim states that assignment and its contrast with code comments.
- **PASS** In Continuum Engine, code comments should not contain rationale essays, restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence prohibits rationale essays and lists restating, re-arguing, and rename explanations and the claim reproduces that prohibition.
- **PASS** In Continuum Engine, the doc should be linked if the reader needs it, instead of writing a rationale essay in a comment.
  - The evidence says to link the doc if the reader needs it alongside the rationale-essay prohibition and the claim states linking as the alternative.
- **PASS** In Continuum Engine, comments should describe the trap, not the code; if the line reads plainly, say nothing.
  - The evidence directs commenting the trap rather than the code and saying nothing when the line reads plainly and the claim states both parts.
- **PASS** In Continuum Engine, eight lines of doc comment on a const string is always wrong.
  - The evidence says eight lines of doc comment on a const string is always wrong and the claim preserves that example and always qualifier.
- **PASS** In Continuum Engine, if a comment is longer than the thing it describes, the comment should be cut or moved to a doc.
  - The evidence says a comment longer than what it describes should be cut or moved to a doc and the claim preserves that condition and remedy.
- **PASS** In Continuum Engine, braces must always be used and never omitted; single-line uses `if (condition) { statement; }` and multi-line puts braces on separate lines.
  - The evidence requires braces always and specifies single-line and multi-line placement and the claim reproduces both placements under the always rule.
- **PASS** In Continuum Engine, ILogger<T> is always the first constructor or method parameter.
  - The evidence places ILogger<T> always first in constructor/method parameters and the claim preserves that position and always qualifier.
- **PASS** In Continuum Engine, SQL `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence places SQL private static readonly string fields directly above the first using method and the claim states that placement.
- **PASS** In Continuum Engine, SQL INSERT/UPDATE statements should use one column per line for clean diffs.
  - The evidence requires one column per line in INSERT/UPDATE for clean diffs and the claim preserves both the format and its reason.
- **PASS** In Continuum Engine, explicit anonymous types should be used for Dapper binding; records/DTOs should never be passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and forbids passing records/DTOs directly and the claim states both sides.
- **PASS** In Continuum Engine, JSONB constructor parameters should be named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence names JSONB constructor parameters {Property}Json with string? for Dapper mapping and the claim preserves name, type, and purpose.
- **PASS** In Continuum Engine, computed typed properties deserialize once at construction.
  - The evidence states computed typed properties deserialize once at construction and the claim repeats that mechanism as a design fact.
- **PASS** In Continuum Engine, JSONB SQL aliases follow the pattern `metadata AS MetadataJson`.
  - The evidence gives SQL alias metadata AS MetadataJson and the claim states that alias pattern for JSONB.
- **PASS** In Continuum Engine, JSONB writes bind back to the column name.
  - The evidence states writes bind back to the column name and the claim states the same binding for JSONB writes.
- **PASS** In Continuum Engine, the repo never touches System.Text.Json.
  - The evidence states the repo never touches the JSON library and the claim preserves that never prohibition.
- **PASS** In Continuum Engine, cache logic should be extracted into reusable static helpers with `<T>`.
  - The evidence directs extracting cache logic into reusable static helpers with <T> and the claim states that extraction.
- **PASS** In Continuum Engine, cache operations are best-effort: return null on read failure, swallow write failure, and log warnings.
  - The evidence defines best-effort cache handling as null on read failure, swallowed write failure, and logged warnings and the claim reproduces all three outcomes.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, exceptions must never be swallowed.
  - The evidence states 'Never swallow exceptions' and the claim asserts the same prohibition for Continuum Engine, so it is sound.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence states API errors return RFC 9457 Problem Details and the claim asserts exactly that, so it is sound.
- **FAIL** In Continuum Engine, a worker failure must mark the step FAILED in Postgres and emit an error category, not a stack trace. — not atomic
  - The evidence gives two distinct worker-failure actions (marking the step FAILED and emitting an error category), but the claim bundles both into one assertion, so it is non-atomic although supported and faithful.
- **PASS** In Continuum Engine, a worker failure emits an error category, not a stack trace.
  - The evidence includes emitting an error category rather than a stack trace for worker failure and the claim asserts only that part, so it is sound.
- **PASS** In Continuum Engine, no sensitive data may appear in logs or event payloads.
  - The evidence states no sensitive data in logs or event payloads and the claim asserts the same prohibition, so it is sound.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires EnsureSuccessStatusCode() or checking IsSuccessStatusCode for all HttpClient calls and the claim asserts the same, so it is sound.
- **PASS** In Continuum Engine, silent success on a 500 response inside Temporal activities is a correctness bug.
  - The evidence states silent success on 500 inside Temporal activities is a correctness bug and the claim asserts exactly that, so it is sound.

