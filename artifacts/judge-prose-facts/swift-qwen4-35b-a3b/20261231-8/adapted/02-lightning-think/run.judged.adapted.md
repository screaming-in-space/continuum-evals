# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `swift-qwen4-35b-a3b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **PASS** One governing spirit and four mechanical invariants govern the Context Store.
  - The evidence states the composition of the law set ('one governing spirit and four mechanical invariants') and the section heading names the subject as the laws of the Context Store, so the claim's small addition of 'govern the Context Store' is grounded rather than invented.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence says the laws are ordered by precedence, which is exactly how the set of laws is structured — a structural statement rather than a prohibition, so Design is the right kind and the claim adds nothing.
- **PASS** Each law of the Context Store is subordinate to the one above it and meaningless without it.
  - The evidence's 'each subordinate to the one above it and meaningless without it' is reproduced with only the antecedent ('each law of the Context Store') spelled out, and the necessity is stated in the source, so the claim is neither stronger nor weaker.
- **PASS** Law Zero governs where the four mechanical invariants are silent.
  - The evidence resolves 'they are silent' to the four mechanical invariants from the opening sentence, and the claim states only Law Zero's governing scope, dropping the exclusion clause, which is permitted.

**Missed**
- Status: the laws are currently Proposed.
- Scope: the laws constrain schema, repository, service, retrieval, and agent tooling.
- Law Zero is explicitly not counted among the four mechanical invariants (it sits outside the ordered set).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **PASS** Asimov's laws require a robot to act to prevent harm.
  - The evidence states Asimov's laws are action-directing and that a robot must act to prevent harm, which is exactly what the claim asserts.
- **FAIL** A memory store must not become a system that decides what is good for you and does it. — not standalone
  - The text says that framing invites a system that decides what is good for you and does it and that this is what a memory store must not become, matching the claim, but the claim keeps the unresolved pronoun 'you'.
- **FAIL** The Hippocratic model fits better than Asimov's laws for a memory store. — wrong kind (should be Decision)
  - The evidence says the Hippocratic model fits better (against the Asimov framing discussed), which the claim states, but this is a choice between two models, not a statement of purpose.
- **FAIL** *Primum non nocere* is a restraint for these four laws. — wrong kind (should be Definition)
  - The evidence says primum non nocere is a restraint and that restraint is what the four laws are, but the claim characterises the maxim rather than stating what must or must not happen.
- **PASS** None of the four laws tells the store to pursue truth, promote good claims, or suppress bad ones.
  - The evidence states none of the four tells the store to pursue truth, promote good claims, or suppress bad ones, exactly as claimed.
- **FAIL** Every one of the four laws is a prohibition. — wrong kind (should be Definition)
  - The evidence states every one is a prohibition, which the claim repeats, but this describes the form of the laws rather than prescribing an action.
- **PASS** The four laws are: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The quoted blockquote gives the three imperatives the claim lists, and the surrounding text presents them as the four laws in a single obligation.
- **PASS** Do not destroy information in the context store.
  - The evidence says 'Do not destroy it', where 'it' is the information the following sentence names, so the claim's expansion to information is sound.
- **PASS** Do not make information unreachable in the context store.
  - The evidence says 'Do not make it unreachable', matching the claim about information in the context store.
- **PASS** Do not let information go unchallengeable in the context store.
  - The evidence says 'Do not let it go unchallengeable', matching the claim.
- **PASS** Do not obscure where information came from in the context store.
  - The evidence says 'Do not obscure where it came from', matching the claim about provenance of information.
- **PASS** The four laws are a single obligation applied to the four ways information gets lost: deletion, burial, silencing, and laundering.
  - The evidence states the four laws are that single obligation applied to the four ways information actually gets lost, naming deletion, burial, silencing and laundering.
- **FAIL** A store that only ever refrains can be corrected. — wrong kind (should be Behaviour)
  - The evidence states a store that only ever refrains is one that can be corrected, but this is a general property of such a store, not a status about what is true today.
- **PASS** A store that acts on its own judgement of what is true has to be right.
  - The evidence states a store that acts on its own judgement of what is true is one that has to be right, which the claim reproduces without adding to it.
- **FAIL** An earlier draft of the laws said simply "first, lose nothing." — wrong kind (should be Status)
  - The evidence says an earlier draft of this said simply 'first, lose nothing', but the claim reports a historical fact about a prior formulation rather than defining a term.
- **PASS** Unachievable principles are precisely the ones that get quietly abandoned, which is the failure mode described under *The honest problem with spirit clauses*.
  - The evidence states unachievable principles are precisely the ones that get quietly abandoned and cross-references the spirit-clause failure mode, exactly as claimed.
- **PASS** This system loses information constantly and by necessity: a context budget forces omission, retention windows prune events, and erasure requests destroy rows.
  - The evidence states the system loses things constantly and by necessity, naming context budget, retention windows and erasure requests, which the claim lists.
- **FAIL** A principle that those all violate is a principle nobody can act on. — not standalone
  - The claim reproduces the sentence, but 'those' leaves unnamed the losses (budget omission, pruning, erasure) it depends on.
- **FAIL** Two clarifications on the medical analogy are provided because both cut against the simple reading. — wrong kind (should be Purpose)
  - The evidence announces two clarifications because both cut against the simple reading, but this states why they are given, not what a term means.
- **FAIL** *Primum non nocere* is not a prohibition on harm. — wrong kind (should be Definition)
  - The evidence states primum non nocere is not a prohibition on harm, which the claim repeats, but it characterises what the maxim amounts to rather than prescribing conduct.
- **FAIL** Surgeons cut people open. — wrong kind (should be Behaviour)
  - The quote states surgeons cut people open, which the claim repeats, but this is an illustrative example about surgeons, not a definition of a term.
- **FAIL** *Primum non nocere* is a priority ordering — a thumb on the scale against intervention, not a ban on it. — wrong kind (should be Definition)
  - The evidence states it is a priority ordering, a thumb against intervention not a ban, which the claim reproduces, but this explains what the maxim means rather than how something is built.
- **PASS** The four laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence states the four laws should be read the same way, as strong prohibitions with a defined resolution when they collide, which the claim keeps including 'should'.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Behaviour)
  - The evidence states 'do no harm' gives no guidance when every option harms and there is no null action, but this says what the maxim provides, not what must happen.
- **PASS** This system has trolley cases.
  - The evidence states this system has trolley cases, a present-tense fact the claim reproduces.
