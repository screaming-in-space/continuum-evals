# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `swift-qwen3.8-27b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **PASS** One governing spirit and four mechanical invariants govern the Context Store.
  - The quote gives the composition as one governing spirit and four mechanical invariants, and the surrounding heading ties that composition to the Context Store, so the definition is sound.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The quote directly states that the laws are ordered by precedence, which is a structural statement about how the law set is arranged.
- **FAIL** Each law of the Context Store is subordinate to the one above it and meaningless without it. — not standalone, wrong kind (should be Design)
  - The quote supports the subordination and dependence on the law above, but the claim uses pronouns and frames a structural dependency as a rule rather than design.
- **FAIL** Law Zero governs where the four mechanical invariants are silent. — wrong kind (should be Behaviour)
  - The quote says Law Zero governs where “they” are silent, which the preceding sentence identifies as the invariants, and this states Law Zero’s function rather than a normative rule.

**Missed**
- The laws of the Context Store are in Proposed status.
- The laws constrain schema, repository, service, retrieval, and agent tooling.
- Law Zero is not one of the four mechanical invariants.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws require a robot to act to prevent harm.
  - The evidence states that Asimov's laws are action-directing and that a robot must act to prevent harm, so the rule is sound.
- **PASS** A memory store must not become a system that decides what is good for you and does it.
  - The evidence explicitly calls that self-deciding system exactly what a memory store must not become.
- **FAIL** The Hippocratic model fits better than Asimov's laws for a memory store. — wrong kind (should be Decision)
  - The section compares the Hippocratic model with Asimov's framing and says the Hippocratic model fits better, making this a model choice rather than a purpose.
- **FAIL** *Primum non nocere* is a restraint for these four laws. — unsupported, unfaithful, wrong kind (should be Definition)
  - The evidence says the principle is a restraint and that these four laws are restraints, but it does not say the principle is a restraint for the four laws.
- **FAIL** None of the four laws tells the store to pursue truth, promote good claims, or suppress bad ones. — wrong kind (should be Definition)
  - The evidence directly states that none of the four laws directs the store toward truth, good claims, or suppression of bad claims.
- **FAIL** Every one of the four laws is a prohibition. — wrong kind (should be Definition)
  - The evidence directly identifies every one of the four laws as a prohibition, which defines their character rather than stating a directive.
- **FAIL** The four laws are: lose nothing silently, lose nothing irreversibly, and where you must lose, say so. — unsupported, unfaithful
  - The quoted block presents a condensed prohibition, not an explicit enumeration of the four laws, so the claim overstates what the evidence says.
- **PASS** Do not destroy information in the context store.
  - In context, the pronoun “it” refers to information in the store, so the expanded imperative is supported.
- **PASS** Do not make information unreachable in the context store.
  - In context, the pronoun “it” refers to information in the store, so the expanded imperative is supported.
- **PASS** Do not let information go unchallengeable in the context store.
  - In context, the pronoun “it” refers to information in the store, so the expanded imperative is supported.
- **PASS** Do not obscure where information came from in the context store.
  - In context, the pronoun “it” refers to information in the store, so the expanded imperative is supported.
- **PASS** The four laws are a single obligation applied to the four ways information gets lost: deletion, burial, silencing, and laundering.
  - The evidence directly explains that the four laws are a single obligation applied to four named ways information is lost.
- **FAIL** A store that only ever refrains can be corrected. — wrong kind (should be Behaviour)
  - The evidence states that a store that only ever refrains can be corrected, which is a capability claim rather than a current-status claim.
- **FAIL** A store that acts on its own judgement of what is true has to be right. — wrong kind (should be Definition)
  - The evidence states that a self-judging store is one that has to be right, which describes a property of that kind of store rather than a rule.
- **FAIL** An earlier draft of the laws said simply "first, lose nothing." — wrong kind (should be Status)
  - The evidence says an earlier draft of “this” said the phrase, and the section context makes the subject the present argument about the laws, so the claim is supportable.
- **FAIL** Unachievable principles are precisely the ones that get quietly abandoned, which is the failure mode described under *The honest problem with spirit clauses*. — wrong kind (should be Behaviour)
  - The evidence directly states the abandonment pattern and identifies it as the failure mode described in the referenced section.
- **PASS** This system loses information constantly and by necessity: a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - The evidence directly states that the system loses things constantly and by necessity and gives the three named causes.
- **FAIL** A principle that those all violate is a principle nobody can act on. — not standalone
  - The evidence supports the conditional claim, but the claim uses the pronoun “those” without identifying what it refers to.
- **FAIL** Two clarifications on the medical analogy are provided because both cut against the simple reading. — wrong kind (should be Purpose)
  - The evidence gives the purpose of the two clarifications, which is a purpose claim rather than a definition.
- **FAIL** *Primum non nocere* is not a prohibition on harm. — wrong kind (should be Definition)
  - The evidence directly states that Primum non nocere is not a prohibition on harm, which defines its character.
- **FAIL** Surgeons cut people open. — wrong kind (should be Behaviour)
  - The evidence directly states that surgeons cut people open, which is an illustrative behavior claim rather than a definition.
- **FAIL** *Primum non nocere* is a priority ordering — a thumb on the scale against intervention, not a ban on it. — wrong kind (should be Definition)
  - The evidence directly defines Primum non nocere as a priority ordering rather than a ban, which is a definition rather than a design fact.
- **PASS** The four laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence directly says the four laws should be read that way, so the normative reading is supported.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence directly states that do no harm gives no guidance in that situation, which is a behavior claim rather than a rule.
- **PASS** This system has trolley cases.
  - The evidence directly says this system has trolley cases, which is a present-tense status claim.
- **FAIL** Precedence information can be found at [Precedence](#precedence). — wrong kind (should be Status)
  - The evidence is a pointer to the Precedence section, so it supports the reference, but it is a navigation/status pointer rather than a definition.

**Missed**
- Asimov's action-directing framing invites a system that decides what is good for a user and acts on it.
- The earlier draft principle “first, lose nothing” is unachievable.
- The situation in which every option harms and there is no null action is the trolley problem.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The principles "Be truthful" and "Do no evil" are unusable as written because their force depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — wrong kind (should be Behaviour)
  - The evidence states the two principles are unusable as written and gives the definitional-control and redefinition-cost reasons, so the claim is supported.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making "we comply with Law Zero" unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence says a spirit clause launders the current definition and that the Law Zero compliance claim becomes unfalsifiable when the audited party controls the definition.
- **FAIL** Don't be evil failed for years before it was removed, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence explicitly says “Don't be evil” failed for years before removal, while meaning whatever its author said it meant.
- **FAIL** A definition that closes on itself, such as *good is what we do, and we do good*, is not merely weak but actively provides cover. — wrong kind (should be Behaviour)
  - The evidence says a self-closing definition such as “good is what we do” makes the principle not merely weak but actively cover-providing.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Definition)
  - The evidence says Law Zero is deliberately not a claim about truth or goodness.
