# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **FAIL** One governing spirit and four mechanical invariants govern the Context Store. — wrong kind (should be Design)
  - The evidence lists one governing spirit and four mechanical invariants for the Context Store laws, and the claim restates that composition, so the content is sound but it describes the laws' parts rather than defining a term.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence directly states the laws are ordered by precedence, and the claim faithfully restates that structural ordering with the Context Store subject supplied by the section title.
- **FAIL** Each law of the Context Store is subordinate to the one above it and meaningless without it. — wrong kind (should be Design)
  - The evidence in its full sentence makes each law subordinate to the one above it and meaningless without it, and the claim restates that single hierarchy relation, though it describes structural dependency rather than a must or may rule.
- **PASS** Law Zero governs where the four mechanical invariants are silent.
  - The evidence says Law Zero governs where they are silent, with they referring to the four mechanical invariants from the opening description, and the claim faithfully restates that gap-governing rule.

**Missed**
- The Context Store laws have the status Proposed.
- The laws constrain the schema, repository, service, retrieval, and agent tooling.
- Law Zero is not one of the four mechanical invariants.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws require a robot to act to prevent harm.
  - Evidence says Asimov's laws are action-directing with a robot must act to prevent harm, matching the claim exactly.
- **PASS** A memory store must not become a system that decides what is good for you and does it.
  - Evidence says that framing invites deciding what is good and doing it, exactly what a memory store must not become, matching the claim.
- **FAIL** The Hippocratic model fits better than Asimov's laws for a memory store. — wrong kind (should be Decision)
  - Evidence says the Hippocratic model fits better than the preceding Asimov model, a choice between alternatives rather than a purpose.
- **FAIL** *Primum non nocere* is a restraint for these four laws. — wrong kind (should be Definition)
  - Evidence characterises primum non nocere as a restraint like the four laws, defining the term rather than prescribing a must.
- **FAIL** None of the four laws tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - Evidence says none of the laws tells the store to pursue truth, promote good claims, or suppress bad ones, characterising the laws' content rather than stating a prescription.
- **FAIL** Every one of the four laws is a prohibition. — wrong kind (should be Definition)
  - Evidence says every one is a prohibition, classifying the nature of the laws rather than stating a specific must or must-not.
- **FAIL** The four laws are: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — unsupported, unfaithful, wrong kind (should be Definition)
  - Evidence lists three quoted statements, not four laws, so the claim misrepresents the count and completeness of the four laws.
- **PASS** Do not destroy information in the context store.
  - In context 'Do not destroy it' refers to information under the context-store laws, which the claim names in full.
- **PASS** Do not make information unreachable in the context store.
  - In context 'Do not make it unreachable' refers to information under the context-store laws, which the claim names in full.
- **PASS** Do not let information go unchallengeable in the context store.
  - In context 'Do not let it go unchallengeable' refers to information under the context-store laws, which the claim names in full.
- **PASS** Do not obscure where information came from in the context store.
  - In context 'Do not obscure where it came from' refers to information under the context-store laws, which the claim names in full.
- **PASS** The four laws are a single obligation applied to the four ways information gets lost: deletion, burial, silencing, and laundering.
  - Evidence states the four laws apply that single obligation to deletion, burial, silencing, and laundering, matching the claim's structure.
- **FAIL** A store that only ever refrains can be corrected. — wrong kind (should be Behaviour)
  - Evidence says a store that only ever refrains can be corrected, a general capability claim rather than a present-day status marker.
- **FAIL** A store that acts on its own judgement of what is true has to be right. — wrong kind (should be Behaviour)
  - Evidence says a store acting on its own judgement of truth has to be right, a general consequence claim rather than a prescription.
- **FAIL** An earlier draft of the laws said simply "first, lose nothing." — wrong kind (should be Status)
  - Evidence reports the wording of an earlier draft, a factual report about a prior state rather than a definition of a term.
- **FAIL** Unachievable principles are precisely the ones that get quietly abandoned, which is the failure mode described under *The honest problem with spirit clauses*. — wrong kind (should be Behaviour)
  - Evidence states unachievable principles get quietly abandoned as the described failure mode, describing what happens to them rather than prescribing a must.
- **PASS** This system loses information constantly and by necessity: a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - Evidence states the system loses things constantly and by necessity through budget omission, retention pruning, and erasure requests, matching the claim.
- **FAIL** A principle that those all violate is a principle nobody can act on. — not standalone, wrong kind (should be Behaviour)
  - Evidence states a principle violated by those cases is one nobody can act on, but the claim's 'those' depends on the preceding sentence and is not standalone.
- **FAIL** Two clarifications on the medical analogy are provided because both cut against the simple reading. — wrong kind (should be Purpose)
  - Evidence introduces two clarifications because both cut against the simple reading, stating why they are provided rather than defining a term.
- **FAIL** *Primum non nocere* is not a prohibition on harm. — wrong kind (should be Definition)
  - Evidence says primum non nocere is not a prohibition on harm, defining what the principle is not rather than prescribing action.
- **FAIL** Surgeons cut people open. — wrong kind (should be Behaviour)
  - Evidence states surgeons cut people open as an illustration, describing what surgeons do rather than defining a term.
- **FAIL** *Primum non nocere* is a priority ordering — a thumb on the scale against intervention, not a ban on it. — wrong kind (should be Definition)
  - Evidence defines primum non nocere as a priority ordering against intervention, not a ban, rather than describing how a system is built.
- **PASS** The four laws should be read as strong prohibitions with a defined resolution when they collide.
  - Evidence says the four laws should be read as strong prohibitions with a defined resolution when they collide, matching the claim's reading directive.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - Evidence says 'do no harm' gives no guidance when every option harms and there is no null action, describing a limitation rather than prescribing a must.
- **PASS** This system has trolley cases.
  - Evidence says this system has trolley cases, a present factual state matching the claim.
- **FAIL** Precedence information can be found at [Precedence](#precedence). — wrong kind (should be Design)
  - Evidence is a cross-reference to the Precedence section, indicating document structure rather than defining a term.

**Missed**
- The 'do no harm' situation is described as the one situation where guidance is most needed.
- 'First, lose nothing' is unachievable.
- The four laws' collision resolution is defined under Precedence.
- Primum non nocere is a thumb on the scale against intervention.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The principles "Be truthful" and "Do no evil" are unusable as written because their force depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — wrong kind (should be Status)
  - The evidence directly states both principles are unusable because their force depends on who defines the words and redefining a word is cheaper than changing code, matching the claim without additions.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making "we comply with Law Zero" unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence directly states that a spirit clause launders the current definition and makes compliance unfalsifiable when the audited party controls the definition, matching the claim.
- **FAIL** Don't be evil failed for years before it was removed, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence directly states that Don't be evil failed for years before removal while meaning whatever its author said it meant, matching the claim.
- **FAIL** A definition that closes on itself, such as *good is what we do, and we do good*, is not merely weak but actively provides cover. — wrong kind (should be Behaviour)
  - The evidence directly states that a self-closing definition such as good is what we do is not merely weak but actively provides cover, matching the claim.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Definition)
  - The evidence directly states that Law Zero is deliberately not a claim about truth or goodness, matching the claim.
