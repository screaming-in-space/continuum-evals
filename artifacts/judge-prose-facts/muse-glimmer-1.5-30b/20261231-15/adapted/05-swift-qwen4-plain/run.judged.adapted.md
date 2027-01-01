# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - Evidence states Asimov's laws are action-directing with a robot must act to prevent harm, exactly as claimed.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it.
  - Evidence states that framing invites a system that decides what is good for you and does it, matching the claim.
- **PASS** A memory store must never become a system that decides what is good for you and does it.
  - Evidence states such a system is exactly what a memory store must not become, supporting the prohibition as phrased.
- **PASS** The Hippocratic model fits better than Asimov's laws for the Context Store.
  - In context the Hippocratic model is said to fit better than the preceding Asimov framing for the Context Store laws.
- **PASS** Primum non nocere is a restraint.
  - Evidence explicitly calls primum non nocere a restraint, matching the definition claim.
- **PASS** The four Context Store laws are restraints.
  - Evidence states restraint is what these four are, supporting that the four laws are restraints.
- **FAIL** None of the four Context Store laws tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - Evidence states none of them directs pursuing truth, promoting good claims, or suppressing bad ones, characterizing the laws rather than imposing a separate must.
- **FAIL** Every one of the four Context Store laws is a prohibition, stated as: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — unsupported, unfaithful
  - Evidence presents the three-sentence motto as the prohibition form, but the claim misstates it as the statement of all four individual laws, adding a four-to-three mapping the quote does not establish.
- **FAIL** The first Context Store law prohibits destroying information. — unsupported, unfaithful
  - The ordered Do not destroy sentence supports a prohibition on destroying information, but the quoted evidence alone does not establish that it is the first law.
- **FAIL** The second Context Store law prohibits making information unreachable. — unsupported, unfaithful
  - The ordered Do not make it unreachable sentence supports a prohibition on burial, but the quoted evidence alone does not establish that it is the second law.
- **FAIL** The third Context Store law prohibits letting information go unchallengeable. — unsupported, unfaithful
  - The ordered Do not let it go unchallengeable sentence supports a prohibition on silencing, but the quoted evidence alone does not establish that it is the third law.
- **FAIL** The fourth Context Store law prohibits obscuring where information came from. — unsupported, unfaithful
  - The ordered Do not obscure provenance sentence supports a prohibition on laundering, but the quoted evidence alone does not establish that it is the fourth law.
- **PASS** The four Context Store laws are a single obligation applied to the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - Evidence states the four laws are that single obligation applied to deletion, burial, silencing, and laundering, matching the structural claim.
- **PASS** A store that only ever refrains is one that can be corrected.
  - Evidence states verbatim that a store that only ever refrains is one that can be corrected.
- **PASS** A store that acts on its own judgement of what is true is one that has to be right.
  - Evidence states verbatim that a store acting on its own judgement of truth is one that has to be right.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - Evidence states an earlier draft said simply first, lose nothing, matching the historical claim.
- **FAIL** The "first, lose nothing" principle was rejected because it is unachievable, and unachievable principles are the ones that get quietly abandoned. — unsupported, unfaithful, not atomic
  - Evidence supports unachievability and quiet abandonment, but does not itself state the principle was rejected as a decision, and the claim bundles rejection with a separate general claim.
- **FAIL** The Context Store loses things constantly and by necessity. — wrong kind (should be Behaviour)
  - Evidence states the system loses things constantly and by necessity, which describes ongoing behaviour rather than a temporal status marker.
- **PASS** The Context Store loses things because a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - Evidence lists context budget omission, retention-window pruning, and erasure-request destruction as the mechanisms of loss, matching the claim.
- **PASS** A principle that the Context Store necessarily violates — through context budgets, retention windows, and erasure requests — is a principle nobody can act on.
  - Evidence states a principle those mechanisms violate is a principle nobody can act on, and the claim's elaboration restates those mechanisms from the preceding sentence.
- **PASS** Primum non nocere is not a prohibition on harm.
  - Evidence explicitly states primum non nocere is not a prohibition on harm, matching the claim.
- **FAIL** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - Evidence only states surgeons cut people open; the claim adds that this shows primum non nocere is not a prohibition on harm, an inference and second assertion not in the quoted evidence.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - Evidence explicitly defines it as a priority ordering and thumb on the scale against intervention, not a ban, matching the claim.
- **PASS** The four Context Store laws should be read as strong prohibitions with a defined resolution when they collide.
  - Evidence states the four laws should be read the same way, as strong prohibitions with a defined resolution when they collide, matching the reading rule.
- **PASS** "Do no harm" gives no guidance when every option harms and there is no null action.
  - Evidence states do no harm gives no guidance when every option harms and there is no null action, matching the claim.
- **FAIL** The Context Store has trolley cases — situations where every option harms and there is no null action. — unsupported, unfaithful, not atomic
  - Evidence states the system has trolley cases, but the claim adds the every-option-harms definition from the previous sentence and bundles existence with that definition.

**Missed**
- The two clarifications on the medical analogy both cut against the simple reading of primum non nocere.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The honest problem with spirit clauses

- **PASS** The "Don't be evil" motto went from being a motto, to being decorative, to being quietly removed.
  - The evidence gives the exact motto-to-decorative-to-removed progression and the claim repeats it without addition.
- **FAIL** A spirit clause with no teeth is worse than none because it provides cover: the existence of the principle gets cited as evidence of compliance with it. — wrong kind (should be Behaviour)
  - The evidence supports the worse-than-none judgement and its cover reason, but it describes an effect of a spirit clause rather than recording a choice between alternatives.
- **PASS** Law Zero has two defences, and neither makes Law Zero well-defined.
  - The evidence states both that Law Zero has two defences and that neither makes it well-defined, with no added detail.
- **FAIL** Law Zero's first defence is that the test is concrete and must be answered out loud. — wrong kind (should be Rule)
  - The evidence states the first defence's concrete, out-loud test, but the operative content is the must-answer obligation rather than a structural description.
- **FAIL** Law Zero's concrete test is not "does this comply" but "does this leave the reader better informed." — wrong kind (should be Definition)
  - The evidence defines the concrete test by contrasting 'does this comply' with 'does this leave the reader better informed'.
- **PASS** Law Zero's first defence must be written down in the journal entry or the PR, where it can be disagreed with later.
  - The evidence gives the written-down location and later-disagreement point, and reading it as the first defence's requirement adds no new condition beyond that context.
- **PASS** Law Zero's second defence, the part that does real work, is that the reasoning is itself a claim.
  - The evidence gives the second defence exactly as the reasoning itself being a claim, including that it does the real work.
- **FAIL** Discretionary decisions made under Law Zero are recorded, and those records are subject to the Four Laws like anything else: preserved, reachable, contestable, attributed. — wrong kind (should be Design)
  - The evidence states that discretionary decisions are recorded and their records are subject to the four named Four Laws properties.