- **FAIL** Law Zero is a correspondence property: does what the system shows match what the system holds? — wrong kind (should be Definition)
  - The evidence defines Law Zero as a correspondence property asking whether what the system shows matches what it holds.
- **FAIL** When both sides are inspectable, a mismatch between what the store holds and what the interface presents is a misrepresentation regardless of the claim's truth or agreed meaning of "truth", and nobody needs to adjudicate the world to detect the mismatch. — unsupported, unfaithful, not atomic, wrong kind (should be Definition)
  - The evidence gives a specific thin-claim scenario and says that mismatch need not be adjudicated by the world, but it does not state that any mismatch is a misrepresentation.
- **PASS** If the store holds a claim with one corroborating author and thin activation, and the interface presents it as settled, that is a misrepresentation whether or not the claim is true or anyone agrees about what "truth" means.
  - The evidence states that the specific thin-claim-as-settled presentation is a misrepresentation regardless of truth or agreement about truth.
- **FAIL** The narrowing says nothing about whether the store's contents are good. — not standalone, wrong kind (should be Design)
  - The evidence says the narrowing says nothing about whether the store's contents are good, but the claim's subject “the narrowing” is not fully named.
- **FAIL** The narrowing says only that the store may not lie about itself. — not standalone, wrong kind (should be Design)
  - The evidence says the narrowing says only that the store may not lie about itself, but the claim's subject “the narrowing” is not fully named.
- **PASS** The store must not present a thin retrieval as a confident one.
  - The bullet is a direct prohibition against presenting a thin retrieval as confident, and the surrounding section makes the store the subject.
- **PASS** The store must not smooth away uncertainty because the interface looks better without it.
  - The bullet directly prohibits smoothing away uncertainty because the interface looks better without it.
- **PASS** A system must say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand, because a system that cannot express ignorance will confabulate.
  - The bullet requires saying “I do not recall anything relevant” and gives the reason that inability to express ignorance leads to confabulation.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence explicitly states that a system that cannot express ignorance will confabulate.
- **PASS** A system must show the reasoning when asked, including when it is unflattering.
  - The bullet directly requires showing the reasoning when asked, including when unflattering.
- **PASS** A system must not imply more corroboration, more authority, or more currency than the record supports.
  - The bullet directly prohibits implying more corroboration, authority, or currency than the record supports.
- **FAIL** A store can be wrong about the world and still be truthful. — wrong kind (should be Definition)
  - The evidence explicitly says a store can be wrong about the world and still be truthful.
- **FAIL** A store cannot be truthful while misrepresenting what it holds. — wrong kind (should be Definition)
  - The evidence explicitly says a store cannot be truthful while misrepresenting what it holds.

**Missed**
- The principles “Be truthful” and “Do no evil” are not unusable because they are vague.
- The principles “Be truthful” and “Do no evil” are levers.
- “Don't be evil” did not fail when it was removed.
- The correspondence property is much harder to redefine because both sides are inspectable.
- The narrowing costs reach and buys teeth.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The test for novel cases

- **FAIL** When the four laws are silent regarding a new feature, ranking tweak, agent tool, or UI affordance, the question about leaving the reader better informed is triggered. — wrong kind (should be Rule)
  - The evidence states the condition under which the test question arises, and the claim accurately restates that condition as triggering the question.
- **FAIL** Does this leave the reader better informed, or merely better persuaded? — unsupported, not standalone, wrong kind (should be Definition)
  - The evidence is only the question itself and does not state that this is the governing test question, so the claim is not a complete rule supported by the quote.
- **FAIL** If the honest answer is that the change merely persuades, it violates Law Zero, regardless of compliance with the other laws. — not standalone
  - The evidence says a merely persuasive answer violates Law Zero even if it complies with the rest, and the claim restates that accurately, though it uses a pronoun for the subject.

**Missed**
- Law Zero is the test applied to novel cases when the four laws are silent.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** No claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence is the exact normative sentence, so the claim states the rule and its exception without adding anything.
- **PASS** The First Law's cascade may remove a claim entirely at a user's request.
  - The evidence’s exception explicitly identifies the First Law’s cascade at a user’s request as the permitted case for complete removal.
- **PASS** Preservation without reachability is a sealed vault.
  - The evidence directly equates preservation without reachability with a sealed vault, so the claim is a supported definitional statement.
- **FAIL** A claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence defines an unretrievable claim as effectively deleted, which is a meaning statement rather than a commanded action.
- **PASS** In the Context Store's Second Law, the β floor inside the base-level log enforces activation asymptotes that never run to −∞.
  - The table row under the Second Law’s enforcement column states the β floor is in the base-level log and that activation asymptotes without running to −∞.
- **PASS** The β floor is applied inside the base-level log.
  - The evidence directly says the β floor is inside the base-level log, so the claim restates one part of the table row.
- **PASS** The ceiling is `min(raw, ceiling)`, which caps how high a claim goes and never pushes it below `τ`.
  - The evidence gives the ceiling formula and the two stated effects, and the claim reproduces both without changing them.
- **FAIL** The ceiling never pushes a claim below `τ`. — wrong kind (should be Behaviour)
  - The evidence explicitly says the ceiling never pushes a claim below τ, which is a behavioral guarantee about the ceiling.
- **PASS** Candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The evidence states that candidate generation is unthresholded and union-based and gives the stated consequence for dormant claims.
- **FAIL** Union-based candidate generation ensures a dormant claim still reaches scoring. — unsupported, unfaithful
  - The evidence attributes the result to both unthresholded and union-based generation, while the claim says union-based generation alone ensures it.
- **PASS** An unthresholded deliberate-search path exists alongside gated recall.
  - The evidence directly states that an unthresholded deliberate-search path exists alongside gated recall.
- **PASS** `SearchCorpusAsync` implements the unthresholded deliberate-search path.
  - The table’s Where column ties the unthresholded deliberate-search path to SearchCorpusAsync, supporting the implementation claim.