- **FAIL** Law Zero is a correspondence property: does what the system shows match what the system holds? — wrong kind (should be Definition)
  - The evidence directly defines Law Zero as a correspondence property asking whether what the system shows matches what it holds, matching the claim.
- **FAIL** When both sides are inspectable, a mismatch between what the store holds and what the interface presents is a misrepresentation regardless of the claim's truth or agreed meaning of "truth", and nobody needs to adjudicate the world to detect the mismatch. — not atomic, wrong kind (should be Definition)
  - The evidence supports the misrepresentation and no-need-to-adjudicate-the-world points from a specific example, but the claim combines a general misrepresentation criterion with the separate adjudication assertion into one fact.
- **FAIL** If the store holds a claim with one corroborating author and thin activation, and the interface presents it as settled, that is a misrepresentation whether or not the claim is true or anyone agrees about what "truth" means. — wrong kind (should be Definition)
  - The evidence directly gives the one-author thin-activation example presented as settled as a misrepresentation regardless of truth or agreement about truth, matching the claim.
- **FAIL** The narrowing says nothing about whether the store's contents are good. — not standalone, wrong kind (should be Definition)
  - The evidence directly states the narrowing says nothing about whether the store's contents are good, although the claim leaves the subject as only the unspecified narrowing.
- **FAIL** The narrowing says only that the store may not lie about itself. — not standalone
  - The evidence directly states the narrowing says only that the store may not lie about itself, although the claim leaves the subject as only the unspecified narrowing.
- **PASS** The store must not present a thin retrieval as a confident one.
  - The evidence directly prohibits presenting a thin retrieval as a confident one, matching the claim's must-not form.
- **PASS** The store must not smooth away uncertainty because the interface looks better without it.
  - The evidence directly prohibits smoothing away uncertainty because the interface looks better without it, matching the claim including its stated reason.
- **PASS** A system must say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand, because a system that cannot express ignorance will confabulate.
  - The evidence directly requires saying it does not recall anything relevant rather than filling with the least-irrelevant item and gives confabulation as the reason, matching the claim as rule with reason.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence directly states that a system that cannot express ignorance will confabulate, matching the claim.
- **PASS** A system must show the reasoning when asked, including when it is unflattering.
  - The evidence directly requires showing the reasoning when asked including when it is unflattering, matching the claim.
- **PASS** A system must not imply more corroboration, more authority, or more currency than the record supports.
  - The evidence directly prohibits implying more corroboration authority or currency than the record supports, matching the claim.
- **FAIL** A store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence directly states a store can be wrong about the world and still be truthful, defining truthfulness independently of world accuracy in the claim.
- **FAIL** A store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence directly states a store cannot be truthful while misrepresenting what it holds, defining the correspondence criterion in the claim.

**Missed**
- The principles are unusable not because they are vague.
- The correspondence property is much harder to redefine than vague principles because both what the system shows and what it holds are inspectable.
- The narrowing costs reach and buys teeth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The test for novel cases

- **FAIL** When the four laws are silent regarding a new feature, ranking tweak, agent tool, or UI affordance, the question about leaving the reader better informed is triggered. — wrong kind (should be Rule)
  - The evidence gives the silence-of-the-four-laws trigger and its examples and the claim restates that trigger for the better-informed question, but that is an applicability rule rather than a purpose.
- **FAIL** Does this leave the reader better informed, or merely better persuaded? — not standalone
  - The evidence gives the exact informed-versus-persuaded question and the claim reproduces it verbatim, but the pronoun 'this' leaves its subject unnamed so the claim is not standalone.
- **PASS** If the honest answer is that the change merely persuades, it violates Law Zero, regardless of compliance with the other laws.
  - The evidence states that an honest second answer violates Law Zero however well the rest is complied with and the claim faithfully restates that conditional violation without adding conditions or certainty.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** No claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence states the prohibition with its First Law cascade exception verbatim and the claim repeats it without addition, so it is sound.
- **PASS** The First Law's cascade may remove a claim entirely at a user's request.
  - The evidence's exception states the cascade removes a claim entirely at a user's request and the claim states that permitted removal without adding a condition, so it is sound.
- **PASS** Preservation without reachability is a sealed vault.
  - The evidence states preservation without reachability is a sealed vault verbatim and the claim repeats that characterization, so it is sound.
- **FAIL** A claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence states an unretrievable claim has been deleted in every sense that matters verbatim and the claim repeats that equivalence, so it is sound.
- **PASS** In the Context Store's Second Law, the β floor inside the base-level log enforces activation asymptotes that never run to −∞.
  - The evidence's enforcement table gives the β floor inside the base-level log with activation asymptoting and never running to −∞ and the claim restates that mechanism under the Second Law, so it is sound.
- **PASS** The β floor is applied inside the base-level log.
  - The evidence explicitly places the β floor inside the base-level log and the claim states only that placement, so it is sound.
- **PASS** The ceiling is `min(raw, ceiling)`, which caps how high a claim goes and never pushes it below `τ`.
  - The evidence gives the ceiling as min(raw, ceiling) capping height and never pushing below τ and the claim restates both properties, so it is sound.
- **FAIL** The ceiling never pushes a claim below `τ`. — wrong kind (should be Design)
  - The evidence states the ceiling never pushes below τ and the claim states only that property, so it is sound.
- **PASS** Candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The evidence states candidate generation is unthresholded and union-based so a dormant claim still reaches scoring and the claim repeats that jointly, so it is sound.
- **FAIL** Union-based candidate generation ensures a dormant claim still reaches scoring. — unsupported, unfaithful
  - The evidence attributes reaching scoring to candidate generation being unthresholded and union-based together and the claim attributes it to union-based generation alone, so it overstates the cause.
- **PASS** An unthresholded deliberate-search path exists alongside gated recall.
  - The evidence states an unthresholded deliberate-search path exists alongside gated recall and the claim repeats that existence, so it is sound.
