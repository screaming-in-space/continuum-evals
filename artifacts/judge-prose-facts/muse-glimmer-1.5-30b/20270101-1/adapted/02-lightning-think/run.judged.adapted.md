# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `muse-glimmer-1.5-30b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **FAIL** One governing spirit and four mechanical invariants govern the Context Store. — wrong kind (should be Design)
  - The evidence gives one governing spirit and four mechanical invariants as the laws' composition, and the claim restates that composition for the Context Store, so the content is sound but the kind is structural rather than a definition.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence states the laws are ordered by precedence and the claim restates exactly that ordering for the Context Store laws.
- **FAIL** Each law of the Context Store is subordinate to the one above it and meaningless without it. — wrong kind (should be Design)
  - The evidence states each law is subordinate to the one above it and meaningless without it, and the claim restates that single precedence-dependence relationship, so the content is sound but it describes structure rather than a must-rule.
- **FAIL** Law Zero governs where the four mechanical invariants are silent. — wrong kind (should be Behaviour)
  - The evidence states Law Zero governs where they, the four mechanical invariants, are silent, and the claim restates that scope with the antecedent made explicit, so the content is sound but it describes what Law Zero does rather than a must-rule.

**Missed**
- The laws' status is Proposed.
- The laws constrain schema, repository, service, retrieval, and agent tooling.
- Law Zero is not one of the four mechanical invariants.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws require a robot to act to prevent harm.
  - The evidence states Asimov's laws require a robot to must act to prevent harm, and the claim restates that requirement directly.
- **PASS** A memory store must not become a system that decides what is good for you and does it.
  - The evidence says the framing invites a deciding system and that a memory store must not become one, and the claim states that prohibition.
- **FAIL** The Hippocratic model fits better than Asimov's laws for a memory store. — wrong kind (should be Decision)
  - The section context compares the Hippocratic model with Asimov's laws for the memory store, and the claim makes that comparison explicit.
- **FAIL** *Primum non nocere* is a restraint for these four laws. — wrong kind (should be Definition)
  - The evidence calls Primum non nocere a restraint and says restraint is what the four laws are, and the claim paraphrases that characterization.
- **PASS** None of the four laws tells the store to pursue truth, promote good claims, or suppress bad ones.
  - The evidence says none of the laws directs pursuit of truth, promotion of good claims, or suppression of bad ones, and the claim states the same.
- **PASS** Every one of the four laws is a prohibition.
  - The evidence says every one is a prohibition, and the claim restates that for the four laws.
- **FAIL** The four laws are: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — unsupported, unfaithful
  - The evidence lists only three imperatives while the claim presents those three as the four laws, so the enumeration is incomplete and miscounted.
- **PASS** Do not destroy information in the context store.
  - The evidence says do not destroy it in the context of information loss, and the claim expands the pronoun to information in the context store.
- **PASS** Do not make information unreachable in the context store.
  - The evidence says do not make it unreachable in the context of information loss, and the claim expands the pronoun to information in the context store.
- **PASS** Do not let information go unchallengeable in the context store.
  - The evidence says do not let it go unchallengeable in the context of information loss, and the claim expands the pronoun to information in the context store.
- **PASS** Do not obscure where information came from in the context store.
  - The evidence says do not obscure where it came from in the context of information loss, and the claim expands the pronoun to information in the context store.
- **PASS** The four laws are a single obligation applied to the four ways information gets lost: deletion, burial, silencing, and laundering.
  - The evidence says the four laws apply a single obligation to deletion, burial, silencing, and laundering, and the claim restates that structure.
- **FAIL** A store that only ever refrains can be corrected. — wrong kind (should be Behaviour)
  - The evidence says a refraining store can be corrected, and the claim states that capability without temporal or prescriptive framing.
- **FAIL** A store that acts on its own judgement of what is true has to be right. — wrong kind (should be Behaviour)
  - The evidence says a store acting on its own truth judgement has to be right, and the claim states that consequence.
- **FAIL** An earlier draft of the laws said simply "first, lose nothing." — wrong kind (should be Status)
  - The evidence says an earlier draft said 'first, lose nothing', and the claim restates that historical wording.
- **FAIL** Unachievable principles are precisely the ones that get quietly abandoned, which is the failure mode described under *The honest problem with spirit clauses*. — wrong kind (should be Behaviour)
  - The evidence links unachievable principles to quiet abandonment as the named failure mode, and the claim states that link.
- **FAIL** This system loses information constantly and by necessity: a context budget forces omission, retention windows prune events, and erasure requests destroy rows. — not standalone
  - The evidence gives three necessary loss mechanisms for this system, and the claim lists them but leaves the subject as the deictic 'this system'.
- **FAIL** A principle that those all violate is a principle nobody can act on. — not standalone, wrong kind (should be Behaviour)
  - The evidence says a principle violated by those mechanisms is one nobody can act on, and the claim uses 'those' without naming the mechanisms.
- **FAIL** Two clarifications on the medical analogy are provided because both cut against the simple reading. — wrong kind (should be Purpose)
  - The evidence introduces two clarifications because they cut against the simple reading, and the claim gives that reason for providing them.
- **FAIL** *Primum non nocere* is not a prohibition on harm. — wrong kind (should be Definition)
  - The evidence denies that Primum non nocere is a prohibition on harm, and the claim restates that clarification of the term.
- **FAIL** Surgeons cut people open. — wrong kind (should be Behaviour)
  - The evidence states surgeons cut people open, and the claim restates that example of intervention.
- **FAIL** *Primum non nocere* is a priority ordering — a thumb on the scale against intervention, not a ban on it. — wrong kind (should be Definition)
  - The evidence defines Primum non nocere as a priority ordering against intervention rather than a ban, and the claim restates that definition.
- **PASS** The four laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence says the four laws should be read as strong prohibitions with a defined resolution when they collide, and the claim states the same reading rule.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence says 'do no harm' gives no guidance when every option harms and no null action exists, and the claim states that limitation.
- **FAIL** This system has trolley cases. — not standalone
  - The evidence says this system has trolley cases, and the claim states that but leaves the subject as the deictic 'this system'.
