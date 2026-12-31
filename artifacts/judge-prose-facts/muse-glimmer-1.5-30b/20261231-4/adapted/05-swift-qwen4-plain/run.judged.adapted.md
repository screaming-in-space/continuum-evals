# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence states the definition verbatim, with no addition.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it.
  - The evidence says that framing invites such a system, and the claim reproduces that effect without adding a subject or certainty.
- **PASS** A memory store must never become a system that decides what is good for you and does it.
  - The evidence says such a system is exactly what a memory store must not become, which supports the stated prohibition.
- **PASS** The Hippocratic model fits better than Asimov's laws for the Context Store.
  - In the section the Hippocratic model is presented as fitting better than the preceding Asimov model for the Context Store laws.
- **PASS** Primum non nocere is a restraint.
  - The evidence explicitly characterises primum non nocere as a restraint.
- **PASS** The four Context Store laws are restraints.
  - The second clause of the evidence explicitly says restraint is what these four laws are.
- **PASS** None of the four Context Store laws tells the store to pursue truth, promote good claims, or suppress bad ones.
  - The evidence states none of the laws tells the store to pursue truth, promote good claims, or suppress bad ones.
- **FAIL** Every one of the four Context Store laws is a prohibition, stated as: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — wrong kind (should be Rule)
  - The evidence states every law is a prohibition and gives the quoted wording, although the four laws are condensed into three sentences.
- **PASS** The first Context Store law prohibits destroying information.
  - In order, the first prohibition sentence is 'Do not destroy it', corresponding to deletion in the following list.
- **PASS** The second Context Store law prohibits making information unreachable.
  - In order, the second prohibition sentence is 'Do not make it unreachable', corresponding to burial in the following list.
- **PASS** The third Context Store law prohibits letting information go unchallengeable.
  - In order, the third prohibition sentence is 'Do not let it go unchallengeable', corresponding to silencing in the following list.
- **PASS** The fourth Context Store law prohibits obscuring where information came from.
  - In order, the fourth prohibition sentence is 'Do not obscure where it came from', corresponding to laundering in the following list.
- **PASS** The four Context Store laws are a single obligation applied to the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence states the four laws are that single obligation applied to deletion, burial, silencing and laundering.
- **PASS** A store that only ever refrains is one that can be corrected.
  - The evidence states a store that only ever refrains is one that can be corrected.
- **PASS** A store that acts on its own judgement of what is true is one that has to be right.
  - The evidence states a store that acts on its own judgement of what is true is one that has to be right.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence states an earlier draft said simply 'first, lose nothing'.
- **PASS** The "first, lose nothing" principle was rejected because it is unachievable, and unachievable principles are the ones that get quietly abandoned.
  - The section presents the earlier draft as unachievable and unachievable principles as ones quietly abandoned, supporting its rejection on that ground.
- **FAIL** The Context Store loses things constantly and by necessity. — wrong kind (should be Behaviour)
  - The evidence states the system loses things constantly and by necessity, describing ongoing behaviour rather than a dated status.
- **PASS** The Context Store loses things because a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - The evidence lists the context budget, retention windows and erasure requests as the mechanisms causing loss.
- **PASS** A principle that the Context Store necessarily violates — through context budgets, retention windows, and erasure requests — is a principle nobody can act on.
  - The evidence states a principle violated by all those necessary losses is one nobody can act on.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence explicitly states primum non nocere is not a prohibition on harm.
- **PASS** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm.
  - The evidence gives surgeons cutting people open as the example following the statement that primum non nocere is not a ban on harm.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence defines it as a priority ordering and thumb on the scale against intervention, not a ban.
- **PASS** The four Context Store laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence says the four laws should be read the same way, as strong prohibitions with a defined resolution when they collide.
- **PASS** "Do no harm" gives no guidance when every option harms and there is no null action.
  - The evidence states 'do no harm' gives no guidance when every option harms and there is no null action.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The preceding sentence defines the trolley situation and the evidence states this system has trolley cases.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The honest problem with spirit clauses

- **PASS** The "Don't be evil" motto went from being a motto, to being decorative, to being quietly removed.
  - The quoted sentence states exactly the motto-to-decorative-to-removed progression the claim asserts.
- **FAIL** A spirit clause with no teeth is worse than none because it provides cover: the existence of the principle gets cited as evidence of compliance with it. — wrong kind (should be Behaviour)
  - The evidence states the comparative judgement and its cover explanation, which describes the clause's effect rather than a choice made.
- **FAIL** Law Zero has two defences, and neither makes Law Zero well-defined. — wrong kind (should be Design)
  - The evidence gives both the number of defences and that neither makes Law Zero well-defined, describing its components and effect.
- **PASS** Law Zero's first defence is that the test is concrete and must be answered out loud.
  - The evidence identifies the first defence and its concrete, out-loud test, without adding anything in the claim.
- **FAIL** Law Zero's concrete test is not "does this comply" but "does this leave the reader better informed." — wrong kind (should be Definition)
  - The evidence defines the test by contrasting 'does this comply' with 'does this leave the reader better informed.'
- **PASS** Law Zero's first defence must be written down in the journal entry or the PR, where it can be disagreed with later.
  - The evidence states the answer is written in the journal entry or PR where it can later be disagreed with, matching the claim's requirement.
- **PASS** Law Zero's second defence, the part that does real work, is that the reasoning is itself a claim.
  - The evidence identifies the second defence as the reasoning itself being a claim and calls it the part that does real work.
- **FAIL** Discretionary decisions made under Law Zero are recorded, and those records are subject to the Four Laws like anything else: preserved, reachable, contestable, attributed. — wrong kind (should be Design)
  - The evidence states decisions are recorded and records are subject to the Four Laws as preserved, reachable, contestable and attributed, describing how the system works.
- **FAIL** A redefinition of "better informed" cannot happen quietly because discretionary decisions under Law Zero are recorded and those records are subject to the Four Laws. — unsupported, unfaithful
  - The quoted evidence supports only that a redefinition cannot happen quietly, not the added because-clause about recording and the Four Laws.
- **FAIL** Under Law Zero, a redefinition of "better informed" has to be written, cannot be deleted, the old definition stays queryable beside the new one, and both carry the name of whoever wrote them. — not atomic
  - The evidence lists all four consequences of a redefinition, but they are several distinct properties rather than one answer.
- **FAIL** Law Zero's second defence does not prevent redefinition. — wrong kind (should be Behaviour)
  - The evidence states that the defence does not prevent redefinition, describing its effect rather than a present-tense status marker.