- **PASS** `SearchCorpusAsync` implements the unthresholded deliberate-search path.
  - The evidence places SearchCorpusAsync in the Where column for the unthresholded deliberate-search path and the claim states SearchCorpusAsync implements that path, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states Asimov's laws are chiefly remembered through stories about how they fail and the claim repeats that statement exactly.
- **FAIL** The laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The evidence states they cannot make the store correct and the claim repeats that limitation with the same subject.
- **FAIL** The laws preserve that wrongness faithfully and explain it beautifully. — unfaithful, not atomic, not standalone
  - The evidence conditions preservation of wrongness on every claim being wrong, while the claim drops that condition and uses the undefined that wrongness for a compound preserve-and-explain assertion.
- **FAIL** The laws do not prevent burial. — wrong kind (should be Behaviour)
  - The evidence states the laws do not prevent burial and the claim repeats that limitation exactly.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence states reachability guarantees a true claim remains findable rather than found and the claim repeats that distinction exactly.
- **FAIL** Ten thousand false claims can bury one true one without breaking a single law. — wrong kind (should be Behaviour)
  - The evidence states ten thousand false claims can bury one true one without breaking a single law and the claim repeats that statement exactly.
- **FAIL** Independence-weighted corroboration (R3) blunts burial; it does not solve it. — wrong kind (should be Behaviour)
  - The evidence states independence-weighted corroboration R3 blunts burial but does not solve it and the claim repeats that assessment with burial named.
- **FAIL** The laws are enforced by code the operator controls. — wrong kind (should be Design)
  - The evidence states the laws are enforced by code the operator controls and the claim repeats that dependence exactly.
- **PASS** The laws are only as strong as the audit trail the Fourth Law produces.
  - The evidence states the laws are only as strong as the audit trail the Fourth Law produces and the claim repeats that dependence exactly.
- **FAIL** An operator who can change the code can change the audit. — wrong kind (should be Behaviour)
  - The evidence states an operator who can change the code can change the audit and the claim repeats that capability exactly.
- **FAIL** The laws are silent on truth, deliberately. — wrong kind (should be Behaviour)
  - The evidence states the laws are silent on truth deliberately and the claim repeats that statement while keeping the deliberately qualifier.
- **FAIL** Someone can assert the Earth is flat and the store will keep it, surface it, and let it be contested. — not atomic
  - The evidence gives three store actions for a flat-Earth assertion and the claim combines keep, surface and let contested into one assertion.
- **FAIL** The laws will not let that claim become the only retrievable one. — not standalone
  - The evidence states the store will not let that flat-Earth claim become the only retrievable one, while the claim retains the undefined that claim instead of naming it.
- **FAIL** The laws will not let the contrary evidence be deleted, hidden, or stripped of attribution. — not standalone
  - The evidence states contrary evidence will not be deleted, hidden or stripped of attribution, while the claim leaves contrary undefined without naming what it is contrary to.
- **FAIL** That is the whole of the protection, and it is weaker than one would like. It is also achievable, which the stronger version is not. — not atomic, not standalone
  - The evidence gives both that the protection is the whole and weaker than liked and that it is achievable unlike a stronger version, while the claim combines those assessments using pronouns That and it.
- **FAIL** The gap between the four of them is where the real risk lives. — not standalone, wrong kind (should be Status)
  - The evidence states the gap between the four laws is where the real risk lives, while the claim leaves the four undefined through the four of them.
- **FAIL** Every failure above is a case the rules do not reach. — not standalone, wrong kind (should be Behaviour)
  - The evidence states every failure above is a case the rules do not reach, while the claim relies on above and does not name those failures.
- **FAIL** Burial is legal, misleading order is legal, unreadable provenance is legal. — not atomic, wrong kind (should be Rule)
  - The evidence lists burial, misleading order and unreadable provenance as separately legal, while the claim combines those three legality statements into one.
- **FAIL** That gap is exactly the territory Law Zero governs. — not standalone, wrong kind (should be Behaviour)
  - The evidence states that gap is exactly the territory Law Zero governs, while the claim leaves That gap undefined without naming it.
- **FAIL** Law Zero is stated first and cannot be delegated to the code. — not atomic
  - The evidence states Law Zero is stated first and cannot be delegated to code, while the claim combines those two distinct facts into one.

**Missed**
- These laws will fail too, and their failure modes should be written down rather than discovered.
- A sufficiently determined operator edits the enforcement.
- A flat-Earth assertion is treated exactly as any other claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **FAIL** In the ledger, money is stored as integer cents, never as a float. — unsupported, unfaithful
  - The quoted ledger sentence does not appear in this Context Store adjudication section, so it cannot support a claim extracted from this section even though the wording matches the quote.
- **FAIL** In the ledger, every write carries a key, so a retried write changes nothing. — unsupported, unfaithful
  - The quoted idempotent-writes sentence does not appear in this Context Store adjudication section, so it cannot support a claim extracted from this section even though the wording matches the quote.
- **FAIL** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column. — unsupported, unfaithful
  - The quoted integer-cents and CHECK-constraint table fragment does not appear in this Context Store adjudication section, so it cannot support a claim extracted from this section.
- **FAIL** In the Context Store, the Four Laws treat everything as if it were equally replaceable. — wrong kind (should be Behaviour)
  - The evidence states the Four Laws treat the store as if it were equally replaceable, matching the claim, but this describes what the laws do rather than prescribing a must or must-never rule.
- **PASS** In the Context Store, Derived content includes entries and corpus chunked from an ingested document.
  - The Derived table row gives entries and corpus chunked from an ingested document as its example, exactly matching the claim's inclusion wording.
- **PASS** In the Context Store, Witnessed content includes a claim extracted from a conversation or a directly typed assertion.
  - The Witnessed table row gives a claim extracted from a conversation or a directly typed assertion as its example, exactly matching the claim's inclusion wording.
- **PASS** In the Context Store, Adjudicated content includes judgements such as this supersedes that, these two are the same, this source is unreliable, or this claim is wrong.
  - The Adjudicated table row lists the four quoted judgement examples, matching the claim's inclusion wording.
- **PASS** Derived content is cheap.
  - The evidence sentence 'Derived content is cheap' matches the claim exactly and is a present factual characterization.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence gives the three purge-and-rebuild triggers, matching the claim, though the claim drops the 'freely' qualifier without adding a stronger assertion.
- **FAIL** Adjudications are the opposite of Derived content. — wrong kind (should be Status)
  - The evidence's 'Adjudications are the opposite' in the Derived-content context supports the contrast, but this is a factual characterization rather than a prescription.