**Missed**
- The Second Law of the Context Store is Reachability.
- The β floor is located in `B_i`.
- The ceiling is located in `ceiling(i)`.
- Candidate generation is specified in RECALL_AND_ACTIVATION §3.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states this present perception, so the claim is supported, but it is a status statement rather than a definition.
- **FAIL** The laws cannot make the store correct. — not standalone
  - The evidence states the limitation directly, and the claim says exactly that, but it does not name the context-store laws in full.
- **FAIL** The laws preserve that wrongness faithfully and explain it beautifully. — unsupported, unfaithful, not atomic, not standalone
  - The evidence makes the behavior conditional on every claim being wrong and gives two separate actions, while the claim drops the condition and combines two behaviors.
- **FAIL** The laws do not prevent burial. — not standalone
  - The evidence states this limitation directly, and the claim says exactly that, but it does not name the context-store laws in full.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence states the reachability guarantee directly, and the claim preserves its distinguishing qualifier.
- **FAIL** Ten thousand false claims can bury one true one without breaking a single law. — wrong kind (should be Rule)
  - The evidence gives this as a possible case, and the claim states the same possible case without adding anything.
- **FAIL** Independence-weighted corroboration (R3) blunts burial; it does not solve it. — wrong kind (should be Behaviour)
  - The evidence says R3 blunts this problem without solving it, and the claim names burial as the problem without changing the meaning.
- **FAIL** The laws are enforced by code the operator controls. — not standalone, wrong kind (should be Design)
  - The evidence states this enforcement design directly, and the claim says exactly that, but it does not name the context-store laws in full.
- **FAIL** The laws are only as strong as the audit trail the Fourth Law produces. — not standalone
  - The evidence states this dependency directly, and the claim preserves it, but it does not name the context-store laws in full.
- **FAIL** An operator who can change the code can change the audit. — not standalone, wrong kind (should be Behaviour)
  - The evidence states this capability directly, and the claim says exactly that, but it leaves the code and audit under-specified for standalone reading.
- **FAIL** The laws are silent on truth, deliberately. — not standalone, wrong kind (should be Design)
  - The evidence states this deliberate design property directly, and the claim says exactly that, but it does not name the context-store laws in full.
- **FAIL** Someone can assert the Earth is flat and the store will keep it, surface it, and let it be contested. — not atomic, not standalone
  - The evidence supports the described store behavior, but the claim combines three separate behaviors and uses pronouns that prevent standalone reading.
- **FAIL** The laws will not let that claim become the only retrievable one. — unsupported, unfaithful, not standalone
  - The evidence says the store will not let that claim become the only retrievable one, not the laws, and the claim's pronoun makes it depend on the preceding context.
- **FAIL** The laws will not let the contrary evidence be deleted, hidden, or stripped of attribution. — unsupported, unfaithful, not standalone
  - The evidence says the store will not let the contrary evidence be deleted, hidden, or stripped of attribution, not the laws, so the claim shifts the actor.
- **FAIL** That is the whole of the protection, and it is weaker than one would like. It is also achievable, which the stronger version is not. — not atomic, not standalone
  - The evidence supports the evaluation, but the claim is not standalone and combines several distinct assertions about the protection.
- **FAIL** The gap between the four of them is where the real risk lives. — not standalone, wrong kind (should be Status)
  - The evidence supports this current assessment, but the claim relies on the phrase 'the four of them' and is not a rule.
- **FAIL** Every failure above is a case the rules do not reach. — not standalone, wrong kind (should be Status)
  - The evidence supports the statement, but 'above' makes it dependent on the section's preceding list and it is a status characterization rather than a rule.
- **FAIL** Burial is legal, misleading order is legal, unreadable provenance is legal. — not atomic, wrong kind (should be Rule)
  - The evidence states these three things as legal, but the claim combines three separate assertions that should have been split.
- **FAIL** That gap is exactly the territory Law Zero governs. — not standalone, wrong kind (should be Design)
  - The evidence supports the mapping, but 'That gap' is anaphoric and the claim is a design relationship rather than a rule.
- **FAIL** Law Zero is stated first and cannot be delegated to the code. — not atomic
  - The evidence supports both facts, but the claim combines the fact that Law Zero is stated first with a separate delegation constraint.

**Missed**
- These laws will fail too, and their failure modes should be written down rather than discovered.
- A sufficiently determined operator edits the enforcement.
- The store will treat an Earth-is-flat assertion exactly as it would any other claim.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states the integer-cents rule and the prohibition on floats, and the ledger subject is supplied by the section context.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence says every write carries a key and a retried write changes nothing, which is exactly the claim's idempotency rule.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The evidence pairs the integer-cents rule with a CHECK constraint on the amount column, supporting the claim about the enforcement mechanism.
- **FAIL** In the Context Store, the Four Laws treat everything as if it were equally replaceable. — wrong kind (should be Behaviour)
  - The evidence says the Four Laws treat the store as if it were equally replaceable, which the claim restates, but this is a characterization of what the laws do rather than a requirement.
- **PASS** In the Context Store, Derived content includes entries and corpus chunked from an ingested document.
  - The table row gives entries and corpus chunked from an ingested document as the Derived example, so the claim's 'includes' wording is supported and does not overstate the evidence.
- **PASS** In the Context Store, Witnessed content includes a claim extracted from a conversation or a directly typed assertion.
  - The table row gives a claim extracted from a conversation or a directly typed assertion as the Witnessed example, so the claim's 'includes' wording is supported.
- **PASS** In the Context Store, Adjudicated content includes judgements such as this supersedes that, these two are the same, this source is unreliable, or this claim is wrong.
  - The table row lists those adjudication examples and calls them human judgement, so the claim's examples are supported, though it omits the 'never reproducible' qualifier.
- **PASS** Derived content is cheap.
  - The evidence states exactly that Derived content is cheap, so the claim is a direct restatement.
- **FAIL** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store. — wrong kind (should be Behaviour)
  - The evidence says Derived content is purged and rebuilt under those conditions, so the claim is supported, but the sentence is a description of practice rather than a must/never rule.