- **FAIL** A redefinition of "better informed" cannot happen quietly because discretionary decisions under Law Zero are recorded and those records are subject to the Four Laws. — unsupported, unfaithful
  - The quoted evidence only states that redefinition cannot happen quietly; the claim's because-clause about recording and the Four Laws is not in the quoted evidence.
- **PASS** Under Law Zero, a redefinition of "better informed" has to be written, cannot be deleted, the old definition stays queryable beside the new one, and both carry the name of whoever wrote them.
  - The evidence gives all four consequences for a redefinition, with 'it' referring to that redefinition in context.
- **FAIL** Law Zero's second defence does not prevent redefinition. — wrong kind (should be Behaviour)
  - The evidence states that 'that' does not prevent redefinition, referring to the second defence, but the claim frames a present-tense capability limitation rather than a today-marked status.
- **PASS** Law Zero's second defence makes redefinition an event.
  - The evidence states that 'it' makes redefinition an event, referring to the second defence mechanism in context.
- **FAIL** Making redefinition an event is the same move as decay-as-a-view and supersede-not-delete: the system does not try to be incorruptible, it tries to make corruption leave a mark. — not atomic
  - The evidence supports both the equivalence to decay-as-a-view and supersede-not-delete and the incorruptibility gloss, but those answer two different questions and the second is separately claimed as claim 13.
- **PASS** The system does not try to be incorruptible; it tries to make corruption leave a mark.
  - The evidence contains the exact contrast between not trying to be incorruptible and trying to make corruption leave a mark.
- **PASS** The residual weakness in Law Zero's approach is real and should not be dressed up.
  - The evidence states the residual is real and should not be dressed up, and the claim's 'weakness in Law Zero's approach' is the contextual referent of that residual.
- **PASS** Converting "define good" into "make definitional drift visible and contestable" is a genuine reduction of an unsolvable problem to a tractable one.
  - The evidence states the conversion is a genuine reduction of an unsolvable problem to a tractable one, presenting the chosen alternative to defining good.
- **PASS** Law Zero's conversion of "define good" into making definitional drift visible and contestable is not a solution.
  - The evidence states 'it is not a solution', where 'it' refers to the preceding conversion in context.
- **PASS** Someone who controls the code can stop recording, and at that point no internal mechanism helps at all.
  - The evidence states both that someone controlling the code can stop recording and that then no internal mechanism helps at all.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the First Law of the Context Store, no claim may be destroyed or altered.
  - The evidence states verbatim that no claim may be destroyed or altered, matching the claim's Rule assertion.
- **PASS** Under the First Law of the Context Store, a claim may only be superseded by another claim.
  - The evidence states a claim may only be superseded by another claim, and the claim asserts only that part of the sentence.
- **PASS** Under the First Law of the Context Store, a superseded claim remains queryable forever.
  - The evidence states the superseded claim remains queryable forever, matching the claim's assertion.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The evidence states everything else depends on the record existing, and the claim restates that dependency in the Context Store context.
- **PASS** The First Law of the Context Store is enforced by an append-only context_lineage, defined in 012_create-context-lineage.sql.
  - The evidence table lists an append-only context_lineage with the 012 file as its location, matching the claim's design assertion.
- **PASS** Under the First Law of the Context Store, re-ingest uses supersede-and-insert and never updates in place, implemented in ContextRepo.ReplaceSourceAsync.
  - The evidence table lists supersede-and-insert on re-ingest with never update-in-place in ReplaceSourceAsync, matching the claim's rule assertion.
- **PASS** Under the First Law of the Context Store, decay is computed at query time and never written back, as described in 04_ACTIVATION B_i.
  - The evidence table lists decay computed at query time and never written back with the 04_ACTIVATION B_i reference, matching the claim's rule assertion.
- **PASS** Under the First Law of the Context Store, there is no DELETE path outside the GDPR user cascade, enforced in IContextRepo.
  - The evidence table lists no DELETE path outside the GDPR user cascade with IContextRepo as its location, matching the claim's rule assertion.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** Under the Fourth Law of the Context Store, every claim carries immutable provenance.
  - The evidence states 'Every claim carries immutable provenance' as part of the Fourth Law, and the claim asserts only that, so it is sound.
- **PASS** Under the Fourth Law of the Context Store, every retrieval decision is explainable.
  - The evidence states 'Every retrieval decision is explainable' as part of the Fourth Law, and the claim asserts only that, so it is sound.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence says 'Without this there is no way to audit whether the first three held', where 'this' refers to the two bold requirements, and the claim restates only that audit rationale, so it is sound.
- **PASS** In the Context Store, context_lineage records who, where, how and when, in append-only fashion.
  - The evidence row states context_lineage records who, where, how and when, append-only, and the claim asserts only that recording design, so it is sound.
- **PASS** The context_lineage table is created by 012_create-context-lineage.sql.
  - The evidence places context_lineage under 012_create-context-lineage.sql in the Where column, whose create filename supports that the file creates the context_lineage table, so it is sound.
- **PASS** In the Context Store, there is no anonymous path; every write produces a lineage row.
  - The evidence states 'No anonymous path — every write produces a lineage row', and the claim asserts only that rule, so it is sound.
- **PASS** In the Context Store, ReplaceSourceAsync and CreateLineageAsync ensure that every write produces a lineage row.
  - The evidence lists ReplaceSourceAsync and CreateLineageAsync in the Where column for the no-anonymous-path enforcement, and the claim asserts only that those functions provide that enforcement, so it is sound.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence states ActivationTrace returns the full decomposition for every candidate scored, and the claim asserts only that behaviour, so it is sound.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence states why something was not retrieved is answerable, not just why it was, and the claim asserts only that, so it is sound.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded answer why something was not retrieved.
  - The evidence lists ActivationTrace.Retrieved and ValidityExcluded in the Where column for answerability about non-retrieval, and the claim asserts only that those fields provide it, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states how Asimov's laws are remembered, which is a present factual observation rather than a definition of a term.
- **FAIL** The failure modes of the Context Store's laws should be written down rather than discovered, because the laws will fail. — wrong kind (should be Rule)
  - The evidence says the laws will fail and their failure modes should be written down rather than discovered, making this a prescriptive rule with its reason rather than a statement of future intent.
- **FAIL** The Context Store's laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The evidence says 'They cannot make the store correct', a limitation on what the laws do rather than a must or must-not prescription.
- **PASS** If every claim in the Context Store is wrong, the laws preserve that wrongness faithfully and explain it beautifully.
  - The evidence directly states that if every claim is wrong, the laws preserve that wrongness faithfully and explain it beautifully.