- **PASS** Law Zero's second defence makes redefinition an event.
  - The evidence states it makes redefinition an event, and the claim correctly resolves the pronoun to the second defence.
- **FAIL** Making redefinition an event is the same move as decay-as-a-view and supersede-not-delete: the system does not try to be incorruptible, it tries to make corruption leave a mark. — not atomic
  - The evidence gives both the analogy to decay-as-a-view and supersede-not-delete and the system's aim, which are distinct assertions bundled together.
- **FAIL** The system does not try to be incorruptible; it tries to make corruption leave a mark. — wrong kind (should be Purpose)
  - The evidence states the system's aim is not incorruptibility but making corruption leave a mark, which is a purpose rather than a structural design detail.
- **FAIL** The residual weakness in Law Zero's approach is real and should not be dressed up. — not atomic
  - The evidence says the residual is real and should not be dressed up, combining a factual assessment with a separate presentation instruction.
- **PASS** Converting "define good" into "make definitional drift visible and contestable" is a genuine reduction of an unsolvable problem to a tractable one.
  - The evidence states the conversion is a genuine reduction of an unsolvable problem to a tractable one, matching the claim without adding a choice.
- **PASS** Law Zero's conversion of "define good" into making definitional drift visible and contestable is not a solution.
  - The evidence states it is not a solution, and the claim correctly expands the pronoun to the conversion described in the sentence.
- **FAIL** Someone who controls the code can stop recording, and at that point no internal mechanism helps at all. — wrong kind (should be Behaviour)
  - The evidence states someone controlling the code can stop recording and then no internal mechanism helps, describing a capability and its effect.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the First Law of the Context Store, no claim may be destroyed or altered.
  - The evidence states that no claim may be destroyed or altered and the claim restates that prohibition under the First Law without adding or strengthening anything.
- **PASS** Under the First Law of the Context Store, a claim may only be superseded by another claim.
  - The evidence states a claim may only be superseded by another claim and the claim restates only that part of the sentence without adding anything.
- **PASS** Under the First Law of the Context Store, a superseded claim remains queryable forever.
  - The evidence states the superseded claim remains queryable forever and the claim restates exactly that guarantee.
- **PASS** In the Context Store, everything else depends on the record existing.
  - The evidence states everything else depends on the record existing and the claim restates that dependency in the Context Store context without adding a qualifier.
- **PASS** The First Law of the Context Store is enforced by an append-only context_lineage, defined in 012_create-context-lineage.sql.
  - The evidence table pairs append-only context_lineage with the cited creation file under Enforced by and the claim restates that enforcement and location.
- **PASS** Under the First Law of the Context Store, re-ingest uses supersede-and-insert and never updates in place, implemented in ContextRepo.ReplaceSourceAsync.
  - The evidence table pairs supersede-and-insert on re-ingest, never update-in-place, with ContextRepo.ReplaceSourceAsync and the claim restates that rule and location.
- **PASS** Under the First Law of the Context Store, decay is computed at query time and never written back, as described in 04_ACTIVATION B_i.
  - The evidence table pairs decay computed at query time and never written back with 04_ACTIVATION B_i and the claim restates that rule and source.
- **PASS** Under the First Law of the Context Store, there is no DELETE path outside the GDPR user cascade, enforced in IContextRepo.
  - The evidence table pairs no DELETE path outside the GDPR user cascade with IContextRepo and the claim restates that prohibition and location.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** Under the Fourth Law of the Context Store, every claim carries immutable provenance.
  - The evidence states every claim carries immutable provenance as part of the Fourth Law and the claim restates that requirement without addition.
- **PASS** Under the Fourth Law of the Context Store, every retrieval decision is explainable.
  - The evidence states every retrieval decision is explainable and the claim restates that second requirement under the Fourth Law without addition.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence says without this there is no way to audit whether the first three held and the claim unpacks this as immutable provenance and explainable decisions for the first three Context Store laws.
- **PASS** In the Context Store, context_lineage records who, where, how and when, in append-only fashion.
  - The evidence states context_lineage records who, where, how and when in append-only fashion and the claim restates that description exactly.
- **PASS** The context_lineage table is created by 012_create-context-lineage.sql.
  - The evidence places context_lineage in 012_create-context-lineage.sql and the claim restates that file as creating the context_lineage table.
- **PASS** In the Context Store, there is no anonymous path; every write produces a lineage row.
  - The evidence states there is no anonymous path and every write produces a lineage row and the claim restates that paired rule without addition.
- **PASS** In the Context Store, ReplaceSourceAsync and CreateLineageAsync ensure that every write produces a lineage row.
  - The evidence lists ReplaceSourceAsync and CreateLineageAsync as the where for every write producing a lineage row and the claim restates those methods as ensuring that outcome.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence states ActivationTrace returns the full decomposition for every candidate scored and the claim restates that behaviour exactly.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence states why something was not retrieved is answerable, not just why it was, and the claim restates that capability exactly.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded answer why something was not retrieved.
  - The evidence lists ActivationTrace.Retrieved and ValidityExcluded as the where for answerability about non-retrieval and the claim restates those fields as providing that answer.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states only that Asimov's laws are remembered through failure stories, which is a present factual observation rather than a definition of a term.
- **FAIL** The failure modes of the Context Store's laws should be written down rather than discovered, because the laws will fail. — wrong kind (should be Rule)
  - The evidence prescribes writing failure modes down rather than discovering them because the laws will fail, which is a normative prescription, not a statement of intended future subject behaviour.
- **FAIL** The Context Store's laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The evidence describes a limitation on what the laws can do to the store, not a must or must-never prescription.
- **PASS** If every claim in the Context Store is wrong, the laws preserve that wrongness faithfully and explain it beautifully.
  - The evidence directly states that wrong claims are preserved faithfully and explained beautifully, matching the claim's conditional behaviour.
- **FAIL** The Context Store's laws do not prevent burial of true claims. — wrong kind (should be Behaviour)
  - The evidence states the laws do not prevent burial and ties reachability to a true claim, describing a behavioural limitation rather than a prescription.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence directly states reachability guarantees findability rather than being found for a true claim.
- **PASS** Ten thousand false claims can bury one true claim without breaking a single one of the Context Store's laws.
  - The evidence directly states ten thousand false claims can bury one true claim without breaking a single law.
- **FAIL** Independence-weighted corroboration (R3) blunts the burial problem but does not solve it. — wrong kind (should be Behaviour)
  - The evidence states R3 blunts but does not solve the burial problem, describing what R3 does rather than a temporal status marker.
- **PASS** The Context Store's laws are enforced by code the operator controls.
  - The evidence states the laws are enforced by operator-controlled code, describing how enforcement is built and depends on control.