- **FAIL** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and nothing regenerates them. — not atomic
  - The evidence gives both the neuromancer as sole producer and that nothing regenerates adjudications, matching the claim's design description of its sole source and irreproducibility.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence states co-locating adjudications with regenerable content risks destroying the only irreplaceable thing, matching the claim, but the claim states a risk rather than a must or must-never rule.
- **PASS** In the Context Store, Adjudications live in context_adjudications, which is append-only and outside the purge path.
  - The evidence places adjudications in context_adjudications as append-only and outside the purge path, exactly matching the claim's design statement.

**Missed**
- Not everything in the store is equally replaceable.
- Store content is divided into three tiers by what survives a rebuild.
- Derived content is reproducible by re-ingesting the ingested document.
- Witnessed content is not reproducible because the moment happened once.
- Adjudicated content is never reproducible because it is human judgement.
- Derived content should be purgeable and rebuildable freely.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - Evidence states a purge-and-rebuild mints new entry_id values so a referencing judgement dangles, exactly as the claim asserts.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - Evidence states adjudications anchor on content hash plus source path plus section path, and the claim asserts only that anchor composition.
- **PASS** When the material has changed, the anchor fails to resolve, loudly.
  - Evidence states that when material has changed the anchor fails to resolve loudly, exactly as the claim asserts.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - In context evidence's 'That' refers to the loud failure and states it is correct rather than unfortunate, as the claim asserts.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - Evidence states a judgement does not automatically transfer to a rewrite because the rewrite may have fixed the issue or introduced something new, matching the claim including its reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - Evidence states a dangling adjudication becomes the specified queue item and calls that the honest outcome, but the claim describes behaviour rather than a present-day status.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - Evidence states silently re-applying would be fabrication and silently dropping would be loss, matching the claim's paired prohibition and reasons.
- **FAIL** When the anchor fails to resolve, it does so loudly and that is correct rather than unfortunate. — not atomic
  - Evidence supports both the loud failure and its correctness, but the claim joins those two separate assertions into one statement.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - Evidence states a judgement does not automatically transfer to a rewrite because the rewrite may have fixed the issue or introduced something new, matching the claim including its reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - Evidence states a dangling adjudication becomes the specified queue item and calls that the honest outcome, but the claim describes behaviour rather than a present-day status.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - Evidence states silently re-applying would be fabrication and silently dropping would be loss, matching the claim's paired prohibition and reasons.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - Evidence states a purge-and-rebuild mints new entry_id values so a referencing judgement dangles, exactly as the claim asserts.
- **PASS** Adjudications anchor on content hash plus source path plus section path, which identity that a rebuild reproduces when the underlying material is unchanged.
  - Evidence states adjudications anchor on content hash plus source path plus section path as identity a rebuild reproduces when material is unchanged, matching the claim's design description.
- **FAIL** When the material has changed, the anchor fails to resolve loudly, which is correct rather than unfortunate. — unsupported, unfaithful, not atomic
  - Quoted evidence supports only that a changed material makes the anchor fail loudly, while the claim adds the unsupported correctness evaluation and joins it to the failure behaviour.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - In context evidence's 'That' refers to the loud failure and states it is correct rather than unfortunate, as the claim asserts.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - Evidence states a judgement does not automatically transfer to a rewrite because the rewrite may have fixed the issue or introduced something new, matching the claim including its reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - Evidence states a dangling adjudication becomes the specified queue item and calls that the honest outcome, but the claim describes behaviour rather than a present-day status.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - Evidence states silently re-applying would be fabrication and silently dropping would be loss, matching the claim's paired prohibition and reasons.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - Evidence states a purge-and-rebuild mints new entry_id values so a referencing judgement dangles, exactly as the claim asserts.

**Missed**
- Adjudications anchor on an identity that a rebuild reproduces when the underlying material is unchanged.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Being explicit about which parties are currently hard to tamper with answers the question of what is actually holding the system up, because the answer is changing.
  - The evidence says it is worth being explicit about tamper-resistant parties because the answer is changing, and the claim preserves that purpose and reason with the section's framing.
- **PASS** Today the reasoner is a partial check.
  - The evidence directly states that today the reasoner is a partial check and the claim repeats it with the today qualifier.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence directly states that a hosted frontier model is a party the operator cannot silently modify and the claim repeats it.
- **PASS** If the store is captured but the model is not, the model can notice decline to assert what the retrieval does not support or flag that a context looks one-sided.
  - The evidence gives the captured-store/uncaptured-model condition and both model responses, and the claim preserves the condition and responses.
- **FAIL** That is a genuine if accidental separation of powers. — not standalone
  - The evidence supports a genuine but accidental separation of powers, but the claim uses the antecedent-less pronoun 'That' and cannot be read alone.
- **FAIL** It is temporary that local models are not yet the default or fully viable in all contexts. — unsupported, unfaithful, not standalone
  - The evidence only says 'It is temporary' about the prior partial check, while the claim asserts local models are not yet default or fully viable, contradicting the following statement that local models are already viable and LM Studio is the default.
- **PASS** Local models are already viable here with LM Studio as the default provider and will only get easier to run well.
  - The evidence states local models are already viable, LM Studio is the default provider, and they will get easier to run well, and the claim preserves all three points.
- **PASS** A locally-run model can be fine-tuned system-prompted or weight-edited to confabulate on command at which point the operator controls both the record and the reasoner and the separation is gone.
  - The evidence lists fine-tuning, system-prompting, and weight-editing to confabulate and the resulting loss of separation, and the claim preserves them.
- **FAIL** Two consequences follow from the threat model discussion. — wrong kind (should be Behaviour)
  - The evidence and section place two consequences under the threat model, but announcing a count of consequences is not an intent about what a subject is meant to become.
- **PASS** No safeguard may depend on model behaviour because if enforcement leans on the LLM noticing it evaporates exactly when it is needed.
  - The evidence gives the prohibition on safeguards depending on model behaviour together with the reason that enforcement evaporates when needed, and the claim preserves both as one rule and reason.
- **FAIL** The strongest argument is for keeping the Four Laws mechanical and in the data layer and for Law Zero being a correspondence property rather than a judgement the model is asked to make. — not atomic, wrong kind (should be Decision)
  - The evidence supports the strongest-argument framing for keeping the Four Laws mechanical and in the data layer and Law Zero as a correspondence property, but the claim bundles two distinct prescriptions into one assertion.
- **FAIL** The durable defence is tamper-evidence, not incorruptibility. — wrong kind (should be Decision)
  - The evidence presents tamper-evidence over incorruptibility as a choice between alternatives rather than a must/must-not rule, and the claim states the choice without adding a prohibition.
