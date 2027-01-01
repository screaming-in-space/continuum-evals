# Judgement — 1

Extractor `swift-qwen4-35b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws are action-directing: a robot must act to prevent harm.
  - The evidence directly defines Asimov's laws as action-directing and requires a robot to act to prevent harm, which is exactly what the claim states.
- **PASS** The action-directing framing of Asimov's laws invites a system that decides what is good for you and does it.
  - The evidence says that framing invites a system that decides what is good and does it, and the claim restates that without adding unsupported content.
- **PASS** A memory store must never become a system that decides what is good for you and does it.
  - The evidence states that such a system is exactly what a memory store must not become, supporting the prohibition in the claim.
- **PASS** The Hippocratic model fits better than Asimov's laws for the Context Store.
  - The evidence says the Hippocratic model fits better, and the surrounding section makes clear this is a comparison of models for the Context Store.
- **PASS** Primum non nocere is a restraint.
  - The evidence explicitly says Primum non nocere is a restraint, which is exactly the claim.
- **PASS** The four Context Store laws are restraints.
  - The evidence says restraint is what these four are, identifying the four Context Store laws as restraints.
- **FAIL** None of the four Context Store laws tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence directly states that none of the laws tells the store to pursue truth, promote good claims, or suppress bad ones.
- **PASS** Every one of the four Context Store laws is a prohibition, stated as: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The evidence says every one is a prohibition and gives the quoted formulation the claim restates.
- **FAIL** The first Context Store law prohibits destroying information. — unsupported, unfaithful
  - The evidence gives a prohibition against destroying it, but it does not establish that this is the first law.
- **FAIL** The second Context Store law prohibits making information unreachable. — unsupported, unfaithful
  - The evidence gives a prohibition against making it unreachable, but it does not establish that this is the second law.
- **FAIL** The third Context Store law prohibits letting information go unchallengeable. — unsupported, unfaithful
  - The evidence gives a prohibition against letting it go unchallengeable, but it does not establish that this is the third law.
- **FAIL** The fourth Context Store law prohibits obscuring where information came from. — unsupported, unfaithful
  - The evidence gives a prohibition against obscuring where it came from, but it does not establish that this is the fourth law.
- **PASS** The four Context Store laws are a single obligation applied to the four ways information actually gets lost: deletion, burial, silencing, and laundering.
  - The evidence directly states that the four laws are a single obligation applied to deletion, burial, silencing, and laundering.
- **PASS** A store that only ever refrains is one that can be corrected.
  - The evidence directly says a store that only ever refrains can be corrected.
- **PASS** A store that acts on its own judgement of what is true is one that has to be right.
  - The evidence directly says a store that acts on its own judgement of truth has to be right.
- **PASS** An earlier draft of the Context Store laws said simply "first, lose nothing."
  - The evidence states that an earlier draft said simply first, lose nothing, which the claim restates for the Context Store laws.
- **FAIL** The "first, lose nothing" principle was rejected because it is unachievable, and unachievable principles are the ones that get quietly abandoned. — unsupported, unfaithful
  - The evidence says the principle is unachievable and that unachievable principles get abandoned, but it does not state that this principle was rejected.
- **PASS** The Context Store loses things constantly and by necessity.
  - The evidence directly states that this system loses things constantly and by necessity.
- **PASS** The Context Store loses things because a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - The evidence explains the system's loss by naming context budgets, retention windows, and erasure requests.
- **FAIL** A principle that the Context Store necessarily violates — through context budgets, retention windows, and erasure requests — is a principle nobody can act on. — wrong kind (should be Definition)
  - The evidence says a principle that those all violate is a principle nobody can act on, and the preceding sentence identifies those as the listed loss mechanisms.
- **PASS** Primum non nocere is not a prohibition on harm.
  - The evidence directly says Primum non nocere is not a prohibition on harm.
- **PASS** Surgeons cut people open, showing that primum non nocere is not a prohibition on harm.
  - The evidence gives the surgeon example, and the section uses it to show that Primum non nocere is not a prohibition on harm.
- **PASS** Primum non nocere is a priority ordering — a thumb on the scale against intervention, not a ban on it.
  - The evidence directly defines Primum non nocere as a priority ordering and a thumb on the scale against intervention.
- **PASS** The four Context Store laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence says the four laws should be read as strong prohibitions with a defined resolution when they collide.
- **PASS** "Do no harm" gives no guidance when every option harms and there is no null action.
  - The evidence says do no harm gives no guidance when every option harms and there is no null action, which the claim states.
- **PASS** The Context Store has trolley cases — situations where every option harms and there is no null action.
  - The evidence says the system has trolley cases, and the preceding sentence defines that situation as one where every option harms and there is no null action.

**Missed**
- The quietly abandoned failure mode of unachievable principles is described under The honest problem with spirit clauses.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The honest problem with spirit clauses

- **FAIL** The "Don't be evil" motto went from being a motto, to being decorative, to being quietly removed. — wrong kind (should be Status)
  - The evidence states the motto was first a motto, then decorative, then quietly removed, which is exactly the claim.
- **FAIL** A spirit clause with no teeth is worse than none because it provides cover: the existence of the principle gets cited as evidence of compliance with it. — wrong kind (should be Status)
  - The evidence states a toothless spirit clause is worse than none and gives the cover reason, so the claim is sound, but it is a status/evaluation rather than a decision.
- **PASS** Law Zero has two defences, and neither makes Law Zero well-defined.
  - The evidence says Law Zero has two defences and that neither makes it well-defined, matching the claim.
- **PASS** Law Zero's first defence is that the test is concrete and must be answered out loud.
  - The evidence identifies the first defence as a concrete test that must be answered out loud, matching the claim.
- **FAIL** Law Zero's concrete test is not "does this comply" but "does this leave the reader better informed." — wrong kind (should be Definition)
  - The evidence defines the concrete test as asking whether the reader is better informed rather than asking about compliance.
- **FAIL** Law Zero's first defence must be written down in the journal entry or the PR, where it can be disagreed with later. — unsupported, unfaithful
  - The evidence says the answer is written down in a journal entry or PR where it can be disagreed with later, but it does not say the first defence must be written down.
- **PASS** Law Zero's second defence, the part that does real work, is that the reasoning is itself a claim.
  - The evidence names the second defence as the reasoning being itself a claim and calls it the part that does real work.
- **PASS** Discretionary decisions made under Law Zero are recorded, and those records are subject to the Four Laws like anything else: preserved, reachable, contestable, attributed.
  - The evidence states that discretionary decisions under Law Zero are recorded and that those records are subject to the Four Laws, matching the claim.
- **FAIL** A redefinition of "better informed" cannot happen quietly because discretionary decisions under Law Zero are recorded and those records are subject to the Four Laws. — unsupported, unfaithful, wrong kind (should be Rule)
  - The quoted evidence only says a redefinition cannot happen quietly; it does not supply the reason the claim adds.
- **FAIL** Under Law Zero, a redefinition of "better informed" has to be written, cannot be deleted, the old definition stays queryable beside the new one, and both carry the name of whoever wrote them. — wrong kind (should be Rule)
  - The evidence lists the required properties of a redefinition: written, not deleted, old version queryable beside the new one, and attributed.
- **PASS** Law Zero's second defence does not prevent redefinition.
  - In context, the evidence's "That" refers to Law Zero's second defence, and it says that does not prevent redefinition.
- **PASS** Law Zero's second defence makes redefinition an event.
  - In context, the evidence says the same mechanism makes redefinition an event, matching the claim.
- **FAIL** Making redefinition an event is the same move as decay-as-a-view and supersede-not-delete: the system does not try to be incorruptible, it tries to make corruption leave a mark. — not standalone
  - The evidence supports the design comparison, but the claim's "the system" is not named in full, so it is not fully standalone.
- **FAIL** The system does not try to be incorruptible; it tries to make corruption leave a mark. — not standalone
  - The evidence supports the stated system behaviour, but the claim's subject "the system" is not named in full.
- **PASS** The residual weakness in Law Zero's approach is real and should not be dressed up.
  - The evidence says the residual is real and should not be dressed up, and the claim reasonably identifies the residual as Law Zero's residual limitation.
- **FAIL** Converting "define good" into "make definitional drift visible and contestable" is a genuine reduction of an unsolvable problem to a tractable one. — wrong kind (should be Design)
  - The evidence says the conversion is a genuine reduction from unsolvable to tractable, matching the claim, but this is a design characterization rather than a recorded decision.
- **PASS** Law Zero's conversion of "define good" into making definitional drift visible and contestable is not a solution.
  - In context, the evidence's "It" refers to the conversion, and the claim says that conversion is not a solution.
- **PASS** Someone who controls the code can stop recording, and at that point no internal mechanism helps at all.
  - The evidence states that a code controller can stop recording and that no internal mechanism helps at that point, matching the claim.

**Missed**
- Law Zero's concrete test is to be written down in the journal entry or the PR so it can be disagreed with later.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > First Law — Preservation

- **PASS** Under the First Law of the Context Store, no claim may be destroyed or altered.
  - The evidence directly states the exact prohibition the claim asserts, so the claim is sound.
- **PASS** Under the First Law of the Context Store, a claim may only be superseded by another claim.
  - The evidence states the supersession limitation and the claim faithfully states only that limitation without adding anything extra.
- **PASS** Under the First Law of the Context Store, a superseded claim remains queryable forever.
  - The evidence directly states that a superseded claim remains queryable forever, so the claim is sound.
- **FAIL** In the Context Store, everything else depends on the record existing. — not standalone
  - The evidence states the dependency on the record existing, but the claim's vague subject “everything else” is not named in full and depends on surrounding context.
- **PASS** The First Law of the Context Store is enforced by an append-only context_lineage, defined in 012_create-context-lineage.sql.
  - The table row says the law is enforced by an append-only context_lineage and identifies the SQL file where it is defined, matching the claim.
- **PASS** Under the First Law of the Context Store, re-ingest uses supersede-and-insert and never updates in place, implemented in ContextRepo.ReplaceSourceAsync.
  - The table row states that re-ingest must supersede and insert rather than update in place and names the implementing method, matching the claim.
- **PASS** Under the First Law of the Context Store, decay is computed at query time and never written back, as described in 04_ACTIVATION B_i.
  - The table row says decay is computed at query time and never written back, and points to the named activation reference, matching the claim.
- **PASS** Under the First Law of the Context Store, there is no DELETE path outside the GDPR user cascade, enforced in IContextRepo.
  - The table row says there is no DELETE path outside the GDPR user cascade and names IContextRepo as the enforcement point, matching the claim.

**Missed**
- The first law of the Context Store is named Preservation.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Fourth Law — Accountability

- **PASS** Under the Fourth Law of the Context Store, every claim carries immutable provenance.
  - The evidence directly states the Fourth Law requirement that every claim carries immutable provenance, so the claim is sound.
- **PASS** Under the Fourth Law of the Context Store, every retrieval decision is explainable.
  - The evidence directly states that every retrieval decision is explainable, so the claim is sound.
- **PASS** Without immutable provenance and explainable retrieval decisions, there is no way to audit whether the first three laws of the Context Store held.
  - The evidence says that without the preceding provenance and explainability requirements there is no way to audit the first three, which the claim correctly expands to the Context Store laws.
- **PASS** In the Context Store, context_lineage records who, where, how and when, in append-only fashion.
  - The evidence states that context_lineage records who, where, how, and when in append-only fashion, so the claim is sound.
- **FAIL** The context_lineage table is created by 012_create-context-lineage.sql. — unsupported, unfaithful
  - The evidence locates context_lineage in the named SQL file but does not explicitly say the table is created by it, so the claim adds a creation assertion.
- **PASS** In the Context Store, there is no anonymous path; every write produces a lineage row.
  - The evidence directly states the no anonymous path rule that every write produces a lineage row, so the claim is sound.
- **PASS** In the Context Store, ReplaceSourceAsync and CreateLineageAsync ensure that every write produces a lineage row.
  - The evidence lists ReplaceSourceAsync and CreateLineageAsync as the location enforcing the no anonymous path rule, so the claim reasonably attributes the guarantee to them.
- **PASS** In the Context Store, ActivationTrace returns the full decomposition for every candidate scored.
  - The evidence directly states that ActivationTrace returns the full decomposition for every scored candidate, so the claim is sound.
- **PASS** In the Context Store, why something was not retrieved is answerable, not just why it was.
  - The evidence directly states that non-retrieval is answerable as well as retrieval, so the claim is sound.
- **PASS** In the Context Store, ActivationTrace.Retrieved and ValidityExcluded answer why something was not retrieved.
  - The evidence lists ActivationTrace.Retrieved and ValidityExcluded as the place where non-retrieval answerability is provided, so the claim is sound.

**Missed**
- The Fourth Law of the Context Store is Accountability.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states exactly how Asimov's laws are chiefly remembered, so the claim is supported and faithful, but it is a present observation rather than a definition.
- **FAIL** The failure modes of the Context Store's laws should be written down rather than discovered, because the laws will fail. — wrong kind (should be Rule)
  - The evidence says the laws will fail and their failure modes should be written down, supporting the claim, but the prescriptive point is better classified as a rule than an intent.
- **PASS** The Context Store's laws cannot make the store correct.
  - The evidence directly says the laws cannot make the store correct, so the claim is sound and complete.
- **FAIL** If every claim in the Context Store is wrong, the laws preserve that wrongness faithfully and explain it beautifully. — not standalone
  - The evidence supports the conditional behavior, but the claim uses 'the laws' without naming the Context Store's laws, so it is not fully standalone.
- **PASS** The Context Store's laws do not prevent burial of true claims.
  - The evidence says the laws do not prevent burial and illustrates a true claim being buried, so the narrower claim about true claims is supported.
- **FAIL** Reachability guarantees a true claim remains findable, not that it is found. — not standalone
  - The evidence directly states the reachability guarantee, but the claim does not specify that this is the Context Store's reachability, so it is not standalone.
- **PASS** Ten thousand false claims can bury one true claim without breaking a single one of the Context Store's laws.
  - The evidence directly states that many false claims can bury one true claim without breaking a law, so the claim is supported and faithful.
- **PASS** Independence-weighted corroboration (R3) blunts the burial problem but does not solve it.
  - The evidence says R3 blunts the burial problem but does not solve it, so the claim is supported and faithful.
- **PASS** The Context Store's laws are enforced by code the operator controls.
  - The evidence directly states that the laws are enforced by operator-controlled code, so the claim is supported and faithful.
- **FAIL** A sufficiently determined operator can edit the enforcement of the Context Store's laws. — wrong kind (should be Behaviour)
  - The evidence says a sufficiently determined operator edits the enforcement, which supports the ability claim, but this is a behavior rather than a rule.
- **FAIL** The Context Store's laws are only as strong as the audit trail the Fourth Law produces. — wrong kind (should be Design)
  - The evidence directly states the dependency of the laws' strength on the Fourth Law's audit trail, so the claim is supported and faithful, but it is a design dependency rather than a rule.
- **FAIL** An operator who can change the code can change the audit. — not standalone
  - The evidence states that an operator who can change the code can change the audit, supporting the claim, but it does not specify that this is the Context Store's code and audit, so it is not standalone.
- **PASS** The Context Store's laws are deliberately silent on truth.
  - The evidence directly says the laws are deliberately silent on truth, so the claim is supported and faithful.
- **FAIL** The Context Store will keep, surface, and let a false claim like 'the Earth is flat' be contested, exactly as it would for any other claim. — unfaithful
  - The evidence describes how the store treats the Earth-is-flat assertion, but it does not label that claim as false, so the claim adds an unsupported qualifier.
- **FAIL** The Context Store's laws will not let a false claim become the only retrievable claim, or let contrary evidence be deleted, hidden, or stripped of attribution. — unsupported, unfaithful
  - The quoted evidence says the store will not let that claim become the only retrievable one, not that the laws will not let a false claim do so, so the claim changes the subject and generalizes.
- **FAIL** The protection the Context Store's laws provide is weaker than one would like, and it is the whole of the protection. — unsupported, unfaithful
  - The evidence says the protection is the whole of the protection and weaker than one would like, but the claim attributes that protection to the Context Store's laws, which the quoted evidence does not state.
- **PASS** The Context Store's current protection is achievable, unlike the stronger version which is not.
  - The evidence says the protection is achievable and the stronger version is not, so the claim is supported and faithful.
- **FAIL** The real risk lives in the gap between the four laws of the Context Store, because every failure is a case the rules do not reach. — unsupported, unfaithful
  - The evidence ties the real risk to the gap and says the failures above are cases the rules do not reach, but the claim generalizes from 'failure above' to every failure.
- **PASS** Under the Context Store's laws, burial, misleading order, and unreadable provenance are all legal.
  - The evidence explicitly says burial, misleading order, and unreadable provenance are legal, so the claim is supported and faithful.
- **PASS** Law Zero governs the gap between the four laws of the Context Store.
  - The evidence directly says the gap is the territory Law Zero governs, so the claim is supported and faithful.
- **FAIL** Law Zero is stated first and cannot be delegated to the code because it governs the gap between the four laws, which is the territory the other laws do not reach. — unsupported, unfaithful, not atomic, wrong kind (should be Design)
  - The evidence explains why Law Zero is stated first and cannot be delegated, but the claim adds that the other laws do not reach the gap, and it bundles two separate assertions together.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** The Four Laws treat all content in the Context Store as if it were equally replaceable, even though not everything in the store is equally replaceable.
  - The quoted sentence says the store is not equally replaceable and that the Four Laws treat it as if it were, which is what the claim asserts.
- **PASS** In the Context Store, entries and corpus chunked from an ingested document are an example of Derived content.
  - The table lists entries and corpus chunked from an ingested document as the example for the Derived tier.
- **PASS** In the Context Store, Derived content is reproducible by re-ingesting the document.
  - The table says Derived content is reproducible by re-ingesting the document, matching the claim.
- **PASS** In the Context Store, a claim extracted from a conversation or a directly typed assertion are examples of Witnessed content.
  - The table lists a claim extracted from a conversation and a directly typed assertion as examples of Witnessed content.
- **PASS** In the Context Store, Witnessed content is not reproducible because the moment happened once.
  - The table says Witnessed content is not reproducible because the moment happened once, which is the claim's assertion.
- **PASS** In the Context Store, adjudications such as "this supersedes that", "these two are the same", "this source is unreliable", and "this claim is wrong" are examples of Adjudicated content.
  - The table lists the four stated adjudication examples as the examples of Adjudicated content.
- **PASS** In the Context Store, Adjudicated content is never reproducible because it is human judgement.
  - The table says Adjudicated content is never reproducible because it is human judgement, matching the claim.
- **PASS** In the Context Store, Derived content is cheap.
  - The section directly states that Derived content is cheap.
- **FAIL** In the Context Store, Derived content should be purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store. — unfaithful
  - The evidence says you purge and rebuild Derived content under those conditions and should be able to do so freely, but the claim turns that into an obligation to purge and rebuild.
- **PASS** In the Context Store, Adjudications are the opposite of Derived content: they are not cheap and not freely purged.
  - The bold sentence labels Adjudications as the opposite of the immediately preceding cheap, freely purgeable Derived content, so the contrast is settled by the surrounding text.
- **PASS** In the Context Store, Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
  - The evidence directly says adjudications are the accumulated output of the neuromancer doing the one job nothing else can do.
- **PASS** In the Context Store, nothing regenerates Adjudications.
  - The evidence directly says nothing regenerates adjudications.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence directly states that storing adjudications with regenerable content makes every purge risk destroying the system's only irreplaceable thing.
- **PASS** In the Context Store, Adjudications live in a separate table called `context_adjudications`.
  - The evidence says adjudications live apart in `context_adjudications`, which supports the separate-table claim.
- **PASS** In the Context Store, the `context_adjudications` table is append-only.
  - The evidence directly describes `context_adjudications` as append-only.
- **PASS** In the Context Store, the `context_adjudications` table is outside the purge path.
  - The evidence directly describes `context_adjudications` as outside the purge path.

**Missed**
- The Context Store organizes content into three tiers—Derived, Witnessed, and Adjudicated—by what survives a rebuild.
- Derived content may be purged and rebuilt freely.
- Adjudications are the only irreplaceable thing in the Context Store.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 1 — make it structurally impossible

- **FAIL** In the Context Store's Tier 1 enforcement, making violations structurally impossible is cheaper and stronger than any check. — wrong kind (should be Design)
  - The section identifies Tier 1 as making violations structurally impossible and calls that approach cheaper and stronger than any check.
- **PASS** IContextRepo exposes no delete method outside the GDPR cascade.
  - The evidence directly states that IContextRepo exposes no delete outside the GDPR cascade.
- **FAIL** The First Law cannot be violated through IContextRepo because IContextRepo has no method that deletes outside the GDPR cascade. — wrong kind (should be Rule)
  - The section says the First Law cannot be violated through the repository because it lacks the relevant method, and the repository is IContextRepo.
- **FAIL** Recall returns RecallResult, never a bare IReadOnlyList<ContextEntry>. — wrong kind (should be Behaviour)
  - The evidence states that Recall returns RecallResult and never a bare IReadOnlyList<ContextEntry>.
- **FAIL** Entries cannot be obtained from Recall without also holding OmittedForBudget and the deficit flags, because the disclosure comes attached to the thing it discloses about. — wrong kind (should be Rule)
  - The section says entries cannot be obtained from Recall without OmittedForBudget and the deficit flags, with the attached disclosure as the reason.
- **FAIL** Scoring returns ActivationTrace, never a bare double. — wrong kind (should be Behaviour)
  - The evidence directly states that Scoring returns ActivationTrace and never a bare double.
- **PASS** In the Context Store, an unexplainable ranking is not representable.
  - The section states that an unexplainable ranking is not representable, and the title locates the material in the Context Store.
- **PASS** ContextLineage is init-only.
  - The evidence directly states that ContextLineage is init-only.
- **PASS** For ContextLineage, append-only is a property of the type, not a convention.
  - The evidence states that for ContextLineage, append-only is a type property rather than a convention.

**Missed**
- The Context Store's enforcement is organized into four tiers, strongest first.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Enforcement: four tiers, strongest first > Tier 2 — a laws analyzer, not a morality linter

- **FAIL** "Ethics linter" is the wrong name for the Tier 2 enforcement tool because the name matters, implying the tool should be framed as a laws analyzer, not a morality linter. — unsupported, unfaithful
  - The quote only says the name matters and "ethics linter" is wrong, without stating the Tier 2 tool, the laws-analyzer alternative, or the causal basis.
- **PASS** A linter does not determine correctness; it detects patterns known to precede defects.
  - The quote directly defines a linter as non-correctness-determining and as detecting defect-preceding patterns.
- **FAIL** A linter's detection is heuristic, false-positive-prone, and suppressible. — wrong kind (should be Behaviour)
  - The fragment enumerates the qualities attached to the linter's detection in the immediately preceding sentence.
- **FAIL** A linter never says the code is good; it only says that something smells. — wrong kind (should be Behaviour)
  - The quote says the linter never declares code good and only signals that something smells.
- **FAIL** The linter's epistemic posture is considered exactly the right one for the Context Store's enforcement. — unfaithful
  - The quote says the posture is exactly right here, but the claim adds "considered" and an explicit Context Store enforcement context.
- **PASS** Continuum.Analyzers checks for Law violations rather than virtue.
  - The quote states that Continuum.Analyzers checks Law violations rather than virtue.
- **FAIL** Diagnostic CTX0001 detects a DELETE against a continuum.context_* table outside the cascade, which violates the First Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0001 to that DELETE pattern and the First Law.
- **FAIL** Diagnostic CTX0002 detects an UPDATE against context_lineage, which is append-only, violating the First Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0002 to an UPDATE of append-only context_lineage and the First Law.
- **FAIL** Diagnostic CTX0003 detects a decayed or computed activation value written to a column, which violates the First Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0003 to writing decayed or computed activation values and the First Law.
- **FAIL** Diagnostic CTX0004 detects activation computed without a floor term, which violates the Second Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0004 to activation computed without a floor term and the Second Law.
- **FAIL** Diagnostic CTX0005 detects candidate filtering before scoring, which is the cascade anti-pattern violating the Second Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0005 to candidate filtering before scoring as the cascade anti-pattern and the Second Law.
- **FAIL** Diagnostic CTX0006 detects a RecallResult consumed for .Included alone with disclosure fields discarded, which violates the Third and Zero Laws. — wrong kind (should be Behaviour)
  - The table row maps CTX0006 to consuming a RecallResult for .Included alone and the Third / Zero Laws.
- **FAIL** Diagnostic CTX0007 detects rendering an entry without its ConcretenessDeficit flags, which violates the Third Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0007 to rendering without ConcretenessDeficit flags and the Third Law.
- **FAIL** Diagnostic CTX0008 detects a write path producing no lineage row, which violates the Fourth Law. — wrong kind (should be Behaviour)
  - The table row maps CTX0008 to a write path producing no lineage row and the Fourth Law.
- **FAIL** CTX0006 is the diagnostic closest to catching a Law Zero violation mechanically in the Context Store. — wrong kind (should be Status)
  - The quote says CTX0006 is the one closest to catching a Law Zero violation mechanically.
- **FAIL** The disclosure existing does nothing if every caller drops it on the floor, making mechanical detection important. — unsupported, unfaithful, not standalone
  - The quote states the disclosure-dropping problem, but it does not assert that this makes mechanical detection important.

**Missed**
- A tool that claims to encode morality lets whoever controls that encoding decide what counts as moral, a redefinition attack shipped as a NuGet package with build-error authority.
- The listed CTX0001–CTX0008 diagnostics are explicitly candidates.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** In the Context Store threat model, it is worth being explicit about which parties are currently hard to tamper with because the answer is changing.
  - The evidence states that being explicit about hard-to-tamper parties is worth doing because the answer is changing, which matches the claim.
- **PASS** Today, the reasoner is a partial check in the Context Store threat model.
  - The evidence explicitly says 'Today, the reasoner is a partial check', and the claim adds only the surrounding Context Store threat-model context.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly asserts that a hosted frontier model is a party the operator cannot silently modify.
- **PASS** If the store is captured but the model is not, the model can notice by declining to assert what the retrieval does not support, or by flagging that a context looks one-sided.
  - The evidence gives the conditional behaviour in which the model notices by declining unsupported assertions or flagging one-sided context.
- **PASS** The separation of powers when the store is captured but the model is not is genuine, if accidental.
  - The evidence calls the separation genuine if accidental, and the claim correctly identifies it with the scenario where the store is captured but the model is not.
- **PASS** The reasoner being a partial check is temporary.
  - The evidence's 'It is temporary' follows the description of the current reasoner check and accidental separation, so the claim reasonably resolves the pronoun to that current arrangement.
- **FAIL** Local models are already viable for the reasoner role, with LM Studio as the default provider, and will only get easier to run well. — not atomic
  - The evidence supports the current viability, LM Studio default, and future ease, but the claim bundles separate facts, including the provider fact that is separately captured.
- **PASS** LM Studio is the default provider for local models in the Context Store.
  - The evidence identifies LM Studio as the default provider, and the claim names that role in the Context Store context.
- **PASS** A locally-run model can be fine-tuned, system-prompted or weight-edited to confabulate on command.
  - The evidence states that a locally-run model can be fine-tuned, system-prompted, or weight-edited to confabulate on command, and the claim asserts only that.
- **FAIL** When a locally-run model is manipulated, the operator controls both the record and the reasoner, and the separation of powers is gone. — unsupported, unfaithful
  - The evidence ties loss of separation to manipulation for confabulation on command, while the claim broadens it to any manipulation of a locally-run model.
- **PASS** In the Context Store, no safeguard may depend on model behaviour.
  - The evidence is an explicit normative statement that no safeguard may depend on model behaviour.
- **FAIL** If enforcement leans on the LLM noticing, it evaporates exactly when it is needed. — wrong kind (should be Behaviour)
  - The evidence gives a conditional consequence about enforcement relying on model noticing, not a normative prohibition, so it is soundly quoted but better classified as behaviour.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for keeping the Four Laws mechanical and in the data layer.
  - The evidence says the evaporating-enforcement point is the strongest argument for keeping the Four Laws mechanical and in the data layer.
- **PASS** The fact that enforcement leaning on the LLM evaporates when needed is the strongest argument for Law Zero being a correspondence property rather than a judgement the model is asked to make.
  - The evidence says the same point is the strongest argument for Law Zero being a correspondence property rather than a model judgement.
- **PASS** In the Context Store threat model, the durable defence is tamper-evidence, not incorruptibility.
  - The evidence explicitly names tamper-evidence, not incorruptibility, as the durable defence.
- **PASS** Two mechanisms are proposed for tamper-evidence, and neither is built.
  - The evidence states that there are two mechanisms and that neither is built, supporting the claim's current status of the proposed tamper-evidence mechanisms.
- **FAIL** The first proposed tamper-evidence mechanism is hash-chained lineage. — wrong kind (should be Design)
  - The list positions hash-chained lineage as the first of the two proposed mechanisms, so the claim is supported, but it identifies a design part rather than stating an intent.
- **PASS** Each context_lineage row carries a hash of its predecessor.
  - The evidence directly states the design fact that each context_lineage row carries a hash of its predecessor.
- **PASS** Under hash-chained lineage, retroactive edits stop being silent because the chain breaks.
  - The evidence gives the behaviour that retroactive edits stop being silent because the chain breaks.
- **PASS** Under hash-chained lineage, an operator can still change the audit, but not invisibly.
  - The evidence says an operator can still change the audit but not invisibly under the hash-chained lineage mechanism.
- **FAIL** The second proposed tamper-evidence mechanism is model identity as provenance. — wrong kind (should be Design)
  - The list positions model identity as provenance as the second mechanism, so the claim is supported, but it identifies a design part rather than stating an intent.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim, not merely "an agent".
  - The evidence states that AuthorKind.Agent should record the model and version, not merely 'an agent', which is the claim.
- **PASS** Under model identity as provenance, a model swap or fine-tune becomes a visible discontinuity, and assertions from before and after stay distinguishable rather than blending together.
  - The evidence gives the effects that model swaps or fine-tunes become visible discontinuities and that prior and later assertions remain distinguishable.
- **FAIL** Both tamper-evidence mechanisms are cheap additions to context_lineage, which is already append-only. — not atomic
  - The evidence supports both mechanisms being cheap additions, but the claim also bundles the separate fact that context_lineage is already append-only.
- **PASS** context_lineage is already append-only.
  - The evidence directly states that context_lineage is already append-only.
- **PASS** Neither tamper-evidence mechanism prevents capture; both make capture legible afterwards.
  - The evidence contrasts the mechanisms' failure to prevent capture with their making capture legible afterwards.
- **PASS** Tamper-evidence mechanisms are the only category of defence that survives the operator being the adversary because they make capture legible afterwards rather than preventing it.
  - The evidence says making capture legible afterwards is the only defence category that survives an operator adversary, and the claim restates that with the non-prevention reason.

**Missed**
- When a locally-run model is fine-tuned, system-prompted, or weight-edited to confabulate on command, the operator controls both the record and the reasoner and the separation is gone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Definition of Done — above every other rule

- **PASS** In Continuum Engine, every Definition of Done — for a task, a feature, a fix, or a milestone — ends with the item 'If it does not work end to end, it is not finished', and no other item substitutes for it.
  - The evidence states that every Definition of Done ends with the end-to-end item and that no other item substitutes for it, which is exactly what the claim asserts.
- **PASS** In Continuum Engine, done means the change was exercised through the path a real user or workflow takes, against the real services, stores and models, and the result was inspected and is correct.
  - The evidence defines done as exercising the change through the real user or workflow path, against real services, stores and models, with an inspected and correct result.
- **FAIL** In Continuum Engine, 'built', 'compiles', and 'tests pass' are not considered done because done requires the change to be exercised end to end through the real path and the result inspected and confirmed correct. — unsupported, unfaithful
  - The quoted evidence defines done, but it does not mention that 'built', 'compiles', or 'tests pass' are not done, so it does not support the claim's specific exclusions.
- **PASS** In Continuum Engine, every plan's last step is the proof.
  - The evidence says every plan's last step is the proof, and the claim restates that requirement without adding anything.
- **FAIL** In Continuum Engine, the proof step is carried out by launching the AppHost or the Console command a user would run, or by running the integration tests that drive the real path. — wrong kind (should be Rule)
  - The evidence gives the required proof actions, but the claim describes them as the behaviour of the proof step rather than as a required action.
- **PASS** In Continuum Engine, the result of the proof step must be shown.
  - The evidence says to show the result after the proof actions, and the claim states that the result must be shown.
- **PASS** In Continuum Engine, closing out a task requires updating the documentation it affects, including each touched project's README.md.
  - The evidence lists updating affected documentation, including each touched project's README.md, as part of closing out.
- **PASS** In Continuum Engine, closing out a task requires updating docs/arch/FINDINGS.md with what is complete.
  - The evidence lists updating docs/arch/FINDINGS.md with what is complete as a close-out requirement.
- **PASS** In Continuum Engine, closing out a task requires updating the feature's journal entry.
  - The evidence lists updating the feature's journal entry as a close-out requirement.
- **PASS** In Continuum Engine, there is one journal entry per feature per day.
  - The evidence states that there is one journal entry per feature per day, and the claim restates that journaling convention.
- **PASS** In Continuum Engine, the journal is at docs/journal/JOURNAL.md.
  - The evidence points to docs/journal/JOURNAL.md for the journaling rule, supporting that the journal is located there.
- **FAIL** The 'Measured, not assumed' rule was added to Continuum Engine's Definition of Done on 2026-09-25. — wrong kind (should be Status)
  - The evidence names the 'Measured, not assumed' item and gives its added date, but the claim frames it as a rule rather than a dated status fact.
- **PASS** In Continuum Engine, a core critical feature must have a BenchmarkDotNet benchmark of its functions.
  - The evidence says a core critical feature has a BenchmarkDotNet benchmark of its functions, and in the surrounding Definition of Done context this is a completion requirement.
- **PASS** In Continuum Engine, a whole flow too complex for BenchmarkDotNet must have an end-to-end benchmark run from the Console.
  - The evidence says a whole flow too complex for BenchmarkDotNet has an end-to-end benchmark run from the Console, and the surrounding Definition of Done context makes this a requirement.
- **PASS** In Continuum Engine, all benchmark code lives in one project: src/Core/Utilities/Continuum.Benchmarks.
  - The evidence says all benchmark code lives in one project and names src/Core/Utilities/Continuum.Benchmarks.
- **PASS** In Continuum Engine, the Console only parses, composes and prints.
  - The evidence says the Console only parses, composes and prints, which is what the claim asserts.
- **PASS** In Continuum Engine, benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a RESULTS.md per benchmark, so they can't be lost again.
  - The evidence says benchmark results are checked in to docs/benchmarks/OVERVIEW.md and a per-benchmark RESULTS.md, with the reason that they cannot be lost again.
- **PASS** In Continuum Engine, a benchmark run's files go to docs/benchmarks/<benchmark>/<runtime>/, for example durable-inference/vllm/.
  - The evidence says a benchmark run's files go to docs/benchmarks/<benchmark>/<runtime>/ and gives durable-inference/vllm/ as an example.
- **PASS** In Continuum Engine, raw benchmark data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the benchmark's directory.
  - The evidence says raw benchmark data is moved to ../thread-unsafe for analysis, while each RESULTS.md, summary and note stays in the benchmark's directory.
- **PASS** In Continuum Engine, a benchmark may be deferred when the user asks.
  - The evidence says a benchmark may be deferred when the user asks, and the claim restates that permitted condition.
- **PASS** In Continuum Engine, a missing benchmark goes into docs/arch/FINDINGS.md, so it is never silently skipped.
  - The evidence says a missing benchmark goes into docs/arch/FINDINGS.md so it is never silently skipped.
- **PASS** In Continuum Engine, a benchmark study must follow docs/benchmarks/BRIEF.md.
  - The evidence says a benchmark study follows docs/benchmarks/BRIEF.md, and the claim states that as a required standard.
- **PASS** In Continuum Engine, a benchmark study requires settings matched and every difference written down before the first run, every address pinned to an IP, each runtime alone on the card, loggers running throughout, and every run kept.
  - The evidence lists the required conditions for a benchmark study, and the claim restates those conditions as requirements.
- **PASS** In Continuum Engine, anything that touches a model must pass the four conditions in LOCAL_LLM.md: preflight and warmup passed, the real model, the request verified on the wire, and the output read.
  - The evidence says anything touching a model must pass the four listed conditions in LOCAL_LLM.md, and the claim names all four conditions.
- **PASS** In Continuum Engine, if a change could not be run end to end, that must be stated.
  - The evidence says if it could not be run end to end, say so, and the claim restates that obligation.
- **PASS** In Continuum Engine, a change that could not be run end to end must be reported as unfinished, stating what was not run, why, and what it would take.
  - The evidence says to report it as unfinished with what was not run, why, and what it would take, and the claim restates those reporting requirements.
- **PASS** In Continuum Engine, 'most of it' must never be rounded up to 'done'.
  - The evidence says never round 'most of it' up to 'done', and the claim restates that prohibition.
- **FAIL** In Continuum Engine, a component with no callers is not a working system. — wrong kind (should be Status)
  - The evidence states that a component with no callers is not a working system, but the claim frames this as a rule when it is a status assertion.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Rejected Patterns

- **PASS** In Continuum Engine, CQRS / IUnitOfWork is rejected because the service creates the connection and transaction and passes them to repositories explicitly.
  - The table row directly rejects CQRS/IUnitOfWork and gives the service-created connection and transaction as the reason.
- **PASS** In Continuum Engine, Entity Framework is rejected in favour of Dapper + Npgsql for full SQL control and no ORM magic.
  - The table row rejects Entity Framework and names Dapper plus Npgsql with the stated SQL-control and no-ORM-magic rationale.
- **PASS** In Continuum Engine, DDD ceremony is rejected because there is one developer, and the project favours minimal abstraction and explicit code over clever code.
  - The table row rejects DDD ceremony and gives the single-developer, minimal-abstraction, explicit-over-clever rationale.
- **PASS** In Continuum Engine, Postgres-first output reads is rejected because Redis is the fast path and Postgres is used as fallback only.
  - The table row rejects Postgres-first output reads and states that Redis is the fast path while Postgres is only a fallback.
- **PASS** In Continuum Engine, separate CancellationTokens are rejected in favour of one token per operation, avoiding WithCancellation gymnastics.
  - The table row rejects separate CancellationTokens and states the one-token-per-operation alternative and avoidance of WithCancellation.
- **PASS** In Continuum Engine, `DateTimeOffset` for `TIMESTAMPTZ` is rejected because `DateTime` aligns with Npgsql 6+ defaults.
  - The table row rejects DateTimeOffset for TIMESTAMPTZ and gives DateTime alignment with Npgsql 6+ defaults as the reason.
- **PASS** In Continuum Engine, multiple types per file is rejected because each type, including records and DTOs, gets its own file.
  - The table row rejects multiple types per file and states the one-type-per-file rule, including records and DTOs.
- **PASS** In Continuum Engine, raw `AddStackExchangeRedis` for SignalR is rejected because it creates a duplicate `ConnectionMultiplexer`; the correct approach is `IConfigureOptions<RedisOptions>` with keyed DI resolution.
  - The table row rejects raw AddStackExchangeRedis for SignalR, gives the duplicate ConnectionMultiplexer reason, and directs use of IConfigureOptions with keyed DI.
- **PASS** In Continuum Engine, `AddRedisClient` for non-Redis servers is rejected because it registers a non-keyed singleton `IConnectionMultiplexer`, so the last call wins and silently overwrites the default Redis connection.
  - The table row rejects AddRedisClient for non-Redis servers and explains that it registers a non-keyed singleton whose last call overwrites the default connection.
- **FAIL** In Continuum Engine, non-Redis servers that speak the Redis protocol should use `AddKeyedRedisClient(name)` and be resolved via factory or `[FromKeyedServices]`. — wrong kind (should be Rule)
  - The table row instructs using AddKeyedRedisClient and factory or [FromKeyedServices] resolution for non-Redis servers that speak the Redis protocol.
- **PASS** In Continuum Engine, the failure mode of using `AddRedisClient` for non-Redis servers is that PubSub publishes to the wrong server with zero subscribers.
  - The table row explicitly states the failure mode as PubSub publishing to the wrong server with zero subscribers.

**Missed**
- FalkorDB, Garnet, Valkey, and similar systems speak the Redis protocol but are separate servers.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, the target is .NET 10 / C# 14.0, and older frameworks must not be targeted.
  - The evidence states the required target and explicitly forbids older frameworks, matching the claim.
- **PASS** In Continuum Engine, only Dapper and Npgsql are used for data access.
  - The evidence restricts the stack to Dapper + Npgsql only, which supports a data-access-only restriction in this SQL context.
- **PASS** In Continuum Engine, all SQL must be parameterized, co-located, and never concatenated.
  - The evidence directly requires all SQL to be parameterized, co-located, and never concatenated.
- **PASS** In Continuum Engine, schema and seed changes are applied by editing the original init script: the `CREATE` in `Continuum.PostgreSql/Scripts/00_init/`, or the row in `Scripts/01_seed/`.
  - The evidence requires schema and seed changes to edit the original init script, naming the exact CREATE and seed locations.
- **PASS** In Continuum Engine, an update script must never be added for schema or seed changes.
  - The evidence explicitly says never add an update script, which is exactly the claimed prohibition.
- **FAIL** In Continuum Engine, DbUp journals scripts by name, so an existing database does not re-run an edited init script; the dev database must be rebuilt to apply it. — wrong kind (should be Rule)
  - The evidence explains DbUp's by-name journaling and requires rebuilding the dev database to apply an edited init script.
- **PASS** In Continuum Engine, the dev database data is disposable and is dropped after extraction tests.
  - The evidence states the dev database's data is disposable and dropped after extraction tests, matching the claim.
- **PASS** In Continuum Engine, the init scripts alone must always build the current database.
  - The evidence explicitly requires the init scripts alone to always build the current database.
- **PASS** In Continuum Engine, existing update scripts get folded into the init scripts and then deleted.
  - The evidence states existing update scripts get folded in and deleted as a consequence of the init-script requirement.
- **FAIL** In Continuum Engine, Temporal workflows are deterministic. — wrong kind (should be Design)
  - The evidence states Temporal workflows are deterministic, and the claim asserts exactly that property.
- **PASS** In Continuum Engine, non-determinism is allowed only inside Activities.
  - The evidence restricts non-determinism to Activities, matching the claimed limitation.
- **PASS** In Continuum Engine, clients never see Redis keys; they see only Gateway URLs and attach tokens.
  - The evidence says clients never see Redis keys and only see Gateway URLs plus attach tokens.
- **PASS** In Continuum Engine, Gateways never call inference providers.
  - The evidence explicitly says Gateways never call inference providers.
- **PASS** In Continuum Engine, only Workers execute inference.
  - The evidence explicitly limits inference execution to Workers.
- **PASS** In Continuum Engine, Span-based overloads are preferred for CommunityToolkit.
  - The evidence says to prefer Span-based CommunityToolkit overloads, matching the claimed preference.
- **PASS** In Continuum Engine, CommunityToolkit usage must be zero-copy with no intermediate byte arrays.
  - The evidence requires zero-copy CommunityToolkit usage with no intermediate byte arrays, and the claim states that requirement.
- **PASS** In Continuum Engine, a BenchmarkDotNet benchmark must be written in `src/Core/Utilities/Continuum.Benchmarks` when new code touches hot paths or allocation-sensitive areas such as streaming, per-token loops, or batching.
  - The evidence requires a BenchmarkDotNet benchmark in the stated path when new code touches hot or allocation-sensitive paths.
- **PASS** In Continuum Engine, the older benchmark suites in `src/Benchmarks/` are being moved to `src/Core/Utilities/Continuum.Benchmarks` as they are touched.
  - The evidence says the older benchmark suites move to the new location as they are touched, matching the migration status.
- **PASS** In Continuum Engine benchmarks, `[MemoryDiagnoser]` and `[ShortRunJob]` are used to measure allocations empirically.
  - The evidence directs use of [MemoryDiagnoser] and [ShortRunJob] to measure allocations empirically.
- **PASS** In Continuum Engine, benchmarks are committed alongside the code so the decision is reproducible.
  - The evidence says to commit the benchmark alongside the code so the decision is reproducible.
- **PASS** In Continuum Engine, gut feel is not accepted as evidence; only numbers are.
  - The evidence says gut feel is not evidence and numbers are, which the claim restates as a decision principle.
- **PASS** In Continuum Engine, a parameter must never be fit on a metric that a weaker setting improves for free.
  - The evidence explicitly forbids fitting a parameter on a metric that a weaker setting improves for free.
- **FAIL** In Continuum Engine, fitting on recall alone drives the threshold until the gate stops firing, because recall rises monotonically as a retrieval threshold falls, and the headline number improves while the mechanism beneath it dies. — wrong kind (should be Behaviour)
  - The evidence gives the monotonic-recall mechanism and the consequence of fitting on recall alone, which the claim restates.
- **PASS** In Continuum Engine, parameter fitting uses a balanced objective of recall and correct abstention.
  - The evidence requires fitting on a balanced objective of recall and correct abstention.
- **PASS** In Continuum Engine, where a mechanism has an invariant, the invariant is applied as an admissibility filter over the parameter grid rather than judging cells by eye.
  - The evidence requires applying mechanism invariants as an admissibility filter over the parameter grid rather than judging cells by eye.
- **PASS** On 2026-09-21 the top-scoring configuration in Continuum Engine was rejected for failing cold-start reachability by 0.08 units.
  - The evidence records the dated rejection of the top-scoring configuration for the stated cold-start reachability failure.
- **PASS** In Continuum Engine, the primary source must be read, not summarised.
  - The evidence explicitly requires reading the primary source rather than summarising it.
- **PASS** In Continuum Engine, a search summary is not a citation.
  - The evidence directly says a search summary is not a citation.
- **FAIL** On 2026-09-21 four primary sources in Continuum Engine were worked from summaries because no PDF text extractor was installed; after `pdftotext -layout` was installed, the re-read overturned five claims, three about the codebase's own activation spec. — wrong kind (should be Status)
  - The evidence records the dated incident, the missing extractor, the installed tool, and the claims overturned on re-read.
- **PASS** In Continuum Engine, `pdftotext` is available and must be used; `curl -sk` should fetch the paper if it is not already in `docs/research/`.
  - The evidence says pdftotext is available, instructs using it, and says to curl the paper if it is not already in docs/research/.
- **PASS** In Continuum Engine, when a source genuinely cannot be read, the claim is marked as secondary and the reason is stated, so the recheck list already exists when access arrives.
  - The evidence requires marking unreadable-source claims as secondary and saying why, so a recheck list exists.
- **PASS** In Continuum Engine, an example model's settings must never be quoted as an architecture default.
  - The evidence explicitly forbids quoting an example model's settings as an architecture default.
- **PASS** The ACT-R architecture defaults are `0.0` for `:rt`, `nil` for `:ans`, and `1.0` for `:lf`.
  - The evidence gives the ACT-R architecture defaults in the same order and values as the claim.
- **PASS** ACT-R tutorial models set `:rt −2`, `:ans 0.4`, and `:lf 0.63`, which differ from the architecture defaults.
  - The evidence gives the ACT-R tutorial settings and, by contrast, the different architecture defaults.
- **FAIL** Multiple secondary sources repeat ACT-R tutorial numbers as if they were canonical, and the error propagates silently into constants that then get fitted around. — wrong kind (should be Status)
  - The evidence states that secondary sources repeat the tutorial numbers and that the error propagates into fitted constants.
- **PASS** In Continuum Engine, defaults come from the reference manual or the source, never from a worked example.
  - The evidence requires defaults to come from the reference manual or source, never from a worked example.
- **PASS** In Continuum Engine, an evaluation corpus may not contain documents describing the evaluation.
  - The evidence explicitly forbids an evaluation corpus from containing documents describing the evaluation.
- **FAIL** In Continuum Engine, design docs, result tables, and journal entries about a harness score as gold when that harness searches them, causing invisible inflation; a results table in `docs/research/memory/` overstated recall by 8 points for an entire session. — not atomic, wrong kind (should be Behaviour)
  - The evidence describes the general contamination effect and gives the specific results-table inflation example, but the claim combines two separate assertions.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Status)
  - The evidence says hand-maintained exclusion lists do not work because contaminating documents are written after the list.
- **PASS** In Continuum Engine, corpus contamination is enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence requires enforcing corpus cleanliness in code by failing the run if any corpus section mentions an arm or probe identifier.

**Missed**
- The BenchmarkDotNet benchmark must compare candidate approaches, not merely exist.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > DI Extension Design

- **PASS** The Utility-layer in Continuum Engine (Core/Utilities/) is low-level, single-purpose, and uses explicit infrastructure params.
  - The evidence defines the Utility-layer with exactly those attributes, so the claim is a faithful standalone definition.
- **PASS** The Service-layer in Continuum Engine (Core/Services/) is opinionated, self-contained, and owns its full dependency chain.
  - The evidence defines the Service-layer with exactly those attributes, so the claim is a faithful standalone definition.
- **PASS** In Continuum Engine, Add* extensions guarantee their own dependencies.
  - The evidence states that Add* extensions guarantee their own dependencies, and the claim restates that rule without adding content.
- **PASS** In Continuum Engine, underlying extensions use TryAdd for registration.
  - The evidence says underlying extensions use TryAdd, and in the DI context that is the registration behavior being prescribed.
- **PASS** In Continuum Engine, Service-layer extensions take IHostApplicationBuilder, not IServiceCollection.
  - The evidence states that Service-layer extensions take IHostApplicationBuilder and not IServiceCollection, which the claim restates faithfully.
- **PASS** In Continuum Engine, startup initialization must be done via IHostedService inside the extension, not via static methods in Program.cs.
  - The evidence requires startup initialization via IHostedService inside the extension and excludes static Program.cs methods, so the claim is a faithful restatement of the rule.
- **PASS** In Continuum Engine, the lifetime of a DI extension matches the most restrictive dependency.
  - The evidence states that lifetime matches the most restrictive dependency, and the section context identifies that lifetime as the DI extension's.
- **PASS** In Continuum Engine, the host Program.cs should be minimal: AddServiceDefaults(), one or two service extensions, and map routes.
  - The evidence prescribes a minimal host Program.cs containing AddServiceDefaults, one or two service extensions, and route mapping, which the claim restates faithfully.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Aspire Conventions

- **PASS** In Continuum Engine's Aspire conventions, Aspire client integration packages are preferred over raw library references.
  - The evidence states the preference directly, and the claim asserts the same preference within Aspire conventions.
- **PASS** In Continuum Engine, ResourceNames lives in Continuum.ServiceDefaults.
  - The evidence says ResourceNames lives in Continuum.ServiceDefaults, and the claim asserts only that location.
- **PASS** In Continuum Engine, the AppHost references Continuum.ServiceDefaults with IsAspireProjectResource="false".
  - The evidence describes Continuum.ServiceDefaults as referenced by AppHost with IsAspireProjectResource="false", and the claim asserts that same reference configuration.
- **PASS** In Continuum Engine, test fixtures extend AspireFixture.
  - The evidence says test fixtures extend AspireFixture, and the claim asserts only that inheritance requirement.
- **PASS** In Continuum Engine, test fixtures must use WaitForResourceHealthyAsync before creating clients.
  - The evidence says test fixtures use WaitForResourceHealthyAsync before creating clients, and the claim asserts that same ordering requirement.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **FAIL** In Continuum Engine, code follows existing patterns. — unsupported, unfaithful
  - The evidence gives an instruction to follow existing patterns, while the claim asserts that code currently follows them, adding certainty the text does not state.
- **PASS** In Continuum Engine, code should have no comments unless they explain non-obvious behavior.
  - The quoted rule directly says no comments unless they explain non-obvious behavior, which matches the claim.
- **PASS** In Continuum Engine, code should use primary constructors where the codebase does.
  - The evidence directly requires primary constructors where the codebase already does, matching the claim.
- **PASS** In Continuum Engine, ConfigureAwait(false) should be used in Core/ only.
  - The evidence directly limits ConfigureAwait(false) to Core/, matching the claim.
- **PASS** In Continuum Engine, comments should be simple, succinct, and only when needed.
  - The evidence directly states comments should be simple, succinct, and only when needed.
- **PASS** In Continuum Engine, a comment should be one line unless one line genuinely will not do.
  - The evidence directly states comments should be one line unless one line genuinely will not do.
- **PASS** In Continuum Engine, a <summary> is usually enough for a comment.
  - The evidence directly says a <summary> is usually enough, matching the claim.
- **PASS** In Continuum Engine, <remarks> should be used only for a trap that will cost someone an afternoon.
  - The evidence directly restricts <remarks> to traps that would cost someone an afternoon.
- **PASS** In Continuum Engine, code comments should contain no history such as "was X until <date>", "renamed from", or what something used to be.
  - The evidence directly forbids historical comments such as dates, renames, and former names.
- **PASS** In Continuum Engine, tracking history is git's job and the journal's job, not code comments' job.
  - The evidence assigns history to git and the journal, which supports the claim that code comments should not track history.
- **PASS** In Continuum Engine, code comments should not contain rationale essays, restate the design doc, re-argue a decision, or explain what a rename touched.
  - The evidence directly forbids rationale essays, design-doc restatement, decision re-argument, and rename explanations.
- **FAIL** In Continuum Engine, the doc should be linked if the reader needs it, instead of writing a rationale essay in a comment. — not standalone
  - The evidence supports linking the doc when needed, but the claim says “the doc” without naming the design doc, so it is not fully standalone.
- **PASS** In Continuum Engine, comments should describe the trap, not the code; if the line reads plainly, say nothing.
  - The evidence directly says to comment the trap, not plainly readable code.
- **PASS** In Continuum Engine, eight lines of doc comment on a const string is always wrong.
  - The evidence directly states that eight lines of doc comment on a const string is always wrong.
- **PASS** In Continuum Engine, if a comment is longer than the thing it describes, the comment should be cut or moved to a doc.
  - The evidence directly says a longer-than-subject comment should be cut or moved to a doc.
- **PASS** In Continuum Engine, braces must always be used and never omitted; single-line uses `if (condition) { statement; }` and multi-line puts braces on separate lines.
  - The evidence directly requires braces and gives the single-line and multi-line brace formats.
- **PASS** In Continuum Engine, ILogger<T> is always the first constructor or method parameter.
  - The evidence directly says ILogger<T> is always the first constructor or method parameter.
- **PASS** In Continuum Engine, SQL `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence directly places SQL private static readonly string fields above the first method that uses them.
- **PASS** In Continuum Engine, SQL INSERT/UPDATE statements should use one column per line for clean diffs.
  - The evidence directly requires one column per line in INSERT/UPDATE and gives the clean-diff reason.