- **FAIL** Precedence information can be found at [Precedence](#precedence). — wrong kind (should be Behaviour)
  - The evidence points the reader to Precedence, and the claim recasts that pointer as precedence information being available there.

**Missed**
- The earlier draft principle 'first, lose nothing' is unachievable.
- The situation where every option harms and there is no null action is the trolley problem.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The principles "Be truthful" and "Do no evil" are unusable as written because their force depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — wrong kind (should be Status)
  - Evidence states the principles are unusable because they are levers whose force depends on the definer and redefinition is cheaper than code change, and the claim restates that ground soundly.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making "we comply with Law Zero" unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - Evidence states a spirit clause launders the current definition and makes compliance unfalsifiable when the audited party controls the definition, and the claim matches that statement.
- **FAIL** Don't be evil failed for years before it was removed, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - Evidence states Don't be evil failed years before removal while meaning whatever its author said, and the claim restates that history soundly.
- **FAIL** A definition that closes on itself, such as *good is what we do, and we do good*, is not merely weak but actively provides cover. — wrong kind (should be Behaviour)
  - Evidence states a self-closing definition is not merely weak but actively provides cover, and the claim restates that characterization soundly.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Definition)
  - Evidence states Law Zero is deliberately not a claim about truth or goodness, and the claim matches that scope statement.
- **FAIL** Law Zero is a correspondence property: does what the system shows match what the system holds? — wrong kind (should be Definition)
  - Evidence defines Law Zero as a correspondence property asking whether what the system shows matches what it holds, and the claim reproduces that definition.
- **FAIL** When both sides are inspectable, a mismatch between what the store holds and what the interface presents is a misrepresentation regardless of the claim's truth or agreed meaning of "truth", and nobody needs to adjudicate the world to detect the mismatch. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - Evidence gives a thin-activation example and the inspectability point, while the claim generalizes to any mismatch under an inspectability condition and adds a separate adjudication assertion, making it overgeneral and non-atomic.
- **FAIL** If the store holds a claim with one corroborating author and thin activation, and the interface presents it as settled, that is a misrepresentation whether or not the claim is true or anyone agrees about what "truth" means. — wrong kind (should be Definition)
  - Evidence gives the one-author thin-activation example presented as settled as a misrepresentation regardless of truth or agreement on truth, and the claim matches that example.
- **FAIL** The narrowing says nothing about whether the store's contents are good. — not standalone, wrong kind (should be Definition)
  - Evidence states the narrowing says nothing about whether contents are good, and the claim matches it although 'the narrowing' alone does not identify Law Zero's narrowing.
- **FAIL** The narrowing says only that the store may not lie about itself. — not standalone
  - Evidence states the narrowing says only that the store may not lie about itself, and the claim matches it although 'the narrowing' alone does not identify Law Zero's narrowing.
- **PASS** The store must not present a thin retrieval as a confident one.
  - Evidence bullet says do not present a thin retrieval as confident, and the claim restates that prohibition for the store soundly.
- **PASS** The store must not smooth away uncertainty because the interface looks better without it.
  - Evidence bullet says do not smooth away uncertainty because the interface looks better without it, and the claim restates that prohibition with its stated reason soundly.
- **PASS** A system must say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand, because a system that cannot express ignorance will confabulate.
  - Evidence gives the say-I-do-not-recall instruction with the confabulation consequence, and the claim combines that rule with its reason soundly.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - Evidence states a system that cannot express ignorance will confabulate, and the claim reproduces that behavioural consequence soundly.
- **PASS** A system must show the reasoning when asked, including when it is unflattering.
  - Evidence bullet says show the reasoning when asked including when unflattering, and the claim restates that requirement soundly.
- **PASS** A system must not imply more corroboration, more authority, or more currency than the record supports.
  - Evidence bullet says do not imply more corroboration, authority, or currency than the record supports, and the claim restates that prohibition soundly.
- **FAIL** A store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - Evidence states a store can be wrong about the world and still be truthful, and the claim reproduces that definitional boundary soundly.
- **FAIL** A store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - Evidence states a store cannot be truthful while misrepresenting what it holds, and the claim reproduces that definitional boundary soundly.

**Missed**
- The principles are not unusable because they are vague.
- The correspondence property is much harder to redefine than spirit principles because both sides are inspectable.
- The narrowing costs reach but buys teeth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The test for novel cases

- **FAIL** When the four laws are silent regarding a new feature, ranking tweak, agent tool, or UI affordance, the question about leaving the reader better informed is triggered. — wrong kind (should be Rule)
  - The evidence states that the question follows when the four laws are silent for the listed cases, and the claim restates that trigger without adding conditions, so its content is sound although it states a conditional rule rather than a purpose.
- **FAIL** Does this leave the reader better informed, or merely better persuaded? — not standalone
  - The evidence quotes the better-informed-or-merely-persuaded question verbatim, so the wording is supported and faithful, but the claim leaves the evaluated item as the unnamed pronoun 'this' and therefore cannot be read alone.
- **PASS** If the honest answer is that the change merely persuades, it violates Law Zero, regardless of compliance with the other laws.
  - The evidence states that an honest answer of the second kind violates Law Zero however well the rest is complied with, and the claim expands 'second' and 'rest' to merely persuading and the other laws without strengthening the rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** No claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence states the same prohibition with the First Law cascade exception and the claim reproduces it without addition.
- **PASS** The First Law's cascade may remove a claim entirely at a user's request.
  - The evidence's exception implies the First Law cascade may remove a claim entirely at a user's request and the claim states only that permission.
- **PASS** Preservation without reachability is a sealed vault.
  - The evidence equates preservation without reachability with a sealed vault and the claim reproduces that characterization without addition.
- **FAIL** A claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence defines an unretrievable claim as deleted in every sense that matters and the claim reproduces that equivalence rather than stating a prohibition.
- **PASS** In the Context Store's Second Law, the β floor inside the base-level log enforces activation asymptotes that never run to −∞.
  - The table row gives a β floor inside the base-level log with activation asymptoting and never reaching −∞ and the claim reproduces that mechanism in the Second Law context.
- **PASS** The β floor is applied inside the base-level log.
  - The table row places the β floor inside the base-level log and the claim states only that placement.
- **PASS** The ceiling is `min(raw, ceiling)`, which caps how high a claim goes and never pushes it below `τ`.
  - The table row gives the ceiling as min(raw, ceiling) capping height and never pushing below τ and the claim reproduces both effects.
- **FAIL** The ceiling never pushes a claim below `τ`. — wrong kind (should be Design)
  - The table row states the ceiling never pushes below τ as a property of its operation and the claim states only that property rather than a prohibitive rule.
- **PASS** Candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The table row states candidate generation is unthresholded and union-based so a dormant claim still reaches scoring and the claim reproduces that method and consequence.
- **FAIL** Union-based candidate generation ensures a dormant claim still reaches scoring. — unsupported, unfaithful
  - The evidence attributes reaching scoring to candidate generation that is both unthresholded and union-based, whereas the claim attributes the outcome to union-based generation alone.
- **PASS** An unthresholded deliberate-search path exists alongside gated recall.
  - The table row states an unthresholded deliberate-search path exists alongside gated recall and the claim reproduces that existence without addition.