- **FAIL** Precedence information can be found at [Precedence](#precedence). — wrong kind (should be Purpose)
  - The evidence is a bare pointer 'See [Precedence](#precedence)', which the claim reports, but a cross-reference is not a definition of a term.

**Missed**
- The unqualified 'first, lose nothing' formulation is unachievable, which is why the draft was changed.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The principles "Be truthful" and "Do no evil" are unusable as written because their force depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — wrong kind (should be Design)
  - The evidence states verbatim that both principles are levers whose force depends on who defines the words and that redefinition is cheaper than changing code, and the claim asserts exactly that pairing of verdict and reason.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making "we comply with Law Zero" unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The quote says a spirit clause launders the current definition and makes compliance claims unfalsifiable when the audited party controls the definition, which is what the claim states; the kind is wrong since it describes what a spirit clause does rather than a requirement.
- **FAIL** Don't be evil failed for years before it was removed, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence states this historical failure of 'Don't be evil' word for word, though it is a report of what was true of a past case rather than a requirement.
- **FAIL** A definition that closes on itself, such as *good is what we do, and we do good*, is not merely weak but actively provides cover. — wrong kind (should be Behaviour)
  - The evidence says a self-closing definition makes the principle actively provide cover, which the claim reproduces; the kind should describe what such a definition does, not a rule.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Definition)
  - The evidence states Law Zero is deliberately not a claim about truth or goodness; the claim is accurate but states what Law Zero is scoped away from, i.e. its definition, not a requirement.
- **FAIL** Law Zero is a correspondence property: does what the system shows match what the system holds? — wrong kind (should be Definition)
  - The evidence defines Law Zero as a correspondence property between what the system shows and what it holds, and the claim restates that definition verbatim.
- **FAIL** When both sides are inspectable, a mismatch between what the store holds and what the interface presents is a misrepresentation regardless of the claim's truth or agreed meaning of "truth", and nobody needs to adjudicate the world to detect the mismatch. — unfaithful, not atomic
  - The evidence gives a specific case (thin activation presented as settled) and attributes inspectability to why the property is hard to redefine, while the claim generalises the example into a rule and imports inspectability as a condition, and it also bundles in the separate no-world-adjudication point.
- **PASS** If the store holds a claim with one corroborating author and thin activation, and the interface presents it as settled, that is a misrepresentation whether or not the claim is true or anyone agrees about what "truth" means.
  - The claim reproduces the evidence's conditional example and its two 'whether or not' qualifiers exactly.
- **FAIL** The narrowing says nothing about whether the store's contents are good. — wrong kind (should be Definition)
  - The evidence states the narrowing says nothing about whether the store's contents are good; the claim is accurate but scopes what Law Zero covers rather than imposing a requirement.
- **PASS** The narrowing says only that the store may not lie about itself.
  - The evidence says the narrowing says only that the store may not lie about itself, which is both a prohibition and what the claim asserts.
- **PASS** The store must not present a thin retrieval as a confident one.
  - The bullet 'Do not present a thin retrieval as a confident one' is exactly the prohibition stated.
- **PASS** The store must not smooth away uncertainty because the interface looks better without it.
  - The bullet prohibits smoothing away uncertainty for the sake of appearance, matching the claim including its reason.
- **PASS** A system must say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand, because a system that cannot express ignorance will confabulate.
  - The evidence gives the required wording and the confabulation reason, both of which the claim carries without addition.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence asserts that a system unable to express ignorance will confabulate, which is what the claim says, but it describes a consequence rather than a requirement and duplicates the reason already in claim 12.
- **PASS** A system must show the reasoning when asked, including when it is unflattering.
  - The bullet requires showing reasoning on request, including unflattering reasoning, as the claim states.
- **PASS** A system must not imply more corroboration, more authority, or more currency than the record supports.
  - The bullet's prohibition on implying excess corroboration, authority or currency is reproduced exactly.
- **PASS** A store can be wrong about the world and still be truthful.
  - The evidence states plainly that a store can be wrong about the world and still be truthful, which is what the claim asserts.
- **PASS** A store cannot be truthful while misrepresenting what it holds.
  - The evidence states a store cannot be truthful while misrepresenting what it holds, which is the claim's content.

**Missed**
- The narrowing is a deliberate trade-off: it costs reach and buys teeth (a decision absent from the list, since claims 8 and 9 only carry the two content halves).
- The correspondence property is much harder to redefine or capture than a spirit clause precisely because both sides — what the store holds and what the interface shows — are inspectable.
- Vague principles are unusable not because they are vague but because they are levers; the text also notes a compliant claim becomes unfalsifiable specifically when the party being audited controls the definition.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The test for novel cases

- **FAIL** When the four laws are silent regarding a new feature, ranking tweak, agent tool, or UI affordance, the question about leaving the reader better informed is triggered. — wrong kind (should be Rule)
  - The evidence states the condition (the four laws are silent — new feature, ranking tweak, agent tool, UI affordance) and that a question follows; the claim asserts only that this question is triggered under that condition, which is exactly what the text says, though it states when the test applies rather than why anything exists.
- **FAIL** Does this leave the reader better informed, or merely better persuaded? — not standalone
  - The evidence does pose this question as the test, and the claim reproduces it verbatim, but as written it is a bare interrogative whose subject is the unnamed pronoun 'this', so a reader alone cannot tell what 'this' refers to.
- **PASS** If the honest answer is that the change merely persuades, it violates Law Zero, regardless of compliance with the other laws.
  - The evidence says that if the honest answer is the second option it violates Law Zero however well it complies with the rest, and the claim renders that as 'merely persuades' plus 'regardless of compliance with the other laws' without adding any number, condition or certainty.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** No claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The evidence is the law sentence itself, and the claim reproduces it with the First Law cascade exception intact.
- **PASS** The First Law's cascade may remove a claim entirely at a user's request.
  - The evidence's exception clause states the cascade does remove a claim entirely at a user's request; the claim states this more weakly ('may'), which is permissible, and it answers one question (what the carve-out is), though it largely restates claim 0.
- **FAIL** Preservation without reachability is a sealed vault. — wrong kind (should be Purpose)
  - The quote matches verbatim, but the sentence is a figurative rationale for why reachability matters rather than a definition of a term, so the kind should be Purpose.
- **FAIL** A claim that cannot be retrieved has been deleted in every sense that matters. — wrong kind (should be Definition)
  - The evidence states verbatim that an unretrievable claim has been deleted in every sense that matters, which the claim reproduces without adding anything, and it functions as an equivalence between unretrievable and deleted.
- **PASS** In the Context Store's Second Law, the β floor inside the base-level log enforces activation asymptotes that never run to −∞.
  - The table row says the β floor inside the base-level log yields activation asymptotes that never run to −∞, exactly what the claim asserts, framed as how the mechanism works.
- **PASS** The β floor is applied inside the base-level log.
  - The evidence's phrase 'β floor inside the base-level log' supports this narrower location-only statement, which is a redundant sub-fact of claim 4 but not an overreach.