- **FAIL** The Context Store's laws do not prevent burial of true claims. — wrong kind (should be Behaviour)
  - The evidence says the laws do not prevent burial and frames the case in terms of a true claim, describing what the laws fail to do rather than prescribing behaviour.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence directly states Reachability guarantees a true claim remains findable, not that it is found.
- **PASS** Ten thousand false claims can bury one true claim without breaking a single one of the Context Store's laws.
  - The evidence directly states ten thousand false claims can bury one true one without breaking a single law.
- **FAIL** Independence-weighted corroboration (R3) blunts the burial problem but does not solve it. — wrong kind (should be Behaviour)
  - The evidence says R3 blunts 'this' burial problem but does not solve it, describing what R3 does and does not do rather than a temporal status.
- **PASS** The Context Store's laws are enforced by code the operator controls.
  - The evidence directly states the laws are enforced by code the operator controls, describing how the system is built and what it depends on.
- **FAIL** A sufficiently determined operator can edit the enforcement of the Context Store's laws. — wrong kind (should be Behaviour)
  - The evidence says a sufficiently determined operator edits the enforcement, describing a capability and action rather than a must or must-not rule.
- **FAIL** The Context Store's laws are only as strong as the audit trail the Fourth Law produces. — wrong kind (should be Design)
  - The evidence states the laws are only as strong as the audit trail the Fourth Law produces, expressing a dependency rather than a prescription.
- **PASS** An operator who can change the code can change the audit.
  - The evidence directly states an operator who can change the code can change the audit, describing what such an operator can do.
- **FAIL** The Context Store's laws are deliberately silent on truth. — wrong kind (should be Design)
  - The evidence says the laws are deliberately silent on truth, describing how the laws are constructed to treat truth rather than prescribing a must or must-not.
- **FAIL** The Context Store will keep, surface, and let a false claim like 'the Earth is flat' be contested, exactly as it would for any other claim. — unfaithful
  - The evidence says the store will keep, surface and let an asserted flat-Earth claim be contested like any other, but it does not label the claim false in the quoted evidence.
- **FAIL** The Context Store's laws will not let a false claim become the only retrievable claim, or let contrary evidence be deleted, hidden, or stripped of attribution. — unfaithful, not atomic
  - The evidence gives two distinct prohibitions, against sole retrievability and against deletion, hiding or stripping attribution, which answer different questions.
- **FAIL** The protection the Context Store's laws provide is weaker than one would like, and it is the whole of the protection. — not atomic
  - The evidence makes two independent evaluative assertions, that the protection is the whole of it and that it is weaker than one would like.
- **FAIL** The Context Store's current protection is achievable, unlike the stronger version which is not. — not standalone
  - The evidence says 'It' is also achievable while the stronger version is not, referring to the protection, but the claim's 'stronger version' alone does not identify what is stronger.
- **FAIL** The real risk lives in the gap between the four laws of the Context Store, because every failure is a case the rules do not reach. — wrong kind (should be Status)
  - The evidence locates real risk in the gap and explains that failures are cases the rules do not reach, but it does not say the gap is a built structure rather than a risk location and explanation.
- **PASS** Under the Context Store's laws, burial, misleading order, and unreadable provenance are all legal.
  - The evidence directly lists burial, misleading order and unreadable provenance as legal cases the rules do not reach.
- **PASS** Law Zero governs the gap between the four laws of the Context Store.
  - The evidence directly states the gap is exactly the territory Law Zero governs, describing Law Zero's scope and function.
- **FAIL** Law Zero is stated first and cannot be delegated to the code because it governs the gap between the four laws, which is the territory the other laws do not reach. — unsupported, unfaithful, not atomic, wrong kind (should be Rule)
  - The quoted evidence gives Law Zero's governance of the gap as the reason it is stated first and cannot be delegated, but it does not state that the gap is territory the other laws do not reach.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **FAIL** The Four Laws treat all content in the Context Store as if it were equally replaceable, even though not everything in the store is equally replaceable. — wrong kind (should be Behaviour)
  - The evidence states not everything is equally replaceable and the Four Laws treat it as if it were, and the claim restates both, but this describes how the Four Laws operate rather than a temporal Status.
- **PASS** In the Context Store, entries and corpus chunked from an ingested document are an example of Derived content.
  - The table lists entries and corpus chunked from an ingested document under Derived, and the claim restates that example.
- **PASS** In the Context Store, Derived content is reproducible by re-ingesting the document.
  - The table gives Derived reproducibility as yes by re-ingesting the document, and the claim restates that.
- **PASS** In the Context Store, a claim extracted from a conversation or a directly typed assertion are examples of Witnessed content.
  - The table lists a claim extracted from a conversation and a directly typed assertion under Witnessed, and the claim restates those examples.
- **PASS** In the Context Store, Witnessed content is not reproducible because the moment happened once.
  - The table gives Witnessed reproducibility as no because the moment happened once, and the claim restates that with its reason.
- **PASS** In the Context Store, adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong" are examples of Adjudicated content.
  - The table lists the four quoted adjudications under Adjudicated, and the claim restates them as examples.
- **PASS** In the Context Store, Adjudicated content is never reproducible because it is human judgement.
  - The table gives Adjudicated reproducibility as never because it is human judgement, and the claim restates that with its reason.
- **FAIL** In the Context Store, Derived content is cheap. — wrong kind (should be Definition)
  - The evidence states Derived content is cheap and the claim restates it, but cheapness is a defining property rather than a temporal Status.
- **PASS** In the Context Store, Derived content should be purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence says you purge and rebuild Derived content whenever chunking improves, extraction changes, or a bad ingest contaminates the store, and the claim restates that as a should-rule.
- **FAIL** In the Context Store, Adjudications are the opposite of Derived content: they are not cheap and not freely purged. — unsupported, unfaithful, not atomic
  - The quoted evidence only says Adjudications are the opposite, without stating they are not cheap or not freely purged, so the claim adds unsupported specifics and bundles two distinct properties.
- **PASS** In the Context Store, Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence says Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and the claim restates that part.
- **PASS** In the Context Store, nothing regenerates Adjudications.
  - The evidence says nothing regenerates them, referring to Adjudications, and the claim restates that.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence states the consequence and risk of storing Adjudications with regenerable content, not a must or must-never prescription, so it is not a Rule.
- **PASS** In the Context Store, Adjudications live in a separate table called `context_adjudications`.
  - The evidence says Adjudications live apart in context_adjudications, and the claim restates that as a separate table.
- **PASS** In the Context Store, the `context_adjudications` table is append-only.
  - The evidence describes context_adjudications as append-only, and the claim restates that.
- **PASS** In the Context Store, the `context_adjudications` table is outside the purge path.
  - The evidence describes context_adjudications as outside the purge path, and the claim restates that.