- **FAIL** Each context_lineage row carries a hash of its predecessor so that retroactive edits stop being silent the chain breaks and an operator can still change the audit but not invisibly. — unfaithful, not atomic, wrong kind (should be Intent)
  - The evidence describes the hash of a predecessor and the resulting tamper-evidence, but the claim presents the proposed, unbuilt mechanism in present-tense design form and bundles design with multiple effects.
- **FAIL** AuthorKind.Agent should record which model and which version asserted a claim not merely an agent so that a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together. — not atomic, wrong kind (should be Intent)
  - The evidence states AuthorKind.Agent should record model and version, which is a not-yet-built intended provenance change rather than an existing design, and the claim bundles the prescription with its effects.
- **FAIL** Both are cheap additions to context_lineage which is already append-only neither prevents capture but both make it legible afterwards the only category of defence that survives the operator being the adversary. — not atomic, not standalone, wrong kind (should be Intent)
  - The evidence supports cheap append-only additions that do not prevent capture but make it legible, but the claim uses the antecedent-less 'Both' and bundles cost, append-only status, non-prevention, legibility, and uniqueness.

**Missed**
- The current partial check and separation of powers are temporary.
- The two proposed mechanisms, hash-chained lineage and model identity as provenance, are neither built.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** When two laws conflict, the lower number wins.
  - Evidence directly states lower number wins on conflict and claim reproduces it without addition.
- **FAIL** The lower number winning handles ordering. — wrong kind (should be Behaviour)
  - Evidence says 'That handles ordering' and claim identifies that as lower-number winning, describing its function rather than prescribing conduct.
- **FAIL** The lower number winning does not handle the harder shape where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - Evidence states the precedence rule does not handle cases where every option violates something and non-choice has consequences, and claim reproduces that limitation.
- **FAIL** Restraint-only ethics have nothing to say about the trolley cases. — wrong kind (should be Behaviour)
  - Evidence says restraint-only ethics have nothing to say 'there', i.e. in the harder trolley cases, and claim makes that reference explicit without adding content.
- **FAIL** "Do no harm" assumes a null action exists. — wrong kind (should be Definition)
  - Evidence directly states 'Do no harm' assumes a null action exists, and claim reproduces that presupposition of the principle.
- **FAIL** The trolley problem is the standing counterexample, and this system has genuine trolley cases that are not hypotheticals but paths that execute on every request. — not atomic, not standalone, wrong kind (should be Status)
  - Evidence supports both the counterexample claim and the genuine executing-paths claim, but the claim joins two different assertions and leaves 'this system' and counterexample-to-what unstated.
- **FAIL** In the Context Store's trolley case for Context budget, including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — wrong kind (should be Behaviour)
  - Evidence row gives including A excluding B and injecting nothing as also a usually worse choice, and claim reproduces both for the single Context budget case.
- **FAIL** In the Context Store's trolley case for Retention window, pruning old reference events destroys the record, and unbounded growth makes the store unusable which loses everything. — wrong kind (should be Behaviour)
  - Evidence row gives pruning destroying the record and unbounded growth making the store unusable and losing everything, and claim reproduces both for the single Retention window case.
- **FAIL** In the Context Store's trolley case for Erasure request, honouring it destroys the record and refusing it harms the person; retaining by default is a decision, not neutrality. — wrong kind (should be Behaviour)
  - Evidence row gives honouring destroying the record, refusing harming the person, and retaining by default as a decision not neutrality, and claim reproduces all for the single Erasure request case.
- **FAIL** In the Context Store's trolley case for Contested claim under budget, surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — wrong kind (should be Behaviour)
  - Evidence row gives surfacing one side may be worse than neither and omitting both removing the disagreement, and claim reproduces both with the 'may' qualifier for the single case.
- **FAIL** In the Context Store's trolley case for Retrieval noise ε, accepting occasional retrieval failure entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - Evidence says determinism, not accepting retrieval failure, entrenches the ranking's bias, while the claim reverses this and attributes entrenchment to accepting failure.
- **FAIL** Assembly is structurally a trolley problem. — wrong kind (should be Definition)
  - Evidence directly classifies Assembly structurally as a trolley problem and claim reproduces that classification.
- **FAIL** Every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — not atomic, wrong kind (should be Purpose)
  - Evidence supports both that every context is a decision about omission and that omission is what the Second Law exists to prevent, but these answer different questions about context and the Second Law's purpose.
- **FAIL** The laws are in tension with the operational reality of the system on every single request. — wrong kind (should be Status)
  - Evidence directly states the laws are in tension with operational reality on every single request and claim reproduces it without addition.
- **FAIL** Pretending otherwise would make the laws decorative. — not standalone, wrong kind (should be Behaviour)
  - Evidence says pretending otherwise would make them decorative and claim reproduces the consequence, but 'otherwise' depends on the preceding tension claim and is not intelligible alone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **FAIL** Three steps, in order, replace "do no harm" where harm is forced. — unsupported, unfaithful, not standalone
  - The evidence only says 'Three steps, in order' and does not mention replacing 'do no harm' where harm is forced, so the claim adds an unsupported replacement assertion.
- **FAIL** This replaces "do no harm" where harm is forced. — not standalone
  - The evidence directly states that this replaces 'do no harm' where harm is forced, matching the claim, although the claim retains the pronoun 'This' without naming its subject.
- **PASS** **1. Prefer the reversible harm.**
  - The evidence directly gives the heading 'Prefer the reversible harm', which the claim reproduces exactly as a single imperative.
- **FAIL** In the resolution rule, omitting an entry from one context is reversible, because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence directly states that omitting an entry from one context is reversible because the next turn can include it, matching the claim.
- **FAIL** In the resolution rule, deleting a row is not reversible. — wrong kind (should be Behaviour)
  - In context the evidence's elided 'Deleting a row is not' means not reversible, which the claim expands correctly.
- **FAIL** In the resolution rule, pruning an event is not reversible. — wrong kind (should be Behaviour)
  - In context the evidence's elided 'Pruning an event is not' means not reversible, which the claim expands correctly.
- **PASS** In the resolution rule, where the choice is between a loss that can be undone and one that cannot, take the reversible one, even when it is larger in the moment.
  - The evidence directly prescribes taking the reversible loss even when it is larger in the moment, matching the claim exactly.
- **FAIL** This principle is already load-bearing elsewhere in the design: decay is a view rather than a write, supersession appends rather than deletes. — not atomic, not standalone
  - The evidence directly gives both design examples but they state two distinct design facts about decay and supersession, and the claim's 'This principle' does not name its subject.