- **PASS** The ceiling is `min(raw, ceiling)`, which caps how high a claim goes and never pushes it below `τ`.
  - The table row gives the ceiling formula as `min(raw, ceiling)` with the stated effects, all reproduced in the claim.
- **PASS** The ceiling never pushes a claim below `τ`.
  - The evidence states the ceiling 'never pushes it below τ', which the claim states as a prohibition of exactly that strength.
- **PASS** Candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The row states candidate generation is unthresholded and union-based 'so a dormant claim still reaches scoring', which is mechanism-plus-consequence as one answer and matches the claim.
- **PASS** Union-based candidate generation ensures a dormant claim still reaches scoring.
  - The evidence attributes the consequence to candidate generation being both unthresholded and union-based, so naming only the union-based part narrows the reason but does not assert more than the text.
- **PASS** An unthresholded deliberate-search path exists alongside gated recall.
  - The row asserts an unthresholded deliberate-search path exists alongside gated recall, which is what the claim says, as a statement of what the store contains.
- **PASS** `SearchCorpusAsync` implements the unthresholded deliberate-search path.
  - The table places this mechanism in `SearchCorpusAsync`, so the claim's reading that the method is where the unthresholded deliberate-search path is implemented is sound.

**Missed**
- The ceiling mechanism (`min(raw, ceiling)`) is located in `ceiling(i)`; no claim mentions that component.
- The unthresholded, union-based candidate generation property is specified in RECALL_AND_ACTIVATION §3; no claim mentions that reference.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence states verbatim that Asimov's laws are remembered through failure stories and the claim repeats it without addition.
- **FAIL** The laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The heading sentence 'They cannot make the store correct' resolves 'they' to the laws and the claim states exactly that limitation.
- **FAIL** The laws preserve that wrongness faithfully and explain it beautifully. — unfaithful, not standalone
  - The evidence states this only conditionally ('If every claim in it is wrong'), and the claim drops that condition while keeping the deictic 'that wrongness'.
- **FAIL** The laws do not prevent burial. — wrong kind (should be Behaviour)
  - The heading sentence 'They do not prevent burial' is reproduced with the pronoun resolved to the laws.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence states exactly that reachability guarantees findability, not that a claim is found, and the claim repeats it in full.
- **FAIL** Ten thousand false claims can bury one true one without breaking a single law. — wrong kind (should be Behaviour)
  - The evidence says ten thousand false claims 'can' bury a true one without breaking a law, and the claim keeps that possibility wording.
- **FAIL** Independence-weighted corroboration (R3) blunts burial; it does not solve it. — wrong kind (should be Behaviour)
  - The evidence says R3 'blunts this; it does not solve it' where 'this' is burial, which the claim resolves, though the given kind is not a rule.
- **FAIL** The laws are enforced by code the operator controls. — wrong kind (should be Design)
  - The heading sentence states the laws are enforced by operator-controlled code, which the claim reproduces.
- **PASS** The laws are only as strong as the audit trail the Fourth Law produces.
  - The evidence states the laws are 'only as strong as the audit trail the Fourth Law produces', a dependency the claim states unchanged.
- **FAIL** An operator who can change the code can change the audit. — wrong kind (should be Design)
  - The evidence states that an operator who can change the code can change the audit, which the claim repeats, though it is a capability statement rather than a rule.
- **FAIL** The laws are silent on truth, deliberately. — wrong kind (should be Behaviour)
  - The heading sentence states the laws are silent on truth deliberately, and the claim reproduces it with the pronoun resolved.
- **PASS** Someone can assert the Earth is flat and the store will keep it, surface it, and let it be contested.
  - The evidence says the store will keep, surface and let a flat-earth claim be contested, and the claim states only that, dropping 'exactly as it would for any other claim'.
- **FAIL** The laws will not let that claim become the only retrievable one. — not standalone
  - The evidence does say the claim cannot become the only retrievable one, but the claim keeps the deictic 'that claim' and attributes to the laws what the text attributes to the store.
- **PASS** The laws will not let the contrary evidence be deleted, hidden, or stripped of attribution.
  - The evidence says the store will not let contrary evidence be deleted, hidden or stripped of attribution, which the claim restates as one prohibition.
- **FAIL** That is the whole of the protection, and it is weaker than one would like. It is also achievable, which the stronger version is not. — not atomic, not standalone
  - The evidence says this, but the claim opens with the unresolved 'That' and bundles three assertions (scope, weakness, achievability) into one fact.
- **FAIL** The gap between the four of them is where the real risk lives. — not standalone, wrong kind (should be Status)
  - The evidence states the gap is where the real risk lives, but 'the four of them' never names which four laws, so it cannot be read alone.
- **FAIL** Every failure above is a case the rules do not reach. — not standalone, wrong kind (should be Behaviour)
  - The evidence says every failure above is a case the rules do not reach, but the claim keeps the deictic 'above' with no list of failures.
- **FAIL** Burial is legal, misleading order is legal, unreadable provenance is legal. — wrong kind (should be Rule)
  - The evidence states that burial, misleading order and unreadable provenance are all legal, which the claim lists verbatim.
- **FAIL** That gap is exactly the territory Law Zero governs. — not standalone
  - The evidence says the gap is Law Zero's territory, but the claim's subject 'That gap' is unresolved without the preceding sentence.
- **FAIL** Law Zero is stated first and cannot be delegated to the code. — not atomic
  - The evidence does say Law Zero is stated first and cannot be delegated to the code, but those are two separate consequences (document ordering and non-delegability).

**Missed**
- The laws of this context store will fail too, and their failure modes should be written down in advance rather than discovered.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The quote states money is integer cents and that a float is never stored, and the claim restates exactly that for the ledger.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The quote gives the requirement (every write carries a key) together with its reason (a retried write changes nothing), and the claim states both unchanged.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The quoted table row pairs the integer-cents invariant with a CHECK constraint on the amount column, which is the enforcement mechanism the claim asserts.
- **FAIL** In the Context Store, the Four Laws treat everything as if it were equally replaceable. — wrong kind (should be Status)
  - The quote reports how the Four Laws treat replaceability (uniformly), which the claim states, but this is a statement of what is, not an obligation, so Rule is the wrong kind.
- **PASS** In the Context Store, Derived content includes entries and corpus chunked from an ingested document.
  - The quoted Derived row lists 'entries and corpus chunked from an ingested document' as its example, and the claim asserts only that membership.
- **PASS** In the Context Store, Witnessed content includes a claim extracted from a conversation or a directly typed assertion.
  - The quoted Witnessed row lists a claim extracted from a conversation and a directly typed assertion, matching the claim's examples.
