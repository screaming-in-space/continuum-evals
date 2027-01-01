# Judgement — 1

Extractor `nvidia-nemotron-3.5-lightning-30b-a3b` (extract-facts/1), judge `qwen4-35b-a3b`, rubric judge-claims/4.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store

- **FAIL** One governing spirit and four mechanical invariants govern the Context Store. — wrong kind (should be Design)
  - The fragment "One governing spirit and four mechanical invariants" describes the make-up of the law set under the heading "The Laws of the Context Store", and the claim restates exactly that, adding only the heading's subject; the content is sound but it reports the parts of the whole rather than defining a term.
- **PASS** The laws of the Context Store are ordered by precedence.
  - The evidence states the laws are ordered by precedence and the claim asserts precisely that of the Context Store's laws, with nothing added; it reports how the laws are arranged, which is design rather than anything else.
- **FAIL** Each law of the Context Store is subordinate to the one above it and meaningless without it. — wrong kind (should be Design)
  - The evidence states each law is subordinate to the one above it and meaningless without it, which is what the claim says, but the statement is a structural dependency between the laws rather than a must, must-not, or may-only obligation.
- **FAIL** Law Zero governs where the four mechanical invariants are silent. — unfaithful
  - The evidence says "Law Zero is not one of them — it governs where they are silent", where "them/they" refers to the laws just described (the governing spirit and the four invariants); the claim fixes that pronoun to only "the four mechanical invariants" and drops the assertion that Law Zero is not one of the laws.

**Missed**
- Status: the laws of the Context Store are currently "Proposed".
- Scope: the laws constrain schema, repository, service, retrieval, and agent tooling.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Why laws rather than principles > The right model is the oath, not the robot

- **FAIL** Asimov's laws require a robot to act to prevent harm. — wrong kind (should be Definition)
  - The quote says Asimov's laws are action-directing and that a robot must act to prevent harm, which is exactly what the claim states; the label is arguable since it describes what those laws are rather than a rule for this store, but the wording is faithful.
- **PASS** A memory store must not become a system that decides what is good for you and does it.
  - The evidence states that the action-directing framing invites a system that decides what is good for you and does it, and that this is exactly what a memory store must not become; the claim restates that prohibition without addition.
- **FAIL** The Hippocratic model fits better than Asimov's laws for a memory store. — wrong kind (should be Decision)
  - The evidence says only 'The Hippocratic model fits better', with the contrast against Asimov's laws and the memory store supplied by the surrounding text; the claim records a choice between two models rather than a purpose.
- **FAIL** *Primum non nocere* is a restraint for these four laws. — not standalone, wrong kind (should be Definition)
  - The evidence says the maxim is a restraint and that restraint is what the four laws are, so the pairing is fair, but the claim leaves 'these four laws' as an unexplained demonstrative and characterises the maxim rather than stating a rule.
- **PASS** None of the four laws tells the store to pursue truth, promote good claims, or suppress bad ones.
  - The evidence states verbatim that none of them tells the store to pursue truth, promote good claims, or suppress bad ones, and the claim carries only that.
- **FAIL** Every one of the four laws is a prohibition. — wrong kind (should be Definition)
  - The evidence states every one of the laws is a prohibition, but the claim describes the form the laws take rather than stating what must or must not happen.
- **PASS** The four laws are: lose nothing silently, lose nothing irreversibly, and where you must lose, say so.
  - The quote gives the single obligation in three clauses and the claim reproduces all three without adding or strengthening anything.
- **PASS** Do not destroy information in the context store.
  - The evidence states 'Do not destroy it', with 'it' resolved by the surrounding text as the information held by the store; the claim states the same prohibition.
- **PASS** Do not make information unreachable in the context store.
  - The evidence states 'Do not make it unreachable' and the claim renders that prohibition with the referent resolved.
- **PASS** Do not let information go unchallengeable in the context store.
  - The evidence states 'Do not let it go unchallengeable' and the claim states the same prohibition with the referent resolved.
- **PASS** Do not obscure where information came from in the context store.
  - The evidence states 'Do not obscure where it came from' and the claim states that prohibition with the referent resolved.
- **PASS** The four laws are a single obligation applied to the four ways information gets lost: deletion, burial, silencing, and laundering.
  - The evidence says the four laws are a single obligation applied to the four ways information actually gets lost — deletion, burial, silencing and laundering — and the claim reports that structure and mapping exactly.
- **FAIL** A store that only ever refrains can be corrected. — wrong kind (should be Behaviour)
  - The evidence says a store that only ever refrains is one that can be corrected, matching the claim, but this is a general property of such a store rather than a statement about what is true of this system today.
- **FAIL** A store that acts on its own judgement of what is true has to be right. — wrong kind (should be Behaviour)
  - The evidence says a store that acts on its own judgement of what is true is one that has to be right, which the claim reproduces, but it describes a consequence rather than stating a requirement.
- **FAIL** An earlier draft of the laws said simply "first, lose nothing." — wrong kind (should be Status)
  - The evidence reports what an earlier draft of the document said, which is a historical fact about the draft rather than a definition of a term.
- **FAIL** Unachievable principles are precisely the ones that get quietly abandoned, which is the failure mode described under *The honest problem with spirit clauses*. — wrong kind (should be Behaviour)
  - The evidence states the generalisation about unachievable principles and the cross-reference, both of which the claim carries, but it is a generalisation about principles rather than a statement of what must happen.
- **FAIL** This system loses information constantly and by necessity: a context budget forces omission, retention windows prune events, and erasure requests destroy rows. — not standalone
  - The evidence lists the three mechanisms verbatim and the claim restates them, but it keeps the unnamed demonstrative 'this system' instead of naming the store.
- **FAIL** A principle that those all violate is a principle nobody can act on. — not standalone, wrong kind (should be Behaviour)
  - The evidence states that a principle those mechanisms all violate is a principle nobody can act on, but the claim's 'those' is an unresolved demonstrative and the sentence is a generalisation rather than a rule.
- **FAIL** Two clarifications on the medical analogy are provided because both cut against the simple reading. — wrong kind (should be Purpose)
  - The evidence announces two clarifications given because both cut against the simple reading, which the claim restates, but this is a note about the document's structure rather than a definition of a term.
- **FAIL** *Primum non nocere* is not a prohibition on harm. — wrong kind (should be Definition)
  - The evidence states verbatim that the maxim is not a prohibition on harm, and the claim says only that, explaining what the maxim means.
- **FAIL** Surgeons cut people open. — wrong kind (should be Behaviour)
  - The evidence states 'Surgeons cut people open' verbatim and the claim reproduces it, but it is an illustrative example about surgeons rather than a definition of a term.
- **FAIL** *Primum non nocere* is a priority ordering — a thumb on the scale against intervention, not a ban on it. — wrong kind (should be Definition)
  - The evidence says the maxim is a priority ordering, a thumb on the scale against intervention rather than a ban, and the claim carries that exactly; it explains what the maxim means rather than how something is built.
- **PASS** The four laws should be read as strong prohibitions with a defined resolution when they collide.
  - The evidence says the four laws should be read the same way — strong prohibitions with a defined resolution when they collide — and the claim keeps the softer 'should be read' without strengthening it.
- **FAIL** "Do no harm" gives no guidance when every option harms and there is no null action. — wrong kind (should be Definition)
  - The evidence states the maxim gives no guidance when every option harms and there is no null action, and the claim states that while dropping the aside about guidance being most needed, which is permitted.
- **FAIL** This system has trolley cases. — not standalone
  - The evidence states that this system has trolley cases, matching the claim as a present fact, but the claim keeps the unnamed demonstrative 'this system'.