- **PASS** `SearchCorpusAsync` implements the unthresholded deliberate-search path.
  - The table lists SearchCorpusAsync in the Where column for the unthresholded deliberate-search path and the claim identifies it as implementing that path.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states verbatim that Asimov's laws are chiefly remembered through stories about failure, and the claim repeats that present-tense observation without adding a definition, condition, or strength.
- **FAIL** The laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The evidence states the laws cannot make the store correct, and the claim repeats that limitation exactly with its subject named as the laws.
- **FAIL** The laws preserve that wrongness faithfully and explain it beautifully. — not standalone
  - The evidence states that, when claims are wrong, the laws preserve the wrongness faithfully and explain it beautifully, but the claim's 'that wrongness' has no antecedent when read alone.
- **FAIL** The laws do not prevent burial. — wrong kind (should be Behaviour)
  - The evidence states the laws do not prevent burial, and the claim repeats that single limitation without adding a condition or obligation.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence states reachability guarantees findability rather than being found, and the claim repeats that distinction with reachability named as the subject.
- **FAIL** Ten thousand false claims can bury one true one without breaking a single law. — wrong kind (should be Behaviour)
  - The evidence states ten thousand false claims can bury one true claim without breaking a law, and the claim repeats that possibility exactly.
- **FAIL** Independence-weighted corroboration (R3) blunts burial; it does not solve it. — wrong kind (should be Behaviour)
  - The evidence states independence-weighted corroboration (R3) blunts burial but does not solve it, and the claim repeats that single effectiveness assessment.
- **FAIL** The laws are enforced by code the operator controls. — wrong kind (should be Design)
  - The evidence states the laws are enforced by code the operator controls, and the claim repeats that enforcement dependency without changing its strength.
- **PASS** The laws are only as strong as the audit trail the Fourth Law produces.
  - The evidence states the laws are only as strong as the audit trail the Fourth Law produces, and the claim repeats that dependency exactly.
- **FAIL** An operator who can change the code can change the audit. — wrong kind (should be Behaviour)
  - The evidence states an operator who can change the code can change the audit, and the claim repeats that capability exactly with the operator condition preserved.
- **FAIL** The laws are silent on truth, deliberately. — wrong kind (should be Behaviour)
  - The evidence states the laws are silent on truth deliberately, and the claim repeats both the silence and the deliberate qualifier.
- **PASS** Someone can assert the Earth is flat and the store will keep it, surface it, and let it be contested.
  - The evidence states a flat-Earth assertion is kept, surfaced, and left contestable, and the claim repeats that single treatment example while omitting only the equality clause.
- **FAIL** The laws will not let that claim become the only retrievable one. — not standalone
  - The evidence prohibits letting that claim become the only retrievable one, and the claim repeats that prohibition but leaves 'that claim' unresolved when read alone.
- **FAIL** The laws will not let the contrary evidence be deleted, hidden, or stripped of attribution. — not standalone
  - The evidence prohibits deleting, hiding, or stripping contrary evidence of attribution, and the claim repeats that prohibition but leaves contrary to what unresolved when read alone.
- **FAIL** That is the whole of the protection, and it is weaker than one would like. It is also achievable, which the stronger version is not. — not atomic, not standalone
  - The evidence gives both the weakness and completeness of the protection and its achievability versus a stronger version, but the claim combines two evaluations and relies on 'that' and 'it' without antecedents.
- **FAIL** The gap between the four of them is where the real risk lives. — not standalone, wrong kind (should be Status)
  - The evidence locates the real risk in the gap between the four laws, but the claim's 'the four of them' does not name those laws when read alone.
- **FAIL** Every failure above is a case the rules do not reach. — not standalone, wrong kind (should be Status)
  - The evidence classifies every failure above as outside the rules, but the claim's 'above' and unspecified 'rules' have no antecedent when read alone.
- **FAIL** Burial is legal, misleading order is legal, unreadable provenance is legal. — not atomic, wrong kind (should be Rule)
  - The evidence states burial, misleading order, and unreadable provenance are all legal, and the claim repeats all three but bundles three separate legality assertions into one claim.
- **FAIL** That gap is exactly the territory Law Zero governs. — not standalone, wrong kind (should be Behaviour)
  - The evidence states the gap is Law Zero's territory, but the claim refers to it only as 'that gap' without naming the gap's defining laws when read alone.
- **FAIL** Law Zero is stated first and cannot be delegated to the code. — not atomic
  - The evidence states Law Zero is stated first and cannot be delegated to code, but the claim bundles the separate positional and non-delegation assertions into one claim.

**Missed**
- The Context Store laws will fail too, and their failure modes should be written down rather than discovered.
- A sufficiently determined operator edits the enforcement.
- A flat-Earth assertion is treated exactly as any other claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **FAIL** In the ledger, money is stored as integer cents, never as a float. — unsupported, unfaithful
  - The quoted money rule matches the claim wording, but the adjudication-record section gives no ledger rule and the claim adds a ledger subject the section does not support.
- **FAIL** In the ledger, every write carries a key, so a retried write changes nothing. — unsupported, unfaithful
  - The quoted idempotent-writes rule matches the claim wording, but the adjudication-record section gives no ledger write rule and the claim adds a ledger subject the section does not support.
- **FAIL** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column. — unsupported, unfaithful
  - The quoted table row juxtaposes integer cents with a CHECK constraint but the adjudication-record section gives no ledger enforcement rule and the claim adds an enforcement relation and ledger subject not supported by the section.
- **FAIL** In the Context Store, the Four Laws treat everything as if it were equally replaceable. — wrong kind (should be Behaviour)
  - The evidence says the Four Laws treat store content as if it were equally replaceable and the claim captures that description, but the description is a behaviour rather than a must or must-never rule.
- **PASS** In the Context Store, Derived content includes entries and corpus chunked from an ingested document.
  - The table row gives entries and corpus chunked from an ingested document as the Derived example and the claim states that as an inclusion, which the evidence supports.
- **PASS** In the Context Store, Witnessed content includes a claim extracted from a conversation or a directly typed assertion.
  - The table row gives a claim extracted from a conversation or a directly typed assertion as the Witnessed example and the claim states that as an inclusion, which the evidence supports.
- **PASS** In the Context Store, Adjudicated content includes judgements such as this supersedes that, these two are the same, this source is unreliable, or this claim is wrong.
  - The table row lists the four supersedes, sameness, unreliability, and wrongness judgements as Adjudicated examples and the claim states them as inclusions, which the evidence supports.
- **PASS** Derived content is cheap.
  - The evidence sentence states exactly that Derived content is cheap and the claim repeats that statement without adding a qualifier.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence gives the same chunking, extraction, and bad-ingest triggers for purging and rebuilding Derived content and the claim captures those triggers without adding new ones.