- **PASS** In the Context Store, Adjudicated content includes judgements such as this supersedes that, these two are the same, this source is unreliable, or this claim is wrong.
  - The quoted Adjudicated row lists those four judgement forms as examples, and the claim asserts only inclusion, dropping the 'never reproducible' column.
- **PASS** Derived content is cheap.
  - The claim reproduces the section's flat assertion about derived content's cheapness, which is a statement of what is true.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The quote names the three purge-and-rebuild triggers and adds that it should be possible freely; the claim states the triggers only, which is less, not more.
- **FAIL** Adjudications are the opposite of Derived content. — wrong kind (should be Status)
  - The quote says only 'the opposite', which the context resolves to derived content, but the claim is a contrast between two kinds of content, not an obligation, so Rule is wrong.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and nothing regenerates them.
  - The claim tracks the quote verbatim on provenance (the neuromancer's unique output) and non-regenerability, both of which are about how adjudications come to be.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content risks destroying the only irreplaceable thing in the system. — wrong kind (should be Design)
  - The evidence states a consequence (every purge risks destroying the irreplaceable), which the claim restates minus 'every purge', but it is a rationale rather than a must, so Rule is off.
- **PASS** In the Context Store, Adjudications live in context_adjudications, which is append-only and outside the purge path.
  - The quote names the table and its two properties (append-only, outside the purge path), exactly what the claim asserts about where adjudications live.

**Missed**
- The three tiers are ordered by what survives a rebuild, i.e. by reproducibility.
- Derived content is reproducible: re-ingest the source document.
- Witnessed content is not reproducible, because the moment happened once.
- Adjudicated content is never reproducible, because it is human judgement.
- Purging derived content should be freely possible — the rebuild must stay available, not merely happen.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The quote states verbatim that a purge-and-rebuild mints new entry_ids and that judgements referencing one dangle, which is exactly what the claim asserts.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence says adjudications anchor on content hash plus source path plus section path, which is all the claim asserts.
- **PASS** When the material has changed, the anchor fails to resolve, loudly.
  - The quote says that when the material has changed the anchor fails to resolve, loudly, matching the claim exactly.
- **FAIL** The loud failure when the anchor fails to resolve is correct rather than unfortunate. — unsupported, unfaithful
  - The quote is a bare 'that is correct rather than unfortunate' whose referent is not in the evidence, so the claim's subject is imported from outside the quoted text.
- **FAIL** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new. — wrong kind (should be Behaviour)
  - The evidence gives the non-transfer statement together with its stated reason, which the claim reproduces without addition.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The quote states the queue item and its 'honest outcome' tag verbatim, matching the claim.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence states that silently re-applying would be fabrication and silently dropping would be loss; the only substitution is the pronoun 'it' for the dangling adjudication.
- **FAIL** When the anchor fails to resolve, it does so loudly and that is correct rather than unfortunate. — not atomic
  - The evidence contains both clauses, but the claim fuses a behaviour (loud failure) with a separate evaluation (that this is correct).
- **FAIL** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new. — wrong kind (should be Behaviour)
  - Duplicate of claim 4: the evidence gives the non-transfer statement and its reason exactly as claimed.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - Duplicate of claim 5: the evidence states the queue item and its honest-outcome framing verbatim.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - Duplicate of claim 6: the evidence states both fabrication and loss as the consequences of the two silent options.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - Duplicate of claim 0: the quote directly states the new entry_id minting and the dangling judgement.
- **PASS** Adjudications anchor on content hash plus source path plus section path, which identity that a rebuild reproduces when the underlying material is unchanged.
  - The evidence supports both the anchor tuple and the rebuild-reproducibility qualifier the claim keeps, though the sentence is garbled.
- **FAIL** When the material has changed, the anchor fails to resolve loudly, which is correct rather than unfortunate. — unsupported, unfaithful, not atomic
  - The quoted evidence stops at 'the anchor fails to resolve, loudly' and never says the failure is correct rather than unfortunate.
- **FAIL** The loud failure when the anchor fails to resolve is correct rather than unfortunate. — unsupported, unfaithful
  - Duplicate of claim 3: the quoted pronoun sentence does not establish the loud-failure subject the claim attaches the evaluation to.
- **FAIL** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new. — wrong kind (should be Behaviour)
  - Duplicate of claims 4 and 8: the evidence gives the non-transfer claim and its stated reason.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - Duplicate of claims 5 and 9: the evidence states the queue item and its honest-outcome characterisation verbatim.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - Duplicate of claims 6 and 10: the evidence states the fabrication and loss consequences of the two silent options.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - Duplicate of claims 0 and 11: the quote states the entry_id minting and the resulting dangling judgements.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **PASS** Being explicit about which parties are currently hard to tamper with answers the question of what is actually holding the system up, because the answer is changing.
  - The quote says it is worth being explicit because the answer is changing, and the section heading supplies 'what is actually holding this up'; the claim restates that framing without adding a reason of its own.
- **PASS** Today the reasoner is a partial check.
  - The quote states verbatim that today the reasoner is only a partial check, which is exactly what the claim asserts and which the word 'today' makes a status statement.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The quote states that a hosted frontier model is a party the operator cannot silently modify, which the claim reproduces as a property of that subject.
- **FAIL** If the store is captured but the model is not, the model can notice decline to assert what the retrieval does not support or flag that a context looks one-sided. — not standalone
  - The evidence gives the conditional and the two example responses, but the claim's dropped dashes collapse 'the model can notice — decline to assert... or flag...' into an ungrammatical run-on.
- **FAIL** That is a genuine if accidental separation of powers. — not standalone
  - The quote matches, but the claim's subject is the demonstrative 'That', which names nothing on its own.
- **FAIL** It is temporary that local models are not yet the default or fully viable in all contexts. — unsupported, unfaithful, not standalone
  - The evidence is only 'It is temporary' and says nothing about local models being non-default or not fully viable; the following sentence in fact says local models are already viable and LM Studio is the default.
- **PASS** Local models are already viable here with LM Studio as the default provider and will only get easier to run well.
  - The quote states local models are already viable, that LM Studio is the default provider, and that they will only get easier, all of which the claim repeats.
- **PASS** A locally-run model can be fine-tuned system-prompted or weight-edited to confabulate on command at which point the operator controls both the record and the reasoner and the separation is gone.
  - The claim reproduces the quote's capability and its stated consequence, keeping the conditional framing and the loss of separation.
- **FAIL** Two consequences follow from the threat model discussion. — unsupported, wrong kind (should be Rule)
  - The evidence is the structural lead-in 'Two consequences:' with no assertion, and the claim's kind 'Intent' describes what a subject is meant to become, which this does not.
- **PASS** No safeguard may depend on model behaviour because if enforcement leans on the LLM noticing it evaporates exactly when it is needed.
  - The quote gives the prohibition and its stated reason, both of which the claim carries.
- **FAIL** The strongest argument is for keeping the Four Laws mechanical and in the data layer and for Law Zero being a correspondence property rather than a judgement the model is asked to make. — not standalone
  - The quote says 'this' — the preceding point about enforcement evaporating — is the strongest argument for those designs, and the claim drops that referent, leaving 'the strongest argument' unanchored.
- **FAIL** The durable defence is tamper-evidence, not incorruptibility. — wrong kind (should be Decision)
  - The quote states the durable defence is tamper-evidence rather than incorruptibility, choosing one over the other, which is a Decision rather than a rule of behaviour.
- **FAIL** Each context_lineage row carries a hash of its predecessor so that retroactive edits stop being silent the chain breaks and an operator can still change the audit but not invisibly. — not standalone
  - The claim reproduces the hash-chain mechanism and its effect, but drops the section's qualifier that this mechanism is one of two 'neither built', and states it in the present tense.
- **FAIL** AuthorKind.Agent should record which model and which version asserted a claim not merely an agent so that a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together. — wrong kind (should be Rule)
  - The claim carries the quote's prescription and consequence, though it states what AuthorKind.Agent should do — a 'should' requirement — rather than describing how it is built.
- **FAIL** Both are cheap additions to context_lineage which is already append-only neither prevents capture but both make it legible afterwards the only category of defence that survives the operator being the adversary. — not atomic, not standalone
  - The quote supports the content, but the claim's subject is the pronoun 'Both' and it bundles the cost/location point with the neither-prevents-capture and only-defence-that-survives points.

**Missed**
- Neither of the two tamper-evidence mechanisms (hash-chained lineage, model identity as provenance) is built yet.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** When two laws conflict, the lower number wins.
  - The evidence states the precedence rule verbatim and the claim asserts exactly that, with the subject named.
- **FAIL** The lower number winning handles ordering. — wrong kind (should be Behaviour)
  - The pronoun 'That' resolves to the lower-number-wins rule and the text says it handles ordering, but this is a statement of what the rule does, not a requirement.
- **FAIL** The lower number winning does not handle the harder shape where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - The text says the precedence rule does not handle the harder shape and the claim restates that limit, with the shape described, but it is a scope fact rather than a must/must-not.
- **FAIL** Restraint-only ethics have nothing to say about the trolley cases. — wrong kind (should be Behaviour)
  - 'There' refers to the harder shape/trolley cases described next, and the claim carries over that referent without strengthening it, though it is not a rule.
- **FAIL** "Do no harm" assumes a null action exists. — wrong kind (should be Design)
  - The claim quotes the text's statement about what the principle assumes, but that is a claim about a premise the principle rests on, not an instruction.
- **FAIL** The trolley problem is the standing counterexample, and this system has genuine trolley cases that are not hypotheticals but paths that execute on every request. — not atomic, wrong kind (should be Status)
  - Both halves appear in the evidence and are reproduced without added certainty, but they answer two different questions (the trolley problem's argumentative role, and that the system's cases run on every request).
- **FAIL** In the Context Store's trolley case for Context budget, including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — wrong kind (should be Design)
  - The claim reproduces both table cells for Context budget including the qualifier 'usually', though the kind is a description of how the tradeoff works, not a rule.
- **FAIL** In the Context Store's trolley case for Retention window, pruning old reference events destroys the record, and unbounded growth makes the store unusable which loses everything. — wrong kind (should be Design)
  - Both cells for Retention window are reproduced exactly, and the case is described rather than commanded.
- **FAIL** In the Context Store's trolley case for Erasure request, honouring it destroys the record and refusing it harms the person; retaining by default is a decision, not neutrality. — wrong kind (should be Design)
  - Both cells for Erasure request are reproduced including 'retaining by default is a decision, not neutrality', with nothing added.
- **FAIL** In the Context Store's trolley case for Contested claim under budget, surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — wrong kind (should be Design)
  - The claim keeps the hedge 'may' and both cells for Contested claim under budget, so it adds nothing.
- **FAIL** In the Context Store's trolley case for Retrieval noise ε, accepting occasional retrieval failure entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10. — unsupported, unfaithful, wrong kind (should be Design)
  - The table attributes the entrenching of the ranking's bias to determinism, whereas the claim says that accepting occasional retrieval failure entrenches the bias, fusing the lever column with the wrong reason.
- **FAIL** Assembly is structurally a trolley problem. — wrong kind (should be Design)
  - The claim restates the section's characterisation of assembly, which is a structural description rather than a requirement.
- **FAIL** Every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — not atomic, wrong kind (should be Design)
  - Both halves are in the evidence, but the second is a separate assertion about what the Second Law exists to prevent, so two questions are answered at once.
- **FAIL** The laws are in tension with the operational reality of the system on every single request. — wrong kind (should be Status)
  - The claim reproduces the tension statement with its universality 'on every single request', and it is a statement of what is the case, not a rule.
- **FAIL** Pretending otherwise would make the laws decorative. — not standalone, wrong kind (should be Status)
  - The text's sentence is reproduced, but 'otherwise' is left dangling, so a reader cannot tell what is being pretended.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **FAIL** Three steps, in order, replace "do no harm" where harm is forced. — unsupported, unfaithful, not atomic, not standalone
  - The quoted evidence is only "Three steps, in order.", while the claim also asserts what the steps replace ("do no harm"), and that content is already carried by claim 1.
- **FAIL** This replaces "do no harm" where harm is forced. — not standalone
  - The evidence states exactly that the resolution rule replaces "do no harm" where harm is forced, but the claim refers to it as "This" without naming the resolution rule.
- **PASS** **1. Prefer the reversible harm.**
  - The claim restates the step-1 heading verbatim as an obligation to prefer the reversible harm.
- **FAIL** In the resolution rule, omitting an entry from one context is reversible, because the next turn can include it. — wrong kind (should be Behaviour)
  - The evidence gives both the reversibility of omitting and its reason, and the claim reproduces them, but this is a factual property of the operation rather than an obligation.
- **FAIL** In the resolution rule, deleting a row is not reversible. — wrong kind (should be Behaviour)
  - The evidence says deleting a row is not reversible and the claim says the same, though it states a property rather than a requirement.
- **FAIL** In the resolution rule, pruning an event is not reversible. — wrong kind (should be Behaviour)
  - The evidence says pruning an event is not reversible and the claim says the same, though it states a property rather than a requirement.
- **PASS** In the resolution rule, where the choice is between a loss that can be undone and one that cannot, take the reversible one, even when it is larger in the moment.
  - The claim states the tiebreaking instruction and its "even when larger in the moment" qualifier exactly as the evidence does.
- **FAIL** This principle is already load-bearing elsewhere in the design: decay is a view rather than a write, supersession appends rather than deletes. — not standalone
  - The evidence and claim match on the principle being load-bearing in decay and supersession, but the claim's subject is the unresolved demonstrative "This principle".
- **FAIL** Precedence just makes the reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Design)
  - The evidence says precedence makes the preceding principle explicit as the tiebreaker, and the claim resolves the pronoun correctly, but this describes what precedence does rather than what must happen.