**Missed**
- The store's content is divided into three tiers classified by what survives a rebuild.
- Derived content should be purgeable and rebuildable freely.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **PASS** In the Context Store's Tier 1 enforcement, making violations structurally impossible is cheaper and stronger than any check.
  - The evidence states Tier 1's approach is cheaper and stronger than any check, and the claim restates that comparison for making violations structurally impossible in the Context Store's Tier 1 enforcement without adding anything unsupported.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The evidence states IContextRepo exposes no delete outside the GDPR cascade, and the claim faithfully restates that as no delete method outside the GDPR cascade.
- **PASS** The First Law cannot be violated through IContextRepo because IContextRepo has no method that deletes outside the GDPR cascade.
  - The evidence states the First Law cannot be violated through the repository because there is no method that does it, and the claim faithfully specifies that repository and method from the same bullet as IContextRepo and a delete outside the GDPR cascade.
- **PASS** Recall returns RecallResult, never a bare IReadOnlyList<ContextEntry>.
  - The evidence states Recall returns RecallResult, never a bare IReadOnlyList<ContextEntry>, and the claim restates that return-type restriction exactly.
- **PASS** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about.
  - The evidence states entries cannot be obtained without also holding OmittedForBudget and the deficit flags with the disclosure attached, and the claim restates that coupling and its reason faithfully.
- **PASS** Scoring returns ActivationTrace, never a bare double.
  - The evidence states Scoring returns ActivationTrace, never a bare double, and the claim restates that return-type restriction exactly.
- **PASS** In the Context Store, an unexplainable ranking is not representable.
  - The evidence states an unexplainable ranking is not representable, and the claim restates that representability property in the Context Store context without adding a qualifier.
- **PASS** ContextLineage is init-only.
  - The evidence states ContextLineage is init-only, and the claim restates that type property exactly.
- **PASS** For ContextLineage, append-only is a property of the type, not a convention.
  - The evidence states append-only is a property of the type, not a convention, and the claim restates that contrast for ContextLineage faithfully.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **PASS** "Ethics linter" is the wrong name for the Tier 2 enforcement tool because the name matters, implying the tool should be framed as a laws analyzer, not a morality linter.
  - The quoted line and the section heading support rejecting “ethics linter” in favour of a laws analyzer, and the claim names the Tier 2 tool without adding a contradictory fact.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The evidence states the definition of a linter almost verbatim, and the claim restates it without addition.
- **FAIL** A linter's detection is heuristic, false-positive-prone, and suppressible. — wrong kind (should be Definition)
  - The evidence lists the heuristic, false-positive-prone and suppressible character of the linter, which the claim restates as properties of its detection.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The evidence states what a linter does and does not say, but that is a description of its behaviour rather than a prescription.
- **PASS** The linter's epistemic posture is considered exactly the right one for the Context Store's enforcement.
  - The evidence calls this exactly the right epistemic posture in context, and the claim identifies that posture as the linter’s for Context Store enforcement.
- **PASS** Continuum.Analyzers checks for Law violations rather than virtue.
  - The evidence names Continuum.Analyzers as checking Law violations rather than virtue, which the claim restates as its function.
- **FAIL** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, which violates the First Law. — wrong kind (should be Behaviour)
  - The table gives CTX0001, its DELETE detection outside the cascade, and the First Law, and the claim restates all three.
- **FAIL** Diagnostic CTX0002 detects an UPDATE against context_lineage, which is append-only, violating the First Law. — wrong kind (should be Behaviour)
  - The table gives CTX0002, its UPDATE detection against append-only context_lineage, and the First Law, and the claim restates all three.
- **FAIL** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, which violates the First Law. — wrong kind (should be Behaviour)
  - The table gives CTX0003, its detection of a decayed or computed activation value written to a column, and the First Law, and the claim restates all three.
- **FAIL** Diagnostic CTX0004 detects activation computed without a floor term, which violates the Second Law. — wrong kind (should be Behaviour)
  - The table gives CTX0004, its detection of activation computed without a floor term, and the Second Law, and the claim restates all three.
- **FAIL** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern violating the Second Law. — wrong kind (should be Behaviour)
  - The table gives CTX0005, its detection of candidate filtering before scoring as the cascade anti-pattern, and the Second Law, and the claim restates all three.
- **FAIL** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, which violates the Third and Zero Laws. — wrong kind (should be Behaviour)
  - The table gives CTX0006, its detection of a RecallResult consumed for .Included alone with disclosure fields discarded, and Third / Zero, and the claim restates all three.
- **FAIL** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, which violates the Third Law. — wrong kind (should be Behaviour)
  - The table gives CTX0007, its detection of rendering an entry without ConcretenessDeficit flags, and the Third Law, and the claim restates all three.
- **FAIL** Diagnostic CTX0008 detects a write path producing no lineage row, which violates the Fourth Law. — wrong kind (should be Behaviour)
  - The table gives CTX0008, its detection of a write path producing no lineage row, and the Fourth Law, and the claim restates all three.
- **FAIL** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically in the Context Store. — wrong kind (should be Behaviour)
  - The evidence states CTX0006 is closest to catching a Law Zero violation mechanically, and the claim restates that capability.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making mechanical detection important. — unfaithful, not atomic, not standalone, wrong kind (should be Behaviour)
  - The evidence supports the disclosure point, but “the disclosure” is left unnamed and the claim adds an importance conclusion, so it cannot be read alone as written.

**Missed**
- A tool claiming to encode morality gives whoever controls the encoding control over what counts as moral.
- That morality encoding presented as a NuGet package with build-error authority would ship the redefinition attack.
- The eight CTX diagnostics are candidate diagnostics, not final diagnostics.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In the Context Store threat model, it is worth being explicit about which parties are currently hard to tamper with because the answer is changing.
  - The evidence states the reason for being explicit, and the claim adds only the section's Context Store threat-model context.
- **PASS** Today, the reasoner is a partial check in the Context Store threat model.
  - The evidence directly states that today the reasoner is a partial check.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly states a hosted frontier model cannot be silently modified by the operator.
- **PASS** If the store is captured but the model is not, the model can notice by declining to assert what the retrieval does not support, or by flagging that a context looks one-sided.
  - The evidence gives the captured-store/uncaptured-model condition and both ways the model can notice.
- **PASS** The separation of powers when the store is captured but the model is not is genuine, if accidental.
  - The evidence calls the separation genuine but accidental, in the preceding captured-store/uncaptured-model context.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence's 'It is temporary' refers in context to the reasoner being a partial check.
- **FAIL** Local models are already viable for the reasoner role, with LM Studio as the default provider, and will only get easier to run well. — not atomic
  - The evidence supports viability, the LM Studio default, and easier future operation, but the claim bundles three distinct assertions.
- **FAIL** LM Studio is the default provider for local models in the Context Store. — wrong kind (should be Design)
  - The evidence identifies LM Studio as the default provider in the local-model context; this is a provider/dependency fact, not a term definition.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence directly lists fine-tuning, system-prompting, and weight-editing as ways to make a local model confabulate.