- **FAIL** Adjudications are the opposite of Derived content. — wrong kind (should be Status)
  - The evidence uses opposite in context after the Derived paragraph to contrast Adjudications with Derived content and the claim captures that contrast, but it states no must or must-never rule.
- **FAIL** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and nothing regenerates them. — not atomic
  - The evidence gives both the neuromancer as the unique source of Adjudications and the fact that nothing regenerates them, but the claim joins those two distinct assertions into one claim.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content risks destroying the only irreplaceable thing in the system. — wrong kind (should be Behaviour)
  - The evidence says co-storing Adjudications with regenerable content risks destroying the only irreplaceable thing and the claim captures that risk, but it states a consequence rather than a must or must-never rule.
- **PASS** In the Context Store, Adjudications live in context_adjudications, which is append-only and outside the purge path.
  - The evidence states that Adjudications live apart in context_adjudications as append-only and outside the purge path and the claim repeats that storage design without adding properties.

**Missed**
- Not everything in the store is equally replaceable.
- Derived content is reproducible by re-ingesting the document.
- Witnessed content is not reproducible because the moment happened once.
- Adjudicated content is never reproducible because it is human judgement.
- Purging and rebuilding Derived content should be possible freely.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence states a purge-and-rebuild mints new entry_id values so judgements referencing one dangle, and the claim asserts exactly that behaviour.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence states adjudications anchor on content hash plus source path plus section path, and the claim asserts that anchoring design without adding to it.
- **PASS** When the material has changed, the anchor fails to resolve, loudly.
  - The evidence states that when material has changed the anchor fails to resolve loudly, and the claim asserts that same conditional behaviour.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - The evidence in context evaluates that loud failure as correct rather than unfortunate, and the claim asserts that same evaluation for the loud failure.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence gives the non-transfer rule for a neuromancer's judgement with the reasons that a rewrite may fix the adjudicated issue or introduce a new one, and the claim asserts that rule and reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The evidence states a dangling adjudication becomes a queue item with the quoted wording as the honest outcome, and the claim asserts that same outcome which is behaviour rather than temporal status.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence states silently re-applying would be fabrication and silently dropping would be loss, and the claim asserts both consequences for a dangling adjudication.
- **FAIL** When the anchor fails to resolve, it does so loudly and that is correct rather than unfortunate. — not atomic
  - The evidence gives both the loud failure behaviour and its correctness evaluation, but the claim merges those two separate assertions into one claim.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence gives the non-transfer rule for a neuromancer's judgement with the reasons that a rewrite may fix the adjudicated issue or introduce a new one, and the claim asserts that rule and reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The evidence states a dangling adjudication becomes a queue item with the quoted wording as the honest outcome, and the claim asserts that same outcome which is behaviour rather than temporal status.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence states silently re-applying would be fabrication and silently dropping would be loss, and the claim asserts both consequences for a dangling adjudication.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence states a purge-and-rebuild mints new entry_id values so judgements referencing one dangle, and the claim asserts exactly that behaviour.
- **FAIL** Adjudications anchor on content hash plus source path plus section path, which identity that a rebuild reproduces when the underlying material is unchanged. — not atomic
  - The evidence gives both the anchor components and that a rebuild reproduces that identity when material is unchanged, but the claim merges those two assertions into one claim.
- **FAIL** When the material has changed, the anchor fails to resolve loudly, which is correct rather than unfortunate. — unsupported, unfaithful, not atomic
  - The quoted evidence gives only the loud failure when material has changed, but the claim adds that this is correct rather than unfortunate which the quote does not state.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - The evidence in context evaluates that loud failure as correct rather than unfortunate, and the claim asserts that same evaluation for the loud failure.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence gives the non-transfer rule for a neuromancer's judgement with the reasons that a rewrite may fix the adjudicated issue or introduce a new one, and the claim asserts that rule and reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The evidence states a dangling adjudication becomes a queue item with the quoted wording as the honest outcome, and the claim asserts that same outcome which is behaviour rather than temporal status.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence states silently re-applying would be fabrication and silently dropping would be loss, and the claim asserts both consequences for a dangling adjudication.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence states a purge-and-rebuild mints new entry_id values so judgements referencing one dangle, and the claim asserts exactly that behaviour.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Being explicit about which parties are currently hard to tamper with answers the question of what is actually holding the system up, because the answer is changing.
  - The evidence says being explicit is worth it because the answer is changing and the section heading frames the question as what is holding the system up, so the claim faithfully restates that purpose.
- **PASS** Today the reasoner is a partial check.
  - The evidence states that today the reasoner is a partial check and the claim repeats it exactly while keeping the today qualifier.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The evidence states that a hosted frontier model is a party the operator cannot silently modify and the claim repeats that characteristic without addition.
- **PASS** If the store is captured but the model is not, the model can notice decline to assert what the retrieval does not support or flag that a context looks one-sided.
  - The evidence gives the conditional store-captured-but-model-not scenario and the two ways the model can notice, and the claim repeats both without changing them.
- **FAIL** That is a genuine if accidental separation of powers. — not standalone
  - The evidence calls the arrangement a genuine if accidental separation of powers, but the claim uses the pronoun That for that arrangement and therefore cannot stand alone.
- **FAIL** It is temporary that local models are not yet the default or fully viable in all contexts. — unsupported, unfaithful
  - The evidence uses It is temporary for the hosted-model separation described just before, whereas the claim wrongly says local models are not yet the default or fully viable, contradicting the next sentence that LM Studio is the default.
- **FAIL** Local models are already viable here with LM Studio as the default provider and will only get easier to run well. — not atomic
  - The evidence combines current viability, LM Studio being the default provider, and future ease of use, and the claim packs those three distinct assertions into one claim.
- **PASS** A locally-run model can be fine-tuned system-prompted or weight-edited to confabulate on command at which point the operator controls both the record and the reasoner and the separation is gone.
  - The evidence gives the manipulation methods and the resulting operator control of both the record and the reasoner and loss of separation as one causal scenario, and the claim repeats that chain without addition.
- **FAIL** Two consequences follow from the threat model discussion. — wrong kind (should be Status)
  - The evidence gives the lead-in Two consequences following the threat-model discussion, so the count and source are supported, but the claim states a present structural fact rather than an Intent about future behaviour.
- **PASS** No safeguard may depend on model behaviour because if enforcement leans on the LLM noticing it evaporates exactly when it is needed.
  - The evidence states the prohibition and its reason that leaning on the LLM noticing evaporates exactly when it is needed, and the claim repeats the rule and its reason as one assertion.
- **FAIL** The strongest argument is for keeping the Four Laws mechanical and in the data layer and for Law Zero being a correspondence property rather than a judgement the model is asked to make. — not atomic
  - The evidence gives two separate prescriptions, keeping the Four Laws mechanical and in the data layer and making Law Zero a correspondence property rather than a model judgement, but the claim packs both prescriptions into one claim.