- **FAIL** Precedence just makes the reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Behaviour)
  - In context the evidence's 'it' refers to the reversible-harm principle, so the claim correctly resolves it while stating Precedence's tiebreaker role.
- **PASS** **2. Make the choice visible. Never omit silently.**
  - The evidence directly gives the heading 'Make the choice visible. Never omit silently', which the claim reproduces as one visibility rule.
- **FAIL** In the resolution rule, the system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - The evidence directly states the system cannot decide which side of a trolley case is better, matching the claim as a capability limitation.
- **FAIL** In the resolution rule, the system can refuse to hide that it pulled the lever. — wrong kind (should be Behaviour)
  - The evidence directly states it can refuse to hide pulling the lever, which the claim correctly renders as the system's ability.
- **PASS** In the resolution rule, an assembly that omits must say so — how many candidates cleared threshold, how many were included, on what ordering.
  - The evidence directly requires an omitting assembly to say how many candidates cleared threshold, how many were included, and on what ordering, matching the claim.
- **PASS** In the resolution rule, a pruning pass must record what it pruned.
  - The evidence directly requires a pruning pass to record what it pruned, matching the claim exactly.
- **FAIL** In the resolution rule, this is Law Zero as a correspondence property doing its actual work: if you lost something, representing the result as complete is a misrepresentation of what you hold. — not standalone, wrong kind (should be Definition)
  - The evidence directly identifies this as Law Zero as a correspondence property and explains misrepresentation, although the claim's 'this' leaves its subject unnamed.
- **PASS** **3. Where the harm is irreversible and forced, escalate rather than decide.**
  - The evidence directly gives the heading requiring escalation rather than decision where harm is irreversible and forced, matching the claim.
- **PASS** In the resolution rule, the system does not get to make an unrecoverable choice unilaterally.
  - The evidence directly states the system does not get to make an unrecoverable choice unilaterally, matching the claim.
- **FAIL** In the resolution rule, it gets to demand one — from explicit configured policy, or from the neuromancer. — not standalone
  - The evidence directly gives the permitted demand sources of explicit configured policy or the neuromancer, although the claim retains the pronouns 'it' and 'one' without naming their referents.
- **PASS** In the resolution rule, an irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence directly calls a silent heuristic irreversible decision the worst available outcome because it is unrecoverable and unattributed, matching the claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, one should build through the Console first, against the real stores and models.
  - The evidence states to build through the Console first against real stores and models and the claim restates that instruction without adding conditions.
- **PASS** In Continuum Engine, once a step works in the Console, one should move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence states that once a step works there it moves into a Temporal workflow starting after the source lands in Postgres and the claim restates that conditional move faithfully.
- **PASS** In Continuum Engine, the Console only parses arguments, composes DI and prints.
  - The evidence limits the Console to parsing arguments, composing DI and printing and the claim reproduces that only restriction exactly.
- **FAIL** In Continuum Engine, the feature logic lives in a Core project, and the Console calls it through the service layer. — not atomic, wrong kind (should be Design)
  - The evidence states both that feature logic lives in a Core project and that the Console calls it through the service layer, so the claim combines two distinct design assertions about location and invocation.
- **PASS** In Continuum Engine, the Console never resolves a repository.
  - The evidence states the Console never resolves a repository and the claim reproduces that prohibition exactly.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls.
  - The evidence describes a Temporal activity as a thin wrapper over the same class the Console calls and the claim restates that design relationship faithfully.
- **PASS** In Continuum Engine, a Temporal workflow runs what the Console proved.
  - The evidence states that what the Console proved is what the workflow runs and the claim restates that workflow behaviour faithfully.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states a working prototype moves out of the Console into a reusable project where that makes sense and the claim preserves that conditional move.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, .NET 10 / C# 14.0 must not target older frameworks.
  - The evidence states '.NET 10 / C# 14.0. Do not target older frameworks.' and the claim asserts exactly that prohibition for Continuum Engine.
- **FAIL** In Continuum Engine, SQL must never be concatenated; all queries must be parameterized and co-located using Dapper + Npgsql. — not atomic
  - The evidence gives Dapper + Npgsql only with parameterized, co-located, never-concatenated SQL, but the claim bundles four distinct SQL requirements into one assertion.
- **FAIL** In Continuum Engine, schema and seed changes must edit the original init script in Continuum.PostgreSql/Scripts/00_init/ or the row in Scripts/01_seed/; never add an update script, as DbUp journals by name and the dev database must be rebuilt to apply edits, and its data is disposable and dropped after extraction tests. — not atomic
  - The evidence supports editing the init script or seed row, never adding an update script, DbUp journaling, rebuilding, and disposable data, but the claim combines all of those distinct points into one assertion.
- **PASS** In Continuum Engine, existing update scripts get folded in and deleted when init scripts are edited to always build the current database.
  - The evidence states that init scripts alone must always build the current database, so existing update scripts get folded in and deleted, and the claim asserts that same consequence.
- **PASS** In Continuum Engine, Temporal workflows are deterministic, and non-determinism is allowed only inside Activities.
  - The evidence states Temporal workflows are deterministic and non-determinism is only inside Activities, and the claim preserves both complementary sides of that single rule.
- **PASS** In Continuum Engine, clients never see Redis keys; they only see Gateway URLs and attach tokens.
  - The evidence states clients never see Redis keys, only Gateway URLs and attach tokens, and the claim asserts exactly that complementary restriction.
- **PASS** In Continuum Engine, Gateways never call inference providers; only Workers execute inference.
  - The evidence states Gateways never call inference providers and only Workers execute inference, and the claim asserts both complementary parts of the same rule.
- **PASS** In Continuum Engine, CommunityToolkit Span-based overloads are preferred for zero-copy with no intermediate byte arrays.
  - The evidence states to prefer Span-based CommunityToolkit overloads, zero-copy with no intermediate byte arrays, and the claim asserts that single preference with its properties.
- **FAIL** In Continuum Engine, developers must write a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for new code touching hot paths or allocation-sensitive areas, using [MemoryDiagnoser] + [ShortRunJob] and committing the benchmark alongside the code for reproducibility. — not atomic
  - The evidence supports benchmarking hot or allocation-sensitive code in Continuum.Benchmarks with MemoryDiagnoser and ShortRunJob and committing it, but the claim bundles location, comparison, attributes, and committing into one assertion.
- **FAIL** In Continuum Engine, parameters must be fitted on a balanced objective of recall and correct abstention, with invariant mechanisms applied as admissibility filters over the parameter grid rather than judging cells by eye. — not atomic
  - The evidence supports fitting on recall and correct abstention and applying invariants as admissibility filters, but the claim combines those two distinct fitting requirements into one assertion.