- **FAIL** A sufficiently determined operator can edit the enforcement of the Context Store's laws. — wrong kind (should be Behaviour)
  - The evidence states a sufficiently determined operator edits the enforcement, a capability or behaviour, not a must or must-never rule.
- **FAIL** The Context Store's laws are only as strong as the audit trail the Fourth Law produces. — wrong kind (should be Design)
  - The evidence states the laws depend on the strength of the Fourth Law audit trail, describing a dependency rather than a prescription.
- **PASS** An operator who can change the code can change the audit.
  - The evidence directly states an operator who can change the code can change the audit.
- **FAIL** The Context Store's laws are deliberately silent on truth. — wrong kind (should be Behaviour)
  - The evidence describes the laws' scope as deliberately silent on truth, a behavioural limitation rather than a must or must-never prescription.
- **FAIL** The Context Store will keep, surface, and let a false claim like 'the Earth is flat' be contested, exactly as it would for any other claim. — unfaithful
  - The evidence gives the Earth-is-flat example without labelling it false, so the claim adds an unstated truth-value certainty while otherwise matching keep, surface and contest behaviour.
- **FAIL** The Context Store's laws will not let a false claim become the only retrievable claim, or let contrary evidence be deleted, hidden, or stripped of attribution. — unfaithful, not atomic
  - The evidence prohibits the claim becoming solely retrievable and contrary evidence being deleted, hidden or stripped, but does not label the example claim false and the claim combines two distinct protections.
- **FAIL** The protection the Context Store's laws provide is weaker than one would like, and it is the whole of the protection. — not atomic
  - The evidence makes two distinct assessments, that the protection is the whole protection and that it is weaker than desired, concerning the present protection rather than one single fact.
- **PASS** The Context Store's current protection is achievable, unlike the stronger version which is not.
  - The evidence states the described protection is achievable while the stronger version is not, a present feasibility assessment.
- **FAIL** The real risk lives in the gap between the four laws of the Context Store, because every failure is a case the rules do not reach. — unfaithful, wrong kind (should be Status)
  - The evidence locates real risk in the gap and says every failure above is unreached by the rules, so the claim overgeneralises 'above' to every failure while stating a present risk assessment rather than design.
- **FAIL** Under the Context Store's laws, burial, misleading order, and unreadable provenance are all legal. — wrong kind (should be Rule)
  - The evidence states burial, misleading order and unreadable provenance are legal, defining what is permitted under the laws rather than merely a temporal status.
- **FAIL** Law Zero governs the gap between the four laws of the Context Store. — wrong kind (should be Purpose)
  - The evidence assigns Law Zero governance of the gap, stating its function or scope rather than a structural part or dependency.
- **FAIL** Law Zero is stated first and cannot be delegated to the code because it governs the gap between the four laws, which is the territory the other laws do not reach. — not atomic, wrong kind (should be Rule)
  - The evidence gives two distinct consequences, first placement and non-delegation, with a governing-gap reason, so the claim bundles two properties and is not a single choice between alternatives.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **FAIL** The Four Laws treat all content in the Context Store as if it were equally replaceable, even though not everything in the store is equally replaceable. — wrong kind (should be Behaviour)
  - The quoted sentence states both that replaceability is not uniform and that the Four Laws treat it as if it were, so the claim is supported and faithful, though its Status kind misses that it describes how the laws treat content.
- **PASS** In the Context Store, entries and corpus chunked from an ingested document are an example of Derived content.
  - The table row directly gives entries and corpus chunked from an ingested document as the Derived example.
- **PASS** In the Context Store, Derived content is reproducible by re-ingesting the document.
  - The Derived row says reproducible is yes by re-ingesting the document, matching the claim.
- **PASS** In the Context Store, a claim extracted from a conversation or a directly typed assertion are examples of Witnessed content.
  - The Witnessed row directly lists a claim extracted from a conversation and a directly typed assertion as examples.
- **PASS** In the Context Store, Witnessed content is not reproducible because the moment happened once.
  - The Witnessed row says not reproducible because the moment happened once, matching the claim.
- **PASS** In the Context Store, adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong" are examples of Adjudicated content.
  - The Adjudicated row directly lists all four quoted adjudications as examples.
- **PASS** In the Context Store, Adjudicated content is never reproducible because it is human judgement.
  - The Adjudicated row says never reproducible because it is human judgement, matching the claim.
- **FAIL** In the Context Store, Derived content is cheap. — wrong kind (should be Behaviour)
  - The sentence 'Derived content is cheap' directly supports the claim, but cheapness is a general property rather than a time-marked status.
- **PASS** In the Context Store, Derived content should be purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The sentence gives purge-and-rebuild for chunking improvements, extraction changes, and bad ingests, and the should be able to freely wording supports a should-rule paraphrase.
- **FAIL** In the Context Store, Adjudications are the opposite of Derived content: they are not cheap and not freely purged. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The quoted fragment only says adjudications are the opposite, without stating the added specifics that they are not cheap and not freely purged, and it is a contrast of properties rather than a definition.
- **PASS** In the Context Store, Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The quoted sentence directly says adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
- **PASS** In the Context Store, nothing regenerates Adjudications.
  - The quoted sentence directly says nothing regenerates them, matching the claim.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The quoted sentence directly states the purge risk from co-locating adjudications, but the claim states a consequence rather than a must or should prescription.
- **PASS** In the Context Store, Adjudications live in a separate table called `context_adjudications`.
  - The closing sentence says they live apart in context_adjudications, supporting a separate table named that.
- **PASS** In the Context Store, the `context_adjudications` table is append-only.
  - The closing sentence explicitly describes context_adjudications as append-only.
- **PASS** In the Context Store, the `context_adjudications` table is outside the purge path.
  - The closing sentence explicitly places context_adjudications outside the purge path.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **PASS** In the Context Store's Tier 1 enforcement, making violations structurally impossible is cheaper and stronger than any check.
  - The Tier 1 heading and the quoted comparison support the claim that making violations structurally impossible is cheaper and stronger than any check, with no added qualifier or certainty.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The quoted sentence directly states that IContextRepo exposes no delete outside the GDPR cascade, exactly as the claim asserts.
- **PASS** The First Law cannot be violated through IContextRepo because IContextRepo has no method that deletes outside the GDPR cascade.
  - The quoted sentence states the First Law cannot be violated through the repository for lack of a method, and the preceding sentence supplies the outside-the-GDPR-cascade scope the claim uses.