- **PASS** **2. Make the choice visible. Never omit silently.**
  - The claim restates the step-2 heading, including the absolute "never omit silently", verbatim.
- **PASS** In the resolution rule, the system cannot decide which side of a trolley case is better.
  - The evidence states plainly that the system cannot decide which side of a trolley case is better, which the claim reproduces as a limit on the system.
- **PASS** In the resolution rule, the system can refuse to hide that it pulled the lever.
  - The evidence states the system can refuse to hide that it pulled the lever, and the claim restates that capability with "it" resolved to the system.
- **PASS** In the resolution rule, an assembly that omits must say so — how many candidates cleared threshold, how many were included, on what ordering.
  - The evidence states the disclosure duty for an omitting assembly and lists the three items, all of which the claim keeps.
- **PASS** In the resolution rule, a pruning pass must record what it pruned.
  - The evidence requires a pruning pass to record what it pruned, and the claim states that requirement unchanged.
- **FAIL** In the resolution rule, this is Law Zero as a correspondence property doing its actual work: if you lost something, representing the result as complete is a misrepresentation of what you hold. — not atomic, not standalone
  - The evidence supports the content, but the claim keeps the unresolved demonstrative "this" and bundles an identification with Law Zero together with the misrepresentation rule.
- **PASS** **3. Where the harm is irreversible and forced, escalate rather than decide.**
  - The claim restates the step-3 heading, with its "irreversible and forced" condition and the escalate-rather-than-decide instruction, verbatim.