- **FAIL** On 2026-09-21 in Continuum Engine, the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units. — wrong kind (should be Status)
  - The evidence reports as a dated past event that on 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units, not as a general prescription.
- **FAIL** In Continuum Engine, primary sources must be read directly; search summaries are not citations, and where a source cannot be read, the claim must be marked as secondary with an explanation so the recheck list exists when access arrives. — not atomic
  - The evidence supports reading primary sources rather than summaries and marking unreadable-source claims as secondary with a reason, but the claim combines the reading rule and the fallback marking rule into one assertion.
- **FAIL** On 2026-09-21, four primary sources were worked from summaries due to no PDF text extractor being installed; after installing pdftotext -layout, the re-read overturned five claims, three about this codebase's own activation spec. — not atomic, not standalone, wrong kind (should be Status)
  - The evidence reports a dated past incident with four summary-worked sources, no extractor, pdftotext installation, and five overturned claims, but the claim bundles the cause and the re-read outcome and uses 'this codebase' without naming Continuum Engine.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from worked examples or tutorial models.
  - The evidence states defaults come from the reference manual or source, never from a worked example, and the claim asserts that same source restriction for architecture defaults.
- **PASS** In Continuum Engine, an evaluation corpus must not contain any documents describing the evaluation, as design docs, result tables, and journal entries about a harness score as gold when that harness searches them cause invisible inflation.
  - The evidence prohibits evaluation-describing documents in an evaluation corpus and gives the gold-scoring and invisible-inflation reason, and the claim preserves that rule and reason as one answer.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Status)
  - The evidence states hand-maintained exclusion lists do not work because contaminating documents are written after the list, a factual efficacy claim rather than a must or must-never prescription.
- **PASS** In Continuum Engine, contamination must be enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence instructs enforcing contamination in code by failing the run if any corpus section mentions an arm or probe identifier, and the claim asserts exactly that enforcement rule.

**Missed**
- Older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- pdftotext is available and should be used, with curl -sk fetching the paper if it is not already in docs/research/.
- The ACT-R tutorial values :rt -2, :ans 0.4, and :lf 0.63 differ from the architecture defaults 0.0, nil, and 1.0.
- A results table in docs/research/memory/ overstated recall by 8 points for an entire session.
- Recall rises monotonically as a retrieval threshold falls, so fitting on recall alone drives the threshold down until the gate stops firing.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** The three-phase lifecycle for client-side relay consumption is Connect → Run → Dispose.
  - The evidence states the three-phase lifecycle as Connect → Run → Dispose under client-side relay consumption and the claim reproduces exactly that sequence with that qualifier.
- **PASS** In Continuum Engine, Channel<T> bridges transport callbacks into async processing.
  - The evidence states Channel<T> bridges transport callbacks into async processing and the claim reproduces that mechanism without addition.
- **PASS** In Continuum Engine, completion is determined by counting terminal events, without waiting for channel or transport close.
  - The evidence instructs counting terminal events for completion and not waiting for channel or transport close and the claim restates that rule without addition.
- **PASS** In Continuum Engine, the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields.
  - The evidence states the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields and the claim reproduces both parts of that design.
- **PASS** In Continuum Engine, send and receive are fully decoupled via Task.WhenAll, and neither blocks the other.
  - The evidence states send and receive are fully decoupled via Task.WhenAll with neither blocking the other and the claim reproduces that mechanism and consequence without addition.

**Missed**
- The reference example for client-side relay consumption is src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In the .NET SDK, a [WorkflowSignal] method name with an Async suffix has the suffix stripped by the server, so SendPromptAsync registers as SendPrompt, and calling SignalAsync with the full name SendPromptAsync delivers the signal but silently drops it because no handler matches, leaving the workflow on WaitConditionAsync forever. — unsupported, unfaithful, not atomic
  - The evidence says the .NET SDK strips the suffix, while the claim attributes stripping to the server and compounds registration with the mismatch consequence.
- **FAIL** In the .NET SDK, a query method name with an Async suffix has the suffix stripped by the server, so GetStateAsync registers as GetState. — unsupported, unfaithful
  - The evidence supports the query convention and GetState example, but the claim wrongly attributes stripping to the server rather than the SDK convention stated.
- **PASS** In Continuum Engine, signal and query names should always be defined as constants in a constants class (e.g., ChatConstants, AgentConstants) rather than hardcoded at call sites.
  - The evidence directly requires constants instead of hardcoding signal and query names, and the claim states that one rule without adding unsupported detail.
- **FAIL** In Continuum Engine, AddTemporalClient must use the two-arg overload (connectionString, namespace) because the hosted worker expects the client to be fully configured via this path. — wrong kind (should be Rule)
  - The evidence states AddTemporalClient must use the two-arg overload because the hosted worker expects full configuration that way, making this a rule with its reason.
- **FAIL** In Continuum Engine, BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker won't crash the host on failure and errors are only visible in logs; if the worker starts but never processes workflows, silent connection errors should be checked. — not atomic, wrong kind (should be Definition)
  - The evidence defines the effect of BackgroundServiceExceptionBehavior.Ignore and separately gives a diagnostic check, so the claim combines a definition with troubleshooting advice.
- **FAIL** In Continuum Engine, AddTemporalClient uses the two-arg overload (connectionString, namespace), enforced as a CHECK constraint on the amount column. — unsupported, unfaithful, not atomic
  - The evidence supports only the two-arg overload, not the invented enforcement as a CHECK constraint on an amount column.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence directs readers to follow existing patterns and the claim states that Continuum Engine code follows existing patterns without adding anything.
- **PASS** In Continuum Engine, comments are only needed to explain non-obvious behavior.
  - The evidence says no comments unless they explain non-obvious behavior and the claim restates that as comments being needed only for non-obvious behavior.
- **PASS** In Continuum Engine, primary constructors are used where the codebase does.
  - The evidence says to use primary constructors where the codebase does and the claim states the same condition.
- **FAIL** In Continuum Engine, `ConfigureAwait(false)` is required in `Core/` only. — unsupported, unfaithful
  - The evidence only restricts ConfigureAwait(false) to Core/ while the claim adds that it is required there, which the evidence does not state.
- **PASS** In Continuum Engine, comments are simple, succinct, and only when needed.
  - The evidence heading says comments are simple, succinct, and only when needed and the claim repeats that wording.
- **PASS** In Continuum Engine, a code comment should be one line unless one line genuinely will not do.
  - The evidence says a comment should be one line unless one line genuinely will not do and the claim states that same exception.