- **PASS** Recall returns RecallResult, never a bare IReadOnlyList<ContextEntry>.
  - The quoted sentence directly states Recall returns RecallResult and never a bare IReadOnlyList<ContextEntry>, exactly as the claim asserts.
- **PASS** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about.
  - The quoted sentence directly states entries cannot be obtained without holding OmittedForBudget and the deficit flags because disclosure is attached to the disclosed thing, exactly as the claim asserts.
- **PASS** Scoring returns ActivationTrace, never a bare double.
  - The quoted sentence directly states Scoring returns ActivationTrace and never a bare double, exactly as the claim asserts.
- **PASS** In the Context Store, an unexplainable ranking is not representable.
  - The quoted sentence directly states an unexplainable ranking is not representable, and the claim merely places that statement in the Context Store context supplied by the section.
- **PASS** ContextLineage is init-only.
  - The quoted sentence directly states ContextLineage is init-only, exactly as the claim asserts.
- **PASS** For ContextLineage, append-only is a property of the type, not a convention.
  - The quoted sentence directly states append-only is a property of the type rather than a convention, and the preceding sentence supplies ContextLineage as that type.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** "Ethics linter" is the wrong name for the Tier 2 enforcement tool because the name matters, implying the tool should be framed as a laws analyzer, not a morality linter. — unsupported, unfaithful
  - The quoted sentence says the name matters and 'ethics linter' is wrong, but it does not state the laws-analyzer alternative or the Tier 2 enforcement framing that the claim adds.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The evidence states the definition directly: a linter does not determine correctness and detects patterns known to precede defects.
- **PASS** A linter's detection is heuristic, false-positive-prone, and suppressible.
  - The evidence gives the three detection characteristics verbatim in context, and the claim attributes them to a linter without adding a qualifier.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The evidence describes what a linter says and does not say, which is behaviour rather than a must or must-never prescription.
- **PASS** The linter's epistemic posture is considered exactly the right one for the Context Store's enforcement.
  - The evidence calls this exactly the right epistemic posture here, and the claim preserves that judgement in the enforcement context.
- **PASS** Continuum.Analyzers checks for Law violations rather than virtue.
  - The evidence introduces Continuum.Analyzers as checking Law violations rather than virtue, matching the claim exactly.
- **PASS** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, which violates the First Law.
  - The table row gives CTX0001, the DELETE pattern, and the First Law, matching the claim without addition.
- **PASS** Diagnostic CTX0002 detects an UPDATE against context_lineage, which is append-only, violating the First Law.
  - The table row gives CTX0002, the UPDATE against append-only context_lineage, and the First Law, matching the claim.
- **PASS** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, which violates the First Law.
  - The table row gives CTX0003, the decayed or computed activation value written to a column, and the First Law, matching the claim.
- **PASS** Diagnostic CTX0004 detects activation computed without a floor term, which violates the Second Law.
  - The table row gives CTX0004, activation computed without a floor term, and the Second Law, matching the claim.
- **PASS** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern violating the Second Law.
  - The table row gives CTX0005, candidate filtering before scoring as the cascade anti-pattern, and the Second Law, matching the claim.
- **PASS** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, which violates the Third and Zero Laws.
  - The table row gives CTX0006, RecallResult consumed for .Included alone with disclosure fields discarded, and Third / Zero, matching the claim.
- **PASS** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, which violates the Third Law.
  - The table row gives CTX0007, rendering an entry without its ConcretenessDeficit flags, and the Third Law, matching the claim.
- **PASS** Diagnostic CTX0008 detects a write path producing no lineage row, which violates the Fourth Law.
  - The table row gives CTX0008, a write path producing no lineage row, and the Fourth Law, matching the claim.
- **PASS** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically in the Context Store.
  - The evidence calls CTX0006 the one closest to catching a Law Zero violation mechanically, matching the claim.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making mechanical detection important. — unfaithful, not standalone
  - The evidence supports that a disclosure does nothing if callers drop it, but it does not explicitly state that this makes mechanical detection important, and 'the disclosure' is not identified fully on its own.

**Missed**
- Claiming to encode morality would let whoever controls the encoding control what counts as moral, presented as the redefinition attack now shipped as a NuGet package with build-error authority.
- The eight CTX diagnostics are presented as candidate diagnostics, not as established diagnostics.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In the Context Store threat model, it is worth being explicit about which parties are currently hard to tamper with because the answer is changing.
  - The evidence states it is worth being explicit about hard-to-tamper parties because the answer is changing, matching the claim's purpose and reason.
- **PASS** Today, the reasoner is a partial check in the Context Store threat model.
  - The evidence explicitly states today the reasoner is a partial check, matching the claim including its today qualifier.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly states a hosted frontier model is a party the operator cannot silently modify.
- **PASS** If the store is captured but the model is not, the model can notice by declining to assert what the retrieval does not support, or by flagging that a context looks one-sided.
  - The evidence gives the same captured-store condition and the two ways the model can notice.
- **PASS** The separation of powers when the store is captured but the model is not is genuine, if accidental.
  - The evidence calls the separation genuine if accidental, and the preceding sentence supplies the captured-store condition the claim spells out.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence says it is temporary, and the claim resolves that pronoun to the reasoner being a partial check.
- **FAIL** Local models are already viable for the reasoner role, with LM Studio as the default provider, and will only get easier to run well. — not atomic
  - The claim bundles current viability, LM Studio as default provider, and future ease of running well, which answer different questions.
- **FAIL** LM Studio is the default provider for local models in the Context Store. — wrong kind (should be Design)
  - The evidence states LM Studio is the default provider in the local-models sentence, but the claim states a provider configuration rather than defining a term.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence lists fine-tuning, system-prompting, and weight-editing as ways a local model can be made to confabulate on command.
- **PASS** When a locally-run model is manipulated, the operator controls both the record and the reasoner, and the separation of powers is gone.
  - The evidence states that at that point the operator controls both record and reasoner and the separation is gone.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The evidence directly states no safeguard may depend on model behaviour, a prohibition.
- **FAIL** If enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence states reliance on the LLM noticing evaporates when needed, but that is a factual consequence rather than a must or may-not prescription.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence calls this the strongest argument for keeping the Four Laws mechanical and in the data layer, a choice to retain that design.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make.
  - The evidence calls this the strongest argument for Law Zero being a correspondence property rather than a model judgement, a choice between alternatives.
- **PASS** In the Context Store threat model, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence chooses tamper-evidence over incorruptibility as the durable defence.
- **PASS** Two mechanisms are proposed for tamper-evidence, and neither is built.
  - The evidence states there are two mechanisms, neither built, and the heading context identifies them as tamper-evidence mechanisms.