- **FAIL** Adjudications are the opposite of Derived content. — wrong kind (should be Definition)
  - The evidence says adjudications are the opposite, and the immediately preceding subject is Derived content, so the claim is a faithful contextual restatement rather than a rule.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and nothing regenerates them.
  - The evidence says adjudications are the neuromancer's accumulated output and that nothing regenerates them, which is exactly what the claim asserts.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content risks destroying the only irreplaceable thing in the system. — wrong kind (should be Design)
  - The evidence says storing adjudications with regenerable content means every purge risks destroying the only irreplaceable thing, so the claim is supported, but it is a design rationale rather than a rule.
- **PASS** In the Context Store, Adjudications live in context_adjudications, which is append-only and outside the purge path.
  - The evidence says adjudications live apart in context_adjudications, append-only and outside the purge path, which the claim restates fully.

**Missed**
- Not everything in the Context Store is equally replaceable.
- The store has three tiers, classified by what survives a rebuild.
- Derived content is reproducible by re-ingesting the document.
- Witnessed content is not reproducible because the moment happened once.
- Adjudicated content is never reproducible because it is human judgement.
- Derived content should be able to be purged and rebuilt freely.
- Every purge risks destroying adjudications if they are stored in the same tables as regenerable content.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **FAIL** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles. — not standalone
  - The evidence states the purge-and-rebuild consequence, and the claim asserts the same causal behaviour without adding to it.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence specifies the anchor components, and the claim asserts only that design choice.
- **FAIL** When the material has changed, the anchor fails to resolve, loudly. — not standalone
  - The evidence gives the changed-material consequence, and the claim restates that the anchor fails loudly.
- **FAIL** The loud failure when the anchor fails to resolve is correct rather than unfortunate. — unsupported, unfaithful, not standalone, wrong kind (should be Behaviour)
  - The quoted evidence only says "That is correct..." without identifying the loud anchor failure, so it does not settle the claim's fuller subject.
- **FAIL** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new. — wrong kind (should be Behaviour)
  - The evidence states the non-transfer principle and its two reasons, and the claim asserts exactly that.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — not atomic, wrong kind (should be Behaviour)
  - The evidence states the queue-item transformation and its honest-outcome assessment, and the claim asserts both.
- **FAIL** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss. — not atomic
  - The evidence states both silent alternatives and their negative labels, and the claim asserts both.
- **FAIL** When the anchor fails to resolve, it does so loudly and that is correct rather than unfortunate. — not atomic, not standalone
  - The evidence gives the loud failure and its correctness, and the claim restates both with pronouns.
- **FAIL** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new. — wrong kind (should be Behaviour)
  - The evidence states the non-transfer principle and its two reasons, and the claim asserts exactly that.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — not atomic, wrong kind (should be Behaviour)
  - The evidence states the queue-item transformation and its honest-outcome assessment, and the claim asserts both.
- **FAIL** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss. — not atomic
  - The evidence states both silent alternatives and their negative labels, and the claim asserts both.
- **FAIL** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles. — not standalone
  - The evidence states the purge-and-rebuild consequence, and the claim restates it identically.
- **PASS** Adjudications anchor on content hash plus source path plus section path, which identity that a rebuild reproduces when the underlying material is unchanged.
  - The evidence states the anchor and the identity property, and the claim restates both despite awkward grammar.
- **FAIL** When the material has changed, the anchor fails to resolve loudly, which is correct rather than unfortunate. — unsupported, unfaithful, not atomic, not standalone
  - The quoted evidence gives only the loud failure on change, not the additional assertion that it is correct rather than unfortunate.
- **FAIL** The loud failure when the anchor fails to resolve is correct rather than unfortunate. — unsupported, unfaithful, not standalone, wrong kind (should be Behaviour)
  - The quoted evidence only says "That is correct..." without identifying the loud anchor failure, so it does not settle the claim's fuller subject.
- **FAIL** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new. — wrong kind (should be Behaviour)
  - The evidence states the non-transfer principle and its two reasons, and the claim asserts exactly that.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — not atomic, wrong kind (should be Behaviour)
  - The evidence states the queue-item transformation and its honest-outcome assessment, and the claim asserts both.
- **FAIL** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss. — not atomic
  - The evidence states both silent alternatives and their negative labels, and the claim asserts both.
- **FAIL** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles. — not standalone
  - The evidence states the purge-and-rebuild consequence, and the claim asserts the same causal behaviour without adding to it.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **FAIL** Being explicit about which parties are currently hard to tamper with answers the question of what is actually holding the system up, because the answer is changing. — unsupported, unfaithful
  - The evidence only says it is worth being explicit because the answer is changing, while the claim adds that this answers what is holding the system up and generalises “this” to “system”.
- **PASS** Today the reasoner is a partial check.
  - The evidence states exactly that, with the same “today” qualifier, so the claim is sound.
- **FAIL** A hosted frontier model is a party the operator cannot silently modify. — wrong kind (should be Definition)
  - The evidence says exactly that a hosted frontier model is a party the operator cannot silently modify, so the claim is sound.
- **PASS** If the store is captured but the model is not, the model can notice decline to assert what the retrieval does not support or flag that a context looks one-sided.
  - The evidence gives the same condition and the same possible model responses, so the claim is sound despite compressed punctuation.
- **FAIL** That is a genuine if accidental separation of powers. — not standalone
  - The evidence supports the characterization, but the claim uses the pronoun “That” and does not name what is a separation of powers.
- **FAIL** It is temporary that local models are not yet the default or fully viable in all contexts. — unsupported, unfaithful
  - The evidence only says “It is temporary” without identifying the referent, while the claim adds that local models are not the default or fully viable in all contexts.
- **FAIL** Local models are already viable here with LM Studio as the default provider and will only get easier to run well. — not atomic
  - The evidence supports both current viability and the future trend, but the claim bundles two separate assertions into one fact.
- **PASS** A locally-run model can be fine-tuned system-prompted or weight-edited to confabulate on command at which point the operator controls both the record and the reasoner and the separation is gone.
  - The evidence states the same local-model manipulation options and the resulting loss of separation, so the claim is sound.
- **FAIL** Two consequences follow from the threat model discussion. — wrong kind (should be Status)
  - The evidence introduces exactly two consequences after the threat-model discussion, so the count is supported, but this is a structural status fact rather than an intent.
- **PASS** No safeguard may depend on model behaviour because if enforcement leans on the LLM noticing it evaporates exactly when it is needed.
  - The evidence gives the same prohibition and its reason, so the claim is sound.