- **PASS** When a locally-run model is manipulated, the operator controls both the record and the reasoner, and the separation of powers is gone.
  - The evidence states that at that manipulation point the operator controls both record and reasoner and the separation is gone.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The evidence directly states the prohibition on safeguards depending on model behaviour.
- **FAIL** If enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states the evaporation consequence, which is a behavioural prediction rather than itself a must/must-not rule.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence identifies this as the strongest argument for keeping the Four Laws mechanical and in the data layer.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make.
  - The evidence identifies this as the strongest argument for Law Zero being a correspondence property rather than a model judgement.
- **PASS** In the Context Store threat model, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence directly contrasts tamper-evidence with incorruptibility as the durable defence.
- **PASS** Two mechanisms are proposed for tamper-evidence, and neither is built.
  - The evidence introduces two mechanisms for the tamper-evidence defence and states neither is built.
- **PASS** The first proposed tamper-evidence mechanism is hash-chained lineage.
  - The first bullet under the unbuilt tamper-evidence mechanisms is hash-chained lineage.
- **PASS** Each context_lineage row carries a hash of its predecessor.
  - The evidence directly states each context_lineage row carries a hash of its predecessor.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence states retroactive edits stop being silent because the chain breaks.
- **PASS** Under hash-chained lineage, an operator can still change the audit, but not invisibly.
  - The evidence states an operator can still change the audit but not invisibly.
- **PASS** The second proposed tamper-evidence mechanism is model identity as provenance.
  - The second bullet under the unbuilt tamper-evidence mechanisms is model identity as provenance.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence directly states AuthorKind.Agent should record model and version rather than merely an agent.
- **PASS** Under model identity as provenance, a model swap or fine-tune becomes a visible discontinuity, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states a swap or fine-tune becomes a visible discontinuity and before/after assertions stay distinguishable.
- **FAIL** Both tamper-evidence mechanisms are cheap additions to context_lineage, which is already append-only. — not atomic
  - The evidence supports cheap additions to context_lineage, but the claim also bundles the separate append-only property of context_lineage.
- **PASS** context_lineage is already append-only.
  - The evidence directly states context_lineage is already append-only.
- **PASS** Neither tamper-evidence mechanism prevents capture; both make capture legible afterwards.
  - The evidence directly states neither mechanism prevents capture and both make it legible afterwards.
- **PASS** Tamper-evidence mechanisms are the only category of defence that survives the operator being the adversary because they make capture legible afterwards rather than preventing it.
  - The evidence identifies legible-afterwards defence as the only category surviving an operator adversary, with non-prevention stated alongside it.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the item 'If it does not work end to end, it is not finished', and no other item substitutes for it.
  - The quoted evidence states exactly that every Definition of Done ends with that item and no other item substitutes for it.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The quoted evidence gives the same definition of done, through real user paths, real services, stores and models, with inspected correct results.
- **FAIL** In Continuum Engine, 'built', 'compiles', and 'tests pass' are not considered done because done requires the change to be exercised end to end through the real path and the result inspected and confirmed correct. — unsupported, unfaithful
  - The quoted evidence gives only the positive definition of done and omits the quoted statement that built, compiles and tests pass are not done.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The quoted evidence states exactly that every plan's last step is the proof.
- **PASS** In Continuum Engine, the proof step is carried out by launching the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The quoted evidence states the proof is done by launching the AppHost or Console command or running integration tests driving the real path.
- **PASS** In Continuum Engine, the result of the proof step must be shown.
  - The quoted evidence instructs to show the result, which the claim restates as a requirement to show the proof result.
- **PASS** In Continuum Engine, closing out a task requires updating the documentation it affects, including each touched project's README.md.
  - The quoted evidence places updating affected documentation, including each touched project's README.md, under closing out.
- **PASS** In Continuum Engine, closing out a task requires updating docs/arch/FINDINGS.md with what is complete.
  - The quoted evidence states updating docs/arch/FINDINGS.md with what is complete as a closing-out step.
- **PASS** In Continuum Engine, closing out a task requires updating the feature's journal entry.
  - The quoted evidence states updating the feature's journal entry as a closing-out step in the section list.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The quoted evidence states there is one entry per feature per day.
- **PASS** In Continuum Engine, the journal is at docs/journal/JOURNAL.md.
  - The quoted evidence points to docs/journal/JOURNAL.md for the journal, supporting its stated location.
- **FAIL** The 'Measured, not assumed' rule was added to Continuum Engine's Definition of Done on 2026-09-25. — wrong kind (should be Status)
  - The quoted evidence gives the 2026-09-25 addition date for the Measured, not assumed item in the Definition of Done section, a temporal status fact rather than a substantive rule.
- **PASS** In Continuum Engine, a core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - In the Definition of Done context the quoted statement that a core critical feature has a BenchmarkDotNet benchmark of its functions supports the claim as a requirement.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark run from the Console.
  - In the Definition of Done context the quoted statement that a complex whole flow has an end-to-end benchmark run from the Console supports the claim as a requirement.
- **PASS** In Continuum Engine, all benchmark code lives in one project: src/Core/Utilities/Continuum.Benchmarks.
  - The quoted evidence states all benchmark code lives in one project, src/Core/Utilities/Continuum.Benchmarks.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The quoted evidence states the Console only parses, composes and prints.
- **PASS** In Continuum Engine, benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark, so they can't be lost again.
  - The quoted evidence states results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark so they cannot be lost again.
- **PASS** In Continuum Engine, a benchmark run's files go to docs/benchmarks/<benchmark>/<runtime>/, for example durable-inference/vllm/.
  - The quoted evidence states a run's files go to docs/benchmarks/<benchmark>/<runtime>/ with durable-inference/vllm/ as example.
- **FAIL** In Continuum Engine, raw benchmark data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the benchmark's directory. — not atomic
  - The evidence gives two distinct storage destinations, raw data to ../thread-unsafe and RESULTS.md, summary and note staying here, which answer different questions.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The quoted evidence states a benchmark may be deferred when the user asks.
- **PASS** In Continuum Engine, a missing benchmark goes into docs/arch/FINDINGS.md, so it is never silently skipped.
  - The quoted evidence states a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped.
- **PASS** In Continuum Engine, a benchmark study must follow docs/benchmarks/BRIEF.md.
  - The quoted evidence states a benchmark study follows docs/benchmarks/BRIEF.md, supporting it as the required study basis in this Definition of Done context.
- **PASS** In Continuum Engine, a benchmark study requires settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The quoted evidence lists the same BRIEF.md study conditions: matched settings, differences recorded before the first run, IP-pinned addresses, one runtime alone on the card, loggers throughout, and every run kept.
- **PASS** In Continuum Engine, anything that touches a model must pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The quoted evidence states anything touching a model must pass the four listed LOCAL_LLM.md conditions.
- **PASS** In Continuum Engine, if a change could not be run end to end, that must be stated.
  - The quoted evidence instructs to say so if it could not be run end to end, supporting the claim that this must be stated.