- **PASS** The durable defence is tamper-evidence, not incorruptibility.
  - The evidence states that the durable defence is tamper-evidence rather than incorruptibility, and the claim repeats that rule without adding to it while omitting the neither-built detail.
- **PASS** Each context_lineage row carries a hash of its predecessor so that retroactive edits stop being silent the chain breaks and an operator can still change the audit but not invisibly.
  - The evidence describes each context_lineage row carrying a predecessor hash and the resulting break on retroactive edits and non-invisible operator changes, and the claim repeats that design and its effects without addition.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim not merely an agent so that a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together.
  - The evidence proposes that AuthorKind.Agent record the model and version so swaps or fine-tunes become visible discontinuities and assertions stay distinguishable, and the claim repeats that proposal and its effects without addition.
- **FAIL** Both are cheap additions to context_lineage which is already append-only neither prevents capture but both make it legible afterwards the only category of defence that survives the operator being the adversary. — not atomic, not standalone
  - The evidence gives several distinct points about cheap additions, existing append-only status, non-prevention, legibility, and uniqueness, but the claim packs them into one Both statement that does not name the two mechanisms.

**Missed**
- The current reasoner partial check and separation of powers are temporary.
- The two tamper-evidence mechanisms, hash-chained lineage and model identity provenance, are neither built yet.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** When two laws conflict, the lower number wins.
  - The evidence states that the lower number wins where two laws conflict and the claim restates that precedence exactly, so it is sound.
- **FAIL** The lower number winning handles ordering. — wrong kind (should be Behaviour)
  - The evidence says that the lower-number rule handles ordering and the claim restates that effect without adding a prescription, so it is sound.
- **FAIL** The lower number winning does not handle the harder shape where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - The evidence says the lower-number rule does not handle cases where every option violates something and refusal is itself a choice, and the claim restates that limitation with its definition, so it is sound.
- **FAIL** Restraint-only ethics have nothing to say about the trolley cases. — wrong kind (should be Behaviour)
  - The evidence says restraint-only ethics have nothing to say there in the harder cases and the claim restates that as applying to trolley cases without adding a claim, so it is sound.
- **FAIL** "Do no harm" assumes a null action exists. — wrong kind (should be Definition)
  - The evidence states that Do no harm assumes a null action exists and the claim reproduces that assumption exactly, so it is sound.
- **FAIL** The trolley problem is the standing counterexample, and this system has genuine trolley cases that are not hypotheticals but paths that execute on every request. — not atomic, not standalone, wrong kind (should be Status)
  - The evidence supports both parts, but the claim joins the trolley problem being a standing counterexample to the system having genuine cases executing on every request and uses this system without naming the Context Store, so it is non-atomic and not fully standalone.
- **FAIL** In the Context Store's trolley case for Context budget, including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — wrong kind (should be Design)
  - The evidence table gives including entry A as excluding entry B and injecting nothing as also a choice usually worse, and the claim reproduces both parts of the Context budget case, so it is sound.
- **FAIL** In the Context Store's trolley case for Retention window, pruning old reference events destroys the record, and unbounded growth makes the store unusable which loses everything. — wrong kind (should be Design)
  - The evidence table gives pruning old reference events as destroying the record and unbounded growth as making the store unusable and losing everything, and the claim reproduces both parts, so it is sound.
- **FAIL** In the Context Store's trolley case for Erasure request, honouring it destroys the record and refusing it harms the person; retaining by default is a decision, not neutrality. — wrong kind (should be Design)
  - The evidence table gives honouring an erasure request as destroying the record, refusing it as harming the person, and retaining by default as a decision rather than neutrality, and the claim reproduces those parts, so it is sound.
- **FAIL** In the Context Store's trolley case for Contested claim under budget, surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — wrong kind (should be Design)
  - The evidence table gives surfacing one side as possibly worse than surfacing neither and omitting both as removing the disagreement from view, and the claim preserves the may and reproduces both parts, so it is sound.
- **FAIL** In the Context Store's trolley case for Retrieval noise ε, accepting occasional retrieval failure entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence attributes entrenching the ranking's own bias to determinism rather than to accepting occasional retrieval failure, so the claim inverts the subject and is unsupported and unfaithful.
- **FAIL** Assembly is structurally a trolley problem. — wrong kind (should be Design)
  - The evidence states that Assembly is structurally a trolley problem and the claim reproduces that structural characterization exactly, so it is sound.
- **FAIL** Every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — not atomic, wrong kind (should be Behaviour)
  - The evidence supports both clauses, but the claim joins every context being a decision about omission to omission being the harm the Second Law exists to prevent, answering two different questions, so it is non-atomic.
- **FAIL** The laws are in tension with the operational reality of the system on every single request. — wrong kind (should be Status)
  - The evidence states that the laws are in tension with operational reality on every single request and the claim reproduces that tension exactly, so it is sound.
- **FAIL** Pretending otherwise would make the laws decorative. — not standalone, wrong kind (should be Behaviour)
  - The evidence says pretending otherwise would make them decorative and the claim reproduces that consequence for the laws, but otherwise depends on the preceding tension claim, so it is not fully standalone.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **FAIL** Three steps, in order, replace "do no harm" where harm is forced. — unsupported, unfaithful
  - The evidence states only 'Three steps, in order,' while the claim adds that they replace 'do no harm' where harm is forced, so the quoted evidence does not support the added replacement assertion.
- **FAIL** This replaces "do no harm" where harm is forced. — not standalone
  - The evidence states that this replaces 'do no harm' where harm is forced, matching the claim, but the claim's subject is the pronoun 'This' rather than a named subject.
- **PASS** **1. Prefer the reversible harm.**
  - The evidence gives the heading '1. Prefer the reversible harm,' exactly matching the claim as a single imperative rule.
- **FAIL** In the resolution rule, omitting an entry from one context is reversible, because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence states omitting an entry from one context is reversible because the next turn can include it, matching the claim's descriptive reversibility assertion and reason.
- **FAIL** In the resolution rule, deleting a row is not reversible. — wrong kind (should be Behaviour)
  - The evidence 'Deleting a row is not' resolves in context to not reversible, matching the claim's single descriptive assertion.
- **FAIL** In the resolution rule, pruning an event is not reversible. — wrong kind (should be Behaviour)
  - The evidence 'Pruning an event is not' resolves in context to not reversible, matching the claim's single descriptive assertion.
- **PASS** In the resolution rule, where the choice is between a loss that can be undone and one that cannot, take the reversible one, even when it is larger in the moment.
  - The evidence states to take the reversible loss even when larger in the moment, matching the claim as a single rule.