- **FAIL** The strongest argument is for keeping the Four Laws mechanical and in the data layer and for Law Zero being a correspondence property rather than a judgement the model is asked to make. — not standalone, wrong kind (should be Design)
  - The evidence says “This” is the strongest argument, but the claim drops the antecedent and does not say what the strongest argument is.
- **FAIL** The durable defence is tamper-evidence, not incorruptibility. — wrong kind (should be Decision)
  - The evidence states the same choice between tamper-evidence and incorruptibility, so the claim is sound as a decision.
- **PASS** Each context_lineage row carries a hash of its predecessor so that retroactive edits stop being silent the chain breaks and an operator can still change the audit but not invisibly.
  - The evidence describes the same hash-chained lineage mechanism and its consequence, so the claim is sound.
- **PASS** AuthorKind.Agent should record which model and which version asserted a claim not merely an agent so that a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together.
  - The evidence states the same recording requirement and its provenance benefit, so the claim is sound.
- **FAIL** Both are cheap additions to context_lineage which is already append-only neither prevents capture but both make it legible afterwards the only category of defence that survives the operator being the adversary. — not atomic, not standalone
  - The evidence supports the assertions, but the claim begins with the pronoun “Both” and bundles several separate facts about cost, append-only state, prevention, and legibility.

**Missed**
- It is worth being explicit about which parties are currently hard to tamper with because the answer is changing.
- The current separation of powers is temporary.
- There are two mechanisms for the durable defence, and neither has been built.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **FAIL** When two laws conflict, the lower number wins. — not standalone
  - The evidence states the precedence rule exactly, and the claim asserts that same rule.
- **FAIL** The lower number winning handles ordering. — not standalone, wrong kind (should be Behaviour)
  - The evidence says the lower-number rule handles ordering, and the claim restates that function.
- **FAIL** The lower number winning does not handle the harder shape where every available option violates something and refusing to choose is itself a choice with consequences. — not standalone, wrong kind (should be Behaviour)
  - The evidence says the lower-number rule does not handle the no-null-action shape, and the claim restates that limitation.
- **FAIL** Restraint-only ethics have nothing to say about the trolley cases. — wrong kind (should be Behaviour)
  - The evidence says restraint-only ethics have nothing to say in the no-null-action cases, and the claim identifies those cases as trolley cases.
- **FAIL** "Do no harm" assumes a null action exists. — wrong kind (should be Definition)
  - The evidence says "Do no harm" assumes a null action exists, and the claim asserts the same assumption.
- **FAIL** The trolley problem is the standing counterexample, and this system has genuine trolley cases that are not hypotheticals but paths that execute on every request. — not atomic, not standalone, wrong kind (should be Status)
  - The evidence supports both that the trolley problem is a standing counterexample and that the system has real trolley-case paths, but these answer two different questions.
- **FAIL** In the Context Store's trolley case for Context budget, including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — wrong kind (should be Design)
  - The evidence gives the Context budget case's exclusion lever and says injecting nothing is a usually worse choice.
- **FAIL** In the Context Store's trolley case for Retention window, pruning old reference events destroys the record, and unbounded growth makes the store unusable which loses everything. — wrong kind (should be Design)
  - The evidence gives the Retention window case's pruning harm and says unbounded growth makes the store unusable.
- **FAIL** In the Context Store's trolley case for Erasure request, honouring it destroys the record and refusing it harms the person; retaining by default is a decision, not neutrality. — wrong kind (should be Design)
  - The evidence says honouring an erasure request destroys the record, refusing harms the person, and default retention is a decision.
- **FAIL** In the Context Store's trolley case for Contested claim under budget, surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — wrong kind (should be Design)
  - The evidence gives the Contested claim case's tradeoff and says omitting both removes the disagreement from view.
- **FAIL** In the Context Store's trolley case for Retrieval noise ε, accepting occasional retrieval failure entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence says determinism entrenches the ranking's own bias, not that accepting occasional retrieval failure does so.
- **FAIL** Assembly is structurally a trolley problem. — not standalone, wrong kind (should be Definition)
  - The evidence directly says assembly is structurally a trolley problem, and the claim restates that categorization.
- **FAIL** Every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — not atomic, not standalone, wrong kind (should be Definition)
  - The evidence supports both clauses, but the claim combines a definition of every context with a purpose statement about the Second Law.
- **FAIL** The laws are in tension with the operational reality of the system on every single request. — not standalone, wrong kind (should be Status)
  - The evidence says the laws are in tension with operational reality on every request, and the claim restates that state.
- **FAIL** Pretending otherwise would make the laws decorative. — not standalone, wrong kind (should be Behaviour)
  - The evidence says pretending otherwise would make the laws decorative, and the claim restates that conditional consequence.

**Missed**
- In the Retrieval noise case, determinism entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **FAIL** Three steps, in order, replace "do no harm" where harm is forced. — unsupported, unfaithful, not atomic, not standalone, wrong kind (should be Behaviour)
  - The quoted evidence only says there are three steps in order, while the claim adds that they replace “do no harm” and combines a structural fact with a functional one.
- **FAIL** This replaces "do no harm" where harm is forced. — not standalone, wrong kind (should be Behaviour)
  - The evidence explicitly says this replaces “do no harm” where harm is forced, but the claim uses “This” without naming the resolution rule.
- **FAIL** **1. Prefer the reversible harm.** — not standalone
  - The evidence is the rule heading itself, but the claim is an uncontextualized imperative that does not name the resolution rule or actor.
- **FAIL** In the resolution rule, omitting an entry from one context is reversible, because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence states the reversibility and next-turn reason, and the claim faithfully names the resolution-rule context.
- **FAIL** In the resolution rule, deleting a row is not reversible. — wrong kind (should be Behaviour)
  - The evidence says deleting a row is not reversible, and the claim names the context without adding anything.
- **FAIL** In the resolution rule, pruning an event is not reversible. — wrong kind (should be Behaviour)
  - The evidence says pruning an event is not reversible, and the claim names the context without adding anything.
- **PASS** In the resolution rule, where the choice is between a loss that can be undone and one that cannot, take the reversible one, even when it is larger in the moment.
  - The evidence is the same normative tiebreaker, including the “larger in the moment” condition.
- **FAIL** This principle is already load-bearing elsewhere in the design: decay is a view rather than a write, supersession appends rather than deletes. — not atomic, not standalone
  - The evidence supports the two design examples, but the claim is compound and uses “This principle” without resolving the subject.
- **FAIL** Precedence just makes the reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Behaviour)
  - The evidence, read with the preceding principle, supports that precedence makes the reversible-harm principle the explicit tiebreaker.