- **PASS** The first proposed tamper-evidence mechanism is hash-chained lineage.
  - The first bullet names hash-chained lineage among the unbuilt mechanisms, so the claim's proposed first-mechanism framing is supported.
- **PASS** Each context_lineage row carries a hash of its predecessor.
  - The evidence directly states each context_lineage row carries a hash of its predecessor.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence states retroactive edits stop being silent because the chain breaks under hash-chained lineage.
- **PASS** Under hash-chained lineage, an operator can still change the audit, but not invisibly.
  - The evidence states an operator can still change the audit but not invisibly, in the hash-chained lineage bullet.
- **PASS** The second proposed tamper-evidence mechanism is model identity as provenance.
  - The second bullet names model identity as provenance among the unbuilt mechanisms, so the claim's proposed second-mechanism framing is supported.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence states AuthorKind.Agent should record which model and version asserted a claim, not merely an agent, for the unbuilt mechanism.
- **PASS** Under model identity as provenance, a model swap or fine-tune becomes a visible discontinuity, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states a model swap or fine-tune becomes a visible discontinuity and before-and-after assertions stay distinguishable rather than blending.
- **FAIL** Both tamper-evidence mechanisms are cheap additions to context_lineage, which is already append-only. — not atomic
  - The claim bundles the cheap-additions design assertion with the separate current append-only property of context_lineage, which claim 24 states on its own.
- **PASS** context_lineage is already append-only.
  - The evidence directly states context_lineage is already append-only.
- **PASS** Neither tamper-evidence mechanism prevents capture; both make capture legible afterwards.
  - The evidence directly states neither mechanism prevents capture and both make it legible afterwards.
- **FAIL** Tamper-evidence mechanisms are the only category of defence that survives the operator being the adversary because they make capture legible afterwards rather than preventing it. — unfaithful, wrong kind (should be Behaviour)
  - The evidence states these defences are the only category surviving an operator adversary, but the claim asserts that exclusivity as a fact rather than a choice between alternatives and adds a because reason the text only juxtaposes.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the item 'If it does not work end to end, it is not finished', and no other item substitutes for it.
  - The evidence states the item and that no other item substitutes, exactly as the claim asserts.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done by end-to-end exercise against real services and inspected correct results, exactly as the claim states.
- **FAIL** In Continuum Engine, 'built', 'compiles', and 'tests pass' are not considered done because done requires the change to be exercised end to end through the real path and the result inspected and confirmed correct. — unsupported, unfaithful
  - The quoted evidence gives the end-to-end definition of done but omits the assertions that built, compiles and tests pass are not done, so the claim adds unsupported content.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence states that every plan's last step is the proof, exactly as the claim states.
- **PASS** In Continuum Engine, the proof step is carried out by launching the AppHost or the Console command a user would run, or by running the integration tests that drive the real path.
  - The evidence lists launching the AppHost or Console command or running real-path integration tests, exactly as the claim states.
- **PASS** In Continuum Engine, the result of the proof step must be shown.
  - The evidence imperatively says to show the result, supporting the claim that the result must be shown.
- **PASS** In Continuum Engine, closing out a task requires updating the documentation it affects, including each touched project's README.md.
  - The evidence places updating affected documentation including each touched project's README under closing out, exactly as the claim states.
- **PASS** In Continuum Engine, closing out a task requires updating docs/arch/FINDINGS.md with what is complete.
  - The evidence says to update docs/arch/FINDINGS.md with what is complete, supporting the claim's close-out requirement in section context.
- **PASS** In Continuum Engine, closing out a task requires updating the feature's journal entry.
  - The evidence says to update the feature's journal entry, supporting the claim's close-out requirement in section context.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The evidence states there is one entry per feature per day, exactly as the claim states.
- **PASS** In Continuum Engine, the journal is at docs/journal/JOURNAL.md.
  - The evidence gives docs/journal/JOURNAL.md as the journal location, exactly as the claim states.
- **FAIL** The 'Measured, not assumed' rule was added to Continuum Engine's Definition of Done on 2026-09-25. — wrong kind (should be Status)
  - The evidence gives the 2026-09-25 addition date for Measured not assumed, making the claim a historical fact rather than a prescription.
- **PASS** In Continuum Engine, a core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence states a core critical feature has a BenchmarkDotNet benchmark of its functions under the Measured rule, supporting the claim's requirement.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark run from the Console.
  - The evidence states a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, supporting the claim's requirement.
- **PASS** In Continuum Engine, all benchmark code lives in one project: src/Core/Utilities/Continuum.Benchmarks.
  - The evidence states all benchmark code lives in one project at src/Core/Utilities/Continuum.Benchmarks, exactly as the claim states.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The evidence states the Console only parses, composes and prints, exactly as the claim states.
- **PASS** In Continuum Engine, benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark, so they can't be lost again.
  - The evidence states results are checked in to OVERVIEW.md and a RESULTS.md per benchmark so they cannot be lost again, exactly as the claim states.
- **PASS** In Continuum Engine, a benchmark run's files go to docs/benchmarks/<benchmark>/<runtime>/, for example durable-inference/vllm/.
  - The evidence gives docs/benchmarks/<benchmark>/<runtime>/ with the durable-inference/vllm/ example, exactly as the claim states.
- **PASS** In Continuum Engine, raw benchmark data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the benchmark's directory.
  - The evidence states raw data is moved to ../thread-unsafe while each RESULTS.md, summary and note stays here, supporting the claim's location contrast.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence states a benchmark may be deferred when the user asks, exactly as the claim states.
- **PASS** In Continuum Engine, a missing benchmark goes into docs/arch/FINDINGS.md, so it is never silently skipped.
  - The evidence states a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped, exactly as the claim states.
- **PASS** In Continuum Engine, a benchmark study must follow docs/benchmarks/BRIEF.md.
  - The evidence states a benchmark study follows docs/benchmarks/BRIEF.md, supporting the claim that it must follow that brief.
- **PASS** In Continuum Engine, a benchmark study requires settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The evidence lists matched settings, pinned IPs, solitary runtimes, running loggers and keeping every run, exactly as the claim's single study requirement set states.
- **PASS** In Continuum Engine, anything that touches a model must pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence lists the four LOCAL_LLM.md conditions for anything touching a model, exactly as the claim states.
- **PASS** In Continuum Engine, if a change could not be run end to end, that must be stated.
  - The evidence imperatively says to say so if it could not be run end to end, supporting the claim that this must be stated.