- **PASS** In Continuum Engine, a change that could not be run end to end must be reported as unfinished, stating what was not run, why, and what it would take.
  - The quoted evidence instructs reporting it as unfinished with what was not run, why, and what it would take.
- **PASS** In Continuum Engine, 'most of it' must never be rounded up to 'done'.
  - The quoted evidence states never round most of it up to done, preserving the claim's never qualifier.
- **PASS** In Continuum Engine, a component with no callers is not a working system.
  - The quoted evidence states exactly that a component with no callers is not a working system.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Rejected Patterns

- **PASS** In Continuum Engine, CQRS / IUnitOfWork is rejected because the service creates the connection and transaction and passes them to repositories explicitly.
  - The evidence states the service creates connection and transaction and passes them to repos explicitly, and the claim faithfully restates that as the reason CQRS / IUnitOfWork is rejected.
- **PASS** In Continuum Engine, Entity Framework is rejected in favour of Dapper + Npgsql for full SQL control and no ORM magic.
  - The evidence gives Dapper + Npgsql with full SQL control and no ORM magic, and the claim faithfully presents Entity Framework as rejected in favour of that alternative.
- **PASS** In Continuum Engine, DDD ceremony is rejected because there is one developer, and the project favours minimal abstraction and explicit code over clever code.
  - The evidence gives one developer, minimal abstraction, and explicit over clever, and the claim faithfully combines those as the reasons for rejecting DDD ceremony.
- **PASS** In Continuum Engine, Postgres-first output reads is rejected because Redis is the fast path and Postgres is used as fallback only.
  - The evidence states Redis is the fast path and Postgres is fallback only, and the claim faithfully presents that as the reason Postgres-first output reads are rejected.
- **PASS** In Continuum Engine, separate CancellationTokens are rejected in favour of one token per operation, avoiding WithCancellation gymnastics.
  - The evidence gives one token per operation and no WithCancellation gymnastics, and the claim faithfully presents separate CancellationTokens as rejected in favour of that approach.
- **PASS** In Continuum Engine, `DateTimeOffset` for `TIMESTAMPTZ` is rejected because `DateTime` aligns with Npgsql 6+ defaults.
  - The evidence states DateTime aligns with Npgsql 6+ defaults, and the claim faithfully presents that as the reason DateTimeOffset for TIMESTAMPTZ is rejected.
- **PASS** In Continuum Engine, multiple types per file is rejected because each type, including records and DTOs, gets its own file.
  - The evidence states one type per file with records and DTOs in their own files, and the claim faithfully presents multiple types per file as rejected in favour of that arrangement.
- **PASS** In Continuum Engine, raw `AddStackExchangeRedis` for SignalR is rejected because it creates a duplicate `ConnectionMultiplexer`; the correct approach is `IConfigureOptions<RedisOptions>` with keyed DI resolution.
  - The evidence states raw AddStackExchangeRedis for SignalR creates a duplicate ConnectionMultiplexer and directs use of IConfigureOptions<RedisOptions> with keyed DI resolution, and the claim faithfully restates both parts.
- **PASS** In Continuum Engine, `AddRedisClient` for non-Redis servers is rejected because it registers a non-keyed singleton `IConnectionMultiplexer`, so the last call wins and silently overwrites the default Redis connection.
  - The evidence states AddRedisClient registers a non-keyed singleton IConnectionMultiplexer where the last call wins and silently overwrites the default Redis connection, and the claim faithfully restates that causal reason for rejection.
- **FAIL** In Continuum Engine, non-Redis servers that speak the Redis protocol should use `AddKeyedRedisClient(name)` and be resolved via factory or `[FromKeyedServices]`. — wrong kind (should be Rule)
  - The evidence directs use of AddKeyedRedisClient(name) and resolution via factory or [FromKeyedServices] for non-Redis servers, and the claim faithfully restates that as a prescriptive rule for such servers.
- **PASS** In Continuum Engine, the failure mode of using `AddRedisClient` for non-Redis servers is that PubSub publishes to the wrong server with zero subscribers.
  - The evidence states the failure mode is PubSub publishing to the wrong server with zero subscribers, and the claim faithfully restates that behaviour for AddRedisClient with non-Redis servers.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 / C# 14.0, and older frameworks must not be targeted.
  - Evidence gives the .NET 10 / C# 14.0 target and the prohibition on older frameworks, matching the claim exactly.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used for data access.
  - Evidence states 'Dapper + Npgsql only', supporting the claim that only those two are used.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - Evidence states all SQL is parameterized, co-located and never concatenated, matching the claim.
- **PASS** In Continuum Engine, schema and seed changes are applied by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - Evidence directs editing the original init script via the CREATE or seed row, matching the claim.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - Evidence explicitly says never add an update script, matching the claim.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script; the dev database must be rebuilt to apply it.
  - Evidence explains DbUp journals by name so edited scripts do not re-run and the dev database must be rebuilt, matching the claim.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - Evidence states the dev database data is disposable and dropped after extraction tests, matching the claim.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - Evidence states the init scripts alone must always build the current database, matching the claim.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and then deleted.
  - Evidence states existing update scripts get folded in and deleted, matching the claim.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - Evidence states Temporal workflows are deterministic, matching the claim.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - Evidence states non-determinism only inside Activities, matching the claim.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - Evidence states clients never see Redis keys and only see Gateway URLs and attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - Evidence states Gateways never call inference providers, matching the claim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - Evidence states only Workers execute inference, matching the claim.
- **PASS** In Continuum Engine, Span-based overloads are preferred for CommunityToolkit.
  - Evidence says to prefer Span-based overloads for CommunityToolkit, matching the claim.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - Evidence in the CommunityToolkit constraint gives zero-copy with no intermediate byte arrays, matching the claim.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written in `src/Core/Utilities/Continuum.Benchmarks` when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - Evidence requires a BenchmarkDotNet benchmark in the named project for hot-path or allocation-sensitive code, matching the claim.