- **FAIL** This principle is already load-bearing elsewhere in the design: decay is a view rather than a write, supersession appends rather than deletes. — not atomic, not standalone
  - The evidence bundles two distinct design examples, decay as a view rather than a write and supersession appending rather than deleting, under the pronoun 'This principle,' so the claim is not atomic and not standalone.
- **FAIL** Precedence just makes the reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Behaviour)
  - The evidence says Precedence makes 'it' explicit as the tiebreaker and the preceding sentence identifies that principle as the reversible-harm principle, matching the claim's description of what Precedence does.
- **PASS** **2. Make the choice visible. Never omit silently.**
  - The evidence gives the heading requiring visible choices and prohibiting silent omission, matching the claim as one visibility rule stated positively and negatively.
- **FAIL** In the resolution rule, the system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - The evidence states the system cannot decide which side of a trolley case is better, matching the claim as a capability description.
- **FAIL** In the resolution rule, the system can refuse to hide that it pulled the lever. — wrong kind (should be Behaviour)
  - The evidence states it can refuse to hide that it pulled the lever, with the claim naming the system as subject, matching the claim as a capability description.
- **PASS** In the resolution rule, an assembly that omits must say so — how many candidates cleared threshold, how many were included, on what ordering.
  - The evidence requires an omitting assembly to say how many candidates cleared threshold, how many were included, and on what ordering, matching the claim as one reporting rule.
- **PASS** In the resolution rule, a pruning pass must record what it pruned.
  - The evidence requires a pruning pass to record what it pruned, matching the claim as a single rule.
- **FAIL** In the resolution rule, this is Law Zero as a correspondence property doing its actual work: if you lost something, representing the result as complete is a misrepresentation of what you hold. — not standalone, wrong kind (should be Definition)
  - The evidence identifies this as Law Zero as a correspondence property and says representing a loss as complete is a misrepresentation, but the claim retains the unresolved pronoun 'this' as its subject.
- **PASS** **3. Where the harm is irreversible and forced, escalate rather than decide.**
  - The evidence gives the heading to escalate rather than decide where harm is irreversible and forced, matching the claim as a single rule.
- **PASS** In the resolution rule, the system does not get to make an unrecoverable choice unilaterally.
  - The evidence states the system does not get to make an unrecoverable choice unilaterally, matching the claim as a single prohibition.
- **FAIL** In the resolution rule, it gets to demand one — from explicit configured policy, or from the neuromancer. — not standalone
  - The evidence states it gets to demand one from explicit configured policy or the neuromancer, but the claim's subject and object remain the pronouns 'it' and 'one' rather than named subjects.
- **PASS** In the resolution rule, an irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The evidence calls an irreversible silent heuristic decision the worst available outcome because it is both unrecoverable and unattributed, matching the claim as one evaluative assertion with its reason.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, one should build through the Console first, against the real stores and models.
  - The evidence imperatively directs building through the Console first against the real stores and models, and the claim restates that same direction without addition.
- **PASS** In Continuum Engine, once a step works in the Console, one should move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence says once a step works there to move it into a Temporal workflow starting after the source lands in Postgres, and the claim preserves that trigger and timing.
- **PASS** In Continuum Engine, the Console only parses arguments, composes DI and prints.
  - The evidence states the Console only parses arguments, composes DI and prints, and the claim repeats that exhaustive list exactly.
- **FAIL** In Continuum Engine, the feature logic lives in a Core project, and the Console calls it through the service layer. — not atomic, wrong kind (should be Design)
  - The evidence gives both the Core-project location of feature logic and the Console's service-layer call, but the claim merges those two distinct design assertions into one.
- **PASS** In Continuum Engine, the Console never resolves a repository.
  - The evidence states the Console never resolves a repository, and the claim restates that prohibition exactly.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls.
  - The evidence defines a Temporal activity as a thin wrapper over the same class the Console calls, and the claim repeats that construction exactly.
- **PASS** In Continuum Engine, a Temporal workflow runs what the Console proved.
  - The evidence concludes that what the Console proved is what the workflow runs, and the claim paraphrases that consequence without strengthening it.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states a working prototype moves out of the Console into a reusable project where that makes sense, and the claim preserves that condition exactly.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, .NET 10 / C# 14.0 must not target older frameworks.
  - The evidence states .NET 10 / C# 14.0 with do not target older frameworks and the claim restates that prohibition for Continuum Engine.
- **PASS** In Continuum Engine, SQL must never be concatenated; all queries must be parameterized and co-located using Dapper + Npgsql.
  - The evidence requires Dapper + Npgsql only and all SQL parameterized, co-located and never concatenated, matching the claim's SQL rule.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script in Continuum.PostgreSql/Scripts/00_init/ or the row in Scripts/01_seed/; never add an update script, as DbUp journals by name and the dev database must be rebuilt to apply edits, and its data is disposable and dropped after extraction tests.
  - The evidence gives the init-script and seed-row locations, the never-add-update rule, DbUp journaling, rebuild, and disposable data dropped after extraction tests, all of which the claim restates.
- **PASS** In Continuum Engine, existing update scripts get folded in and deleted when init scripts are edited to always build the current database.
  - The evidence states init scripts alone must always build the current database so existing update scripts get folded in and deleted, which the claim restates in conditional form.
- **PASS** In Continuum Engine, Temporal workflows are deterministic, and non-determinism is allowed only inside Activities.
  - The evidence states Temporal workflows are deterministic and non-determinism is only inside Activities, exactly as the claim asserts.
- **PASS** In Continuum Engine, clients never see Redis keys; they only see Gateway URLs and attach tokens.
  - The evidence states clients never see Redis keys and only see Gateway URLs plus attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers; only Workers execute inference.
  - The evidence states Gateways never call inference providers and only Workers execute inference, matching the claim.
- **PASS** In Continuum Engine, CommunityToolkit Span-based overloads are preferred for zero-copy with no intermediate byte arrays.
  - The evidence prefers Span-based CommunityToolkit overloads with zero-copy and no intermediate byte arrays, matching the claim.
- **PASS** In Continuum Engine, developers must write a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for new code touching hot paths or allocation-sensitive areas, using [MemoryDiagnoser] + [ShortRunJob] and committing the benchmark alongside the code for reproducibility.
  - The evidence requires a BenchmarkDotNet benchmark in the named project for hot or allocation-sensitive code using MemoryDiagnoser and ShortRunJob and committed with the code, matching the claim.
- **FAIL** In Continuum Engine, parameters must be fitted on a balanced objective of recall and correct abstention, with invariant mechanisms applied as admissibility filters over the parameter grid rather than judging cells by eye. — not atomic
  - The evidence gives two distinct fitting prescriptions, a balanced objective and admissibility filters for invariants, which the claim bundles although they answer different questions.