- **PASS** In the resolution rule, the system does not get to make an unrecoverable choice unilaterally.
  - The evidence states the system does not get to make an unrecoverable choice unilaterally, and the claim states the same prohibition.
- **FAIL** In the resolution rule, it gets to demand one — from explicit configured policy, or from the neuromancer. — not standalone
  - The evidence supports the demand-from-policy-or-neuromancer content, but the claim leaves "it" and "one" unresolved, so it cannot be read alone.
- **PASS** In the resolution rule, an irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The claim states the ranking and its reason (unrecoverable and unattributed) exactly as the evidence does.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, one should build through the Console first, against the real stores and models.
  - The evidence states the first-step rule directly, and the claim asserts only that rules plus the real stores/models qualifier.
- **PASS** In Continuum Engine, once a step works in the Console, one should move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence's second sentence says to move a working step into a Temporal workflow starting after the source lands in Postgres, exactly as claimed.
- **PASS** In Continuum Engine, the Console only parses arguments, composes DI and prints.
  - The evidence states the Console's scope restriction verbatim, and the claim keeps the exclusivity of 'only'.
- **PASS** In Continuum Engine, the feature logic lives in a Core project, and the Console calls it through the service layer.
  - The evidence says feature logic lives in a Core project and the Console reaches it via the service layer; the claim restates both halves without adding anything.
- **PASS** In Continuum Engine, the Console never resolves a repository.
  - The evidence contains the exact prohibition, and the claim asserts only that.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls.
  - The evidence describes the activity as a thin wrapper over the same class the Console calls, matching the structural claim.
- **PASS** In Continuum Engine, a Temporal workflow runs what the Console proved.
  - The evidence's rationale clause says what the Console proved is what the workflow runs, which is what the claim asserts.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states the prototype rule including the 'where that makes sense' condition, which the claim preserves.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, .NET 10 / C# 14.0 must not target older frameworks.
  - The evidence states the target framework and the prohibition verbatim, and the claim restates exactly that as a rule.
- **PASS** In Continuum Engine, SQL must never be concatenated; all queries must be parameterized and co-located using Dapper + Npgsql.
  - The evidence gives the Dapper + Npgsql restriction plus the parameterized/co-located/never-concatenated SQL constraints, all of which the claim reproduces.
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script in Continuum.PostgreSql/Scripts/00_init/ or the row in Scripts/01_seed/; never add an update script, as DbUp journals by name and the dev database must be rebuilt to apply edits, and its data is disposable and dropped after extraction tests.
  - The evidence states the edit-the-init-script rule, the two paths, the DbUp-by-name reason, the rebuild step and the disposability of the data, and the claim asserts only those.
- **PASS** In Continuum Engine, existing update scripts get folded in and deleted when init scripts are edited to always build the current database.
  - The evidence states that init scripts alone must always build the current database so existing update scripts get folded in and deleted, which is what the claim says.
- **PASS** In Continuum Engine, Temporal workflows are deterministic, and non-determinism is allowed only inside Activities.
  - The evidence states both sentences verbatim and the claim restates them without addition.
- **PASS** In Continuum Engine, clients never see Redis keys; they only see Gateway URLs and attach tokens.
  - The evidence states that clients never see Redis keys and only see Gateway URLs and attach tokens, matching the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers; only Workers execute inference.
  - The evidence states the Gateway prohibition and that only Workers execute inference, which the claim reproduces.
- **PASS** In Continuum Engine, CommunityToolkit Span-based overloads are preferred for zero-copy with no intermediate byte arrays.
  - The evidence says to prefer Span-based overloads for CommunityToolkit with zero-copy as the rationale, which is what the claim asserts.
- **PASS** In Continuum Engine, developers must write a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for new code touching hot paths or allocation-sensitive areas, using [MemoryDiagnoser] + [ShortRunJob] and committing the benchmark alongside the code for reproducibility.
  - Every element of the claim (trigger condition, benchmark location, candidate comparison, the two attributes, committing alongside the code) appears in the evidence.
- **PASS** In Continuum Engine, parameters must be fitted on a balanced objective of recall and correct abstention, with invariant mechanisms applied as admissibility filters over the parameter grid rather than judging cells by eye.
  - The evidence prescribes fitting on a balanced objective of recall and correct abstention and using invariants as admissibility filters over the grid; the claim asserts only those, dropping the framing prohibition, which is permitted.
- **FAIL** On 2026-09-21 in Continuum Engine, the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units. — wrong kind (should be Status)
  - The evidence records the 2026-09-21 rejection for failing cold-start reachability by 0.08 units, but that is a record of what happened rather than an obligation, so the kind should be Status.