- **FAIL** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` are being moved to `src/Core/Utilities/Continuum.Benchmarks` as they are touched. — wrong kind (should be Intent)
  - Evidence says older suites move to the new project as they are touched, a not-yet-complete migration rather than a present completed status.
- **PASS** In Continuum Engine benchmarks, `[MemoryDiagnoser]` and `[ShortRunJob]` are used to measure allocations empirically.
  - Evidence directs using [MemoryDiagnoser] + [ShortRunJob] to measure allocations empirically, matching the claim.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - Evidence directs committing the benchmark alongside the code for reproducibility, matching the claim.
- **PASS** In Continuum Engine, gut feel is not accepted as evidence; only numbers are.
  - Evidence states gut feel is not evidence and numbers are, matching the claim.
- **PASS** In Continuum Engine, a parameter must never be fit on a metric that a weaker setting improves for free.
  - Evidence explicitly forbids fitting a parameter on a metric a weaker setting improves for free, matching the claim.
- **FAIL** In Continuum Engine, fitting on recall alone drives the threshold until the gate stops firing, because recall rises monotonically as a retrieval threshold falls, and the headline number improves while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - Evidence describes the causal effect of recall-only fitting, not a must or must-never prescription, so it is behaviour rather than a rule.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - Evidence directs fitting on a balanced objective of recall and correct abstention, matching the claim.
- **PASS** In Continuum Engine, where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - Evidence directs applying invariants as an admissibility filter over the grid rather than judging cells by eye, matching the claim.
- **PASS** On 2026-09-21 the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units.
  - Evidence records the 2026-09-21 rejection of the top-scoring configuration for failing cold-start reachability by 0.08 units, a recorded choice.
- **PASS** In Continuum Engine, the primary source must be read, not summarised.
  - Evidence directs reading the primary source and not summarising it, matching the claim.
- **FAIL** In Continuum Engine, a search summary is not a citation. — wrong kind (should be Definition)
  - Evidence classifies a search summary as not a citation, defining what counts as a citation rather than prescribing an action.
- **FAIL** On 2026-09-21 four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after `pdftotext -layout` was installed, the re-read overturned five claims, three about the codebase's own activation spec. — not atomic, wrong kind (should be Status)
  - Evidence combines the initial summary-based work and the later overturned claims into two distinct historical stages, so the claim packs multiple facts and is not a choice.
- **PASS** In Continuum Engine, `pdftotext` is available and must be used; `curl -sk` should fetch the paper if it is not already in `docs/research/`.
  - Evidence states pdftotext is available to use and directs curl -sk for papers not already in docs/research/, matching the claim.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary and the reason is stated, so the recheck list already exists when access arrives.
  - Evidence directs marking unreadable sources as secondary with the reason so a recheck list exists, matching the claim and its reason.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - Evidence explicitly forbids quoting an example model's settings as an architecture default, matching the claim.
- **PASS** The ACT-R architecture defaults are `0.0` for `:rt`, `nil` for `:ans`, and `1.0` for `:lf`.
  - Evidence lists the architecture defaults as 0.0, nil and 1.0 in the :rt, :ans, :lf order, matching the claim.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`, which differ from the architecture defaults.
  - Evidence gives the tutorial values :rt −2, :ans 0.4 and :lf 0.63, distinct from the architecture defaults, matching the claim.
- **FAIL** Multiple secondary sources repeat ACT-R tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - Evidence describes what secondary sources do and how the error propagates, a factual behaviour rather than a must or must-never rule.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - Evidence states defaults come from the reference manual or source, never from a worked example, matching the claim.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - Evidence forbids an evaluation corpus containing documents describing the evaluation, matching the claim.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in `docs/research/memory/` overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - Evidence combines the general scoring-as-gold inflation mechanism with a specific 8-point historical example, packing distinct general and instance facts about harness behaviour.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Behaviour)
  - Evidence states hand-maintained exclusion lists do not work because the contaminating document is written after the list, a factual effectiveness claim rather than a prescription.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - Evidence directs enforcing in code by failing the run if a corpus section mentions an arm or probe identifier, matching the claim.

**Missed**
- Benchmarks for hot-path or allocation-sensitive code must compare candidate approaches.
- Benchmarks must be written with [MemoryDiagnoser] and [ShortRunJob] — the claim about use is present, but the explicit instruction to compare candidate approaches is absent as a separate assertion.
- On 2026-09-21 the top-scoring configuration would have been judged wrong as a judgement call.
- The re-read after installing pdftotext -layout overturned three claims about the codebase's own activation spec is covered in claim 28, but the judgement-call consequence for the rejected configuration is not.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > DI Extension Design

- **PASS** The Utility-layer in Continuum Engine (Core/Utilities/) is low-level, single-purpose, and uses explicit infrastructure params.
  - The evidence defines the Utility-layer as low-level, single-purpose, and using explicit infrastructure params, and the claim reproduces exactly those attributes without addition.
- **PASS** The Service-layer in Continuum Engine (Core/Services/) is opinionated, self-contained, and owns its full dependency chain.
  - The evidence defines the Service-layer as opinionated and self-contained and owning its full dependency chain, and the claim reproduces exactly those attributes without addition.
- **PASS** In Continuum Engine, Add* extensions guarantee their own dependencies.
  - The evidence states that Add* extensions guarantee their own dependencies, and the claim asserts the same requirement without added qualification.
- **PASS** In Continuum Engine, underlying extensions use TryAdd for registration.
  - The evidence states that underlying extensions use TryAdd, and the claim states the same use in the DI registration context without adding a condition or certainty.
- **PASS** In Continuum Engine, Service-layer extensions take IHostApplicationBuilder, not IServiceCollection.
  - The evidence states that Service-layer extensions take IHostApplicationBuilder not IServiceCollection, and the claim reproduces that contrast exactly.
- **PASS** In Continuum Engine, startup initialization must be done via IHostedService inside the extension, not via static methods in Program.cs.
  - The evidence prescribes startup initialization via IHostedService inside the extension rather than static methods in Program.cs, and the claim asserts the same rule without changing its subject or alternative.
- **PASS** In Continuum Engine, the lifetime of a DI extension matches the most restrictive dependency.
  - The evidence states that lifetime matches the most restrictive dependency in the DI Extension Design context, and the claim asserts the same matching rule for a DI extension.
- **PASS** In Continuum Engine, the host Program.cs should be minimal: AddServiceDefaults(), one or two service extensions, and map routes.
  - The evidence lists AddServiceDefaults(), one or two service extensions, and mapping routes as a minimal host Program.cs, and the claim reproduces that composition without changing the counts or contents.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Aspire Conventions

- **PASS** In Continuum Engine's Aspire conventions, Aspire client integration packages are preferred over raw library references.
  - The evidence states a preference for Aspire client integration packages over raw library references and the claim preserves that preference without strengthening it to a must.
- **PASS** In Continuum Engine, ResourceNames lives in Continuum.ServiceDefaults.
  - The evidence states that ResourceNames lives in Continuum.ServiceDefaults and the claim asserts only that location, separating it from the parenthetical AppHost detail.
- **PASS** In Continuum Engine, the AppHost references Continuum.ServiceDefaults with IsAspireProjectResource="false".
  - The evidence parenthetical states the ServiceDefaults reference by AppHost with IsAspireProjectResource set to false and the claim asserts exactly that reference configuration.