- **PASS** In Continuum Engine, a change that could not be run end to end must be reported as unfinished, stating what was not run, why, and what it would take.
  - The evidence says to report it as unfinished with what was not run, why and what it would take, supporting the claim in the preceding condition's context.
- **PASS** In Continuum Engine, 'most of it' must never be rounded up to 'done'.
  - The evidence states never to round most of it up to done, exactly as the claim states.
- **FAIL** In Continuum Engine, a component with no callers is not a working system. — wrong kind (should be Definition)
  - The evidence gives lack of callers as a criterion that a component is not a working system, defining what counts as a working system rather than prescribing an action.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Rejected Patterns

- **PASS** In Continuum Engine, CQRS / IUnitOfWork is rejected because the service creates the connection and transaction and passes them to repositories explicitly.
  - The evidence states the service creates the connection and transaction and passes them to repositories explicitly, and the claim accurately restates that alternative as the reason for rejecting CQRS / IUnitOfWork.
- **PASS** In Continuum Engine, Entity Framework is rejected in favour of Dapper + Npgsql for full SQL control and no ORM magic.
  - The evidence gives Dapper + Npgsql with full SQL control and no ORM magic, and the claim faithfully restates that as the chosen alternative to Entity Framework.
- **PASS** In Continuum Engine, DDD ceremony is rejected because there is one developer, and the project favours minimal abstraction and explicit code over clever code.
  - The evidence lists one developer, minimal abstraction, and explicit over clever, and the claim faithfully combines those points as the rationale for rejecting DDD ceremony.
- **PASS** In Continuum Engine, Postgres-first output reads is rejected because Redis is the fast path and Postgres is used as fallback only.
  - The evidence states Redis is the fast path and Postgres is fallback only, and the claim faithfully restates that as the reason for rejecting Postgres-first output reads.
- **PASS** In Continuum Engine, separate CancellationTokens are rejected in favour of one token per operation, avoiding WithCancellation gymnastics.
  - The evidence prescribes one token per operation and no WithCancellation gymnastics, and the claim faithfully restates that as the alternative to separate CancellationTokens.
- **PASS** In Continuum Engine, `DateTimeOffset` for `TIMESTAMPTZ` is rejected because `DateTime` aligns with Npgsql 6+ defaults.
  - The evidence states DateTime aligns with Npgsql 6+ defaults, and the claim faithfully restates that alignment as the reason for rejecting DateTimeOffset for TIMESTAMPTZ.
- **PASS** In Continuum Engine, multiple types per file is rejected because each type, including records and DTOs, gets its own file.
  - The evidence states one type per file with Records/DTOs in their own files, and the claim faithfully restates that as the replacement for multiple types per file.
- **PASS** In Continuum Engine, raw `AddStackExchangeRedis` for SignalR is rejected because it creates a duplicate `ConnectionMultiplexer`; the correct approach is `IConfigureOptions<RedisOptions>` with keyed DI resolution.
  - The evidence states raw AddStackExchangeRedis for SignalR creates a duplicate ConnectionMultiplexer and directs use of IConfigureOptions<RedisOptions> with keyed DI resolution, and the claim faithfully restates both points.
- **PASS** In Continuum Engine, `AddRedisClient` for non-Redis servers is rejected because it registers a non-keyed singleton `IConnectionMultiplexer`, so the last call wins and silently overwrites the default Redis connection.
  - The evidence states AddRedisClient registers a non-keyed singleton IConnectionMultiplexer where the last call wins and silently overwrites the default Redis connection, and the claim faithfully restates that mechanism as the reason for rejection.
- **FAIL** In Continuum Engine, non-Redis servers that speak the Redis protocol should use `AddKeyedRedisClient(name)` and be resolved via factory or `[FromKeyedServices]`. — wrong kind (should be Rule)
  - The evidence directs use of AddKeyedRedisClient(name) with resolution via factory or [FromKeyedServices] for Redis-protocol servers, and the claim faithfully restates that prescription without naming the rejected alternative.
- **PASS** In Continuum Engine, the failure mode of using `AddRedisClient` for non-Redis servers is that PubSub publishes to the wrong server with zero subscribers.
  - The evidence explicitly labels PubSub publishing to the wrong server with zero subscribers as the failure mode, and the claim faithfully restates that failure mode.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 / C# 14.0, and older frameworks must not be targeted.
  - The evidence states the .NET 10 and C# 14.0 target and forbids older frameworks, matching the claim exactly.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used for data access.
  - The evidence states Dapper and Npgsql only, matching the claim that only those are used.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - The evidence requires SQL to be parameterized and co-located and never concatenated, matching all three claim requirements.
- **PASS** In Continuum Engine, schema and seed changes are applied by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - The evidence directs schema and seed changes to the original init script CREATE or seed row, matching the claim.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The evidence explicitly says never add an update script, matching the claim.
- **PASS** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script; the dev database must be rebuilt to apply it.
  - The evidence explains DbUp journaling by name prevents re-running edited scripts and requires rebuilding the dev database, matching the claim.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - The evidence calls the dev database data disposable and dropped after extraction tests, matching the claim.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence states the init scripts alone must always build the current database, matching the claim.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and then deleted.
  - The evidence says existing update scripts get folded in and deleted, matching the claim.
- **PASS** In Continuum Engine, Temporal workflows are deterministic.
  - The evidence states Temporal workflows are deterministic, matching the claim.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The evidence states non-determinism only inside Activities, matching the claim.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - The evidence states clients never see Redis keys and only see Gateway URLs and attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence states Gateways never call inference providers, matching the claim.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence states only Workers execute inference, matching the claim.
- **PASS** In Continuum Engine, Span-based overloads are preferred for CommunityToolkit.
  - The evidence says to prefer Span-based overloads for CommunityToolkit, matching the claim.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - The CommunityToolkit evidence requires zero-copy handling with no intermediate byte arrays, matching the claim.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written in `src/Core/Utilities/Continuum.Benchmarks` when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - The evidence requires a BenchmarkDotNet benchmark in the specified project when new code touches hot or allocation-sensitive areas, matching the claim.