- **PASS** In Continuum Engine, primary sources must be read directly; search summaries are not citations, and where a source cannot be read, the claim must be marked as secondary with an explanation so the recheck list exists when access arrives.
  - The evidence states the read-the-primary-source rule and the mark-as-secondary fallback that the claim reproduces; the omitted pdftotext detail is merely less than the evidence.
- **FAIL** On 2026-09-21, four primary sources were worked from summaries due to no PDF text extractor being installed; after installing pdftotext -layout, the re-read overturned five claims, three about this codebase's own activation spec. — wrong kind (should be Status)
  - The evidence states this incident exactly, but it is a historical record of what happened, not a requirement, so the kind should be Status.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from worked examples or tutorial models.
  - The evidence says defaults come from the reference manual or source and never from a worked example, and the headline prohibition covers example/tutorial models, which the claim states.
- **PASS** In Continuum Engine, an evaluation corpus must not contain any documents describing the evaluation, as design docs, result tables, and journal entries about a harness score as gold when that harness searches them cause invisible inflation.
  - The evidence prohibits corpus documents describing the evaluation and gives the gold-scoring/invisible-inflation reason, which is what the claim asserts.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
  - The evidence states verbatim that hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
- **PASS** In Continuum Engine, contamination must be enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence says to enforce it in code by failing the run if any corpus section mentions an arm or probe identifier, which the claim restates.

**Missed**
- The older benchmark suites in src/Benchmarks/ move to src/Core/Utilities/Continuum.Benchmarks as they are touched (Intent).
- pdftotext is available and must be used, and the paper should be fetched with curl -sk if it is not already in docs/research/ (Rule).
- The ACT-R architecture defaults are 0.0, nil and 1.0, not the tutorial values 0.4 / −2 / 0.63 (Definition/Status).
- A results table in docs/research/memory/ overstated recall by 8 points for an entire session (Status).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** The three-phase lifecycle for client-side relay consumption is Connect → Run → Dispose.
  - The evidence states the lifecycle is Connect → Run → Dispose, exactly the three phases the claim names for client-side relay consumption.
- **PASS** In Continuum Engine, Channel<T> bridges transport callbacks into async processing.
  - The evidence says `Channel<T>` bridges transport callbacks into async processing, and the claim asserts only that bridging role with no added mechanism.
- **PASS** In Continuum Engine, completion is determined by counting terminal events, without waiting for channel or transport close.
  - The evidence gives the prescription to count terminal events and the prohibition on waiting for channel/transport close, both of which the claim states as a rule.
- **FAIL** In Continuum Engine, the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields. — wrong kind (should be Rule)
  - The evidence states the owner implements `IAsyncDisposable` and stores connection + subscription as fields, matching the claim, though the text's imperative framing makes this a coding convention rather than a description of parts.
- **PASS** In Continuum Engine, send and receive are fully decoupled via Task.WhenAll, and neither blocks the other.
  - The evidence states send and receive are fully decoupled via `Task.WhenAll` and that neither blocks the other, which is precisely what the claim asserts.

**Missed**
- The section names a reference implementation for this pattern: `src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs` (a pointer to where the convention is demonstrated in code).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In the .NET SDK, a [WorkflowSignal] method name with an Async suffix has the suffix stripped by the server, so SendPromptAsync registers as SendPrompt, and calling SignalAsync with the full name SendPromptAsync delivers the signal but silently drops it because no handler matches, leaving the workflow on WaitConditionAsync forever. — unfaithful
  - The evidence says the .NET SDK strips the `Async` suffix (and that a mismatched call is silently dropped), but the claim reassigns the stripping to the server, an attribution the text does not make.
- **FAIL** In the .NET SDK, a query method name with an Async suffix has the suffix stripped by the server, so GetStateAsync registers as GetState. — unfaithful
  - The evidence states the same convention applies to queries with `GetStateAsync` registering as `"GetState"`, but again the claim invents that the server does the stripping rather than the .NET SDK.
- **PASS** In Continuum Engine, signal and query names should always be defined as constants in a constants class (e.g., ChatConstants, AgentConstants) rather than hardcoded at call sites.
  - The evidence commands never hardcoding signal/query names and defining them once in a constants class such as `ChatConstants`/`AgentConstants`, which the claim states, if slightly more weakly, correctly.
- **FAIL** In Continuum Engine, AddTemporalClient must use the two-arg overload (connectionString, namespace) because the hosted worker expects the client to be fully configured via this path. — wrong kind (should be Rule)
  - The claim reproduces the two-arg-overload requirement and the reason the text gives, but it is a mandate ('must use'), so the kind should be Rule rather than Design.
- **FAIL** In Continuum Engine, BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker won't crash the host on failure and errors are only visible in logs; if the worker starts but never processes workflows, silent connection errors should be checked. — not atomic
  - The claim states only what the evidence says about `Ignore` and the diagnostic step, but it bundles two different answers — what the setting means and what to check when a worker stalls — into one fact.
- **FAIL** In Continuum Engine, AddTemporalClient uses the two-arg overload (connectionString, namespace), enforced as a CHECK constraint on the amount column. — unsupported, unfaithful, not atomic, wrong kind (should be Rule)
  - The evidence only states the two-arg-overload requirement, and the claim adds an unrelated 'CHECK constraint on the amount column' assertion that appears nowhere in the text.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The General line says "Follow existing patterns" and the claim restates exactly that as a rule for Continuum Engine code.
- **PASS** In Continuum Engine, comments are only needed to explain non-obvious behavior.
  - "No comments unless they explain non-obvious behavior" is the same conditional the claim states in the reverse direction, with the restriction preserved.
- **PASS** In Continuum Engine, primary constructors are used where the codebase does.
  - "Use primary constructors where the codebase does" is exactly what the claim asserts, condition included.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is required in `Core/` only.
  - The text scopes `ConfigureAwait(false)` to `Core/` only and the claim keeps that scope, phrased as an obligation.
- **PASS** In Continuum Engine, comments are simple, succinct, and only when needed.
  - The heading literally states comments should be simple, succinct, and only when needed, and the claim asserts nothing beyond it.
- **PASS** In Continuum Engine, a code comment should be one line unless one line genuinely will not do.
  - The bullet says one line unless one line genuinely will not do, which the claim reproduces.
- **PASS** In Continuum Engine, `<remarks>` should be reached for only for a trap that will cost someone an afternoon.
  - "Reach for `<remarks>` only for a trap that will cost someone an afternoon" is what the claim states, restriction intact.
- **PASS** In Continuum Engine, code should not include history such as "was X until <date>", "renamed from", or what-it-used-to-be, as that is git's job and the journal's.
  - The bullet forbids history in code and gives git and the journal as the reason, both of which the claim carries.