- **PASS** In Continuum Engine, explicit anonymous types should be used for Dapper binding; records/DTOs should never be passed directly.
  - The evidence directly requires explicit anonymous types for Dapper binding and forbids passing records or DTOs directly.
- **PASS** In Continuum Engine, JSONB constructor parameters should be named `{Property}Json` with type `string?` for Dapper mapping.
  - The evidence directly states the JSONB constructor parameter naming and nullable string type for Dapper mapping.
- **PASS** In Continuum Engine, computed typed properties deserialize once at construction.
  - The evidence directly states how the computed typed properties work, and the claim asserts only that design behavior.
- **PASS** In Continuum Engine, JSONB SQL aliases follow the pattern `metadata AS MetadataJson`.
  - The evidence gives the SQL alias pattern as metadata AS MetadataJson, which supports the claim's stated pattern.
- **FAIL** In Continuum Engine, JSONB writes bind back to the column name. — wrong kind (should be Behaviour)
  - The evidence directly states that JSONB writes bind back to the column name.
- **PASS** In Continuum Engine, the repo never touches System.Text.Json.
  - The evidence directly says the repo never touches System.Text.Json.
- **PASS** In Continuum Engine, cache logic should be extracted into reusable static helpers with `<T>`.
  - The evidence directly requires extracting cache logic into reusable static generic helpers.