- **FAIL** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` are being moved to `src/Core/Utilities/Continuum.Benchmarks` as they are touched. — wrong kind (should be Intent)
  - The evidence says older suites move to the new benchmark project as they are touched, matching the claim as a planned migration.
- **PASS** In Continuum Engine benchmarks, `[MemoryDiagnoser]` and `[ShortRunJob]` are used to measure allocations empirically.
  - The evidence directs use of MemoryDiagnoser and ShortRunJob to measure allocations empirically, matching the claim.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible, matching the claim.
- **PASS** In Continuum Engine, gut feel is not accepted as evidence; only numbers are.
  - The evidence states gut feel is not evidence and numbers are, matching the claim.
- **PASS** In Continuum Engine, a parameter must never be fit on a metric that a weaker setting improves for free.
  - The evidence forbids fitting a parameter on a metric a weaker setting improves for free, matching the claim.
- **PASS** In Continuum Engine, fitting on recall alone drives the threshold until the gate stops firing, because recall rises monotonically as a retrieval threshold falls, and the headline number improves while the mechanism beneath it dies.
  - The evidence gives the monotonic recall, threshold, gate, and headline-number mechanism, matching the claim as one causal explanation.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - The evidence directs fitting on a balanced objective of recall and correct abstention, matching the claim.
- **PASS** In Continuum Engine, where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence directs applying mechanism invariants as an admissibility filter over the parameter grid rather than judging cells by eye, matching the claim.
- **PASS** On 2026-09-21 the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records the 2026-09-21 rejection of the top-scoring configuration for failing cold-start reachability by 0.08 units, matching the claim.
- **PASS** In Continuum Engine, the primary source must be read, not summarised.
  - The evidence directs reading the primary source and not summarising it, matching the claim.
- **PASS** In Continuum Engine, a search summary is not a citation.
  - The evidence states a search summary is not a citation, matching the claim.
- **FAIL** On 2026-09-21 four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after `pdftotext -layout` was installed, the re-read overturned five claims, three about the codebase's own activation spec. — not atomic, wrong kind (should be Status)
  - The evidence reports the summary-based work, extractor installation, and overturned claims, but the claim bundles several distinct historical events into one assertion.
- **PASS** In Continuum Engine, `pdftotext` is available and must be used; `curl -sk` should fetch the paper if it is not already in `docs/research/`.
  - The evidence states pdftotext is available and should be used and directs fetching the paper with curl -sk when it is not already present, matching the claim.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary and the reason is stated, so the recheck list already exists when access arrives.
  - The evidence directs marking unreadable sources as secondary with reasons so a recheck list exists, matching the claim.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - The evidence forbids quoting an example model's settings as an architecture default, matching the claim.
- **PASS** The ACT-R architecture defaults are `0.0` for `:rt`, `nil` for `:ans`, and `1.0` for `:lf`.
  - The evidence lists the architecture defaults in the same parameter order as the claim, matching the claim.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`, which differ from the architecture defaults.
  - The evidence lists the ACT-R tutorial model values and shows they differ from the architecture defaults, matching the claim.
- **FAIL** Multiple secondary sources repeat ACT-R tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Behaviour)
  - The evidence describes secondary sources repeating tutorial numbers and the resulting silent error propagation, matching the claim as a descriptive fact.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - The evidence states defaults come from the reference manual or source and never from a worked example, matching the claim.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence states an evaluation corpus may not contain documents describing the evaluation, matching the claim.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in `docs/research/memory/` overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - The evidence describes the contamination mechanism and invisible inflation and also gives a separate 8-point session example, so the claim bundles distinct general and specific assertions.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
  - The evidence states hand-maintained exclusion lists do not work because the contaminating document is always written after the list, matching the claim.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence directs enforcing the exclusion in code by failing the run when a corpus section mentions an arm or probe identifier, matching the claim.

**Missed**
- A BenchmarkDotNet benchmark must compare candidate approaches.
- The 2026-09-21 top-scoring configuration would have been judged wrong if decided as a judgement call.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > DI Extension Design

- **PASS** The Utility-layer in Continuum Engine (Core/Utilities/) is low-level, single-purpose, and uses explicit infrastructure params.
  - The evidence defines the Utility-layer in Core/Utilities/ as low-level, single-purpose, and using explicit infrastructure params, and the claim restates exactly those attributes.
- **PASS** The Service-layer in Continuum Engine (Core/Services/) is opinionated, self-contained, and owns its full dependency chain.
  - The evidence defines the Service-layer in Core/Services/ as opinionated and self-contained and owning its full dependency chain, and the claim restates exactly those attributes.
- **PASS** In Continuum Engine, Add* extensions guarantee their own dependencies.
  - The evidence states that Add* extensions guarantee their own dependencies, and the claim restates that rule with the Continuum Engine context.
- **PASS** In Continuum Engine, underlying extensions use TryAdd for registration.
  - The evidence states that underlying extensions use TryAdd, and the claim restates that in the DI registration context without adding a new condition.
- **PASS** In Continuum Engine, Service-layer extensions take IHostApplicationBuilder, not IServiceCollection.
  - The evidence states that Service-layer extensions take IHostApplicationBuilder and not IServiceCollection, and the claim restates that exclusion exactly.
- **PASS** In Continuum Engine, startup initialization must be done via IHostedService inside the extension, not via static methods in Program.cs.
  - The evidence states startup initialization via IHostedService inside the extension and not static methods in Program.cs, and the claim restates that as a rule in the coding-rules context.
- **PASS** In Continuum Engine, the lifetime of a DI extension matches the most restrictive dependency.
  - The evidence states that lifetime matches the most restrictive dependency, and the claim restates that relationship for DI extensions.
- **PASS** In Continuum Engine, the host Program.cs should be minimal: AddServiceDefaults(), one or two service extensions, and map routes.
  - The evidence lists Host Program.cs as AddServiceDefaults(), one or two service extensions, map routes, and Minimal, and the claim restates that minimal composition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Aspire Conventions

- **FAIL** In Continuum Engine's Aspire conventions, Aspire client integration packages are preferred over raw library references. — wrong kind (should be Decision)
  - The evidence says to prefer Aspire client integration packages over raw library references, and the claim restates that choice between alternatives without adding strength or scope.
- **PASS** In Continuum Engine, ResourceNames lives in Continuum.ServiceDefaults.
  - The evidence states that ResourceNames lives in Continuum.ServiceDefaults, and the claim restates only that location without adding the parenthetical reference detail.
- **PASS** In Continuum Engine, the AppHost references Continuum.ServiceDefaults with IsAspireProjectResource="false".
  - The evidence parenthetically states that the AppHost references Continuum.ServiceDefaults with IsAspireProjectResource set to false, and the claim restates only that reference detail.
- **FAIL** In Continuum Engine, test fixtures extend AspireFixture. — wrong kind (should be Design)
  - The evidence states that test fixtures extend AspireFixture, and the claim restates only that inheritance relationship without adding the separate health-check ordering.
- **FAIL** In Continuum Engine, test fixtures must use WaitForResourceHealthyAsync before creating clients. — unfaithful
  - The evidence states only that test fixtures use WaitForResourceHealthyAsync before creating clients, whereas the claim strengthens that use to a must that the quoted wording does not state.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence says to follow existing patterns and the claim restates that as a rule for Continuum Engine code without adding anything.