- **PASS** In Continuum Engine, `<remarks>` should be reached for only for a trap that will cost someone an afternoon.
  - The evidence says to reach for remarks only for a trap that will cost someone an afternoon and the claim preserves that only condition.
- **PASS** In Continuum Engine, code should not include history such as "was X until <date>", "renamed from", or what-it-used-to-be, as that is git's job and the journal's.
  - The evidence bans history examples and attributes that material to git and the journal and the claim includes both the ban and its reason.
- **PASS** In Continuum Engine, code comments should avoid restating the design doc, re-arguing a decision, or explaining what a rename touched, and should link the doc if the reader needs it.
  - The evidence bans restating design docs, re-arguing decisions, and explaining rename effects while directing readers to link the doc and the claim preserves those prohibitions and the link instruction.
- **PASS** In Continuum Engine, code comments should comment the trap, not the code, and if the line reads plainly, nothing should be said.
  - The evidence says to comment the trap rather than the code and to say nothing when the line reads plainly and the claim states both parts of that single principle.
- **PASS** In Continuum Engine, a code comment is considered noise if the line reads plainly, such as `// Redis is the fast path` above a Redis call.
  - The evidence gives the Redis fast-path comment as noise for a plainly readable line and the claim uses that example to state the noise principle.
- **FAIL** In Continuum Engine, a doc comment longer than the thing it describes is always wrong, and should be cut or moved to a doc. — unsupported, unfaithful, not atomic
  - The evidence says eight lines on a const string is always wrong and separately says a longer comment should be cut or moved, while the claim generalizes always wrong to any longer comment.
- **FAIL** In Continuum Engine, the formatting section follows the comments rules in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted heading alone gives no predecessor or ordering, while the claim asserts that the formatting section follows the comments rules.
- **PASS** In Continuum Engine, braces must always be used and never omitted, with single-line braces on the same line and multi-line braces on separate lines.
  - The evidence requires braces in both single-line and multi-line forms with the placement shown and the claim states those brace requirements.
- **PASS** In Continuum Engine, `ILogger<T>` must always be the first constructor or method parameter.
  - The evidence says ILogger<T> is always the first constructor or method parameter and the claim states the same always-first requirement.
- **FAIL** In Continuum Engine, the SQL section follows formatting in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted heading alone gives no predecessor or ordering, while the claim asserts that the SQL section follows formatting.
- **PASS** In Continuum Engine SQL code, `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence places private static readonly string fields directly above the first method that uses them and the claim states that placement.
- **PASS** In Continuum Engine SQL, each column in INSERT/UPDATE statements should be on its own line for clean diffs.
  - The evidence says one column per line in INSERT and UPDATE for clean diffs and the claim preserves both the placement and its reason.
- **PASS** In Continuum Engine SQL code, explicit anonymous types should be used for Dapper binding, and records/DTOs should never be passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and prohibits passing records or DTOs directly and the claim states both sides of that rule.
- **FAIL** In Continuum Engine, the JSONB section follows SQL in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted heading alone gives no predecessor or ordering, while the claim asserts that the JSONB section follows SQL.
- **PASS** In Continuum Engine JSONB, constructor parameters are named `{Property}Json` (`string?`) for Dapper mapping.
  - The evidence names constructor parameters {Property}Json as string? for Dapper mapping and the claim states that naming and type.
- **PASS** In Continuum Engine JSONB, computed typed properties deserialize once at construction.
  - The evidence says computed typed properties deserialize once at construction and the claim states that same construction-time behaviour.
- **PASS** In Continuum Engine JSONB, SQL aliases use `metadata AS MetadataJson`.
  - The evidence gives SQL aliases as metadata AS MetadataJson and the claim states that alias.
- **PASS** In Continuum Engine JSONB, writes bind back to the column name.
  - The evidence says writes bind back to the column name and the claim states that write behaviour.
- **PASS** In Continuum Engine, the repo never touches `System.Text.Json` for JSONB.
  - The evidence says the repo never touches System.Text.Json in the JSONB pattern and the claim preserves that never prohibition with the JSONB qualifier.
- **FAIL** In Continuum Engine, the Cache section follows JSONB in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The quoted heading alone gives no predecessor or ordering, while the claim asserts that the Cache section follows JSONB.
- **FAIL** In Continuum Engine, caching should be extracted into reusable `static` helpers with `<T>`, with best-effort null on read failure, swallowed write failure, and logged warnings. — not atomic
  - The evidence contains the helper-extraction rule plus three distinct best-effort behaviours and the claim combines all four assertions into one statement.

**Missed**
- A `<summary>` is usually enough for a code comment.
- Eight lines of doc comment on a `const string` is always wrong.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** The `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1`. — wrong kind (should be Design)
  - The evidence states that `_ref/` contains upstream reference repos synchronized via `scripts/sync-refs.ps1`, describing its composition and synchronization mechanism rather than its purpose, so the claim is supported and faithful but mis-kinded.
- **PASS** In Continuum Engine, the `_ref/` directory contains read-only reference material, and files under it must not be modified.
  - The evidence states that the material is read-only and prohibits modifying files under `_ref/`, supporting both the characterization and the must-not-modify rule without adding anything beyond the text.
- **FAIL** In Continuum Engine, the full list and upstream sources for reference repos are in `docs/REFS.md`. — wrong kind (should be Behaviour)
  - The evidence directs readers to `docs/REFS.md` for the full list and upstream sources, supporting the claim without adding content, but it describes what that document provides rather than defining a term.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states that money is integer cents and that a float must never be stored, and the claim faithfully restates that prohibition for the ledger.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence states that every write carries a key so a retried write changes nothing, and the claim faithfully restates that requirement and consequence for the ledger.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The evidence pairs integer cents with a CHECK constraint on the amount column, and the claim faithfully presents that constraint as the enforcement mechanism.
- **PASS** In Continuum Engine, the project layout is referenced in docs/STRUCTURE.md.
  - The evidence lists the project layout with a link to the STRUCTURE document, and the claim faithfully states that reference for Continuum Engine.
- **PASS** In Continuum Engine, reference repos are pointed to in docs/REFS.md.
  - The evidence lists reference repos with a link to the REFS document, and the claim faithfully states that reference for Continuum Engine.
- **PASS** In Continuum Engine, local models are referenced in docs/models/LOCAL_LLM.md.
  - The evidence lists local models with a link to the LOCAL_LLM document, and the claim faithfully states that reference for Continuum Engine.
- **PASS** In Continuum Engine, the architecture is referenced in docs/arch/MILESTONE_00.md.
  - The evidence lists the architecture with a link to the MILESTONE_00 document, and the claim faithfully states that reference for Continuum Engine.