- **FAIL** **2. Make the choice visible. Never omit silently.** — not standalone
  - The evidence is the heading, but the claim is an uncontextualized imperative that lacks the resolution rule and actor.
- **FAIL** In the resolution rule, the system cannot decide which side of a trolley case is better. — wrong kind (should be Behaviour)
  - The evidence directly states the system’s inability to choose the better trolley side, and the claim names the context.
- **FAIL** In the resolution rule, the system can refuse to hide that it pulled the lever. — wrong kind (should be Behaviour)
  - The evidence directly states the system can refuse to hide that it pulled the lever, and the claim names the context.
- **PASS** In the resolution rule, an assembly that omits must say so — how many candidates cleared threshold, how many were included, on what ordering.
  - The evidence states the same obligation and required disclosures for omitting assemblies.
- **PASS** In the resolution rule, a pruning pass must record what it pruned.
  - The evidence states the same recording obligation for pruning passes.
- **FAIL** In the resolution rule, this is Law Zero as a correspondence property doing its actual work: if you lost something, representing the result as complete is a misrepresentation of what you hold. — not standalone, wrong kind (should be Definition)
  - The evidence identifies the visibility rule as Law Zero and gives the correspondence condition, but the claim uses “this” without a full subject.
- **FAIL** **3. Where the harm is irreversible and forced, escalate rather than decide.** — not standalone
  - The evidence is the third step heading, but the claim omits the resolution-rule context and actor.
- **PASS** In the resolution rule, the system does not get to make an unrecoverable choice unilaterally.
  - The evidence directly prohibits unilateral unrecoverable choices, and the claim names the context.
- **FAIL** In the resolution rule, it gets to demand one — from explicit configured policy, or from the neuromancer. — not standalone
  - The evidence supports the permission to demand an unrecoverable choice, but the claim leaves the system and the choice as pronouns.
- **FAIL** In the resolution rule, an irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed. — wrong kind (should be Definition)
  - The evidence states the silent-heuristic outcome and its reason, but the claim is an evaluation/definition rather than a prescriptive rule.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, one should build through the Console first, against the real stores and models.
  - The evidence gives the rule to build through the Console first against real stores and models, which is exactly what the claim asserts.
- **PASS** In Continuum Engine, once a step works in the Console, one should move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence gives the conditional move-to-Temporal step and the claim restates it as a normative rule.
- **PASS** In Continuum Engine, the Console only parses arguments, composes DI and prints.
  - The evidence explicitly restricts the Console to parsing arguments, composing DI, and printing, matching the claim.
- **FAIL** In Continuum Engine, the feature logic lives in a Core project, and the Console calls it through the service layer. — not atomic, wrong kind (should be Design)
  - The evidence states where feature logic lives and how the Console invokes it, but the claim bundles two separate design assertions into one fact.
- **PASS** In Continuum Engine, the Console never resolves a repository.
  - The evidence says the Console never resolves a repository, which is exactly what the claim asserts.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls.
  - The evidence defines a Temporal activity as a thin wrapper over the same class the Console calls, matching the claim.
- **PASS** In Continuum Engine, a Temporal workflow runs what the Console proved.
  - The evidence concludes that the workflow runs what the Console proved, which the claim restates as the workflow's behaviour.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence says a working prototype moves from the Console into a reusable project where sensible, and the claim preserves that condition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, .NET 10 / C# 14.0 must not target older frameworks.
  - The evidence states the .NET 10/C# 14.0 target and forbids older frameworks, and the claim restates the prohibition though it omits the positive target.
- **PASS** In Continuum Engine, SQL must never be concatenated; all queries must be parameterized and co-located using Dapper + Npgsql.
  - The evidence directly requires Dapper plus Npgsql only and says all SQL is parameterized, co-located, and never concatenated.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script in Continuum.PostgreSql/Scripts/00_init/ or the row in Scripts/01_seed/; never add an update script, as DbUp journals by name and the dev database must be rebuilt to apply edits, and its data is disposable and dropped after extraction tests.
  - The evidence requires editing the original init script or seed row, forbids update scripts, explains the DbUp rebuild consequence, and notes the disposable data is dropped after extraction tests.
- **PASS** In Continuum Engine, existing update scripts get folded in and deleted when init scripts are edited to always build the current database.
  - The evidence says the init scripts must always build the current database, so existing update scripts are folded in and deleted.
- **PASS** In Continuum Engine, Temporal workflows are deterministic, and non-determinism is allowed only inside Activities.
  - The evidence states that Temporal workflows are deterministic and limits non-determinism to Activities.
- **FAIL** In Continuum Engine, clients never see Redis keys; they only see Gateway URLs and attach tokens. — not standalone
  - The evidence says clients never see Redis keys and only see Gateway URLs plus attach tokens, matching the claim except for its pronoun.
- **PASS** In Continuum Engine, Gateways never call inference providers; only Workers execute inference.
  - The evidence states that Gateways never call inference providers and only Workers execute inference.
- **PASS** In Continuum Engine, CommunityToolkit Span-based overloads are preferred for zero-copy with no intermediate byte arrays.
  - The evidence says to prefer CommunityToolkit Span-based overloads for zero-copy behavior with no intermediate byte arrays.
- **PASS** In Continuum Engine, developers must write a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for new code touching hot paths or allocation-sensitive areas, using [MemoryDiagnoser] + [ShortRunJob] and committing the benchmark alongside the code for reproducibility.
  - The evidence requires a BenchmarkDotNet benchmark in the specified location for hot paths or allocation-sensitive code, with the named attributes and committed alongside the code.
- **PASS** In Continuum Engine, parameters must be fitted on a balanced objective of recall and correct abstention, with invariant mechanisms applied as admissibility filters over the parameter grid rather than judging cells by eye.
  - The evidence requires fitting on a balanced objective of recall and correct abstention and applying invariants as admissibility filters over the parameter grid.
- **FAIL** On 2026-09-21 in Continuum Engine, the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units. — wrong kind (should be Status)
  - The evidence records that on 2026-09-21 the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units.
- **FAIL** In Continuum Engine, primary sources must be read directly; search summaries are not citations, and where a source cannot be read, the claim must be marked as secondary with an explanation so the recheck list exists when access arrives. — unfaithful, not atomic
  - The evidence supports the primary-source and secondary-marking rules, but the claim drops the 'genuinely' qualifier and combines separate requirements.