- **PASS** In Continuum Engine, code should have no comments unless they explain non-obvious behavior.
  - The evidence states no comments unless they explain non-obvious behavior and the claim reproduces that condition exactly.
- **PASS** In Continuum Engine, code should use primary constructors where the codebase does.
  - The evidence says to use primary constructors where the codebase does and the claim preserves that same conditional qualifier.
- **PASS** In Continuum Engine, ConfigureAwait(false) should be used in Core/ only.
  - The evidence restricts ConfigureAwait(false) to Core/ only and the claim states the same restriction.
- **PASS** In Continuum Engine, comments should be simple, succinct, and only when needed.
  - The heading requires comments to be simple, succinct, and only when needed and the claim reproduces all three qualities.
- **PASS** In Continuum Engine, a comment should be one line unless one line genuinely will not do.
  - The evidence states one line unless one line genuinely will not do and the claim says less than the full bullet without distorting it.
- **PASS** In Continuum Engine, a <summary> is usually enough for a comment.
  - The evidence says a summary is usually enough and the claim preserves the qualifier usually in the comment context.
- **PASS** In Continuum Engine, <remarks> should be used only for a trap that will cost someone an afternoon.
  - The evidence allows remarks only for a trap that will cost someone an afternoon and the claim preserves that only condition.
- **PASS** In Continuum Engine, code comments should contain no history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence prohibits history examples such as was X until a date and renamed from and the claim lists the same examples.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not code comments' job.
  - The evidence assigns history to git and the journal under the no-history heading and the claim makes that assignment explicit for code comments.
- **PASS** In Continuum Engine, code comments should not contain rationale essays, restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence prohibits rationale essays, restating the design doc, re-arguing a decision, and explaining a rename and the claim lists the same prohibitions.
- **PASS** In Continuum Engine, the doc should be linked if the reader needs it, instead of writing a rationale essay in a comment.
  - The evidence says to link the doc if the reader needs it in the rationale-essay bullet and the claim preserves that condition and contrast.
- **PASS** In Continuum Engine, comments should describe the trap, not the code; if the line reads plainly, say nothing.
  - The evidence says to comment the trap not the code and to say nothing if the line reads plainly and the claim combines those two parts of one bullet.
- **PASS** In Continuum Engine, eight lines of doc comment on a const string is always wrong.
  - The evidence states eight lines of doc comment on a const string is always wrong and the claim reproduces that statement exactly.
- **PASS** In Continuum Engine, if a comment is longer than the thing it describes, the comment should be cut or moved to a doc.
  - The evidence says to cut or move a comment longer than what it describes to a doc and the claim preserves that condition and remedy.
- **PASS** In Continuum Engine, braces must always be used and never omitted; single-line uses `if (condition) { statement; }` and multi-line puts braces on separate lines.
  - The evidence requires braces always, gives the single-line form, and puts multi-line braces on separate lines and the claim reproduces all three parts of one formatting rule.
- **PASS** In Continuum Engine, ILogger<T> is always the first constructor or method parameter.
  - The evidence states ILogger<T> is always the first constructor/method parameter and the claim reproduces that ordering rule.
- **PASS** In Continuum Engine, SQL `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence places private static readonly string SQL fields directly above the first method using them and the claim states the same placement.
- **PASS** In Continuum Engine, SQL INSERT/UPDATE statements should use one column per line for clean diffs.
  - The evidence requires one column per line in INSERT/UPDATE for clean diffs and the claim preserves both the rule and its reason.
- **PASS** In Continuum Engine, explicit anonymous types should be used for Dapper binding; records/DTOs should never be passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and forbids passing records/DTOs directly and the claim preserves both sides.
- **PASS** In Continuum Engine, JSONB constructor parameters should be named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence names JSONB constructor params {Property}Json of type string? for Dapper mapping and the claim reproduces name, type, and purpose.
- **PASS** In Continuum Engine, computed typed properties deserialize once at construction.
  - The evidence states computed typed properties deserialize once at construction and the claim describes that working mechanism without prescribing a prohibition.
- **PASS** In Continuum Engine, JSONB SQL aliases follow the pattern `metadata AS MetadataJson`.
  - The evidence gives the SQL alias example metadata AS MetadataJson and the claim states that alias pattern.
- **PASS** In Continuum Engine, JSONB writes bind back to the column name.
  - The evidence states writes bind back to column name and the claim reproduces that JSONB write rule.
- **PASS** In Continuum Engine, the repo never touches System.Text.Json.
  - The evidence states the repo never touches System.Text.Json and the claim preserves the never prohibition.
- **PASS** In Continuum Engine, cache logic should be extracted into reusable static helpers with `<T>`.
  - The evidence says to extract cache logic into reusable static helpers with <T> and the claim preserves reusability, static form, and generic parameter.
- **PASS** In Continuum Engine, cache operations are best-effort: return null on read failure, swallow write failure, and log warnings.
  - The evidence defines best-effort cache handling as null on read failure, swallowing write failure, and logging warnings and the claim lists all three.

**Missed**
- A Redis comment such as '// Redis is the fast path' above a Redis call is noise.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, exceptions must never be swallowed.
  - The evidence 'Never swallow exceptions' directly states the prohibition and the claim restates it without adding anything.
- **PASS** In Continuum Engine, API errors return RFC 9457 Problem Details.
  - The evidence states API errors return RFC 9457 Problem Details in the coding-rules list and the claim faithfully restates that required format.
- **FAIL** In Continuum Engine, a worker failure must mark the step FAILED in Postgres and emit an error category, not a stack trace. — not atomic
  - The evidence gives two distinct worker-failure duties, marking the step FAILED in Postgres and emitting an error category, so the combined claim answers two questions rather than one.
- **PASS** In Continuum Engine, a worker failure emits an error category, not a stack trace.
  - The evidence states a worker failure should emit an error category rather than a stack trace and the claim restates only that single duty.
- **PASS** In Continuum Engine, no sensitive data may appear in logs or event payloads.
  - The evidence prohibits sensitive data in logs or event payloads and the claim faithfully restates that prohibition.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires EnsureSuccessStatusCode or checking IsSuccessStatusCode for all HttpClient calls and the claim faithfully restates that requirement.
- **PASS** In Continuum Engine, silent success on a 500 response inside Temporal activities is a correctness bug.
  - The evidence labels silent success on 500 inside Temporal activities a correctness bug and the claim faithfully restates that classification.