- **PASS** In Continuum Engine, code comments should avoid restating the design doc, re-arguing a decision, or explaining what a rename touched, and should link the doc if the reader needs it.
  - The "No rationale essays" bullet lists the three prohibitions and the link-the-doc remedy that the claim states.
- **PASS** In Continuum Engine, code comments should comment the trap, not the code, and if the line reads plainly, nothing should be said.
  - The bullet says comment the trap not the code and say nothing when a line reads plainly, matching the claim.
- **PASS** In Continuum Engine, a code comment is considered noise if the line reads plainly, such as `// Redis is the fast path` above a Redis call.
  - The text calls `// Redis is the fast path` noise and says to say nothing for plainly-reading lines, which the claim states as a rule with that example.
- **FAIL** In Continuum Engine, a doc comment longer than the thing it describes is always wrong, and should be cut or moved to a doc. — unfaithful
  - The text attaches "always wrong" to the eight-lines-on-a-`const string` example and gives a cut-or-move directive for longer comments, while the claim transfers "always wrong" to the general condition.
- **FAIL** In Continuum Engine, the formatting section follows the comments rules in the coding guidelines. — unsupported, unfaithful
  - The evidence is only the bare "Formatting:" heading, which says nothing about formatting following the comment rules.
- **PASS** In Continuum Engine, braces must always be used and never omitted, with single-line braces on the same line and multi-line braces on separate lines.
  - The bullet mandates braces always, shows the single-line form on one line, and puts multi-line braces on separate lines, as the claim states.
- **PASS** In Continuum Engine, `ILogger<T>` must always be the first constructor or method parameter.
  - The text states `ILogger<T>` is always the first constructor/method parameter, which is exactly the claim.
- **FAIL** In Continuum Engine, the SQL section follows formatting in the coding guidelines. — unsupported, unfaithful
  - The evidence is only the bare "SQL:" heading, which asserts no ordering relationship to the formatting rules.
- **PASS** In Continuum Engine SQL code, `private static readonly string` fields should be placed directly above the first method that uses them.
  - The bullet requires `private static readonly string` fields directly above the first method that uses them, as the claim states.
- **PASS** In Continuum Engine SQL, each column in INSERT/UPDATE statements should be on its own line for clean diffs.
  - The bullet requires one column per line in INSERT/UPDATE and gives clean diffs as the reason, both present in the claim.
- **PASS** In Continuum Engine SQL code, explicit anonymous types should be used for Dapper binding, and records/DTOs should never be passed directly.
  - The bullet requires explicit anonymous types for Dapper binding and forbids passing records/DTOs directly, which the claim states.
- **FAIL** In Continuum Engine, the JSONB section follows SQL in the coding guidelines. — unsupported, unfaithful
  - The evidence is only the "JSONB (Json Suffix Pattern):" heading, which names a section and pattern but asserts no ordering relative to SQL.
- **PASS** In Continuum Engine JSONB, constructor parameters are named `{Property}Json` (`string?`) for Dapper mapping.
  - The text states constructor params are named `{Property}Json` (`string?`) for Dapper mapping, which the claim reproduces with the type and purpose.
- **PASS** In Continuum Engine JSONB, computed typed properties deserialize once at construction.
  - The sentence "Computed typed properties deserialize once at construction" is asserted verbatim as how the pattern works.
- **PASS** In Continuum Engine JSONB, SQL aliases use `metadata AS MetadataJson`.
  - The text gives the SQL alias `metadata AS MetadataJson`, which the claim states as the alias form used in this pattern.
- **PASS** In Continuum Engine JSONB, writes bind back to the column name.
  - "Writes bind back to column name" is stated exactly as the claim asserts.
- **PASS** In Continuum Engine, the repo never touches `System.Text.Json` for JSONB.
  - "Repo never touches `System.Text.Json`" is the prohibition the claim states within the JSONB context.
- **FAIL** In Continuum Engine, the Cache section follows JSONB in the coding guidelines. — unsupported, unfaithful
  - The evidence is only the bare "Cache:" heading, which asserts no ordering relationship to the JSONB rules.
- **FAIL** In Continuum Engine, caching should be extracted into reusable `static` helpers with `<T>`, with best-effort null on read failure, swallowed write failure, and logged warnings. — not atomic
  - The claim states both the reusable-static-helper convention and the best-effort failure handling exactly as written, but those answer two different questions and should be split.

**Missed**
- The JSONB convention has a name: it is called the "Json Suffix Pattern".
- A `<summary>` is usually enough for a comment (the text presents it as the default before mentioning `<remarks>`).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** The `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1`. — wrong kind (should be Design)
  - The evidence is the identical sentence, so the claim reproduces it exactly, but it describes what the directory holds and the script it depends on rather than why `_ref/` exists, so the kind is off.
- **PASS** In Continuum Engine, the `_ref/` directory contains read-only reference material, and files under it must not be modified.
  - The evidence states the material is read-only and must not be modified, which the claim restates as a prohibition with its reason; the added 'In Continuum Engine' comes from the section scope and changes nothing.
- **FAIL** In Continuum Engine, the full list and upstream sources for reference repos are in `docs/REFS.md`. — wrong kind (should be Behaviour)
  - The evidence is the pointer sentence and the claim restates it faithfully, but it defines no term - it says what `docs/REFS.md` provides - so 'Definition' is the wrong kind.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states the money-as-integer-cents rule with an explicit prohibition on floats, which is exactly what the claim asserts (the only addition is the 'ledger' scope, supplied by the section context).
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence states the idempotent-writes rule and gives its reason (every write carries a key), which the claim reproduces as rule-plus-reason in one statement.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The quoted table row pairs the integer-cents rule with a CHECK constraint on the amount column, which the claim reads as the enforcement mechanism for that rule.
- **PASS** In Continuum Engine, the project layout is referenced in docs/STRUCTURE.md.
  - The evidence is a navigational pointer from the section to docs/STRUCTURE.md for the project layout, matching the claim, though it is a reference link rather than a substantive assertion about the subject.
- **PASS** In Continuum Engine, reference repos are pointed to in docs/REFS.md.
  - The evidence points to docs/REFS.md for reference repos, which is what the claim states, again a pointer rather than a statement about how the engine works.
- **PASS** In Continuum Engine, local models are referenced in docs/models/LOCAL_LLM.md.
  - The evidence links local models to docs/models/LOCAL_LLM.md, matching the claim with no added conditions or certainty.
- **PASS** In Continuum Engine, the architecture is referenced in docs/arch/MILESTONE_00.md.
  - The evidence links architecture to docs/arch/MILESTONE_00.md, exactly what the claim asserts.