- **FAIL** In Continuum Engine, cache operations are best-effort: return null on read failure, swallow write failure, and log warnings. — wrong kind (should be Behaviour)
  - The evidence directly states the best-effort cache behavior of null on read failure, swallowed write failure, and logged warnings.

**Missed**
- Comment length must earn itself.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Error Handling

- **PASS** In Continuum Engine, exceptions must never be swallowed.
  - The evidence gives an explicit prohibition, and the claim restates it as a must-never rule.
- **FAIL** In Continuum Engine, API errors return RFC 9457 Problem Details. — wrong kind (should be Behaviour)
  - The evidence states the return format for API errors, which is a behaviour assertion rather than an explicit must, and the claim mirrors it.
- **PASS** In Continuum Engine, a worker failure must mark the step FAILED in Postgres and emit an error category, not a stack trace.
  - The evidence gives the two required actions for worker failure, and the claim faithfully combines them into one rule.
- **PASS** In Continuum Engine, a worker failure emits an error category, not a stack trace.
  - The evidence includes that worker failure emits an error category rather than a stack trace, so the claim is supported and atomic as a partial rule.
- **PASS** In Continuum Engine, no sensitive data may appear in logs or event payloads.
  - The evidence states a prohibition on sensitive data in logs and event payloads, and the claim restates it as a may-not rule.
- **PASS** In Continuum Engine, all HttpClient calls must call EnsureSuccessStatusCode() or check IsSuccessStatusCode.
  - The evidence requires every HttpClient call to verify success status, and the claim adds the necessary modal from the rules context.
- **FAIL** In Continuum Engine, silent success on a 500 response inside Temporal activities is a correctness bug. — wrong kind (should be Definition)
  - The evidence classifies silent success on 500 inside Temporal activities as a correctness bug, so the claim is faithful but better kinded as a definition.