- **FAIL** On 2026-09-21 in Continuum Engine, the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units. — wrong kind (should be Status)
  - The evidence reports a dated 2026-09-21 rejection of the top-scoring configuration for failing cold-start reachability by 0.08 units, matching the claim as a historical fact rather than a rule.
- **FAIL** In Continuum Engine, primary sources must be read directly; search summaries are not citations, and where a source cannot be read, the claim must be marked as secondary with an explanation so the recheck list exists when access arrives. — not atomic
  - The evidence gives a read-primary-source rule and a separate mark-as-secondary rule for unreadable sources, which the claim bundles although they answer different conditional questions.
- **FAIL** On 2026-09-21, four primary sources were worked from summaries due to no PDF text extractor being installed; after installing pdftotext -layout, the re-read overturned five claims, three about this codebase's own activation spec. — not standalone, wrong kind (should be Status)
  - The evidence reports four sources worked from summaries without a PDF extractor and a pdftotext re-read overturning five claims including three on activation spec, matching the claim as a dated historical fact, but the claim refers to 'this codebase' rather than naming Continuum Engine in full.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from worked examples or tutorial models.
  - The evidence forbids quoting example-model settings as defaults and requires defaults from the reference manual or source, matching the claim including tutorial models.
- **PASS** In Continuum Engine, an evaluation corpus must not contain any documents describing the evaluation, as design docs, result tables, and journal entries about a harness score as gold when that harness searches them cause invisible inflation.
  - The evidence forbids evaluation-describing documents in a corpus and explains design docs and result tables score as gold invisibly, matching the claim's rule and reason.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
  - The evidence states hand-maintained exclusion lists do not work because the contaminating document is always written after the list, matching the claim's statement and reason.
- **PASS** In Continuum Engine, contamination must be enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence requires enforcement in code by failing the run when a corpus section mentions an arm or probe identifier, matching the claim.

**Missed**
- The older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched.
- Recall rises monotonically as a retrieval threshold falls, so fitting on recall alone drives the threshold until the gate stops firing while the headline improves and the mechanism dies.
- pdftotext is available and should be used, and curl -sk should fetch the paper if it is not already in docs/research/.
- ACT-R tutorial models set :rt -2, :ans 0.4 and :lf 0.63, whereas the architecture defaults are 0.0, nil and 1.0.
- Multiple secondary sources repeat the tutorial numbers as canonical and the error propagates silently into constants that are then fitted around.
- A results table in docs/research/memory/ overstated recall by 8 points for an entire session.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** The three-phase lifecycle for client-side relay consumption is Connect → Run → Dispose.
  - The evidence states the three-phase lifecycle as Connect → Run → Dispose and the claim asserts the same sequence for client-side relay consumption, so it is sound.
- **PASS** In Continuum Engine, Channel<T> bridges transport callbacks into async processing.
  - The evidence states that Channel<T> bridges transport callbacks into async processing and the claim asserts the same bridging role, so it is sound.
- **PASS** In Continuum Engine, completion is determined by counting terminal events, without waiting for channel or transport close.
  - The evidence directs counting terminal events for completion and not waiting for channel or transport close, and the claim asserts the same rule, so it is sound.
- **PASS** In Continuum Engine, the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields.
  - The evidence states the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields, and the claim asserts both, so it is sound.
- **PASS** In Continuum Engine, send and receive are fully decoupled via Task.WhenAll, and neither blocks the other.
  - The evidence states send and receive are decoupled via Task.WhenAll and neither blocks the other, and the claim asserts the same, so it is sound.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In the .NET SDK, a [WorkflowSignal] method name with an Async suffix has the suffix stripped by the server, so SendPromptAsync registers as SendPrompt, and calling SignalAsync with the full name SendPromptAsync delivers the signal but silently drops it because no handler matches, leaving the workflow on WaitConditionAsync forever. — unsupported, unfaithful, not atomic
  - The section says the .NET SDK strips the suffix and the mismatched signal is delivered then silently dropped leaving the workflow waiting forever, but the claim attributes the stripping to the server and bundles registration with the mismatch consequence.
- **FAIL** In the .NET SDK, a query method name with an Async suffix has the suffix stripped by the server, so GetStateAsync registers as GetState. — unsupported, unfaithful
  - The section says the same convention applies to queries and GetStateAsync registers as GetState, but the claim attributes the stripping to the server rather than the SDK.
- **PASS** In Continuum Engine, signal and query names should always be defined as constants in a constants class (e.g., ChatConstants, AgentConstants) rather than hardcoded at call sites.
  - The evidence states to always use constants and never hardcode signal or query names in a constants class, and the claim restates that rule without adding stronger requirements.
- **FAIL** In Continuum Engine, AddTemporalClient must use the two-arg overload (connectionString, namespace) because the hosted worker expects the client to be fully configured via this path. — wrong kind (should be Rule)
  - The evidence requires the two-arg AddTemporalClient overload because the hosted worker expects full configuration via that path, and the claim restates the rule and its reason.
- **FAIL** In Continuum Engine, BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker won't crash the host on failure and errors are only visible in logs; if the worker starts but never processes workflows, silent connection errors should be checked. — not atomic, wrong kind (should be Behaviour)
  - The evidence explains that Ignore prevents hosted services including the Temporal worker from crashing the host with errors only in logs and advises checking silent connection errors if the worker does not process, but the claim bundles the effect with separate diagnostic advice.
- **FAIL** In Continuum Engine, AddTemporalClient uses the two-arg overload (connectionString, namespace), enforced as a CHECK constraint on the amount column. — unsupported, unfaithful, not atomic, wrong kind (should be Rule)
  - The evidence requires the two-arg AddTemporalClient overload and does not mention any CHECK constraint or amount column, but the claim adds that false enforcement mechanism.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence states to follow existing patterns and the claim restates that as a Continuum Engine rule without adding anything.
- **PASS** In Continuum Engine, comments are only needed to explain non-obvious behavior.
  - The evidence states no comments unless they explain non-obvious behavior and the claim restates that restriction accurately.
- **PASS** In Continuum Engine, primary constructors are used where the codebase does.
  - The evidence states to use primary constructors where the codebase does and the claim restates that conditional use accurately.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is required in `Core/` only.
  - The evidence states ConfigureAwait(false) in Core/ only within a rules list and the claim restates that scope restriction as a requirement limited to Core/.
- **PASS** In Continuum Engine, comments are simple, succinct, and only when needed.
  - The evidence heading states comments are simple, succinct, and only when needed and the claim restates those three qualities accurately.
- **PASS** In Continuum Engine, a code comment should be one line unless one line genuinely will not do.
  - The evidence states one line unless one line genuinely will not do and the claim restates that length rule while omitting only the additional summary detail.