- **FAIL** On 2026-09-21, four primary sources were worked from summaries due to no PDF text extractor being installed; after installing pdftotext -layout, the re-read overturned five claims, three about this codebase's own activation spec. — wrong kind (should be Status)
  - The evidence records the dated incident of working from summaries, installing pdftotext -layout, and overturning five claims including three about the activation spec.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from worked examples or tutorial models.
  - The evidence says architecture defaults come from the reference manual or source, never from worked examples such as tutorial models.
- **PASS** In Continuum Engine, an evaluation corpus must not contain any documents describing the evaluation, as design docs, result tables, and journal entries about a harness score as gold when that harness searches them cause invisible inflation.
  - The evidence forbids evaluation-corpus contamination and explains that evaluation-related documents can score as gold invisibly.
- **FAIL** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list. — wrong kind (should be Status)
  - The evidence states that hand-maintained exclusion lists do not work because contaminating documents are written after the list.
- **PASS** In Continuum Engine, contamination must be enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence requires code enforcement by failing the run when any corpus section mentions an arm or probe identifier.

**Missed**
- Continuum Engine must target .NET 10 / C# 14.0, not only avoid older frameworks.
- The init scripts alone must always build the current database.
- Older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they're touched.
- Never fit a parameter on a metric that a weaker setting improves for free.
- Use pdftotext, and curl -sk the paper if it is not already in docs/research/.
- ACT-R architecture defaults are 0.0, nil, and 1.0, unlike tutorial values -2, 0.4, and 0.63.
- A results table in docs/research/memory/ overstated recall by 8 points for an entire session.
- As a judgement call, the rejected top-scoring configuration would have been judged wrong.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **FAIL** The three-phase lifecycle for client-side relay consumption is Connect → Run → Dispose. — wrong kind (should be Definition)
  - The evidence states the three-phase lifecycle as Connect → Run → Dispose, and the claim restates that sequence without adding content.
- **PASS** In Continuum Engine, Channel<T> bridges transport callbacks into async processing.
  - The evidence says Channel<T> bridges transport callbacks into async processing, so the claim’s subject and action are directly supported.
- **PASS** In Continuum Engine, completion is determined by counting terminal events, without waiting for channel or transport close.
  - The evidence commands counting terminal events to determine completion and not waiting for channel or transport close, and the claim captures that rule.
- **FAIL** In Continuum Engine, the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields. — wrong kind (should be Rule)
  - The evidence requires the transport connection owner to implement IAsyncDisposable and store the connection and subscription as fields, so the claim is sound apart from presenting the rule as a design statement.
- **PASS** In Continuum Engine, send and receive are fully decoupled via Task.WhenAll, and neither blocks the other.
  - The evidence states send and receive are fully decoupled via Task.WhenAll and neither blocks the other, which is exactly what the claim says.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In the .NET SDK, a [WorkflowSignal] method name with an Async suffix has the suffix stripped by the server, so SendPromptAsync registers as SendPrompt, and calling SignalAsync with the full name SendPromptAsync delivers the signal but silently drops it because no handler matches, leaving the workflow on WaitConditionAsync forever. — unsupported, unfaithful
  - The evidence says the .NET SDK, not the server, strips the Async suffix, while the claim asserts that the server strips it and otherwise summarizes the silent-drop consequence.
- **FAIL** In the .NET SDK, a query method name with an Async suffix has the suffix stripped by the server, so GetStateAsync registers as GetState. — unsupported, unfaithful
  - The evidence says the same stripping convention applies to queries and gives GetStateAsync as GetState, but it does not say that a server strips the suffix.
- **PASS** In Continuum Engine, signal and query names should always be defined as constants in a constants class (e.g., ChatConstants, AgentConstants) rather than hardcoded at call sites.
  - The evidence states the constant rule exactly, including a constants-class example and the prohibition on hardcoding names at call sites.
- **FAIL** In Continuum Engine, AddTemporalClient must use the two-arg overload (connectionString, namespace) because the hosted worker expects the client to be fully configured via this path. — wrong kind (should be Rule)
  - The evidence requires the two-arg AddTemporalClient overload and gives the hosted-worker configuration expectation as the reason.
- **FAIL** In Continuum Engine, BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker won't crash the host on failure and errors are only visible in logs; if the worker starts but never processes workflows, silent connection errors should be checked. — not atomic, wrong kind (should be Definition)
  - The evidence supports the meaning of Ignore and the diagnostic check, but the claim combines a definition with a separate troubleshooting rule.
- **FAIL** In Continuum Engine, AddTemporalClient uses the two-arg overload (connectionString, namespace), enforced as a CHECK constraint on the amount column. — unsupported, unfaithful, wrong kind (should be Rule)
  - The evidence only requires the two-arg overload, while the claim adds an invented CHECK constraint on an amount column.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence says to follow existing patterns, and the claim states that code follows existing patterns, which is a sound paraphrase.
- **PASS** In Continuum Engine, comments are only needed to explain non-obvious behavior.
  - The evidence says no comments unless they explain non-obvious behavior, which matches the claim that comments are only needed for non-obvious behavior.
- **PASS** In Continuum Engine, primary constructors are used where the codebase does.
  - The evidence says to use primary constructors where the codebase does, and the claim states that primary constructors are used where the codebase does, which is a sound paraphrase.
- **FAIL** In Continuum Engine, `ConfigureAwait(false)` is required in `Core/` only. — unsupported, unfaithful
  - The evidence says ConfigureAwait(false) is for Core/ only, but the claim adds that it is required in Core/, which the text does not state.
- **PASS** In Continuum Engine, comments are simple, succinct, and only when needed.
  - The evidence directly says comments are simple, succinct, and only when needed, so the claim is sound.
- **PASS** In Continuum Engine, a code comment should be one line unless one line genuinely will not do.
  - The evidence says a comment should be one line unless one line genuinely will not do, which matches the claim.
- **PASS** In Continuum Engine, `<remarks>` should be reached for only for a trap that will cost someone an afternoon.
  - The evidence says to reach for remarks only for a trap that will cost someone an afternoon, which matches the claim.
- **PASS** In Continuum Engine, code should not include history such as "was X until <date>", "renamed from", or what-it-used-to-be, as that is git's job and the journal's.
  - The evidence bans historical comments and gives the reason that history belongs to git and the journal, so the claim is sound.