- **FAIL** Precedence information can be found at [Precedence](#precedence). — wrong kind (should be Behaviour)
  - The evidence is a bare pointer to the Precedence section, and the claim restates it as a location of information rather than defining anything.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > Why this is narrow

- **FAIL** The principles "Be truthful" and "Do no evil" are unusable as written because their force depends entirely on who defines the words, and redefining a word is far cheaper than changing code. — wrong kind (should be Design)
  - The evidence states both principles are unusable as written and gives the two reasons the claim reproduces, but nothing here is an obligation — it describes how such clauses work, which is Design rather than Rule.
- **FAIL** A spirit clause launders whatever the current definition happens to be, making "we comply with Law Zero" unfalsifiable the moment the definition is controlled by the party being audited. — wrong kind (should be Behaviour)
  - The evidence states verbatim that a spirit clause launders the current definition and that a compliance claim becomes unfalsifiable once the audited party controls the definition, but this describes what a spirit clause does rather than forbidding anything, so Behaviour fits better than Rule.
- **FAIL** Don't be evil failed for years before it was removed, while it meant whatever its author said it meant. — wrong kind (should be Status)
  - The evidence says 'Don't be evil' failed years before it was removed while it meant whatever its author said it meant, and the claim reports that accurately, but it is a historical assertion rather than a rule of conduct.
- **FAIL** A definition that closes on itself, such as *good is what we do, and we do good*, is not merely weak but actively provides cover. — wrong kind (should be Behaviour)
  - The evidence says a self-closing definition leaves the principle not merely weak but actively providing cover, which the claim reproduces, yet it states an effect rather than an obligation, so Behaviour is the closer kind than Rule.
- **FAIL** Law Zero is deliberately not a claim about truth or goodness. — wrong kind (should be Decision)
  - The evidence states Law Zero is deliberately not a claim about truth or goodness, which the claim matches exactly; it records a choice made between alternatives rather than a prohibition, so Decision is the kind.
- **FAIL** Law Zero is a correspondence property: does what the system shows match what the system holds? — wrong kind (should be Definition)
  - The evidence defines Law Zero as a correspondence property between what the system shows and what the system holds, which the claim states exactly, but it is a definition of what the law means rather than a rule.
- **FAIL** When both sides are inspectable, a mismatch between what the store holds and what the interface presents is a misrepresentation regardless of the claim's truth or agreed meaning of "truth", and nobody needs to adjudicate the world to detect the mismatch. — unsupported, unfaithful
  - The evidence gives one worked example (thin retrieval presented as settled) and separately says the property is hard to redefine because both sides are inspectable, but the claim fuses these into a general rule whose condition is inspectability — a condition the text never states — and shifts 'adjudicate the mismatch' to 'detect' it.
- **PASS** If the store holds a claim with one corroborating author and thin activation, and the interface presents it as settled, that is a misrepresentation whether or not the claim is true or anyone agrees about what "truth" means.
  - The evidence states this conditional in nearly the same words, and the claim is an accurate restatement of a normative criterion for what counts as misrepresentation.
- **FAIL** The narrowing says nothing about whether the store's contents are good. — not standalone, wrong kind (should be Definition)
  - The evidence says the narrowing 'says nothing about whether the store's contents are good', which the claim reproduces, but the subject 'the narrowing' is never resolved to Law Zero, so the claim cannot be read alone.
- **FAIL** The narrowing says only that the store may not lie about itself. — not standalone
  - The evidence says the narrowing states only that the store may not lie about itself, which is a genuine prohibition and correctly captured, but 'the narrowing' is left unanchored to Law Zero so the claim is not standalone.
- **PASS** The store must not present a thin retrieval as a confident one.
  - The evidence is the bare prohibition on presenting a thin retrieval as a confident one, and the claim restates it with the store as subject and 'must not' for the imperative.
- **PASS** The store must not smooth away uncertainty because the interface looks better without it.
  - The evidence forbids smoothing away uncertainty and the claim mirrors it, including the 'because' clause that names the temptation rather than the justification, so nothing is added.
- **PASS** A system must say "I do not recall anything relevant" rather than filling with the least-irrelevant thing to hand, because a system that cannot express ignorance will confabulate.
  - The evidence contains both the instruction to say 'I do not recall anything relevant' rather than filling with the least-irrelevant thing and the reason that a system unable to express ignorance will confabulate, and a rule with its reason counts as one answer.
- **FAIL** A system that cannot express ignorance will confabulate. — wrong kind (should be Behaviour)
  - The evidence states verbatim that a system which cannot express ignorance will confabulate, and the claim reproduces it, but it asserts a causal behaviour rather than an obligation, so Behaviour fits better than Rule.
- **PASS** A system must show the reasoning when asked, including when it is unflattering.
  - The evidence is the imperative to show the reasoning when asked, including when it is unflattering, which the claim states as an obligation without addition.
- **PASS** A system must not imply more corroboration, more authority, or more currency than the record supports.
  - The evidence forbids implying more corroboration, authority or currency than the record supports, and the claim restates that prohibition exactly with the store as subject.
- **PASS** A store can be wrong about the world and still be truthful.
  - The evidence states that a store can be wrong about the world and still be truthful, which the claim reproduces as a statement of what the law permits, and the subject is named.
- **PASS** A store cannot be truthful while misrepresenting what it holds.
  - The evidence states that a store cannot be truthful while misrepresenting what it holds, which the claim reproduces as a prohibition without strengthening.

**Missed**
- Narrowing Law Zero this way is a deliberate trade-off: it costs reach (scope) and buys teeth (enforceability).
- The correspondence formulation is much harder to redefine than a spirit clause, because both sides — what the store holds and what the interface shows — are inspectable.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Law Zero — The Spirit > The test for novel cases

- **FAIL** When the four laws are silent regarding a new feature, ranking tweak, agent tool, or UI affordance, the question about leaving the reader better informed is triggered. — wrong kind (should be Rule)
  - The evidence sets up a test question to be asked when the four laws are silent (listing new features, ranking tweaks, agent tools and UI affordances as the novel cases); the claim recasts this as a mere trigger condition, drops the 'or merely better persuaded' half of the question, and labels it a purpose when it is really the rule for judging novel cases.
- **FAIL** Does this leave the reader better informed, or merely better persuaded? — not standalone
  - The evidence is the test question itself and the claim reproduces it verbatim, but it is a bare quoted question with no named subject or condition, so a reader alone cannot tell what 'this' is or when the question applies.
- **PASS** If the honest answer is that the change merely persuades, it violates Law Zero, regardless of compliance with the other laws.
  - The evidence says that if the honest answer is 'the second' the change violates Law Zero however well it complies with the rest, and the claim legitimately resolves 'the second' to 'merely persuades' while adding nothing further.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The Laws > Second Law — Reachability

- **PASS** No claim may be made permanently unretrievable, except where the First Law's cascade removes it entirely at a user's request.
  - The quoted line is the Second Law verbatim, prohibition and carve-out included, and the claim reproduces it with nothing added.
- **PASS** The First Law's cascade may remove a claim entirely at a user's request.
  - The carve-out clause says the First Law's cascade removes a claim entirely at a user's request, and the claim restates that permission in weaker modal terms, which the text permits.
- **FAIL** Preservation without reachability is a sealed vault. — wrong kind (should be Rule)
  - The sentence is quoted exactly, but it is a metaphor serving as the reason for the law rather than a definition of any term, so 'Definition' mislabels it.
- **PASS** A claim that cannot be retrieved has been deleted in every sense that matters.
  - The sentence is quoted verbatim and states an equivalence used as the law's rationale; 'Rule' is the nearest bucket for a law's stated reason, though no requirement is asserted.
- **PASS** In the Context Store's Second Law, the β floor inside the base-level log enforces activation asymptotes that never run to −∞.
  - The enforcement row lists the β floor inside the base-level log with activation asymptotes that never run to −∞, and the claim asserts exactly that, naming the law it enforces.
- **PASS** The β floor is applied inside the base-level log.
  - The row places the β floor inside the base-level log, which is precisely what this sub-claim asserts, though it is already contained in claim 4.
- **PASS** The ceiling is `min(raw, ceiling)`, which caps how high a claim goes and never pushes it below `τ`.
  - The claim reproduces the row's formula and both of its stated consequences — capping how high a claim goes and never pushing it below τ — with nothing extra.
- **FAIL** The ceiling never pushes a claim below `τ`. — wrong kind (should be Behaviour)
  - The row does say the ceiling never pushes a claim below τ, but this is a property of the mechanism rather than a requirement imposed on the system, so 'Rule' is not the right kind.
- **PASS** Candidate generation is unthresholded and union-based, so a dormant claim still reaches scoring.
  - The row states verbatim that candidate generation is unthresholded and union-based and that a dormant claim therefore still reaches scoring, and the claim keeps both the mechanism and its stated reason.
- **FAIL** Union-based candidate generation ensures a dormant claim still reaches scoring. — unfaithful
  - The text attributes the effect to candidate generation being both unthresholded and union-based, while the claim narrows the cause to union-based alone and hardens 'so' into 'ensures'.
- **PASS** An unthresholded deliberate-search path exists alongside gated recall.
  - The row states verbatim that an unthresholded deliberate-search path exists alongside gated recall, and the claim says no more than that.
- **PASS** `SearchCorpusAsync` implements the unthresholded deliberate-search path.
  - The 'Where' column places that unthresholded deliberate-search path in `SearchCorpusAsync`, so saying it implements the path is a fair reading of the row.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > What the laws do not do

- **FAIL** Asimov's laws are chiefly remembered through stories about how they fail. — wrong kind (should be Status)
  - The evidence is this exact sentence, but it is background framing about how Asimov's laws are remembered, not a definition of any term.
- **FAIL** The laws cannot make the store correct. — wrong kind (should be Behaviour)
  - The evidence states verbatim that the laws cannot make the store correct, which is a limit on what the laws do rather than an obligation, so the kind should be Behaviour rather than Rule.
- **FAIL** The laws preserve that wrongness faithfully and explain it beautifully. — unsupported, unfaithful, not standalone
  - The evidence asserts this only under the condition 'if every claim in it is wrong', and the claim drops both that condition and the referent of the bare demonstrative 'that wrongness'.
- **FAIL** The laws do not prevent burial. — wrong kind (should be Behaviour)
  - The evidence states this exactly, but 'do not prevent' is a capability limit rather than something that must or must not happen, so the kind should be Behaviour.
- **PASS** Reachability guarantees a true claim remains findable, not that it is found.
  - The evidence states exactly this distinction about reachability, and the claim reports it without addition or loss.
- **FAIL** Ten thousand false claims can bury one true one without breaking a single law. — wrong kind (should be Behaviour)
  - The evidence states this exactly, but it is an illustration of the burial limit rather than a statement of present state, so Status is not the right kind.
- **FAIL** Independence-weighted corroboration (R3) blunts burial; it does not solve it. — wrong kind (should be Behaviour)
  - The evidence says R3 blunts burial and does not solve it, and the claim resolves the pronoun correctly, but it describes what a mechanism does rather than what must happen.
- **FAIL** The laws are enforced by code the operator controls. — wrong kind (should be Design)
  - The evidence states this exactly, but it describes what the laws run on and what they depend on rather than an obligation, so the kind should be Design.
- **PASS** The laws are only as strong as the audit trail the Fourth Law produces.
  - The evidence states this exactly, and it names what the laws depend on, so Design is the right kind.
- **FAIL** An operator who can change the code can change the audit. — wrong kind (should be Behaviour)
  - The evidence states this exactly, but it describes what an operator is able to do, not what must or must not happen, so Rule is not the right kind.
- **FAIL** The laws are silent on truth, deliberately. — wrong kind (should be Decision)
  - The evidence states this exactly, and 'deliberately' plus the later contrast with 'the stronger version' marks a chosen stance between alternatives, so the kind is Decision rather than Rule.
- **PASS** Someone can assert the Earth is flat and the store will keep it, surface it, and let it be contested.
  - The evidence states exactly this, and the claim drops only the trailing aside about it being treated as any other claim.
- **FAIL** The laws will not let that claim become the only retrievable one. — not standalone
  - The evidence says this, but it attributes the refusal to the store ('What it will not do') and to a previously named example, so the claim's 'the laws' and the dangling 'that claim' do not stand alone.
- **FAIL** The laws will not let the contrary evidence be deleted, hidden, or stripped of attribution. — not standalone
  - The evidence states the prohibition, but 'the contrary evidence' refers back to an unnamed claim and the evidence attributes it to the store, so the claim is not readable alone.
- **FAIL** That is the whole of the protection, and it is weaker than one would like. It is also achievable, which the stronger version is not. — not atomic, not standalone, wrong kind (should be Decision)
  - The evidence contains both sentences, but they answer two different questions (how weak the protection is, and whether it can be built at all), and 'That' and 'it' leave the subject unnamed.
- **FAIL** The gap between the four of them is where the real risk lives. — not standalone, wrong kind (should be Status)
  - The evidence states this exactly, but 'the four of them' never names the laws and the statement assesses where risk lies rather than prescribing anything, so both the kind and standalone status are off.
- **FAIL** Every failure above is a case the rules do not reach. — not standalone, wrong kind (should be Behaviour)
  - The evidence states this, but 'above' leaves the reader without the set of failures being generalised about, and it describes what the rules do not reach rather than prescribing anything.
- **FAIL** Burial is legal, misleading order is legal, unreadable provenance is legal. — wrong kind (should be Rule)
  - The evidence lists these three legal cases verbatim, and they are permissions rather than a report of present state, so the kind should be Rule.
- **FAIL** That gap is exactly the territory Law Zero governs. — not standalone
  - The evidence states this, but 'That gap' does not name which gap is meant, so the claim cannot be read alone.
- **PASS** Law Zero is stated first and cannot be delegated to the code.
  - The evidence gives both facts as consequences of the gap being Law Zero's territory, and the claim keeps them without adding anything, which is permitted.

**Missed**
- The laws of the context store are expected to fail too, just as Asimov's laws did.
- Their failure modes should be written down rather than discovered.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states money is integer cents and never a float; the claim restates exactly that as a rule.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence states every write carries a key so a retried write changes nothing; the claim restates it as a rule.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The evidence is a table row pairing 'Integer cents' with 'a CHECK constraint on the amount column', i.e. the enforcement mechanism for the integer-cents rule.
- **FAIL** In the Context Store, the Four Laws treat everything as if it were equally replaceable. — wrong kind (should be Behaviour)
  - The evidence says the Four Laws treat the store as if everything were equally replaceable; the claim restates that, though it is an observation about the laws' behaviour, not a must/must-not rule.
- **PASS** In the Context Store, Derived content includes entries and corpus chunked from an ingested document.
  - The evidence lists 'entries and corpus chunked from an ingested document' as the example of the Derived tier; the claim defines Derived content by those examples.
- **PASS** In the Context Store, Witnessed content includes a claim extracted from a conversation or a directly typed assertion.
  - The evidence lists 'a claim extracted from a conversation, a directly typed assertion' as the example of the Witnessed tier; the claim defines Witnessed content by those examples.
- **PASS** In the Context Store, Adjudicated content includes judgements such as this supersedes that, these two are the same, this source is unreliable, or this claim is wrong.
  - The evidence lists the four adjudicated examples and notes 'it is human judgement'; the claim defines Adjudicated content by those examples.
- **PASS** Derived content is cheap.
  - The evidence states directly 'Derived content is cheap'; the claim restates it as a status, though 'cheap' is a property rather than a time-marked fact.
- **PASS** In the Context Store, Derived content is purged and rebuilt whenever chunking improves, extraction changes, or a bad ingest contaminates the store.
  - The evidence says 'you purge and rebuild it whenever [conditions] — and you should be able to, freely'; the claim restates the purge/rebuild practice, though the evidence frames it as a recommended practice plus a capability rather than a hard rule.
- **FAIL** Adjudications are the opposite of Derived content. — not standalone, wrong kind (should be Status)
  - The evidence says only 'Adjudications are the opposite'; the claim keeps that, but 'the opposite' is a relative framing whose referent (Derived content) is only implied, so it is weakly standalone.
- **PASS** Adjudications are the accumulated output of the neuromancer doing the one job nothing else can do, and nothing regenerates them.
  - The evidence states adjudications are the accumulated output of the neuromancer doing the one job nothing else can do and that nothing regenerates them; the claim states this as a design fact.
- **FAIL** In the Context Store, storing Adjudications in the same tables as regenerable content risks destroying the only irreplaceable thing in the system. — wrong kind (should be Design)
  - The evidence states that storing adjudications in the same tables as regenerable content means every purge risks destroying the only irreplaceable thing; the claim restates that risk.
- **PASS** In the Context Store, Adjudications live in context_adjudications, which is append-only and outside the purge path.
  - The evidence states adjudications live apart in context_adjudications, append-only, outside the purge path; the claim states that design.

**Missed**
- The three-tier classification is organised by what survives a rebuild (Tier | Example | Reproducible?), which frames the whole scheme.
- Derived content is reproducible: yes, by re-ingesting the document.
- Witnessed content is not reproducible: no, because the moment happened once.
- Adjudicated content is never reproducible, because it is human judgement.
- The store is not equally replaceable — the premise the tiering exists to correct (the claim only captured the Four Laws' mistaken treatment).
- Derived content should be purgeable and rebuildable freely (the 'you should be able to, freely' requirement, which the claim 8 paraphrase drops).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > The adjudication record > Anchored by content, not by `entry_id`

- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The evidence states exactly this causal pair — a purge-and-rebuild mints new entry_id values and referencing judgements dangle — and the claim restates it without adding anything, though it is repeated verbatim as claims 11 and 18.
- **PASS** Adjudications anchor on content hash plus source path plus section path.
  - The evidence names the three anchor components verbatim and the claim asserts only that anchoring, a statement of how adjudications are built.
- **PASS** When the material has changed, the anchor fails to resolve, loudly.
  - The evidence says that when the material has changed the anchor fails to resolve loudly, which is what the claim states, keeping the changed-material condition.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - The evidence is only the verdict sentence, whose antecedent is the loud failure in the previous line; the claim resolves that pronoun correctly and adds nothing, though it evaluates rather than obliges.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph, because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The evidence gives the non-transfer and both possible causes as an em-dash gloss; the claim renders that gloss as 'because' without strengthening it, and a governing principle with its reason fits Rule.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The evidence says a dangling adjudication turns into a named queue item and that this is the honest outcome; the claim reproduces both, but this describes what the system does, not what is true today, so Status is the wrong kind.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The evidence condemns both silent paths and the claim resolves 'it' to a dangling adjudication, giving both halves of one paired rationale for the loud failure.
- **FAIL** When the anchor fails to resolve, it does so loudly and that is correct rather than unfortunate. — not atomic
  - The evidence's loud-failure sentence and the following verdict are two separate assertions — behaviour and evaluation — and are fused here, and the cause (material having changed) is replaced by the consequence's own condition.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The claim repeats claim 4 word for word against the same evidence, which does state the non-transfer and its two causes.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The claim repeats claim 5 and matches the quote, but the queue-item outcome is behaviour of the system rather than a status statement, so the kind is wrong.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The claim repeats claim 6 and the evidence supports both halves of the silent-reapply/silent-drop condemnation.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The claim is identical to claim 0 and is fully carried by the quoted sentence.
- **PASS** Adjudications anchor on content hash plus source path plus section path, which identity that a rebuild reproduces when the underlying material is unchanged.
  - The evidence supplies both the three anchor components and the property that a rebuild reproduces that identity when the material is unchanged, so the extra clause is faithful, but the claim duplicates claim 1 and is grammatically garbled.
- **FAIL** When the material has changed, the anchor fails to resolve loudly, which is correct rather than unfortunate. — unfaithful, not atomic
  - The quoted evidence covers only the loud failure and not the verdict, so the added 'which is correct rather than unfortunate' goes beyond it, and the claim also fuses two assertions into one.
- **PASS** The loud failure when the anchor fails to resolve is correct rather than unfortunate.
  - The claim repeats claim 3 exactly against the same bare verdict sentence.
- **PASS** A neuromancer's judgement about a paragraph does not automatically transfer to a rewritten paragraph because the rewrite may have fixed the very thing being adjudicated or introduced something new.
  - The claim repeats claims 4 and 8 verbatim and is supported by the quoted sentence.
- **FAIL** A dangling adjudication becomes a queue item reading this judgement has lost its target, re-examine it, which is the honest outcome. — wrong kind (should be Behaviour)
  - The claim repeats claims 5 and 9 and matches the quote, but again the kind is behaviour, not a status statement.
- **PASS** Silently re-applying a dangling adjudication would be fabrication, and silently dropping it would be loss.
  - The claim repeats claims 6 and 10 and is fully carried by the quoted sentence about silent re-application and silent dropping.
- **PASS** A purge-and-rebuild mints new entry_id values, so any judgement referencing one dangles.
  - The claim is a third copy of claim 0 and is supported by the same sentence.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Threat model: what is actually holding this up

- **FAIL** Being explicit about which parties are currently hard to tamper with answers the question of what is actually holding the system up, because the answer is changing. — unsupported, unfaithful
  - The quote says only that it is worth being explicit because the answer is changing; the claim adds a purpose — that this answers 'what is actually holding the system up' — taken from the section heading rather than the quoted sentence, and it is document framing rather than an assertion about the subject.
- **PASS** Today the reasoner is a partial check.
  - The claim restates the quoted sentence verbatim, keeping the 'today' qualifier that marks it as a current-state assertion.
- **PASS** A hosted frontier model is a party the operator cannot silently modify.
  - The claim is the quoted sentence unchanged, stating the property of a hosted frontier model in the threat model.
- **PASS** If the store is captured but the model is not, the model can notice decline to assert what the retrieval does not support or flag that a context looks one-sided.
  - The claim reproduces the conditional and both possible model responses, keeping 'can' rather than strengthening it.
- **FAIL** That is a genuine if accidental separation of powers. — not standalone
  - The wording is faithful, but the claim opens with the dangling demonstrative 'That', so it does not say what thing is the separation of powers.
- **FAIL** It is temporary that local models are not yet the default or fully viable in all contexts. — unsupported, unfaithful, not standalone
  - The quote is only the fragment 'It is temporary'; the claim supplies invented content ('local models are not yet the default or fully viable in all contexts') that the evidence does not state and that the section contradicts by naming LM Studio as the default provider, and it also keeps the pronoun 'It'.
- **PASS** Local models are already viable here with LM Studio as the default provider and will only get easier to run well.
  - The claim matches the sentence, including the parenthetical about LM Studio being the default provider and the forward-looking 'will only get easier'.
- **PASS** A locally-run model can be fine-tuned system-prompted or weight-edited to confabulate on command at which point the operator controls both the record and the reasoner and the separation is gone.
  - The claim carries the whole conditional chain — the manipulation options, operator control of record and reasoner, and the loss of separation — exactly as quoted.
- **FAIL** Two consequences follow from the threat model discussion. — unsupported, unfaithful, wrong kind (should be Behaviour)
  - The evidence is an empty lead-in ('Two consequences:') with no content, so the claim asserts a structural fact about the document plus an unstated attribution ('from the threat model discussion') rather than any property of the subject.
- **PASS** No safeguard may depend on model behaviour because if enforcement leans on the LLM noticing it evaporates exactly when it is needed.
  - The claim states the prohibition and its reason exactly as the section gives them, which is one answer to one question.
- **FAIL** The strongest argument is for keeping the Four Laws mechanical and in the data layer and for Law Zero being a correspondence property rather than a judgement the model is asked to make. — not standalone, wrong kind (should be Design)
  - The content is right, but the claim drops the antecedent of 'This is the strongest argument', leaving it unnamed what the argument is for, and what it states is a design consequence rather than a prohibition.
- **FAIL** The durable defence is tamper-evidence, not incorruptibility. — wrong kind (should be Decision)
  - The claim reproduces the section's chosen stance, but it is a choice between two candidate defences rather than a prohibition.
- **FAIL** Each context_lineage row carries a hash of its predecessor so that retroactive edits stop being silent the chain breaks and an operator can still change the audit but not invisibly. — unfaithful, not standalone, wrong kind (should be Intent)
  - The wording follows the bullet, but the claim presents hash-chaining as a present property of `context_lineage` while the section's lead-in says both mechanisms are 'neither built', so it drops a qualifier that changes what is true.
- **FAIL** AuthorKind.Agent should record which model and which version asserted a claim not merely an agent so that a model swap or fine-tune becomes a visible discontinuity and assertions from before and after stay distinguishable rather than blending together. — wrong kind (should be Intent)
  - The claim keeps the 'should' and the full stated effect, but since `AuthorKind.Agent` does not yet record model and version it is a statement of what the subject is meant to become, not of how it is built.
- **FAIL** Both are cheap additions to context_lineage which is already append-only neither prevents capture but both make it legible afterwards the only category of defence that survives the operator being the adversary. — not standalone
  - Everything asserted appears in the quote, but the claim opens with the pronoun 'Both' and never names the two mechanisms it is about.

**Missed**
- Both tamper-evidence mechanisms are proposals that are not built yet: the section says of hash-chained lineage and model-identity provenance, 'Two mechanisms, neither built'.
- The separation of powers the hosted model gives is accidental rather than designed — stated in the section as 'a genuine, if accidental, separation of powers' (only implicitly captured, and the claim drops the qualifier).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases

- **PASS** When two laws conflict, the lower number wins.
  - The evidence states the precedence rule for conflicting laws verbatim, and the claim asserts exactly that with no addition.
- **FAIL** The lower number winning handles ordering. — wrong kind (should be Behaviour)
  - The evidence only says the precedence rule 'handles ordering'; the claim adds the actor ('the lower number winning') but asserts nothing beyond the text.
- **FAIL** The lower number winning does not handle the harder shape where every available option violates something and refusing to choose is itself a choice with consequences. — wrong kind (should be Behaviour)
  - The evidence contrasts precedence-ordering with 'the harder shape' of cases where every option violates something and refusing to choose is itself a consequential choice, matching the claim.
- **FAIL** Restraint-only ethics have nothing to say about the trolley cases. — wrong kind (should be Behaviour)
  - The evidence says restraint-only ethics 'have nothing to say there', i.e. about the trolley cases, which is what the claim asserts; labelling it a prohibition rather than a limitation is a kind mismatch only.
- **FAIL** "Do no harm" assumes a null action exists. — wrong kind (should be Definition)
  - The evidence is the sentence itself asserting that 'do no harm' presupposes the existence of a null action.
- **FAIL** The trolley problem is the standing counterexample, and this system has genuine trolley cases that are not hypotheticals but paths that execute on every request. — not atomic, wrong kind (should be Status)
  - The evidence calls the trolley problem the standing counterexample and states this system has genuine trolley cases that are paths executing on every request, exactly as claimed.
- **FAIL** In the Context Store's trolley case for Context budget, including entry A means excluding entry B, and injecting nothing is also a choice and usually the worse one. — wrong kind (should be Behaviour)
  - The quoted table row gives the lever ('including entry A means excluding entry B') and the no-null-action reason ('injecting nothing is also a choice, and usually the worse one'), both reproduced with the hedge kept.
- **FAIL** In the Context Store's trolley case for Retention window, pruning old reference events destroys the record, and unbounded growth makes the store unusable which loses everything. — wrong kind (should be Behaviour)
  - Both halves come straight from the Retention window row: pruning destroys the record, and unbounded growth makes the store unusable and loses everything.
- **FAIL** In the Context Store's trolley case for Erasure request, honouring it destroys the record and refusing it harms the person; retaining by default is a decision, not neutrality. — wrong kind (should be Behaviour)
  - The Erasure request row supplies honouring destroys the record, refusing harms the person, and default retention is a decision rather than neutrality, all as the claim states.
- **FAIL** In the Context Store's trolley case for Contested claim under budget, surfacing one side may be worse than surfacing neither, and omitting both also removes the disagreement from view. — wrong kind (should be Behaviour)
  - The Contested claim row says surfacing one side may be worse than surfacing neither and that omitting both removes the disagreement from view; the claim keeps the hedge and adds nothing.
- **FAIL** In the Context Store's trolley case for Retrieval noise ε, accepting occasional retrieval failure entrenches the ranking's own bias per RECALL_AND_ACTIVATION §10. — unsupported, unfaithful
  - The evidence's 'Why there is no null action' column attributes the choice to determinism entrenching the ranking's bias, so the claim's framing of 'accepting occasional retrieval failure' as what entrenches the bias misstates the sentence.
- **FAIL** Assembly is structurally a trolley problem. — wrong kind (should be Behaviour)
  - The evidence states outright that assembly is structurally a trolley problem.
- **FAIL** Every context is a decision about what to omit, and omission is the exact harm the Second Law exists to prevent. — wrong kind (should be Behaviour)
  - The evidence says every context is a decision about what to omit and that omission is the exact harm the Second Law exists to prevent, which the claim reproduces.
- **FAIL** The laws are in tension with the operational reality of the system on every single request. — wrong kind (should be Status)
  - The evidence asserts the laws are in tension with operational reality on every single request, exactly as claimed.
- **FAIL** Pretending otherwise would make the laws decorative. — wrong kind (should be Behaviour)
  - The evidence says 'pretending otherwise would make them decorative'; the claim substitutes 'the laws' for the pronoun and keeps the conditional.

**Missed**
- The section frames the precedence rule's scope narrowly: numbering handles ordering only, and the harder shape of conflict needs the trolley-case treatment (largely covered by claim 2, but the 'numbering only orders' scope statement is not separately extracted).
- The table is explicitly a catalogue of trolley cases the system has — five named cases — and that inventory of cases is itself an assertion, beyond the individual rows.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/CONTEXT_LAWS.md > The Laws of the Context Store > Precedence — the trolley cases > The resolution rule

- **FAIL** Three steps, in order, replace "do no harm" where harm is forced. — unsupported, unfaithful, not standalone
  - The quote establishes only that there are three ordered steps; it says nothing about replacing "do no harm", and the claim never names the rule whose steps these are (it also duplicates claim 1's assertion).
- **FAIL** This replaces "do no harm" where harm is forced. — not standalone
  - The quote states verbatim that this is what replaces "do no harm" where harm is forced, but the claim keeps the unresolved demonstrative "This" instead of naming the resolution rule.
- **PASS** **1. Prefer the reversible harm.**
  - The quoted heading is the first step's rule stated verbatim, with no added condition or strength.
- **FAIL** In the resolution rule, omitting an entry from one context is reversible, because the next turn can include it. — wrong kind (should be Design)
  - The evidence gives a fact about how omission works plus its reason, not a prescription, and the claim reproduces it accurately with the causal link the sentence supplies.
- **FAIL** In the resolution rule, deleting a row is not reversible. — wrong kind (should be Design)
  - The evidence states that deleting a row is not reversible; the claim says exactly that and nothing more, though it is a design fact rather than a requirement.
- **FAIL** In the resolution rule, pruning an event is not reversible. — wrong kind (should be Design)
  - The evidence states that pruning an event is not reversible; the claim matches it exactly, again a design fact rather than a requirement.
- **PASS** In the resolution rule, where the choice is between a loss that can be undone and one that cannot, take the reversible one, even when it is larger in the moment.
  - The quote is the rule verbatim, and the claim keeps both the condition (a loss that can be undone versus one that cannot) and the "even when it is larger in the moment" qualifier.
- **FAIL** This principle is already load-bearing elsewhere in the design: decay is a view rather than a write, supersession appends rather than deletes. — not standalone
  - The quote matches the claim's content, but the claim retains the unresolved "This principle", so a reader cannot tell which principle is meant to be load-bearing elsewhere.
- **FAIL** Precedence just makes the reversible-harm principle explicit as the tiebreaker. — wrong kind (should be Behaviour)
  - "It" resolves to the reversibility principle from the preceding paragraph, and the claim describes what precedence does — makes it the explicit tiebreaker — rather than what must happen.
- **PASS** **2. Make the choice visible. Never omit silently.**
  - The quoted heading is the second step's rule, stated positively and negatively about the same obligation, and the claim reproduces it unchanged.
- **PASS** In the resolution rule, the system cannot decide which side of a trolley case is better.
  - The evidence states verbatim that the system cannot decide which side of a trolley case is better, which constrains what the system may do in such a case.
- **PASS** In the resolution rule, the system can refuse to hide that it pulled the lever.
  - The claim renders the sentence with "it" resolved to the system, matching the evidence's contrast with the system's inability to adjudicate.
- **PASS** In the resolution rule, an assembly that omits must say so — how many candidates cleared threshold, how many were included, on what ordering.
  - The quote states the disclosure obligation and its required content verbatim, and the claim keeps all three items the assembly must report.
- **PASS** In the resolution rule, a pruning pass must record what it pruned.
  - The evidence states the pruning-pass recording obligation verbatim and the claim adds nothing to it.
- **FAIL** In the resolution rule, this is Law Zero as a correspondence property doing its actual work: if you lost something, representing the result as complete is a misrepresentation of what you hold. — not standalone
  - The quote matches the claim, but the claim keeps "this" unresolved, so a reader cannot tell what is being identified as Law Zero as a correspondence property.
- **PASS** **3. Where the harm is irreversible and forced, escalate rather than decide.**
  - The quoted heading states the third step's rule verbatim, including the condition that the harm be both irreversible and forced.
- **PASS** In the resolution rule, the system does not get to make an unrecoverable choice unilaterally.
  - The evidence states verbatim that the system does not get to make an unrecoverable choice unilaterally, and the claim adds no condition or stronger modal.
- **FAIL** In the resolution rule, it gets to demand one — from explicit configured policy, or from the neuromancer. — not standalone
  - The claim reproduces the sentence but leaves both "it" and "one" dangling, so it cannot be read without the preceding claim's system and unrecoverable choice.
- **PASS** In the resolution rule, an irreversible decision taken silently by a heuristic is the worst available outcome, because it is both unrecoverable and unattributed.
  - The claim restates the sentence's ranking and its stated reason (unrecoverable and unattributed) exactly, and this is the reason the escalation rule is given.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Building Features

- **PASS** In Continuum Engine, one should build through the Console first, against the real stores and models.
  - The evidence states 'Build through the Console first, against the real stores and models', and the claim restates that single directive without adding anything (it drops the following sentence, which claim 1 covers).
- **PASS** In Continuum Engine, once a step works in the Console, one should move it into a Temporal workflow that starts after the source has landed in Postgres.
  - The evidence says 'Once a step works there, move it into a Temporal workflow that starts after the source has landed in Postgres', and the claim carries both the condition ('works in the Console') and the Postgres qualifier.
- **PASS** In Continuum Engine, the Console only parses arguments, composes DI and prints.
  - The evidence gives the Console's permitted responsibilities verbatim, and the claim's 'only' preserves the restriction exactly as stated.
- **FAIL** In Continuum Engine, the feature logic lives in a Core project, and the Console calls it through the service layer. — not atomic, wrong kind (should be Design)
  - The evidence does say the feature logic lives in a Core project and that the Console calls it through the service layer, so the claim is supported and faithful, but it bundles two assertions answering different questions (where the logic lives, and by what layer the Console reaches it).
- **PASS** In Continuum Engine, the Console never resolves a repository.
  - The evidence's 'It never resolves a repository' has 'the Console' as its subject, which the claim names in full, keeping the absolute 'never'.
- **PASS** In Continuum Engine, a Temporal activity is a thin wrapper over the same class the Console calls.
  - The evidence states a Temporal activity is a thin wrapper over the same class the Console calls, and the claim reproduces that structural statement without the stated consequence.
- **PASS** In Continuum Engine, a Temporal workflow runs what the Console proved.
  - The evidence's consequence clause is 'what the Console proved is what the workflow runs', which is what the claim asserts about the workflow.
- **PASS** In Continuum Engine, a prototype that works moves out of the Console into a reusable project, where that makes sense.
  - The evidence states a working prototype moves out of the Console into a reusable project, and the claim keeps the limiting qualifier 'where that makes sense'.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Hard Constraints

- **PASS** In Continuum Engine, .NET 10 / C# 14.0 must not target older frameworks.
  - The evidence states the target frameworks and the prohibition 'Do not target older frameworks', which is exactly what the claim asserts.
- **PASS** In Continuum Engine, SQL must never be concatenated; all queries must be parameterized and co-located using Dapper + Npgsql.
  - The bullet says 'Dapper + Npgsql only. All SQL parameterized, co-located, never concatenated', and the claim restates the prohibition plus the parameterization/co-location requirements, simply dropping the exclusivity 'only' (weaker, so acceptable).
- **PASS** In Continuum Engine, schema and seed changes must edit the original init script in Continuum.PostgreSql/Scripts/00_init/ or the row in Scripts/01_seed/; never add an update script, as DbUp journals by name and the dev database must be rebuilt to apply edits, and its data is disposable and dropped after extraction tests.
  - The evidence gives the edit-the-init-script rule, the ban on update scripts, the DbUp journaling reason, the rebuild step and the disposable-data justification, all of which the claim reports without adding anything.
- **FAIL** In Continuum Engine, existing update scripts get folded in and deleted when init scripts are edited to always build the current database. — unfaithful
  - The text says update scripts get folded in and deleted because the init scripts alone must always build the current database, but the claim re-casts this as conditional on the init scripts being edited.
- **PASS** In Continuum Engine, Temporal workflows are deterministic, and non-determinism is allowed only inside Activities.
  - The evidence says workflows are deterministic and non-determinism lives only inside Activities, which the claim states unchanged.
- **PASS** In Continuum Engine, clients never see Redis keys; they only see Gateway URLs and attach tokens.
  - The evidence's 'Clients never see Redis keys - only Gateway URLs + attach tokens' is exactly the two halves of the claim.
- **PASS** In Continuum Engine, Gateways never call inference providers; only Workers execute inference.
  - The evidence states Gateways never call inference providers and only Workers do, matching the claim verbatim in substance.
- **PASS** In Continuum Engine, CommunityToolkit Span-based overloads are preferred for zero-copy with no intermediate byte arrays.
  - The evidence says 'prefer Span-based overloads. Zero-copy, no intermediate byte arrays', and the claim renders the preference and its stated rationale.
- **PASS** In Continuum Engine, developers must write a BenchmarkDotNet benchmark in src/Core/Utilities/Continuum.Benchmarks comparing candidate approaches for new code touching hot paths or allocation-sensitive areas, using [MemoryDiagnoser] + [ShortRunJob] and committing the benchmark alongside the code for reproducibility.
  - The evidence requires a BenchmarkDotNet benchmark in the named project for hot-path/allocation-sensitive code, with those two attributes, committed alongside the code, all of which the claim keeps including the trigger condition.
- **PASS** In Continuum Engine, parameters must be fitted on a balanced objective of recall and correct abstention, with invariant mechanisms applied as admissibility filters over the parameter grid rather than judging cells by eye.
  - The evidence directs fitting on a balanced objective and using invariants as admissibility filters over the grid, which is what the claim states (it omits the headline prohibition, which is permitted).
- **FAIL** On 2026-09-21 in Continuum Engine, the top-scoring configuration was rejected for failing cold-start reachability by 0.08 units. — wrong kind (should be Decision)
  - The evidence does record the 2026-09-21 rejection of the top-scoring configuration for failing cold-start reachability by 0.08 units, but this is a recorded decision, not a constraint on behaviour.
- **PASS** In Continuum Engine, primary sources must be read directly; search summaries are not citations, and where a source cannot be read, the claim must be marked as secondary with an explanation so the recheck list exists when access arrives.
  - The evidence commands reading the primary source, denies citation status to search summaries, and requires marking unreadable sources as secondary with a reason, all of which the claim reproduces (it omits the pdftotext/curl instruction).
- **FAIL** On 2026-09-21, four primary sources were worked from summaries due to no PDF text extractor being installed; after installing pdftotext -layout, the re-read overturned five claims, three about this codebase's own activation spec. — wrong kind (should be Status)
  - The evidence narrates the 2026-09-21 incident and its outcome exactly as claimed, but the fact is a historical record rather than a constraint.
- **PASS** In Continuum Engine, architecture defaults must come from the reference manual or the source, never from worked examples or tutorial models.
  - The evidence says defaults come from the reference manual or the source and never from a worked example, with tutorial model settings named as the counter-case, matching the claim.
- **PASS** In Continuum Engine, an evaluation corpus must not contain any documents describing the evaluation, as design docs, result tables, and journal entries about a harness score as gold when that harness searches them cause invisible inflation.
  - The evidence states the prohibition on evaluation-describing documents and gives the invisible-inflation reason the claim cites.
- **PASS** In Continuum Engine, hand-maintained exclusion lists do not work because the contaminating document is always written after the list.
  - The evidence asserts hand-maintained exclusion lists do not work because the contaminating document is always written after the list, which is the claim word for word.
- **PASS** In Continuum Engine, contamination must be enforced in code by failing the run if any corpus section mentions an arm or probe identifier.
  - The evidence says 'Enforce it in code: fail the run if any corpus section mentions an arm or probe identifier', exactly the requirement the claim states.

**Missed**
- The older benchmark suites in `src/Benchmarks/` move to `src/Core/Utilities/Continuum.Benchmarks` as they are touched (an intent about migration, absent from the list).
- Never fit a parameter on a metric that a weaker setting improves for free, because recall rises monotonically as a retrieval threshold falls and the mechanism beneath the headline number dies (the headline prohibition and its reason, which claim 9 drops).
- `pdftotext` is available and should be used, and `curl -sk` the paper if it is not already in `docs/research/` (an actionable instruction absent from claim 11).
- ACT-R tutorial models set `:rt −2`, `:ans 0.4`, `:lf 0.63` while the architecture defaults are `0.0`, `nil` and `1.0`, and secondary sources repeat the tutorial numbers, silently propagating them into constants that get fitted around.
- A results table in `docs/research/memory/` overstated recall by 8 points for an entire session (the concrete incident justifying the corpus rule).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Transport Conventions > Client-Side Relay Consumption

- **PASS** The three-phase lifecycle for client-side relay consumption is Connect → Run → Dispose.
  - The evidence states the three-phase lifecycle verbatim as Connect → Run → Dispose, and the claim asserts exactly that for client-side relay consumption, with nothing added or dropped.
- **PASS** In Continuum Engine, Channel<T> bridges transport callbacks into async processing.
  - The bullet says Channel<T> bridges transport callbacks into async processing and the claim repeats that role, with 'In Continuum Engine' taken from the section path rather than added content; describing what the component turns into what fits Design.
- **PASS** In Continuum Engine, completion is determined by counting terminal events, without waiting for channel or transport close.
  - The bullet gives the instruction to count terminal events for completion and forbids waiting for channel/transport close, and the claim states both halves with no added reason or strength.
- **FAIL** In Continuum Engine, the transport connection owner implements IAsyncDisposable and stores connection and subscription as fields. — wrong kind (should be Rule)
  - The evidence states the owner implements IAsyncDisposable and instructs storing connection + subscription as fields, and the claim carries both across unchanged, though as a directive in a coding-rules list it is a requirement rather than a description of construction.
- **PASS** In Continuum Engine, send and receive are fully decoupled via Task.WhenAll, and neither blocks the other.
  - The bullet states send and receive are fully decoupled via Task.WhenAll and that neither blocks the other, and the claim joins those two phrasings of the same design fact without adding a mechanism or guarantee the text does not give.

**Missed**
- The section points to a reference implementation: src/Apps/Continuum.Console/Prototypes/InferenceSignalRDemo.cs (a worked example of these conventions).

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Temporal Troubleshooting

- **FAIL** In the .NET SDK, a [WorkflowSignal] method name with an Async suffix has the suffix stripped by the server, so SendPromptAsync registers as SendPrompt, and calling SignalAsync with the full name SendPromptAsync delivers the signal but silently drops it because no handler matches, leaving the workflow on WaitConditionAsync forever. — unsupported, unfaithful, not atomic
  - The evidence attributes the Async-suffix stripping to the .NET SDK, but the claim says the server strips it, and it also merges the naming mechanism with the silent-drop failure mode and its WaitConditionAsync symptom.
- **FAIL** In the .NET SDK, a query method name with an Async suffix has the suffix stripped by the server, so GetStateAsync registers as GetState. — unfaithful
  - The evidence says the same convention applies to queries and that GetStateAsync registers as "GetState", which the claim reports, but it never says the server does the stripping.
- **PASS** In Continuum Engine, signal and query names should always be defined as constants in a constants class (e.g., ChatConstants, AgentConstants) rather than hardcoded at call sites.
  - The evidence states the mandate verbatim (always use constants, never hardcode at the call site, define once in a constants class such as ChatConstants or AgentConstants) and the claim adds nothing beyond it.
- **FAIL** In Continuum Engine, AddTemporalClient must use the two-arg overload (connectionString, namespace) because the hosted worker expects the client to be fully configured via this path. — wrong kind (should be Rule)
  - The claim reproduces the mandate, the rejected options-callback alternative and the hosted-worker reason given in the evidence, but the content is a mandate rather than a description of construction.
- **FAIL** In Continuum Engine, BackgroundServiceExceptionBehavior.Ignore means hosted services including the Temporal worker won't crash the host on failure and errors are only visible in logs; if the worker starts but never processes workflows, silent connection errors should be checked. — not atomic, wrong kind (should be Behaviour)
  - The wording tracks the evidence, but it fuses what BackgroundServiceExceptionBehavior.Ignore does with a separate troubleshooting instruction to check for silent connection errors.
- **FAIL** In Continuum Engine, AddTemporalClient uses the two-arg overload (connectionString, namespace), enforced as a CHECK constraint on the amount column. — unsupported, unfaithful, not atomic, wrong kind (should be Rule)
  - The evidence supports only the two-arg overload requirement, while the claim adds an enforced CHECK constraint on an amount column that appears nowhere in the section, and repeats claim 3.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Code Style

- **PASS** In Continuum Engine, code follows existing patterns.
  - The evidence is the imperative 'Follow existing patterns' under General, and the claim restates it as a rule scoped to the Continuum Engine.
- **PASS** In Continuum Engine, comments are only needed to explain non-obvious behavior.
  - The evidence says 'No comments unless they explain non-obvious behavior', which is exactly the conditional the claim states.
- **PASS** In Continuum Engine, primary constructors are used where the codebase does.
  - The evidence says 'Use primary constructors where the codebase does', matching the claim's conditional use without added strength.
- **PASS** In Continuum Engine, `ConfigureAwait(false)` is required in `Core/` only.
  - The evidence states '`ConfigureAwait(false)` in `Core/` only', and the claim renders that as a requirement confined to `Core/`.
- **PASS** In Continuum Engine, comments are simple, succinct, and only when needed.
  - The quoted heading gives the three comment qualities verbatim, and the claim asserts no more.
- **PASS** In Continuum Engine, a code comment should be one line unless one line genuinely will not do.
  - The bullet states 'One line unless one line genuinely will not do', which the claim reproduces with its exception intact.
- **PASS** In Continuum Engine, `<remarks>` should be reached for only for a trap that will cost someone an afternoon.
  - The evidence says 'Reach for `<remarks>` only for a trap that will cost someone an afternoon', and the claim keeps both the restriction and the threshold.
- **PASS** In Continuum Engine, code should not include history such as "was X until <date>", "renamed from", or what-it-used-to-be, as that is git's job and the journal's.
  - The evidence forbids history in code and gives git and the journal as its reason; the claim carries both without addition.
- **PASS** In Continuum Engine, code comments should avoid restating the design doc, re-arguing a decision, or explaining what a rename touched, and should link the doc if the reader needs it.
  - The bullet forbids rationale essays (restating the design doc, re-arguing, explaining a rename) and offers the link-the-doc alternative, both of which appear in the claim.
- **PASS** In Continuum Engine, code comments should comment the trap, not the code, and if the line reads plainly, nothing should be said.
  - The evidence says to comment the trap not the code and to say nothing when a line reads plainly, which is precisely what the claim states.
- **PASS** In Continuum Engine, a code comment is considered noise if the line reads plainly, such as `// Redis is the fast path` above a Redis call.
  - The evidence gives one instance (`// Redis is the fast path` is noise) alongside 'if the line reads plainly, say nothing', and the claim generalises that to plainly-reading lines.
- **FAIL** In Continuum Engine, a doc comment longer than the thing it describes is always wrong, and should be cut or moved to a doc. — unfaithful
  - The evidence says only that a comment longer than its subject should be cut or moved, while 'always wrong' is stated about a separate example (eight lines on a `const string`), so the claim imports that stronger verdict.
- **FAIL** In Continuum Engine, the formatting section follows the comments rules in the coding guidelines. — unsupported, unfaithful
  - The evidence is the bare heading '**Formatting:**', which states no rule about formatting following the comment rules.
- **PASS** In Continuum Engine, braces must always be used and never omitted, with single-line braces on the same line and multi-line braces on separate lines.
  - The evidence requires braces always and specifies single-line and multi-line placement, all of which the claim reproduces.
- **PASS** In Continuum Engine, `ILogger<T>` must always be the first constructor or method parameter.
  - The evidence says `ILogger<T>` is always the first constructor/method parameter, matching the claim's 'must always be first'.
- **FAIL** In Continuum Engine, the SQL section follows formatting in the coding guidelines. — unsupported, unfaithful
  - The evidence is the bare heading '**SQL:**', which asserts nothing about the SQL section following formatting rules.
- **PASS** In Continuum Engine SQL code, `private static readonly string` fields should be placed directly above the first method that uses them.
  - The evidence places `private static readonly string` fields directly above the first method that uses them, exactly as claimed.
- **PASS** In Continuum Engine SQL, each column in INSERT/UPDATE statements should be on its own line for clean diffs.
  - The evidence says one column per line in INSERT/UPDATE for clean diffs, and the claim keeps both the rule and its stated reason.
- **PASS** In Continuum Engine SQL code, explicit anonymous types should be used for Dapper binding, and records/DTOs should never be passed directly.
  - The evidence prescribes explicit anonymous types for Dapper binding and forbids passing records/DTOs directly, both present in the claim.
- **FAIL** In Continuum Engine, the JSONB section follows SQL in the coding guidelines. — unsupported, unfaithful
  - The evidence is the bare heading '**JSONB (Json Suffix Pattern):**', which states no ordering relationship to the SQL section.
- **PASS** In Continuum Engine JSONB, constructor parameters are named `{Property}Json` (`string?`) for Dapper mapping.
  - The evidence names constructor params `{Property}Json` (`string?`) for Dapper mapping, and the claim states the same naming rule with its purpose.
- **PASS** In Continuum Engine JSONB, computed typed properties deserialize once at construction.
  - The evidence states computed typed properties deserialize once at construction, which is how the pattern works and what the claim asserts.
- **PASS** In Continuum Engine JSONB, SQL aliases use `metadata AS MetadataJson`.
  - The evidence gives 'SQL aliases: `metadata AS MetadataJson`' as part of the JSONB pattern, which the claim states as the aliasing convention.
- **PASS** In Continuum Engine JSONB, writes bind back to the column name.
  - The evidence says 'Writes bind back to column name', restated without addition by the claim.
- **PASS** In Continuum Engine, the repo never touches `System.Text.Json` for JSONB.
  - The evidence says 'Repo never touches `System.Text.Json`' within the JSONB rules, which the claim reproduces as an absolute prohibition.
- **FAIL** In Continuum Engine, the Cache section follows JSONB in the coding guidelines. — unsupported, unfaithful
  - The evidence is the bare heading '**Cache:**', which asserts nothing about its position relative to the JSONB section.
- **FAIL** In Continuum Engine, caching should be extracted into reusable `static` helpers with `<T>`, with best-effort null on read failure, swallowed write failure, and logged warnings. — not atomic
  - The evidence does state helper extraction and the best-effort failure handling, but the claim bundles two different questions (where cache code lives, and what happens on failure) into one fact.

**Missed**
- A `<summary>` tag is usually enough for a code comment.
- Eight lines of doc comment on a `const string` is always wrong (the concrete illustration behind 'length must earn itself').

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference Repos (`_ref/`)

- **FAIL** The `_ref/` directory contains upstream reference repos synchronized via `scripts/sync-refs.ps1`. — wrong kind (should be Design)
  - The evidence is the sentence itself, which says `_ref/` holds upstream reference repos kept in sync by `scripts/sync-refs.ps1`, and the claim asserts exactly that, but it reports what the directory holds and what script populates it rather than why the directory exists.
- **PASS** In Continuum Engine, the `_ref/` directory contains read-only reference material, and files under it must not be modified.
  - The evidence states the material is read-only and instructs not to modify files under `_ref/`, and the claim restates that prohibition at the same strength, with the Continuum Engine scope supplied by the section heading.
- **FAIL** In Continuum Engine, the full list and upstream sources for reference repos are in `docs/REFS.md`. — wrong kind (should be Behaviour)
  - The evidence points the reader to `docs/REFS.md` as the place holding the full list and upstream sources, and the claim reports that pointer accurately, but it is not a definition of a term — it says what `docs/REFS.md` provides.

---

## src/Core/Utilities/Continuum.Benchmarks/Extraction/Corpus/RULES.md > Coding Rules - Continuum Engine > Reference

- **PASS** In the ledger, money is stored as integer cents, never as a float.
  - The evidence states the rule ('Money is integer cents. Never store a float.') and the claim restates it exactly, with 'In the ledger' only naming the subject rather than adding content.
- **PASS** In the ledger, every write carries a key, so a retried write changes nothing.
  - The evidence gives both the requirement (every write carries a key) and its stated consequence/reason (a retried write changes nothing), which the claim reproduces without strengthening.
- **PASS** In the ledger, the rule that money is integer cents is enforced by a CHECK constraint on the amount column.
  - The evidence is a table row pairing 'Integer cents' with 'a CHECK constraint on the amount column', which reads as rule-to-enforcement and supports the claim that the rule is enforced that way; the claim adds no extra detail.
- **PASS** In Continuum Engine, the project layout is referenced in docs/STRUCTURE.md.
  - The evidence is a reference bullet pointing the project layout at docs/STRUCTURE.md, which is what the claim asserts, with the section heading supplying the Continuum Engine scope.
- **PASS** In Continuum Engine, reference repos are pointed to in docs/REFS.md.
  - The evidence is a reference bullet pointing reference repos at docs/REFS.md, matching the claim's assertion with nothing added.
- **PASS** In Continuum Engine, local models are referenced in docs/models/LOCAL_LLM.md.
  - The evidence points local models at docs/models/LOCAL_LLM.md, which is precisely what the claim states.
- **PASS** In Continuum Engine, the architecture is referenced in docs/arch/MILESTONE_00.md.
  - The evidence points architecture at docs/arch/MILESTONE_00.md, and the claim asserts only that pointer.