- **PASS** In Continuum Engine, `<remarks>` should be reached for only for a trap that will cost someone an afternoon.
  - The evidence states to reach for remarks only for a trap that will cost someone an afternoon and the claim restates that restriction accurately.
- **PASS** In Continuum Engine, code should not include history such as "was X until <date>", "renamed from", or what-it-used-to-be, as that is git's job and the journal's.
  - The evidence forbids history examples and attributes them to git and the journal and the claim restates both the prohibition and its reason accurately.
- **PASS** In Continuum Engine, code comments should avoid restating the design doc, re-arguing a decision, or explaining what a rename touched, and should link the doc if the reader needs it.
  - The evidence forbids restating the design doc, re-arguing decisions, or explaining rename effects and directs linking the doc instead and the claim restates all of that accurately.
- **PASS** In Continuum Engine, code comments should comment the trap, not the code, and if the line reads plainly, nothing should be said.
  - The evidence says comment the trap not the code and say nothing when the line reads plainly and the claim restates both parts of that single principle accurately.
- **PASS** In Continuum Engine, a code comment is considered noise if the line reads plainly, such as `// Redis is the fast path` above a Redis call.
  - The evidence gives the plain-line instruction and calls the Redis fast-path comment noise and the claim restates that example as noise for a plain line.
- **FAIL** In Continuum Engine, a doc comment longer than the thing it describes is always wrong, and should be cut or moved to a doc. — unsupported, unfaithful
  - The evidence calls eight lines on a const string always wrong and says longer comments should be cut or moved, but the claim generalizes always wrong to any comment longer than its subject.
- **FAIL** In Continuum Engine, the formatting section follows the comments rules in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence contains only the Formatting heading and the claim asserts a relationship to the comments rules that the heading alone does not state.
- **PASS** In Continuum Engine, braces must always be used and never omitted, with single-line braces on the same line and multi-line braces on separate lines.
  - The evidence requires braces always and specifies single-line and multi-line placement and the claim restates all three elements accurately.
- **PASS** In Continuum Engine, `ILogger<T>` must always be the first constructor or method parameter.
  - The evidence states ILogger<T> is always the first constructor/method parameter and the claim restates that always-first rule accurately.
- **FAIL** In Continuum Engine, the SQL section follows formatting in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence contains only the SQL heading and the claim asserts it follows formatting that the heading alone does not state.
- **PASS** In Continuum Engine SQL code, `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence places private static readonly string fields directly above the first method that uses them and the claim restates that placement accurately.
- **PASS** In Continuum Engine SQL, each column in INSERT/UPDATE statements should be on its own line for clean diffs.
  - The evidence requires one column per line in INSERT/UPDATE for clean diffs and the claim restates both the placement and its reason accurately.
- **PASS** In Continuum Engine SQL code, explicit anonymous types should be used for Dapper binding, and records/DTOs should never be passed directly.
  - The evidence requires explicit anonymous types for Dapper binding and forbids passing records/DTOs directly and the claim restates both sides accurately.
- **FAIL** In Continuum Engine, the JSONB section follows SQL in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence contains only the JSONB heading and the claim asserts it follows SQL that the heading alone does not state.
- **FAIL** In Continuum Engine JSONB, constructor parameters are named `{Property}Json` (`string?`) for Dapper mapping. — wrong kind (should be Design)
  - The evidence defines constructor parameters as {Property}Json of type string? for Dapper mapping and the claim restates that JSONB pattern structure accurately.
- **PASS** In Continuum Engine JSONB, computed typed properties deserialize once at construction.
  - The evidence states computed typed properties deserialize once at construction and the claim restates that JSONB design detail accurately.
- **PASS** In Continuum Engine JSONB, SQL aliases use `metadata AS MetadataJson`.
  - The evidence specifies the SQL alias metadata AS MetadataJson and the claim restates that alias accurately.
- **PASS** In Continuum Engine JSONB, writes bind back to the column name.
  - The evidence states writes bind back to the column name and the claim restates that JSONB write design accurately.
- **PASS** In Continuum Engine, the repo never touches `System.Text.Json` for JSONB.
  - The evidence states the repo never touches System.Text.Json in the JSONB pattern and the claim restates that prohibition accurately with its JSONB scope.
- **FAIL** In Continuum Engine, the Cache section follows JSONB in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence contains only the Cache heading and the claim asserts it follows JSONB that the heading alone does not state.
- **FAIL** In Continuum Engine, caching should be extracted into reusable `static` helpers with `<T>`, with best-effort null on read failure, swallowed write failure, and logged warnings. — not atomic
  - The evidence gives both helper extraction with <T> and best-effort failure handling, and the claim accurately restates both but bundles two distinct questions into one claim.

**Missed**
- A `<summary>` is usually enough for a code comment.
- Eight lines of doc comment on a `const string` is always wrong.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** The `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1`. — wrong kind (should be Design)
  - The evidence states that the `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1` and the claim repeats that exactly, but this describes its parts and synchronization mechanism rather than its purpose.
- **PASS** In Continuum Engine, the `_ref/` directory contains read-only reference material, and files under it must not be modified.
  - The evidence describes the material as read-only and says not to modify files under `_ref/` and the claim restates that prohibition with its read-only basis without adding content.
- **FAIL** In Continuum Engine, the full list and upstream sources for reference repos are in `docs/REFS.md`. — wrong kind (should be Behaviour)
  - The evidence directs readers to `docs/REFS.md` for the full list and upstream sources and the claim restates that location, which describes what the document provides rather than defining a term.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states money is integer cents and never to store a float, which the claim restates as a ledger rule without adding beyond that context.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence states every write carries a key so a retried write changes nothing, which the claim reproduces as an idempotent-writes rule with its consequence.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The evidence pairs 'Integer cents' with 'a CHECK constraint on the amount column', which the claim restates as that rule being enforced by the constraint.
- **PASS** In Continuum Engine, the project layout is referenced in docs/STRUCTURE.md.
  - The evidence labels 'Project layout' with a link displayed as docs/STRUCTURE.md, which the claim restates as a reference to that document.
- **PASS** In Continuum Engine, reference repos are pointed to in docs/REFS.md.
  - The evidence labels 'Reference repos' with a link displayed as docs/REFS.md, which the claim restates as a pointer to that document.
- **PASS** In Continuum Engine, local models are referenced in docs/models/LOCAL_LLM.md.
  - The evidence labels 'Local models' with a link displayed as docs/models/LOCAL_LLM.md, which the claim restates as a reference to that document.
- **PASS** In Continuum Engine, the architecture is referenced in docs/arch/MILESTONE_00.md.
  - The evidence labels 'Architecture' with a link displayed as docs/arch/MILESTONE_00.md, which the claim restates as a reference to that document.