- **PASS** In Continuum Engine, code comments should avoid restating the design doc, re-arguing a decision, or explaining what a rename touched, and should link the doc if the reader needs it.
  - The evidence says not to restate design docs, re-argue decisions, or explain rename details, and to link docs when needed, so the claim is sound.
- **PASS** In Continuum Engine, code comments should comment the trap, not the code, and if the line reads plainly, nothing should be said.
  - The evidence says to comment the trap and say nothing when the line reads plainly, which matches the claim.
- **PASS** In Continuum Engine, a code comment is considered noise if the line reads plainly, such as `// Redis is the fast path` above a Redis call.
  - The evidence calls the Redis example noise because the line reads plainly, so the claim's example-based assertion is supported.
- **FAIL** In Continuum Engine, a doc comment longer than the thing it describes is always wrong, and should be cut or moved to a doc. — unsupported, unfaithful
  - The evidence says an eight-line const string doc comment is always wrong and longer comments should be cut or moved, but it does not say any longer comment is always wrong.
- **FAIL** In Continuum Engine, the formatting section follows the comments rules in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence is only the Formatting heading and does not state that the section follows the comments rules.
- **PASS** In Continuum Engine, braces must always be used and never omitted, with single-line braces on the same line and multi-line braces on separate lines.
  - The evidence requires braces, specifies single-line and multi-line brace placement, and the claim matches that rule.
- **PASS** In Continuum Engine, `ILogger<T>` must always be the first constructor or method parameter.
  - The evidence says ILogger<T> is always the first constructor/method parameter, which matches the claim.
- **FAIL** In Continuum Engine, the SQL section follows formatting in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence is only the SQL heading and does not state that the section follows formatting.
- **PASS** In Continuum Engine SQL code, `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence says private static readonly string fields go directly above the first method that uses them, so the claim is sound.
- **PASS** In Continuum Engine SQL, each column in INSERT/UPDATE statements should be on its own line for clean diffs.
  - The evidence says to use one column per line in INSERT/UPDATE for clean diffs, which matches the claim.
- **PASS** In Continuum Engine SQL code, explicit anonymous types should be used for Dapper binding, and records/DTOs should never be passed directly.
  - The evidence says to use explicit anonymous types for Dapper binding and never pass records/DTOs directly, so the claim is sound.
- **FAIL** In Continuum Engine, the JSONB section follows SQL in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence is only the JSONB heading and does not state that the section follows SQL.
- **PASS** In Continuum Engine JSONB, constructor parameters are named `{Property}Json` (`string?`) for Dapper mapping.
  - The evidence says constructor parameters are named {Property}Json as string? for Dapper mapping, so the claim is sound.
- **PASS** In Continuum Engine JSONB, computed typed properties deserialize once at construction.
  - The evidence says computed typed properties deserialize once at construction, so the claim is sound.
- **FAIL** In Continuum Engine JSONB, SQL aliases use `metadata AS MetadataJson`. — wrong kind (should be Rule)
  - The evidence gives SQL aliases such as metadata AS MetadataJson, so the claim is a sound paraphrase.
- **FAIL** In Continuum Engine JSONB, writes bind back to the column name. — wrong kind (should be Behaviour)
  - The evidence says writes bind back to the column name, so the claim is sound.
- **PASS** In Continuum Engine, the repo never touches `System.Text.Json` for JSONB.
  - The evidence says the repo never touches System.Text.Json, and the claim correctly limits that to the JSONB context.
- **FAIL** In Continuum Engine, the Cache section follows JSONB in the coding guidelines. — unsupported, unfaithful, wrong kind (should be Design)
  - The evidence is only the Cache heading and does not state that the section follows JSONB.
- **PASS** In Continuum Engine, caching should be extracted into reusable `static` helpers with `<T>`, with best-effort null on read failure, swallowed write failure, and logged warnings.
  - The evidence says to extract caching into reusable static generic helpers with best-effort null reads, swallowed write failures, and warnings, so the claim is sound.

**Missed**
- A `<summary>` is usually enough for a code comment.
- Eight lines of doc comment on a `const string` is always wrong.
- `ConfigureAwait(false)` is to be used only in `Core/`.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** The `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1`. — wrong kind (should be Design)
  - The evidence states the directory's contents and synchronization script exactly as the claim does, so it is supported and faithful, but it describes composition and maintenance rather than purpose.
- **PASS** In Continuum Engine, the `_ref/` directory contains read-only reference material, and files under it must not be modified.
  - The evidence says the reference material is read-only and explicitly prohibits modification, which matches the rule and its stated reason.
- **PASS** In Continuum Engine, the full list and upstream sources for reference repos are in `docs/REFS.md`.
  - The evidence points to `docs/REFS.md` as the location of the full list and upstream sources, which the claim states without adding anything.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **FAIL** In the ledger, money is stored as integer cents, never as a float. — unsupported, unfaithful
  - The evidence states the integer-cents/no-float rule but does not identify a ledger, so the claim’s ledger qualifier is unsupported and unfaithful.
- **FAIL** In the ledger, every write carries a key, so a retried write changes nothing. — unsupported, unfaithful
  - The evidence gives the idempotent-write rule and reason but does not name a ledger, so the claim adds an unsupported subject.
- **FAIL** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column. — unsupported, unfaithful
  - The table row only links integer cents to a CHECK constraint on the amount column and does not state a ledger, so the claim adds an unsupported subject and enforcement wording.
- **PASS** In Continuum Engine, the project layout is referenced in docs/STRUCTURE.md.
  - The evidence directly gives the project-layout link to docs/STRUCTURE.md, so the claim is supported and faithful as a documentation reference.
- **PASS** In Continuum Engine, reference repos are pointed to in docs/REFS.md.
  - The evidence directly gives the reference-repos link to docs/REFS.md, so the claim is supported and faithful as a documentation reference.
- **PASS** In Continuum Engine, local models are referenced in docs/models/LOCAL_LLM.md.
  - The evidence directly gives the local-models link to docs/models/LOCAL_LLM.md, so the claim is supported and faithful as a documentation reference.
- **PASS** In Continuum Engine, the architecture is referenced in docs/arch/MILESTONE_00.md.
  - The evidence directly gives the architecture link to docs/arch/MILESTONE_00.md, so the claim is supported and faithful as a documentation reference.

**Missed**
- Money is integer cents.
- Never store a float.
- Every write carries a key, so a retried write changes nothing.
- Integer cents has a CHECK constraint on the amount column.