- **PASS** In Continuum Engine, test fixtures extend AspireFixture.
  - The evidence states that test fixtures extend AspireFixture and the claim asserts only that inheritance, separating it from the WaitForResourceHealthyAsync requirement.
- **PASS** In Continuum Engine, test fixtures must use WaitForResourceHealthyAsync before creating clients.
  - The evidence in the Coding Rules states that test fixtures use WaitForResourceHealthyAsync before creating clients and the claim renders that prescribed ordering as a must without adding a new condition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence directly gives the instruction to follow existing patterns and the claim restates it without adding strength or content.
- **PASS** In Continuum Engine, code should have no comments unless they explain non-obvious behavior.
  - The evidence directly states no comments unless they explain non-obvious behavior and the claim preserves that condition.
- **PASS** In Continuum Engine, code should use primary constructors where the codebase does.
  - The evidence directly states to use primary constructors where the codebase does and the claim preserves the qualifier.
- **PASS** In Continuum Engine, ConfigureAwait(false) should be used in Core/ only.
  - The evidence restricts ConfigureAwait(false) to Core/ only and the claim restates that restriction without adding scope.
- **PASS** In Continuum Engine, comments should be simple, succinct, and only when needed.
  - The evidence directly gives the comment style as simple, succinct, and only when needed and the claim restates it.
- **PASS** In Continuum Engine, a comment should be one line unless one line genuinely will not do.
  - The evidence directly states one line unless one line genuinely will not do and the claim preserves the exception.
- **PASS** In Continuum Engine, a <summary> is usually enough for a comment.
  - The evidence directly states a summary is usually enough and the claim preserves the usually qualifier.
- **PASS** In Continuum Engine, <remarks> should be used only for a trap that will cost someone an afternoon.
  - The evidence directly restricts remarks to a trap costing an afternoon and the claim preserves that restriction.
- **PASS** In Continuum Engine, code comments should contain no history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence directly prohibits history examples in code and the claim lists those same examples without generalising beyond them.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not code comments' job.
  - The evidence states history is git's and the journal's job under a no-history-in-code heading and the claim restates that allocation.
- **PASS** In Continuum Engine, code comments should not contain rationale essays, restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence directly prohibits restating the design doc, re-arguing decisions, and explaining rename effects and the claim preserves them.
- **PASS** In Continuum Engine, the doc should be linked if the reader needs it, instead of writing a rationale essay in a comment.
  - The evidence directly says to link the doc if the reader needs it under the no-rationale-essays heading and the claim preserves that alternative.
- **PASS** In Continuum Engine, comments should describe the trap, not the code; if the line reads plainly, say nothing.
  - The evidence directly says comment the trap not the code and say nothing if the line reads plainly and the claim preserves both parts of that rule.
- **PASS** In Continuum Engine, eight lines of doc comment on a const string is always wrong.
  - The evidence directly states eight lines of doc comment on a const string is always wrong and the claim preserves always.
- **PASS** In Continuum Engine, if a comment is longer than the thing it describes, the comment should be cut or moved to a doc.
  - The evidence directly says cut or move a comment longer than what it describes and the claim preserves that condition and alternatives.
- **PASS** In Continuum Engine, braces must always be used and never omitted; single-line uses `if (condition) { statement; }` and multi-line puts braces on separate lines.
  - The evidence directly gives always use braces, the single-line form, and braces on separate lines for multi-line code and the claim preserves all three parts of the one brace-formatting rule.
- **PASS** In Continuum Engine, ILogger<T> is always the first constructor or method parameter.
  - The evidence directly states ILogger<T> is always the first constructor/method parameter and the claim preserves that position and scope.
- **PASS** In Continuum Engine, SQL `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence directly places the specified SQL fields directly above the first method using them and the claim restates that placement.
- **PASS** In Continuum Engine, SQL INSERT/UPDATE statements should use one column per line for clean diffs.
  - The evidence directly gives one column per line in INSERT/UPDATE for clean diffs and the claim preserves both the rule and its reason.
- **PASS** In Continuum Engine, explicit anonymous types should be used for Dapper binding; records/DTOs should never be passed directly.
  - The evidence directly requires explicit anonymous types for Dapper binding and prohibits passing records/DTOs directly and the claim preserves both sides.
- **PASS** In Continuum Engine, JSONB constructor parameters should be named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence directly gives the {Property}Json name, string? type, and Dapper mapping purpose and the claim preserves all three.
- **PASS** In Continuum Engine, computed typed properties deserialize once at construction.
  - The evidence directly states computed typed properties deserialize once at construction, describing how the JSONB pattern is built.
- **PASS** In Continuum Engine, JSONB SQL aliases follow the pattern `metadata AS MetadataJson`.
  - The evidence directly gives SQL aliases as metadata AS MetadataJson and the claim restates that alias pattern.
- **PASS** In Continuum Engine, JSONB writes bind back to the column name.
  - The evidence directly states writes bind back to the column name and the claim preserves that JSONB write rule.
- **PASS** In Continuum Engine, the repo never touches System.Text.Json.
  - The evidence directly states the repo never touches System.Text.Json and the claim preserves that prohibition.
- **PASS** In Continuum Engine, cache logic should be extracted into reusable static helpers with `<T>`.
  - The evidence directly says extract cache into reusable static helpers with <T> and the claim preserves those qualifiers.
- **PASS** In Continuum Engine, cache operations are best-effort: return null on read failure, swallow write failure, and log warnings.
  - The evidence directly defines best-effort cache handling as null on read failure, swallowing write failure, and logging warnings and the claim preserves all three.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, exceptions must never be swallowed.
  - The evidence states 'Never swallow exceptions' and the claim asserts only that prohibition for Continuum Engine, which is sound.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence states API errors return RFC 9457 Problem Details and the claim asserts only that requirement for Continuum Engine, which is sound.
- **FAIL** In Continuum Engine, a worker failure must mark the step FAILED in Postgres and emit an error category, not a stack trace. — not atomic
  - The evidence gives two distinct worker-failure actions and the claim bundles marking the step FAILED in Postgres and emitting an error category instead of a stack trace into one claim.
- **PASS** In Continuum Engine, a worker failure emits an error category, not a stack trace.
  - The evidence includes emitting an error category rather than a stack trace on worker failure and the claim asserts only that part, which is sound.
- **PASS** In Continuum Engine, no sensitive data may appear in logs or event payloads.
  - The evidence states no sensitive data in logs or event payloads and the claim asserts only that prohibition for Continuum Engine, which is sound.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires EnsureSuccessStatusCode() or checking IsSuccessStatusCode for all HttpClient calls and the claim asserts only that requirement, which is sound.
- **PASS** In Continuum Engine, silent success on a 500 response inside Temporal activities is a correctness bug.
  - The evidence states silent success on 500 inside Temporal activities is a correctness bug and the claim asserts only that classification for Continuum Engine, which is sound.

